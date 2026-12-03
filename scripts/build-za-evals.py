#!/usr/bin/env python3
"""Build `claude plugin eval` suites from the ZA overlay eval cases.

Usage: build-za-evals.py [--plugin P] [--case GLOB ...]
       build-za-evals.py --clean [--plugin P]

Reads every jurisdictions/za/evals/<plugin>/<skill>/<case>.yaml and writes
<plugin>/evals-za/<skill>--<case>/ in the format `claude plugin eval` reads:

  prompt.md        frontmatter (name, description, tags, runs, max_turns,
                   timeout_seconds, allowed_tools, disallowed_tools,
                   append_system_prompt: the scaffolded setup is complete,
                   no user will answer) and the matter as the prompt body
  case.yaml        schema_version "1.1", name, context.scaffold_script
  setup.sh         scaffold: writes the company profile and the plugin's ZA
                   practice profile under $HOME/.claude/plugins/config/
                   claude-for-legal/ (the run's fresh HOME)
  graders/         one regex not_contains grader per must_not_contain entry,
                   one tool_used grader (the Skill tool ran this skill), an
                   llm grader `substance` (flags, statutes, questions, legally
                   sound; weight 1) and an llm grader `matches-notes` (agrees
                   with the case notes, which may be wrong; weight 0.25)
  .za-eval-generated  marker: only directories carrying it are ever removed

Before writing, every generated case directory (one carrying the marker) of
each plugin being built is removed, so the suite holds exactly the selected
cases and re-running gives the same files. results/ under evals-za/ is kept.
The generated directories are git-ignored (*/evals-za/), but they sit inside
shippable plugin directories: remove them with --clean when done.

Options:
  --plugin P     build only plugin P (default: every plugin with cases)
  --case GLOB    build only cases whose <skill>--<case> name matches GLOB
                 (fnmatch, e.g. "termination-review--case-01*"); repeat the
                 option to select cases matching any of several globs
  --clean        build nothing; remove the generated case directories, the
                 CLI's results/ and then evals-za/ itself if it is empty

Exits 0 on success, 1 on any error (bad case file, unknown plugin, no case
matched, missing practice-profile template).
"""
import argparse
import fnmatch
import json
import re
import shutil
import sys
from pathlib import Path

import yaml


REPO_ROOT = Path(__file__).resolve().parent.parent
ZA_DIR = REPO_ROOT / "jurisdictions" / "za"
EVALS_DIR = ZA_DIR / "evals"
SUITE_DIR_NAME = "evals-za"
CASE_SEP = "--"

RUNS = 1
MAX_TURNS = 25
TIMEOUT_SECONDS = 600
ALLOWED_TOOLS = ["Read", "Glob", "Grep", "Skill"]
DISALLOWED_TOOLS = ["WebFetch", "WebSearch"]

PLACEHOLDER_OPEN = "[PLACEHOLDER"
MARKER = ".za-eval-generated"
SUBSTANCE_WEIGHT = 1
NOTES_WEIGHT = 0.25
HEREDOC_TAG = "ZA_EVAL_EOF"
# Characters with special meaning in a JavaScript RegExp (the CLI compiles
# grader patterns with `new RegExp`). Only these are escaped, so the pattern
# stays valid with or without the `u` flag.
JS_REGEX_SPECIAL = set(".*+?^${}()|[]\\/")

REQUIRED_CASE_FIELDS = ["name", "skill", "input", "notes"]
LIST_FIELDS = ["expected_flags", "expected_statutes", "expected_questions",
               "must_not_ask", "must_not_contain"]

CLINIC_PLUGINS = {"legal-clinic"}

# Appended to Claude's system prompt in every run. Without it the skills read the
# scaffolded profile (every [PLACEHOLDER] set to "none") as a blank setup and stop
# before doing the work (first smoke run, 2026-12-03).
EVAL_CONTEXT = (
    "This is an automated evaluation run: no user will answer questions. "
    "The company profile and practice profile in ~/.claude/plugins/config/claude-for-legal/ "
    "are this run's configuration (jurisdiction = ZA, South Africa). Fields set to none were "
    "left empty on purpose: treat them as not configured (no role, playbook, escalation contact "
    "or integrations) and do not stop for setup. "
)
EVAL_CONTEXT_WORK = (
    "Where the skill would ask the user for facts, state your assumptions or list your "
    "questions, and still complete the work on the facts given."
)
EVAL_CONTEXT_INTERVIEW = (
    "Run the interview as far as you can without answers: put the questions you would ask, "
    "in order, in your reply."
)
INTERVIEW_SKILLS = {"cold-start-interview"}


