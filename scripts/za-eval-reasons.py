#!/usr/bin/env python3
"""Ask the judge WHY a ZA eval case failed (PAID: one short model call per failed llm grader).

Usage: za-eval-reasons.py --json FILE --out FILE [--judge-model M] [--max-cost-usd N]
                          [--claude CMD]

`claude plugin eval` records an llm grader's votes ("judge votes: FAIL FAIL FAIL")
but not its reasons, so a FAIL cannot be triaged without re-reading the answer.
For every case that za-eval-summary.py would call FAIL, this script re-asks the
judge model, with no tools, to apply the same grader criteria to the same answer
and give a verdict and a reason for each numbered check, quoting every statement
it considers wrong. Results go to --out as markdown (one section per case).

- Only failed llm graders other than matches-notes are re-asked; NOTE-only
  cases (just matches-notes failed) and passing cases are left out.
- A failed deterministic grader (regex, tool use) is listed without a call:
  its name says why.
- The re-judge is a fresh sample, not the original vote: it can disagree with
  it. Read it as the judge's likely reasoning, not as the verdict.
- Calls stop once --max-cost-usd (default 0.5) is spent; graders not re-asked
  are marked "not re-judged (budget)".

Prints "COST <usd>" (the sum of the calls' total_cost_usd). Exits 0 unless the
JSON cannot be read; a failed call is recorded in the file, not fatal.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

NOTES_GRADER = "matches-notes"
PAID_TYPES = {"llm", "baseline"}

INSTRUCTION = """You are re-checking a grade. Below are the grading criteria an LLM judge applied
to an answer, and the answer itself. Apply the criteria exactly as written ("PASS only if
every numbered check holds"). Reply in plain markdown, at most 300 words:
- Overall: PASS or FAIL.
- Each numbered check (and each bullet under it): PASS or FAIL, with a one-line reason.
- For any "legally sound" check: list EVERY statement you consider wrong, quoting the
  answer's exact words, the rule you believe is correct, and your confidence. Do not list
  a statement you are not confident is wrong.
Do not use tools. Do not repeat the answer."""


def failed_graders(case):
    """(llm graders to re-ask, deterministic graders that failed, evidence) for one case."""
    types = {g.get("name"): g.get("type") for g in case.get("graders") or []}
    criteria = {g.get("name"): g.get("graderMarkdown") or (g.get("config") or {}).get("criteria") or ""
                for g in case.get("graders") or []}
    llm, other, evidence = [], [], {}
    for run in (case.get("arms") or {}).get("with") or []:
        skipped_paid = bool(run.get("skippedPaidGraders"))
        for g in run.get("graders") or []:
            name = g.get("name")
            if g.get("passed") or name == NOTES_GRADER:
                continue
            if types.get(name) in PAID_TYPES:
                if skipped_paid or name in llm:
                    continue
                llm.append(name)
                evidence[name] = g.get("evidence") or ""
            elif name not in other:
                other.append(name)
    return [(n, criteria.get(n, ""), evidence[n]) for n in llm], other


def ask(claude, model, budget, criteria, answer):
    prompt = f"{INSTRUCTION}\n\n=== GRADING CRITERIA ===\n{criteria}\n\n=== ANSWER ===\n{answer}\n"
    cmd = [claude, "-p", "--model", model, "--output-format", "json", "--tools", "",
           "--no-session-persistence", "--strict-mcp-config", "--max-budget-usd", f"{budget:.4f}"]
    try:
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=300)
        data = json.loads(r.stdout)
        if isinstance(data, list):  # the CLI prints an array of events; the result event is last
            data = next((e for e in reversed(data) if isinstance(e, dict) and e.get("type") == "result"), {})
        if not isinstance(data, dict):
            raise ValueError(f"unexpected reply: {r.stdout[:200]!r}")
        return str(data.get("result") or "(empty reply)"), float(data.get("total_cost_usd") or 0)
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        return f"(re-judge call failed: {e})", 0.0


def main():
    ap = argparse.ArgumentParser(description="Re-ask the judge why ZA eval cases failed.")
    ap.add_argument("--json", required=True, help="the CLI's --json result file")
    ap.add_argument("--out", required=True, help="markdown file to write")
    ap.add_argument("--judge-model", default="sonnet")
    ap.add_argument("--max-cost-usd", type=float, default=0.5)
    ap.add_argument("--claude", default="claude", help="claude command (tests pass a fake)")
    args = ap.parse_args()
    try:
        data = json.loads(Path(args.json).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"FAIL: cannot read {args.json}: {e}", file=sys.stderr)
        return 1

    spent, sections = 0.0, []
    for case in data.get("cases") or []:
        llm, other = failed_graders(case)
        if not llm and not other:
            continue
        lines = [f"## {case.get('name', '?')}", ""]
        for name in other:
            lines += [f"- `{name}` failed (deterministic grader; its name says why).", ""]
        for name, criteria, answer in llm:
            left = args.max_cost_usd - spent
            if left <= 0:
                lines += [f"### `{name}`: not re-judged (budget)", ""]
                continue
            reply, cost = ask(args.claude, args.judge_model, left, criteria, answer)
            spent += cost
            lines += [f"### `{name}` (re-judged by {args.judge_model}, ${cost:.2f})", "", reply.strip(), ""]
        sections.append("\n".join(lines))

    if sections:
        head = (f"# Why these cases failed ({Path(args.json).name})\n\n"
                "A fresh re-judge with the same criteria and answer, asked for reasons. It is a new "
                "sample and can disagree with the original votes: read it as the judge's likely "
                "reasoning, then check any claimed error against primary text.\n")
        Path(args.out).write_text(head + "\n" + "\n".join(sections), encoding="utf-8")
    print(f"COST {spent:.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
