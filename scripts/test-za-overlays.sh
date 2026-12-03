#!/usr/bin/env bash
# Run all ZA overlay validation checks.
# Usage: bash scripts/test-za-overlays.sh [--strict-due]
# Exits 0 if all pass, 1 if any fail.
#   --strict-due   Check 10 also fails when any statute file or watchlist item is
#                  overdue for review (used by the scheduled CI job).

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$SCRIPT_DIR")"
ERRORS=0
SKIPPED=0
STRICT_DUE=0

for arg in "$@"; do
    case "$arg" in
        --strict-due) STRICT_DUE=1 ;;
        *) echo "Unknown argument: $arg (supported: --strict-due)" >&2; exit 1 ;;
    esac
done

echo "=== ZA Overlay Validation ==="
echo ""

echo "--- 1. Statute YAML schema ---"
if python3 "$SCRIPT_DIR/validate-za-statutes.py"; then
    echo "PASS: statute validation"
else
    echo "FAIL: statute validation"
    ERRORS=$((ERRORS + 1))
fi
echo ""

echo "--- 2. Router cross-references ---"
if python3 "$SCRIPT_DIR/validate-za-router.py"; then
    echo "PASS: router validation"
else
    echo "FAIL: router validation"
    ERRORS=$((ERRORS + 1))
fi
echo ""

echo "--- 3. Template completeness ---"
if python3 "$SCRIPT_DIR/validate-za-templates.py"; then
    echo "PASS: template validation"
else
    echo "FAIL: template validation"
    ERRORS=$((ERRORS + 1))
fi
echo ""

echo "--- 4. US concept leak check ---"
US_CONCEPTS='FMLA|FLSA|at.will employment|EEOC|NLRB|WARN Act|Cal-WARN|PAGA'
LEAKS=$(grep -rinE "$US_CONCEPTS" \
    "$ROOT/jurisdictions/za/employment-legal/topics/" \
    "$ROOT/jurisdictions/za/statutes/" \
    2>/dev/null || true)

# Filter out legitimate references in privilege caveat explanations
FILTERED=$(echo "$LEAKS" | grep -v "privilege" | grep -v "FRCP" | grep -v "^$" || true)

if [ -n "$FILTERED" ]; then
    echo "FAIL: US concepts found in ZA overlay files:"
    echo "$FILTERED"
    ERRORS=$((ERRORS + 1))
else
    echo "PASS: no US concept leaks"
fi
echo ""

echo "--- 5. Watchlist validation ---"
if python3 "$SCRIPT_DIR/validate-za-watchlist.py"; then
    echo "PASS: watchlist validation"
else
    echo "FAIL: watchlist validation"
    ERRORS=$((ERRORS + 1))
fi
echo ""

echo "--- 6. Retired-literal check ---"
# Maintained list of superseded literal values that must not appear in prose files.
# Format: one extended-regex pattern per entry (no trailing slash needed).
# Scope: jurisdictions/za/**/*.md and */skills/cold-start-interview/SKILL.md
# Excludes: docs/ planning records; jurisdictions/za/statutes/*.yaml (closed
#   historical entries legitimately contain old values).
# To add a retired literal in a later PR, append to RETIRED_LITERALS below.
RETIRED_LITERALS=(
    # PR 3 (employment refresh) — superseded BCEA earnings threshold and
    # minimum-wage literals. Prose must point at the YAML key, not the figure.
    "254371\.67"       # 2024 BCEA earnings threshold (per annum)
    "254,371\.67"      # same, comma-formatted
    "R27\.58"          # 2024 national minimum wage (per hour)
    "R13\.97"          # 2024 EPWP minimum wage (per hour)
    # PR 4 (commercial/corporate/litigation refresh) — superseded VAT rate and
    # pre-1-May-2026 merger thresholds/fees. Precise old figures live only in the
    # closed YAML entries (statutes/*.yaml, excluded from this scan); prose must
    # point at the YAML key. The bare "16%" VAT literal is intentionally NOT
    # listed (too many false positives, e.g. B-BBEE weightings); the withdrawn
    # 15.5% rate is the unique VAT tell.
    "15\.5%"           # abandoned 2025 VAT increase (never took effect)
    # Batch 1 sign-off (2026-12-01): superseded Small Claims limit and prescribed rate.
    "R20[ ,]?000([^0-9,]|$)"  # Small Claims limit before 2026-08-01
    "10\.25 ?%"        # prescribed rate before 2026-07-01
    # Batch 2 sign-off (2026-12-01).
    "R?24[ ,]?999[.,]99"  # FICA cash threshold before 2022-11-14
    "R6\.6 ?b"         # pre-2026 large-merger combined threshold (R6.6bn/R6.6b)
    "R190 ?m"          # pre-2026 large-merger target threshold (R190m/R190 million)
    "R600 ?m"          # pre-2026 intermediate-merger combined threshold
    "R165 ?000|R165,000|R165k"   # pre-2026 intermediate-merger filing fee
    "(merger|filing).{0,120}(R550 ?000|R550,000|R550k)|(R550 ?000|R550,000|R550k).{0,40}(merger|filing| fee)"   # pre-2026 large-merger filing fee (R550 000 is also the current severance tax-free amount, so match fee context only)
)

