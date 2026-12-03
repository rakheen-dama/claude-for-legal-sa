#!/usr/bin/env python3
"""Test scripts/za-eval-reasons.py with a fake judge command.

Usage: test-za-eval-reasons.py

Builds a synthetic `claude plugin eval --json` result (same shape as the
2026-12-03 run) and a fake `claude` command that records its prompt and prints
a JSON reply. Checks that only failed llm graders are re-asked, that a failed
deterministic grader is listed without a call, that passing cases and NOTE-only
cases are left out, that the budget stops further calls, and that COST is
reported. Free: no CLI and no network.

Exits 0 if every scenario gives the expected result, 1 otherwise.
"""
import json
import os
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "za-eval-reasons.py"

FAKE = """#!/usr/bin/env python3
import json, os, sys
prompt = sys.stdin.read()
log = os.environ["FAKE_LOG"]
with open(log, "a") as f:
    f.write(json.dumps({"argv": sys.argv[1:], "prompt": prompt}) + "\\n")
reply = {"type": "result", "result": "Check 2: FAIL - LRA s188 not cited.", "total_cost_usd": 0.05}
if os.environ.get("FAKE_LIST"):  # the real CLI prints an array of events, the result event last
    reply = [{"type": "system", "subtype": "init"}, {"type": "assistant"}, reply]
print(json.dumps(reply))
"""

GRADERS = [("must-not-contain-01-fmla", "regex"), ("substance", "llm"), ("matches-notes", "llm")]


def case(name, failed=(), evidence="ANSWER TEXT for " + "x"):
    return {
        "name": name,
        "graders": [{"name": n, "type": t, "graderMarkdown": f"CRITERIA {n} for {name}"} for n, t in GRADERS],
        "arms": {"with": [{
            "error": None, "skippedPaidGraders": False,
            "graders": [{"name": n, "passed": n not in failed, "evidence": f"ANSWER of {name}",
                         "explanation": "judge votes: FAIL FAIL FAIL" if n in failed else "ok"}
                        for n, _ in GRADERS],
        }]},
    }


def run(cases, budget="1", list_output=False):
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        fake = d / "fake-claude"
        fake.write_text(FAKE)
        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
        (d / "r.json").write_text(json.dumps({"cases": cases}))
        out = d / "r.reasons.md"
        env = dict(os.environ, FAKE_LOG=str(d / "log"))
        if list_output:
            env["FAKE_LIST"] = "1"
        r = subprocess.run([sys.executable, str(SCRIPT), "--json", str(d / "r.json"), "--out", str(out),
                            "--max-cost-usd", budget, "--claude", str(fake)],
                           capture_output=True, text=True, env=env)
        calls = [json.loads(l) for l in (d / "log").read_text().splitlines()] if (d / "log").exists() else []
        return r.returncode, r.stdout, out.read_text() if out.exists() else "", calls


def main():
    failures = []

    def check(name, cond, detail=""):
        print(("ok" if cond else "FAIL") + f": {name}" + (f" ({detail})" if detail and not cond else ""))
        if not cond:
            failures.append(name)

    code, out, md, calls = run([case("a"), case("b", failed={"substance"}),
                                case("c", failed={"matches-notes"}),
                                case("d", failed={"must-not-contain-01-fmla", "substance"})])
    check("exit 0", code == 0, out)
    check("one call per failed llm grader (b, d), none for PASS or NOTE-only cases", len(calls) == 2, len(calls))
    check("prompt carries the grader criteria and the answer",
          bool(calls) and "CRITERIA substance for b" in calls[0]["prompt"] and "ANSWER of b" in calls[0]["prompt"])
    check("judge runs with the requested model and no tools",
          bool(calls) and "--model" in calls[0]["argv"] and "--tools" in calls[0]["argv"])
    check("reasons file has the failed cases and the judge's reply",
          "## b" in md and "## d" in md and "LRA s188 not cited" in md)
    check("passing and NOTE-only cases are left out", "## a" not in md and "## c" not in md)
    check("failed deterministic grader listed without a call", "must-not-contain-01-fmla" in md)
    check("COST reported", "COST 0.1000" in out, out)

    code, out, md, calls = run([case("b", failed={"substance"}), case("d", failed={"substance"})], budget="0.05")
    check("budget stops further calls", len(calls) == 1, len(calls))
    check("case not re-judged is marked as skipped for budget", "budget" in md.lower())

    code, out, md, calls = run([case("b", failed={"substance"})], list_output=True)
    check("array-of-events output (real CLI shape) is parsed", "LRA s188 not cited" in md and "COST 0.0500" in out, out)

    code, out, md, calls = run([case("a")])
    check("nothing failed: no calls, no file needed", len(calls) == 0 and "COST 0.0000" in out, out)

    print(f"{'all' if not failures else len(failures)} {'scenarios pass' if not failures else 'failed'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
