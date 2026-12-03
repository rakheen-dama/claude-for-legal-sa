#!/usr/bin/env bash
# Build and run the ZA eval suites with `claude plugin eval` (PAID: each case is a
# real Claude Code run on your own credential, plus LLM judge calls).
#
# Usage: bash scripts/run-za-evals.sh [plugin|all] [--case GLOB ...] [--max-cost-usd N]
#                                     [--judge-model M] [--keep-suites] [--no-reasons]
#
#   plugin|all        one plugin with cases under jurisdictions/za/evals/, or all (default)
#   --case GLOB       only cases whose <skill>--<case> name matches GLOB
#                     (e.g. "termination-review--case-01*"); repeatable
#   --max-cost-usd N  total budget across every plugin run by this call (default 5).
#                     Each plugin gets what is left of N; the CLI checks its ceiling
#                     before each run starts, so the overrun is at most one run.
#                     0 is a free dry run: the CLI validates every staged case and
#                     stops before running any (invalid cases print "✗" in the log).
#   --judge-model M   model for the llm graders (default sonnet; the CLI's own
#                     default is haiku, which misses nuance in legal answers)
#   --keep-suites     keep the generated <plugin>/evals-za/ suites afterwards
#                     (default: removed, so nothing untracked stays in plugin dirs)
#   --no-reasons      do not re-ask the judge why a case failed (see "Reasons" below)
#
# Steps: scripts/build-za-evals.py writes <plugin>/evals-za/ (git-ignored). For each
# plugin with built cases, the plugin (with its suite) is copied to a mktemp
# directory with its overlay symlinks dereferenced, as the installer does: the eval
# sandbox refuses reads that resolve outside the plugin under test. Then:
#   claude plugin eval <copy> --eval-dir evals-za --trust-plugin --scaffold \
#     --ablation none --runs 1 --no-publish --judge-model <M> --threshold 0 \
#     --json <out> --max-cost-usd <left>
# The copy is deleted after each run (and on exit). Results stay in
# logs/za-evals/<UTC timestamp>/ (git-ignored): <plugin>.json, <plugin>.log and
# <plugin>.html (the CLI's report).
#
# --threshold 0 stops the CLI from failing on scores; scripts/za-eval-summary.py
# grades instead and prints one line per case:
#   PASS     every grader passed
#   NOTE     only matches-notes failed (disagrees with the case notes, which are a
#            reference, not an authority); does not affect the exit code
#   FAIL     any other grader failed, or the run errored or timed out
#   SKIPPED  not run, or its llm graders skipped, because the budget ran out
#
# Reasons: the CLI records an llm grader's votes but not why. After each plugin,
# unless --no-reasons or a dry run, scripts/za-eval-reasons.py re-asks the judge
# model (no tools) for a per-check verdict and reason on each failed llm grader and
# writes <plugin>.reasons.md next to the results. It spends from the same budget,
# at most $0.50 per plugin (about $0.04 per failed grader).
#
# Exits 0 if no case is FAIL or SKIPPED (a dry run counts cases as validated);
# 1 on any FAIL or SKIPPED case, an invalid case file, a build error or a CLI error.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$SCRIPT_DIR")"

usage() { awk 'NR > 1 && !/^#/ { exit } NR > 1 { sub(/^# ?/, ""); print }' "$0"; }