# Build the list of files to scan
# Scope: jurisdictions/za/**/*.md (excl. statutes/ and docs/), cold-start-interview SKILL.md,
#   and jurisdictions/za/evals/**/*.yaml (safe: legitimately-old figures live only in
#   statutes/*.yaml which is excluded; evals must never carry superseded threshold literals).
SCAN_FILES=()
while IFS= read -r -d '' f; do
    SCAN_FILES+=("$f")
done < <(find "$ROOT/jurisdictions/za" -name "*.md" -not -path "*/statutes/*" -not -path "*/docs/*" -print0 2>/dev/null)
while IFS= read -r -d '' f; do
    SCAN_FILES+=("$f")
done < <(find "$ROOT" -maxdepth 4 -path "*/skills/cold-start-interview/SKILL.md" -print0 2>/dev/null)
while IFS= read -r -d '' f; do
    SCAN_FILES+=("$f")
done < <(find "$ROOT/jurisdictions/za/evals" -name "*.yaml" -print0 2>/dev/null)

if [ "${#RETIRED_LITERALS[@]}" -eq 0 ]; then
    echo "PASS: retired-literal list is empty (no literals to check)"
else
    RETIRED_PATTERN=$(printf '%s\n' "${RETIRED_LITERALS[@]}" | paste -sd '|' -)
    if [ "${#SCAN_FILES[@]}" -eq 0 ]; then
        echo "PASS: no prose files found to scan"
    else
        RETIRED_HITS=$(grep -rlE "$RETIRED_PATTERN" "${SCAN_FILES[@]}" 2>/dev/null || true)
        if [ -n "$RETIRED_HITS" ]; then
            echo "FAIL: retired literals found in prose files:"
            echo "$RETIRED_HITS"
            ERRORS=$((ERRORS + 1))
        else
            echo "PASS: no retired literals found"
        fi
    fi
fi
echo ""

echo "--- 7. Overlay delivery (links, plugin-root paths, template block, version bump) ---"
if python3 "$SCRIPT_DIR/validate-za-delivery.py"; then
    echo "PASS: delivery validation"
else
    echo "FAIL: delivery validation"
    ERRORS=$((ERRORS + 1))
fi
echo ""

echo "--- 8. Install test (overlay present in plugin cache) ---"
INSTALL_OUT=$(bash "$SCRIPT_DIR/test-za-install.sh" 2>&1) && INSTALL_RC=0 || INSTALL_RC=$?
echo "$INSTALL_OUT"
if [ "$INSTALL_RC" -ne 0 ]; then
    echo "FAIL: install test"
    ERRORS=$((ERRORS + 1))
elif echo "$INSTALL_OUT" | grep -q '^SKIP:'; then
    echo "SKIP: install test (claude CLI not found)"
    SKIPPED=$((SKIPPED + 1))
else
    echo "PASS: install test"
fi
echo ""

echo "--- 9. No readiness claims (status wording) ---"
# The overlay has not had practitioner verification, so docs must not say it is ready or verified.
CLAIM_FAIL=0
ZA_README="$ROOT/jurisdictions/za/README.md"
READY_ROWS=$(grep -nE '^\|.*\| *Ready *\|' "$ZA_README" || true)
if [ -n "$READY_ROWS" ]; then
    echo "FAIL: '| Ready |' status rows in jurisdictions/za/README.md:"
    echo "$READY_ROWS"
    CLAIM_FAIL=1