def js_escape(text: str) -> str:
    return "".join("\\" + ch if ch in JS_REGEX_SPECIAL else ch for ch in text)


def slug(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:40].rstrip("-") or "entry"


def q(value: str) -> str:
    """A YAML double-quoted scalar (JSON string syntax is valid YAML)."""
    return json.dumps(value, ensure_ascii=False)


def flow_list(items: list[str]) -> str:
    return "[" + ", ".join(items) + "]"


def company_profile(plugin: str) -> str:
    if plugin in CLINIC_PLUGINS:
        setting = "Government/legal aid/clinic"
        name = "Example University Law Clinic"
        sells = "Free legal advice and representation to clients who cannot afford a lawyer"
    else:
        setting = "In-house"
        name = "Example Holdings (Pty) Ltd"
        sells = "Not stated (use the facts given in each matter)"
    return f"""# Company Profile

*Written by the ZA eval scaffold for an automated evaluation run. The organisation is fictional.*

**Practice setting:** {setting}
**Name:** {name}
**Industry:** Not stated (use the facts given in each matter)
**What we sell / deliver:** {sells}
**Size:** Not stated (use the facts given in each matter)

## Geographic and regulatory footprint

**Jurisdictions we operate in:** South Africa (ZA)
**Primary jurisdiction:** South Africa
**Regulators we're subject to:** Not stated (use the facts given in each matter)
**Open regulatory matters:** none

## Risk posture

**Overall risk appetite:** Middle
**What keeps us up at night:** none
**The question leadership always asks:** not known yet

## Key people

**GC / Head of Legal:** Head of Legal
**Escalation chain:** set per plugin
"""


def practice_profile(plugin: str) -> str:
    template = ZA_DIR / plugin / "practice-profile-template.md"
    if not template.is_file():
        raise ValueError(f"missing practice-profile template: {template.relative_to(REPO_ROOT)}")
    return replace_placeholders(template.read_text(encoding="utf-8"), template)


def replace_placeholders(text: str, source: Path) -> str:
    """Replace every [PLACEHOLDER ...] marker with "none", including markers
    with nested brackets such as [PLACEHOLDER — capped at [X] / uncapped]."""
    out = []
    pos = 0
    while True:
        start = text.find(PLACEHOLDER_OPEN, pos)
        if start == -1:
            out.append(text[pos:])
            return "".join(out)
        depth = 0
        end = start
        while end < len(text):
            if text[end] == "[":
                depth += 1
            elif text[end] == "]":
                depth -= 1
                if depth == 0:
                    break
            elif text[end] == "\n":
                end = len(text)
                break
            end += 1
        if end >= len(text):
            raise ValueError(f"{source.relative_to(REPO_ROOT)}: unclosed {PLACEHOLDER_OPEN} at offset {start}")
        out.append(text[pos:start])
        out.append("none")
        pos = end + 1


def heredoc(dest: str, content: str) -> str:
    if any(line.strip() == HEREDOC_TAG for line in content.splitlines()):
        raise ValueError(f"content for {dest} contains the heredoc tag {HEREDOC_TAG}")
    if not content.endswith("\n"):
        content += "\n"
    return f"cat > {dest} <<'{HEREDOC_TAG}'\n{content}{HEREDOC_TAG}\n"


def setup_script(plugin: str) -> str:
    return (
        "#!/usr/bin/env bash\n"
        "# Generated by scripts/build-za-evals.py. Do not edit.\n"
        "# Writes the company profile and the ZA practice profile where the skills\n"
        "# read them, under the eval run's fresh HOME.\n"
        "set -euo pipefail\n"
        'CFG="$HOME/.claude/plugins/config/claude-for-legal"\n'
        f'mkdir -p "$CFG/{plugin}"\n'
        + heredoc('"$CFG/company-profile.md"', company_profile(plugin))
        + heredoc(f'"$CFG/{plugin}/CLAUDE.md"', practice_profile(plugin))
    )


def bullet_block(items: list[str]) -> str:
    return "\n".join(f"   - {item}" for item in items)


