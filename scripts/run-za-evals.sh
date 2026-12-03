#!/usr/bin/env bash
# Build and run the ZA eval suites with `claude plugin eval` (PAID: each case is a
# real Claude Code run on your own credential, plus an LLM judge).
#
# Usage: bash scripts/run-za-evals.sh [plugin|all] [--case GLOB ...] [--max-cost-usd N]
#
#   plugin|all       one plugin with cases under jurisdictions/za/evals/, or all (default)
#   --case GLOB      only cases whose <skill>--<case> name matches GLOB
#                    (e.g. "termination-review--case-01*"); repeatable
#   --max-cost-usd N total budget across every plugin run by this call (default 5).
#                    Each plugin gets what is left of N; the CLI checks its ceiling
#                    before each run starts, so the overrun is at most one run.
#
# Steps: scripts/build-za-evals.py writes <plugin>/evals-za/ (git-ignored), then for
# each plugin with built cases, copies the plugin with its overlay symlinks
# dereferenced (as the installer does; the eval sandbox refuses reads that resolve
# outside the plugin) to logs/za-evals/<timestamp>/stage/<plugin>/ and runs:
#   claude plugin eval <copy> --eval-dir evals-za --trust-plugin --scaffold \
#     --ablation none --runs 1 --no-publish --json <out> --max-cost-usd <left>
# Results: logs/za-evals/<UTC timestamp>/<plugin>.json (+ <plugin>/ for the CLI's
# aggregate-result.json and HTML report, <plugin>.log for its output). Prints one line per case and the paths.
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
TARGET_SET=0
while [ $# -gt 0 ]; do
    case "$1" in
        -h|--help) usage; exit 0 ;;
        --case) [ $# -ge 2 ] || { echo "FAIL: --case needs a value" >&2; exit 1; }; CASE_ARGS+=(--case "$2"); shift 2 ;;
        --max-cost-usd) [ $# -ge 2 ] || { echo "FAIL: --max-cost-usd needs a value" >&2; exit 1; }; BUDGET="$2"; shift 2 ;;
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

BUILD_ARGS=(${CASE_ARGS[@]+"${CASE_ARGS[@]}"})
if [ "$TARGET" != "all" ]; then
    BUILD_ARGS+=(--plugin "$TARGET")
fi
echo "=== Build ==="
python3 "$SCRIPT_DIR/build-za-evals.py" "${BUILD_ARGS[@]}" | tail -1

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
echo "=== Run (budget \$$BUDGET across ${#PLUGINS[@]} plugin(s)) ==="
SPENT="0"
FAILED=0
for p in ${PLUGINS[@]+"${PLUGINS[@]}"}; do
    LEFT=$(python3 -c "import sys; print(f'{max(float(sys.argv[1]) - float(sys.argv[2]), 0):.4f}')" "$BUDGET" "$SPENT")
    if python3 -c "import sys; sys.exit(0 if float(sys.argv[1]) <= 0 else 1)" "$LEFT"; then
        echo "$p: SKIPPED (budget used up)"
        FAILED=1
        continue
    fi
    echo "$p (budget left \$$LEFT):"
    # Run a copy with the overlay symlinks dereferenced, as the plugin installer
    # makes. The eval sandbox refuses reads that resolve outside the plugin under
    # test, so the in-repo links (-> ../../../jurisdictions/za) cannot be read.
    STAGE="$OUT/stage/$p"
    mkdir -p "$OUT/stage"
    cp -RL "$ROOT/$p" "$STAGE"
    rm -rf "$STAGE/evals-za/results"
    RC=0
    claude plugin eval "$STAGE" --eval-dir evals-za --trust-plugin --scaffold \
        --ablation none --runs 1 --no-publish \
        --json "$OUT/$p.json" --output-dir "$OUT/$p" --max-cost-usd "$LEFT" \
        > "$OUT/$p.log" 2>&1 || RC=$?
    if [ ! -s "$OUT/$p.json" ]; then
        echo "  FAIL: no result JSON (exit $RC); see $OUT/$p.log"
        FAILED=1
        continue
    fi
    SUMMARY="$(summarise "$OUT/$p.json")"
    echo "$SUMMARY" | grep -v '^COST '
    COST="$(echo "$SUMMARY" | sed -n 's/^COST //p')"
    SPENT=$(python3 -c "import sys; print(f'{float(sys.argv[1]) + float(sys.argv[2]):.4f}')" "$SPENT" "$COST")
    echo "  cost \$$COST, exit $RC"
    if [ "$RC" -ne 0 ]; then FAILED=1; fi
done

echo ""
echo "Total cost: \$$SPENT"
echo "Results: $OUT"
exit "$FAILED"