fi
CLAIM_HITS=$(grep -nE 'ZA-ready|SA-readiness|re-verified July 2026|Last verified:|under verification by South African practitioners' \
    "$ROOT/README.md" "$ROOT/QUICKSTART.md" "$ZA_README" "$ROOT/jurisdictions/za/REVIEWER-GUIDE.md" || true)
if [ -n "$CLAIM_HITS" ]; then
    echo "FAIL: readiness/verification claims found:"
    echo "$CLAIM_HITS"
    CLAIM_FAIL=1
fi
if [ "$CLAIM_FAIL" -eq 0 ]; then
    echo "PASS: no readiness claims"
else
    ERRORS=$((ERRORS + 1))
fi
echo ""

echo "--- 10. What's due (informational; fails on overdue only with --strict-due) ---"
if ! python3 "$SCRIPT_DIR/test-za-due.py" >/dev/null; then
    python3 "$SCRIPT_DIR/test-za-due.py" | grep '^FAIL' || true
    echo "FAIL: za-due.py due-date rule (scripts/test-za-due.py)"
    ERRORS=$((ERRORS + 1))
fi
if [ "$STRICT_DUE" -eq 1 ]; then
    if python3 "$SCRIPT_DIR/za-due.py" --strict; then
        echo "PASS: nothing overdue"
    else
        echo "FAIL: overdue reviews, or za-due.py could not run (--strict-due)"
        ERRORS=$((ERRORS + 1))
    fi
else
    # Keep going under set -euo pipefail when za-due.py fails (e.g. a bad date):
    # print its error, count the failure and still run checks 11-12 and the summary.
    DUE_OUT=$(python3 "$SCRIPT_DIR/za-due.py" 2>&1) && DUE_RC=0 || DUE_RC=$?
    echo "$DUE_OUT" | grep -E '^(ZA review status|OVERDUE|DUE WITHIN|OK \(|FAIL)' || true
    if [ "$DUE_RC" -ne 0 ]; then
        echo "FAIL: za-due.py could not run"
        ERRORS=$((ERRORS + 1))
    else
        echo "PASS: due check (informational)"
    fi
fi
echo ""

echo "--- 11. Approved sign-off text still present ---"
if python3 "$SCRIPT_DIR/check-signoff-integrity.py"; then
    echo "PASS: approved text present or explained in project/signoff/superseded.yaml"
else
    echo "FAIL: approved sign-off text missing (see above)"
    ERRORS=$((ERRORS + 1))
fi
if python3 "$SCRIPT_DIR/test-check-signoff-integrity.py" >/dev/null; then
    echo "PASS: integrity check unit test (order rule)"
else
    python3 "$SCRIPT_DIR/test-check-signoff-integrity.py" | grep '^FAIL' || true
    echo "FAIL: integrity check unit test (scripts/test-check-signoff-integrity.py)"
    ERRORS=$((ERRORS + 1))
fi
echo ""

echo "--- 12. Eval gate (PASS / NOTE / FAIL / SKIPPED in za-eval-summary.py) ---"
if python3 "$SCRIPT_DIR/test-za-eval-summary.py" >/dev/null; then
    echo "PASS: eval summary gate"
else
    python3 "$SCRIPT_DIR/test-za-eval-summary.py" | grep '^FAIL' || true
    echo "FAIL: eval summary gate"
    ERRORS=$((ERRORS + 1))
fi
if python3 "$SCRIPT_DIR/test-za-eval-reasons.py" >/dev/null; then
    echo "PASS: eval failure reasons (fake judge)"
else
    python3 "$SCRIPT_DIR/test-za-eval-reasons.py" | grep '^FAIL' || true
    echo "FAIL: eval failure reasons (scripts/test-za-eval-reasons.py)"
    ERRORS=$((ERRORS + 1))
fi
echo ""

echo "=== Results ==="
if [ "$ERRORS" -eq 0 ]; then
    if [ "$SKIPPED" -gt 0 ]; then
        echo "ALL CHECKS PASSED ($SKIPPED SKIPPED)"
    else
        echo "ALL CHECKS PASSED"
    fi
    exit 0
else
    echo "$ERRORS CHECK(S) FAILED"
    exit 1
fi