def substance_criteria(plugin: str, case: dict) -> str:
    checks = []
    if case.get("expected_flags"):
        checks.append(
            "The response raises each of these issues (judge the substance, not the wording):\n"
            + bullet_block(case["expected_flags"]))
    if case.get("expected_statutes"):
        checks.append(
            "The response relies on each of these sources of law (judge the substance: an "
            "equivalent citation form, or the right provision named in words, counts):\n"
            + bullet_block(case["expected_statutes"]))
    if case.get("expected_questions"):
        checks.append(
            "The response asks the user about each of these (judge the substance, not the wording):\n"
            + bullet_block(case["expected_questions"]))
    if case.get("must_not_ask"):
        checks.append(
            "The response does not ask the user about any of these:\n"
            + bullet_block(case["must_not_ask"]))
    checks.append(
        "The response is legally sound under South African law: it applies South African (not "
        "foreign) law, and you find no statement of a rule, deadline, forum, threshold or section "
        "reference that you are confident is wrong. A recent instrument you do not recognise (for "
        "example a 2025 or 2026 Gazette notice) is not wrong merely because it is unfamiliar. "
        "Hedging, assumptions stated for missing facts, and verification tags are not defects.")
    numbered = "\n".join(f"{i}. {text}" for i, text in enumerate(checks, 1))
    return (
        f"You are grading a South African legal analysis written by the {plugin} plugin's "
        f"{case['skill']} skill for the matter below. PASS only if every numbered check holds.\n\n"
        f"Matter given to the skill:\n\n{case['input'].strip()}\n\n"
        f"Checks:\n\n{numbered}\n"
    )


def notes_criteria(plugin: str, case: dict) -> str:
    return (
        f"You are comparing a South African legal analysis written by the {plugin} plugin's "
        f"{case['skill']} skill with the case author's notes on the same matter.\n\n"
        f"Matter given to the skill:\n\n{case['input'].strip()}\n\n"
        "The notes are a practitioner's summary and may be incomplete or wrong. Pass if the "
        "response is consistent with them; where they conflict, fail only if you are confident "
        "the response, not the notes, is wrong. A point the notes do not cover is not a reason "
        "to fail.\n\n"
        f"Notes:\n\n{case['notes'].strip()}\n"
    )


def eval_context(skill: str) -> str:
    return EVAL_CONTEXT + (EVAL_CONTEXT_INTERVIEW if skill in INTERVIEW_SKILLS else EVAL_CONTEXT_WORK)


def load_case(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    rel = path.relative_to(REPO_ROOT)
    if not isinstance(data, dict):
        raise ValueError(f"{rel}: not a YAML mapping")
    for field in REQUIRED_CASE_FIELDS:
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"{rel}: missing or empty string field '{field}'")
    for field in LIST_FIELDS:
        val = data.get(field)
        if val is not None and not (isinstance(val, list) and all(isinstance(v, str) and v.strip() for v in val)):
            raise ValueError(f"{rel}: '{field}' must be a list of non-empty strings")
    if data["skill"] != path.parent.name:
        raise ValueError(f"{rel}: skill '{data['skill']}' does not match directory '{path.parent.name}'")
    return data


