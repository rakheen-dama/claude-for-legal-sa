#!/usr/bin/env bash
# Build and run the ZA eval suites with `claude plugin eval` (PAID: each case is a
# real Claude Code run on your own credential, plus LLM judge calls).
#
# Usage: bash scripts/run-za-evals.sh [plugin|all] [--case GLOB ...] [--max-cost-usd N]
#                                     [--judge-model M] [--keep-suites]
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
#
# Steps: scripts/build-za-evals.py writes <plugin>/evals-za/ (git-ignored). For each
# plugin with built cases, the plugin (with its suite) is copied to a mktemp
# directory with its overlay symlinks dereferenced, as the installer does: the eval
# sandbox refuses reads that resolve outside the plugin under test. Then:
#   claude plugin eval <copy> --eval-dir evals-za --trust-plugin --scaffold \
#     --ablation none --runs 1 --no-publish --judge-model <M> \
#     --json <out> --max-cost-usd <left>
# The copy is deleted after each run (and on exit). Results stay in
# logs/za-evals/<UTC timestamp>/ (git-ignored): <plugin>.json, <plugin>.log and
# <plugin>.html (the CLI's report). Prints one line per case and the path.
#
# Exits 0 if every case passed every grader, 1 otherwise (a failed grader, a
# build error, the budget running out, or a CLI error).

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$SCRIPT_DIR")"

usage() { awk 'NR > 1 && !/^#/ { exit } NR > 1 { sub(/^# ?/, ""); print }' "$0"; }

TARGET="all"
CASE_ARGS=()
BUDGET="5"
JUDGE_MODEL="sonnet"
KEEP_SUITES=0
TARGET_SET=0
while [ $# -gt 0 ]; do
    case "$1" in
        -h|--help) usage; exit 0 ;;
        --case) [ $# -ge 2 ] || { echo "FAIL: --case needs a value" >&2; exit 1; }; CASE_ARGS+=(--case "$2"); shift 2 ;;
        --max-cost-usd) [ $# -ge 2 ] || { echo "FAIL: --max-cost-usd needs a value" >&2; exit 1; }; BUDGET="$2"; shift 2 ;;
        --judge-model) [ $# -ge 2 ] || { echo "FAIL: --judge-model needs a value" >&2; exit 1; }; JUDGE_MODEL="$2"; shift 2 ;;
        --keep-suites) KEEP_SUITES=1; shift ;;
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

# Reads one CLI result JSON; prints a line per case, then "COST <usd>" last.
summarise() {
    python3 - "$1" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
total = 0.0
for c in d.get("cases") or []:
    name = c.get("name", "?")
    runs = (c.get("arms") or {}).get("with") or []
    verdicts = []
    for r in runs:
        if r.get("error"):
            verdicts.append(f"ERROR({str(r['error'])[:80]})")
        for g in r.get("graders") or []:
            verdicts.append(f"{g.get('name')}={'pass' if g.get('passed') else 'FAIL'}")
    score = (c.get("aggregates") or {}).get("score")
    score_s = f"{score:.2f}" if isinstance(score, (int, float)) else "?"
    cost = sum((r.get("costUsd") or 0) + (r.get("judgeCostUsd") or 0) for r in runs)
    total += cost
    print(f"  {name}: score {score_s}, ${cost:.2f} | " + (", ".join(verdicts) or "no runs"))
print(f"COST {max(total, float(d.get('costUsd') or 0)):.4f}")
PY
}

echo ""
echo "=== Run (budget \$$BUDGET across ${#PLUGINS[@]} plugin(s), judge $JUDGE_MODEL) ==="
SPENT="0"
FAILED=0
for p in ${PLUGINS[@]+"${PLUGINS[@]}"}; do
    LEFT=$(python3 -c "import sys; print(f'{max(float(sys.argv[1]) - float(sys.argv[2]), 0):.4f}')" "$BUDGET" "$SPENT")
    if python3 -c "import sys; sys.exit(0 if float(sys.argv[2]) > 0 and float(sys.argv[1]) <= 0 else 1)" "$LEFT" "$BUDGET"; then
        echo "$p: SKIPPED (budget used up)"
        FAILED=1
        continue
    fi
    echo "$p (budget left \$$LEFT):"
    STAGE="$STAGE_ROOT/$p"
    cp -RL "$ROOT/$p" "$STAGE"
    rm -rf "$STAGE/evals-za/results"
    RC=0
    claude plugin eval "$STAGE" --eval-dir evals-za --trust-plugin --scaffold \
        --ablation none --runs 1 --no-publish --judge-model "$JUDGE_MODEL" \
        --json "$OUT/$p.json" --report "$OUT/$p.html" --output-dir "$STAGE_ROOT/$p-results" \
        --max-cost-usd "$LEFT" > "$OUT/$p.log" 2>&1 || RC=$?
    rm -rf "$STAGE" "$STAGE_ROOT/$p-results"
    if [ ! -s "$OUT/$p.json" ]; then
        echo "  FAIL: no result JSON (exit $RC); see $OUT/$p.log"
        FAILED=1
        continue
    fi
    SUMMARY="$(summarise "$OUT/$p.json")"
    echo "$SUMMARY" | grep -v '^COST ' || true
    INVALID=$(grep -c '^✗' "$OUT/$p.log" || true)
    if [ "$INVALID" -gt 0 ]; then
        echo "  FAIL: $INVALID invalid case file(s); see $OUT/$p.log"
        FAILED=1
    fi
    COST="$(echo "$SUMMARY" | sed -n 's/^COST //p')"
    SPENT=$(python3 -c "import sys; print(f'{float(sys.argv[1]) + float(sys.argv[2]):.4f}')" "$SPENT" "$COST")
    echo "  cost \$$COST, exit $RC"
    # A dry run (budget 0) always stops at the ceiling: CLI exit 2 is expected there.
    if [ "$RC" -ne 0 ] && ! { [ "$RC" -eq 2 ] && [ "$BUDGET" = "0" ]; }; then FAILED=1; fi
done

echo ""
echo "Total cost: \$$SPENT"
echo "Results: $OUT"
exit "$FAILED"
