#!/usr/bin/env python3
"""Summarise one `claude plugin eval` result for the ZA suites and gate on it.

Usage: za-eval-summary.py --suite DIR [--json FILE] [--dry-run]

  --suite DIR   the plugin's evals-za/ directory; every generated case in it
                (a directory carrying .za-eval-generated) is expected
  --json FILE   the CLI's --json output; omit it when the plugin was skipped
                because the budget ran out (every case is then SKIPPED)
  --dry-run     the run used --max-cost-usd 0: no case was meant to run, so
                cases missing from the JSON are counted as validated, not SKIPPED

The CLI is run with --threshold 0, so its exit code says nothing about
grades; this script decides. One line per expected case:

  PASS     every grader passed in every run
  NOTE     only matches-notes failed: the answer disagrees with the case notes,
           which are a reference, not an authority (does not fail the run)
  FAIL     any other grader failed, or a run errored or timed out
  SKIPPED  not run, or its paid (llm) graders were skipped, because the budget
           ran out

Then "COST <usd>" and "COUNTS pass=.. note=.. fail=.. skipped=..".

Exits 0 if no case is FAIL or SKIPPED, 1 otherwise (or on a bad argument or
unreadable JSON).
"""
import argparse
import json
import sys
from pathlib import Path

MARKER = ".za-eval-generated"
NOTES_GRADER = "matches-notes"
PAID_TYPES = {"llm", "baseline"}


def expected_cases(suite: Path) -> list[str]:
    if not suite.is_dir():
        return []
    return sorted(d.name for d in suite.iterdir() if d.is_dir() and (d / MARKER).is_file())


def classify(case: dict) -> tuple[str, str, float]:
    """Return (status, detail, cost) for one case object from the CLI JSON."""
    runs = (case.get("arms") or {}).get("with") or []
    grader_types = {g.get("name"): g.get("type") for g in case.get("graders") or []}
    cost = sum((r.get("costUsd") or 0) + (r.get("judgeCostUsd") or 0) for r in runs)
    if not runs:
        return "SKIPPED", "not run (budget)", cost
    failed: list[str] = []
    errors: list[str] = []
    notes_failed = False
    paid_skipped = False
    for r in runs:
        if r.get("error"):
            errors.append(str(r["error"]).replace("\n", " ")[:120])
        skipped_paid = bool(r.get("skippedPaidGraders"))
        paid_skipped = paid_skipped or skipped_paid
        for g in r.get("graders") or []:
            name = g.get("name")
            if g.get("passed"):
                continue
            if skipped_paid and grader_types.get(name) in PAID_TYPES:
                continue
            if name == NOTES_GRADER:
                notes_failed = True
            elif name not in failed:
                failed.append(name)
    if errors:
        return "FAIL", "error: " + "; ".join(errors), cost
    if failed:
        return "FAIL", "graders: " + ", ".join(failed), cost
    if paid_skipped:
        return "SKIPPED", "llm graders skipped (budget)", cost
    if notes_failed:
        return "NOTE", "disagrees with case notes", cost
    return "PASS", "", cost


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Summarise a claude plugin eval JSON for a ZA suite; exit 1 on FAIL or SKIPPED.")
    ap.add_argument("--suite", required=True, help="the plugin's evals-za/ directory")
    ap.add_argument("--json", help="the CLI's --json result file (omit if the plugin was skipped)")
    ap.add_argument("--dry-run", action="store_true", help="the run used --max-cost-usd 0")
    args = ap.parse_args()

    cases = {}
    total_cost = 0.0
    if args.json:
        try:
            data = json.loads(Path(args.json).read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            print(f"FAIL: cannot read {args.json}: {e}", file=sys.stderr)
            return 1
        for c in data.get("cases") or []:
            cases[c.get("name", "?")] = c
        total_cost = float(data.get("costUsd") or 0)

    names = expected_cases(Path(args.suite))
    names += sorted(n for n in cases if n not in names)
    counts = {"PASS": 0, "NOTE": 0, "FAIL": 0, "SKIPPED": 0, "VALIDATED": 0}
    case_cost = 0.0
    for name in names:
        if name in cases:
            status, detail, cost = classify(cases[name])
        elif args.dry_run:
            status, detail, cost = "VALIDATED", "dry run", 0.0
        else:
            status, detail, cost = "SKIPPED", "not run (budget)", 0.0
        counts[status] += 1
        case_cost += cost
        tail = f" ({detail})" if detail else ""
        cost_s = f" [${cost:.2f}]" if cost else ""
        print(f"  {status:<9} {name}{tail}{cost_s}")
    print(f"COST {max(total_cost, case_cost):.4f}")
    print("COUNTS " + " ".join(f"{k.lower()}={v}" for k, v in counts.items()))
    return 1 if counts["FAIL"] or counts["SKIPPED"] else 0


if __name__ == "__main__":
    sys.exit(main())