TARGET="all"
CASE_ARGS=()
BUDGET="5"
JUDGE_MODEL="sonnet"
KEEP_SUITES=0
REASONS=1
TARGET_SET=0
while [ $# -gt 0 ]; do
    case "$1" in
        -h|--help) usage; exit 0 ;;
        --case) [ $# -ge 2 ] || { echo "FAIL: --case needs a value" >&2; exit 1; }; CASE_ARGS+=(--case "$2"); shift 2 ;;
        --max-cost-usd) [ $# -ge 2 ] || { echo "FAIL: --max-cost-usd needs a value" >&2; exit 1; }; BUDGET="$2"; shift 2 ;;
        --judge-model) [ $# -ge 2 ] || { echo "FAIL: --judge-model needs a value" >&2; exit 1; }; JUDGE_MODEL="$2"; shift 2 ;;
        --keep-suites) KEEP_SUITES=1; shift ;;
        --no-reasons) REASONS=0; shift ;;
        -*) echo "FAIL: unknown option $1" >&2; usage >&2; exit 1 ;;
        *)
            if [ "$TARGET_SET" -eq 1 ]; then echo "FAIL: more than one plugin given" >&2; exit 1; fi
            TARGET="$1"; TARGET_SET=1; shift ;;
    esac
done

if ! [[ "$BUDGET" =~ ^[0-9]+(\.[0-9]+)?$ ]]; then
    echo "FAIL: --max-cost-usd must be a number, got: $BUDGET" >&2
    exit 1
fi
if ! command -v claude >/dev/null 2>&1; then
    echo "FAIL: claude CLI not found on PATH" >&2
    exit 1
fi

PLUGIN_ARGS=()
if [ "$TARGET" != "all" ]; then
    PLUGIN_ARGS=(--plugin "$TARGET")
fi

STAGE_ROOT="$(mktemp -d "${TMPDIR:-/tmp}/za-evals.XXXXXX")"
cleanup() {
    rm -rf "$STAGE_ROOT"
    if [ "$KEEP_SUITES" -eq 0 ]; then
        python3 "$SCRIPT_DIR/build-za-evals.py" --clean ${PLUGIN_ARGS[@]+"${PLUGIN_ARGS[@]}"} >/dev/null || true
    fi
}
trap cleanup EXIT

echo "=== Build ==="
python3 "$SCRIPT_DIR/build-za-evals.py" ${CASE_ARGS[@]+"${CASE_ARGS[@]}"} ${PLUGIN_ARGS[@]+"${PLUGIN_ARGS[@]}"} | tail -1

# Plugins that now have at least one built case, in name order.
PLUGINS=()
for dir in "$ROOT"/jurisdictions/za/evals/*/; do
    p="$(basename "$dir")"
    if [ "$TARGET" != "all" ] && [ "$p" != "$TARGET" ]; then continue; fi
    if compgen -G "$ROOT/$p/evals-za/*--*/prompt.md" >/dev/null; then PLUGINS+=("$p"); fi
done

OUT="$ROOT/logs/za-evals/$(date -u +%Y-%m-%dT%H-%M-%SZ)"
mkdir -p "$OUT"

DRY_RUN=0
if python3 -c "import sys; sys.exit(0 if float(sys.argv[1]) == 0 else 1)" "$BUDGET"; then DRY_RUN=1; fi

