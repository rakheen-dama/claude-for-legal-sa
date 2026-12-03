#!/usr/bin/env python3
"""Test the PASS / NOTE / FAIL / SKIPPED gate in scripts/za-eval-summary.py.

Usage: test-za-eval-summary.py

Builds synthetic `claude plugin eval --json` results in a temporary directory
(the same shape as a real 2026-12-03 run) and checks each case's status and
the script's exit code. Free: no CLI and no network.

Exits 0 if every scenario gives the expected result, 1 otherwise.
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "za-eval-summary.py"
MARKER = ".za-eval-generated"
GRADERS = [
    ("must-not-contain-01-fmla", "regex"),
    ("skill-invoked", "tool_used"),
    ("substance", "llm"),
    ("matches-notes", "llm"),
]


def case(name: str, failed=(), error=None, skipped_paid=False, runs=1) -> dict:
    return {
        "name": name,
        "graders": [{"name": n, "type": t, "weight": 1} for n, t in GRADERS],
        "arms": {"with": [{
            "score": 0.5, "passed": False, "turns": 5, "costUsd": 0.1, "judgeCostUsd": 0.01,
            "error": error, "skippedPaidGraders": skipped_paid,
            "graders": [{"name": n, "passed": n not in failed} for n, _ in GRADERS],
        } for _ in range(runs)]},
    }


# (scenario, suite case names, JSON cases or None, flags, expected statuses, expected exit)
SCENARIOS = [
    ("all pass", ["a"], [case("a")], [], {"a": "PASS"}, 0),
    ("only matches-notes failed", ["a"], [case("a", failed={"matches-notes"})], [], {"a": "NOTE"}, 0),
    ("substance failed", ["a"], [case("a", failed={"substance"})], [], {"a": "FAIL"}, 1),
    ("substance and notes failed", ["a"], [case("a", failed={"substance", "matches-notes"})], [],
     {"a": "FAIL"}, 1),
    ("regex failed", ["a"], [case("a", failed={"must-not-contain-01-fmla"})], [], {"a": "FAIL"}, 1),
    ("skill not invoked", ["a"], [case("a", failed={"skill-invoked"})], [], {"a": "FAIL"}, 1),
    ("run errored", ["a"], [case("a", error="timed out after 600s")], [], {"a": "FAIL"}, 1),
    ("no runs", ["a"], [case("a", runs=0)], [], {"a": "SKIPPED"}, 1),
    ("llm graders skipped by budget", ["a"], [case("a", failed={"substance"}, skipped_paid=True)], [],
     {"a": "SKIPPED"}, 1),
    ("regex failed, llm skipped", ["a"],
     [case("a", failed={"must-not-contain-01-fmla", "substance"}, skipped_paid=True)], [],
     {"a": "FAIL"}, 1),
    ("case missing from JSON", ["a", "b"], [case("a")], [], {"a": "PASS", "b": "SKIPPED"}, 1),
    ("plugin skipped (no JSON)", ["a", "b"], None, [], {"a": "SKIPPED", "b": "SKIPPED"}, 1),
    ("dry run", ["a", "b"], [], ["--dry-run"], {"a": "VALIDATED", "b": "VALIDATED"}, 0),
    ("note and pass mixed", ["a", "b"], [case("a"), case("b", failed={"matches-notes"})], [],
     {"a": "PASS", "b": "NOTE"}, 0),
]


def run(tmp: Path, names, cases, flags) -> tuple[dict, int]:
    suite = tmp / "evals-za"
    suite.mkdir()
    for n in names:
        (suite / n).mkdir()
        (suite / n / MARKER).write_text("x\n")
    cmd = [sys.executable, str(SCRIPT), "--suite", str(suite), *flags]
    if cases is not None:
        j = tmp / "result.json"
        j.write_text(json.dumps({"costUsd": 0.0, "cases": cases}))
        cmd += ["--json", str(j)]
    p = subprocess.run(cmd, capture_output=True, text=True)
    statuses = {}
    for line in p.stdout.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[0] in {"PASS", "NOTE", "FAIL", "SKIPPED", "VALIDATED"}:
            statuses[parts[1]] = parts[0]
    return statuses, p.returncode


def main() -> int:
    argparse.ArgumentParser(description="Test the za-eval-summary.py gate.").parse_args()
    failures = 0
    for label, names, cases, flags, want, want_rc in SCENARIOS:
        with tempfile.TemporaryDirectory() as d:
            got, rc = run(Path(d), names, cases, flags)
        if got != want or rc != want_rc:
            print(f"FAIL: {label}: got {got} exit {rc}, want {want} exit {want_rc}")
            failures += 1
        else:
            print(f"ok: {label}")
    if failures:
        print(f"FAIL: {failures} scenario(s)")
        return 1
    print(f"OK: {len(SCENARIOS)} scenarios")
    return 0


if __name__ == "__main__":
    sys.exit(main())