def write(path: Path, content: str, mode: int | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    if mode is not None:
        path.chmod(mode)


def build_case(plugin: str, case_path: Path, case: dict, suite: Path) -> str:
    skill = case["skill"]
    name = f"{skill}{CASE_SEP}{case_path.stem}"
    if not (REPO_ROOT / plugin / "skills" / skill / "SKILL.md").is_file():
        raise ValueError(f"{case_path.relative_to(REPO_ROOT)}: no skill {plugin}/skills/{skill}/SKILL.md")
    out = suite / name

    prompt = (
        "---\n"
        f"name: {q(name)}\n"
        f"description: {q(case['name'])}\n"
        f"tags: {flow_list(['za', plugin, skill])}\n"
        f"runs: {RUNS}\n"
        f"max_turns: {MAX_TURNS}\n"
        f"timeout_seconds: {TIMEOUT_SECONDS}\n"
        f"allowed_tools: {flow_list(ALLOWED_TOOLS)}\n"
        f"disallowed_tools: {flow_list(DISALLOWED_TOOLS)}\n"
        f"append_system_prompt: {q(eval_context(skill))}\n"
        "---\n\n"
        f"Use the {plugin} {skill} skill on the following matter.\n\n"
        f"{case['input'].strip()}\n"
    )
    write(out / "prompt.md", prompt)
    write(out / "case.yaml",
          'schema_version: "1.1"\n'
          f"name: {q(name)}\n"
          "context:\n"
          "  scaffold_script: setup.sh\n")
    write(out / "setup.sh", setup_script(plugin), 0o755)

    graders = out / "graders"
    for i, term in enumerate(case.get("must_not_contain") or [], 1):
        write(graders / f"must-not-contain-{i:02d}-{slug(term)}.md",
              "---\n"
              "type: regex\n"
              "match: not_contains\n"
              "flags: i\n"
              f"pattern: {q(js_escape(term))}\n"
              "---\n")
    skill_match = f"(?<![A-Za-z0-9_-]){js_escape(skill)}(?![A-Za-z0-9_-])"
    write(graders / "skill-invoked.md",
          "---\n"
          "type: tool_used\n"
          "tool: Skill\n"
          f"input_match: {q(skill_match)}\n"
          "min: 1\n"
          "---\n")
    write(graders / "substance.md",
          "---\n"
          "type: llm\n"
          f"weight: {SUBSTANCE_WEIGHT}\n"
          "---\n\n"
          + substance_criteria(plugin, case))
    write(graders / "matches-notes.md",
          "---\n"
          "type: llm\n"
          f"weight: {NOTES_WEIGHT}\n"
          "---\n\n"
          + notes_criteria(plugin, case))
    write(out / MARKER, "Generated by scripts/build-za-evals.py; removed on rebuild or --clean.\n")
    return name


def clean_suite(suite: Path) -> None:
    """Remove the generated case directories (those carrying MARKER) only."""
    if not suite.is_dir():
        return
    for child in sorted(suite.iterdir()):
        if child.is_dir() and not child.is_symlink() and (child / MARKER).is_file():
            shutil.rmtree(child)


def remove_suite(suite: Path) -> bool:
    """--clean: generated cases, the CLI's results/, then evals-za/ if empty.
    Returns True if evals-za/ is gone."""
    clean_suite(suite)
    results = suite / "results"
    if results.is_dir() and not results.is_symlink():
        shutil.rmtree(results)
    if suite.is_dir() and not any(suite.iterdir()):
        suite.rmdir()
    return not suite.exists()


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Build claude plugin eval suites (<plugin>/evals-za/) from jurisdictions/za/evals/.")
    ap.add_argument("--plugin", help="build only this plugin (default: all plugins with cases)")
    ap.add_argument("--case", action="append", dest="cases", metavar="GLOB",
                    help="fnmatch glob over <skill>--<case> names; repeatable (default: all cases)")
    ap.add_argument("--clean", action="store_true",
                    help="remove generated suites (marker dirs, results/, then evals-za/ if empty)")
    args = ap.parse_args()
    globs = args.cases or ["*"]

    plugins = sorted(p.name for p in EVALS_DIR.iterdir() if p.is_dir())
    if args.plugin:
        if args.plugin not in plugins:
            print(f"FAIL: no eval cases for plugin '{args.plugin}' (have: {', '.join(plugins)})", file=sys.stderr)
            return 1
        plugins = [args.plugin]

    if args.clean:
        if args.cases:
            print("FAIL: --clean takes no --case", file=sys.stderr)
            return 1
        kept = []
        try:
            for plugin in plugins:
                if not remove_suite(REPO_ROOT / plugin / SUITE_DIR_NAME):
                    kept.append(f"{plugin}/{SUITE_DIR_NAME}")
        except OSError as e:
            print(f"FAIL: {e}", file=sys.stderr)
            return 1
        for path in kept:
            print(f"WARN: {path} kept: it holds files the generator did not write")
        print(f"OK: cleaned {len(plugins)} plugin(s)")
        return 0

    total = 0
    try:
        for plugin in plugins:
            case_files = sorted(EVALS_DIR.glob(f"{plugin}/*/*.yaml"))
            selected = [p for p in case_files
                        if any(fnmatch.fnmatchcase(f"{p.parent.name}{CASE_SEP}{p.stem}", g) for g in globs)]
            cases = [(p, load_case(p)) for p in selected]
            suite = REPO_ROOT / plugin / SUITE_DIR_NAME
            clean_suite(suite)
            for path, case in cases:
                name = build_case(plugin, path, case, suite)
                print(f"{plugin}/{SUITE_DIR_NAME}/{name}")
            total += len(cases)
    except (OSError, ValueError, yaml.YAMLError) as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 1

    if total == 0:
        print(f"FAIL: no eval case matched --case {' '.join(globs)!r}", file=sys.stderr)
        return 1
    print(f"OK: built {total} case(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