# Prints the per-case lines from za-eval-summary.py, adds its COST to SPENT and its
# COUNTS to the totals, and sets FAILED when it exits non-zero. Args: suite [json].
TOTALS="pass=0 note=0 fail=0 skipped=0 validated=0"
summarise() {
    local args=(--suite "$1") out src=0
    if [ $# -ge 2 ]; then args+=(--json "$2"); fi
    if [ "$DRY_RUN" -eq 1 ]; then args+=(--dry-run); fi
    out="$(python3 "$SCRIPT_DIR/za-eval-summary.py" "${args[@]}")" || src=$?
    echo "$out" | grep -v '^COST \|^COUNTS ' || true
    COST="$(echo "$out" | sed -n 's/^COST //p')"
    SPENT=$(python3 -c "import sys; print(f'{float(sys.argv[1]) + float(sys.argv[2] or 0):.4f}')" "$SPENT" "$COST")
    TOTALS=$(python3 - "$TOTALS" "$(echo "$out" | sed -n 's/^COUNTS //p')" <<'PY'
import sys
def parse(s):
    return {k: int(v) for k, v in (kv.split("=") for kv in s.split())}
a, b = parse(sys.argv[1]), parse(sys.argv[2] or "")
print(" ".join(f"{k}={a[k] + b.get(k, 0)}" for k in a))
PY
)
    if [ "$src" -ne 0 ]; then FAILED=1; fi
}

echo ""
echo "=== Run (budget \$$BUDGET across ${#PLUGINS[@]} plugin(s), judge $JUDGE_MODEL) ==="
SPENT="0"
FAILED=0
COST="0"
for p in ${PLUGINS[@]+"${PLUGINS[@]}"}; do
    LEFT=$(python3 -c "import sys; print(f'{max(float(sys.argv[1]) - float(sys.argv[2]), 0):.4f}')" "$BUDGET" "$SPENT")
    if python3 -c "import sys; sys.exit(0 if float(sys.argv[2]) > 0 and float(sys.argv[1]) <= 0 else 1)" "$LEFT" "$BUDGET"; then
        echo "$p: SKIPPED (budget used up)"
        summarise "$ROOT/$p/evals-za"
        continue
    fi
    echo "$p (budget left \$$LEFT):"
    STAGE="$STAGE_ROOT/$p"
    cp -RL "$ROOT/$p" "$STAGE"
    rm -rf "$STAGE/evals-za/results"
    RC=0
    claude plugin eval "$STAGE" --eval-dir evals-za --trust-plugin --scaffold \
        --ablation none --runs 1 --no-publish --judge-model "$JUDGE_MODEL" --threshold 0 \
        --json "$OUT/$p.json" --report "$OUT/$p.html" --output-dir "$STAGE_ROOT/$p-results" \
        --max-cost-usd "$LEFT" > "$OUT/$p.log" 2>&1 || RC=$?
    rm -rf "$STAGE" "$STAGE_ROOT/$p-results"
    if [ ! -s "$OUT/$p.json" ]; then
        echo "  FAIL: no result JSON (exit $RC); see $OUT/$p.log"
        FAILED=1
        continue
    fi
    summarise "$ROOT/$p/evals-za" "$OUT/$p.json"
    INVALID=$(grep -c '^✗' "$OUT/$p.log" || true)
    if [ "$INVALID" -gt 0 ]; then
        echo "  FAIL: $INVALID invalid case file(s); see $OUT/$p.log"
        FAILED=1
    fi
    echo "  cost \$$COST, CLI exit $RC"
    if [ "$REASONS" -eq 1 ] && [ "$DRY_RUN" -eq 0 ]; then
        RLEFT=$(python3 -c "import sys; print(f'{min(max(float(sys.argv[1]) - float(sys.argv[2]), 0), 0.5):.4f}')" "$BUDGET" "$SPENT")
        RCOST="$(python3 "$SCRIPT_DIR/za-eval-reasons.py" --json "$OUT/$p.json" --out "$OUT/$p.reasons.md" \
            --judge-model "$JUDGE_MODEL" --max-cost-usd "$RLEFT" | sed -n 's/^COST //p')" || RCOST=0
        SPENT=$(python3 -c "import sys; print(f'{float(sys.argv[1]) + float(sys.argv[2] or 0):.4f}')" "$SPENT" "$RCOST")
        if [ -s "$OUT/$p.reasons.md" ]; then echo "  reasons: $OUT/$p.reasons.md (\$${RCOST:-0})"; fi
    fi
    # With --threshold 0 the CLI exits 0, or 2 when the cost ceiling stops it (the
    # cases it did not run are reported SKIPPED above). Anything else is an error.
    if [ "$RC" -ne 0 ] && [ "$RC" -ne 2 ]; then
        echo "  FAIL: claude plugin eval exited $RC; see $OUT/$p.log"
        FAILED=1
    fi
done

echo ""
echo "Cases: $TOTALS"
echo "Total cost: \$$SPENT"
echo "Results: $OUT"
exit "$FAILED"
