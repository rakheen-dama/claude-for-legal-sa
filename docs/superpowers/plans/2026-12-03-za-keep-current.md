# ZA overlay: keep it current

**Goal:** the repo notices on its own when SA law in the overlay may be out of date, when an approved correction has been undone, and when skills give wrong answers, instead of relying on someone remembering to audit.
**Decided (user opted out of design questions; these are the lead's calls):** repo scripts + one GitHub Actions workflow; no live Gazette monitoring (later, separate); paid eval runs are on demand, not in CI (no API key secret; issues are disabled, so a failing scheduled workflow, emailed by GitHub, is the alert).
**Base:** branch `feat/za-keep-current` from main 3946b39.

## Global Constraints

- No change to any statement of law. Only add metadata fields (`next_review`, `review_trigger`, `next_check`) to statute YAML and watchlist; do not touch `sections` content or watchlist status text.
- Statute files are shipped: adding fields to them needs a version bump; bump the nine ZA plugins to 1.0.8 and kazi-legal-za to 0.2.4 once, in Task 1 (the first task that edits shipped files), and re-run `scripts/sync-kazi-knowledge.py`.
- Every new script: python3 standard library + PyYAML only; exit codes 0 ok / 1 fail; `--help`; deterministic output; runs from any cwd (resolve repo root from the script path). Follow the style of `scripts/validate-za-statutes.py`.
- `bash scripts/test-za-overlays.sh` must pass at the end of each task; free checks only in it.
- Never run `claude plugin` install/marketplace commands without `CLAUDE_CONFIG_DIR` set to a fresh temp dir. Paid eval runs: only the smoke run in Task 3, capped with `--max-cost-usd 3`.
- No fetching of saflii.org or lawlibrary.org.za. Final newline, no trailing whitespace. `.serena/` and `project/signoff/.sources` are never committed.
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Task 1: Dated reviews and the "what's due" check

Files: `scripts/za-due.py` (new), `scripts/za-statute-schema.yaml`, `scripts/validate-za-statutes.py`, `scripts/validate-za-watchlist.py`, `jurisdictions/za/statutes/*.yaml` (metadata only), `jurisdictions/za/watchlist.yaml` (metadata only), `scripts/test-za-overlays.sh`.

1. TDD: extend both validators first. Statute files gain optional top-level `next_review` (YYYY-MM-DD) and `review_trigger` (string, required if next_review present). Watchlist items gain optional `next_check` (YYYY-MM-DD) and `check_trigger` (string). Malformed values fail. Write failing cases in a scratch copy and record them.
2. `scripts/za-due.py [--as-of YYYY-MM-DD] [--strict] [--json]`: lists every statute file and watchlist item that is due, grouped OVERDUE / DUE WITHIN 30 DAYS / OK counts. A statute file is due on `next_review` if set, else `last_confirmed` + its volatility window (as the existing validator computes). A watchlist item is due on `next_check` if set, else `last_checked` + 90 days. Each line: due date, file or item, trigger text, source_url. `--strict` exits 1 if anything is overdue. Default as-of is today.
3. Populate dates (metadata only). Use these exact dates and triggers where they apply:
   - `prescribed-rate-of-interest.yaml`: next_review 2027-01-29, trigger "SARB MPC announcements 2027: 28 Jan, 18 Mar, 27 May, 22 Jul, 29 Sep, 25 Nov; rate changes on the first day of the second month after a repo change (s1(2)(c))".
   - `bcea.yaml`: 2027-03-01, "Annual earnings-threshold determination (BCEA s6(3)); recent notices took effect 1 Apr 2025 and 1 May 2026".
   - `sectoral-determinations.yaml`: 2027-02-15, "National minimum wage review for 2027 (NMW Commission recommendation; new rates usually from 1 March)".
   - `vat.yaml`: 2027-01-15, "Passage of Bill B34-2026 (registration thresholds) and Budget Review Feb 2027".
   - `competition.yaml`: 2027-04-15, "Merger threshold and fee review (s11 notices); s18A commencement".
   - `small-claims.yaml`: 2027-08-01, "Annual check of the Small Claims monetary limit".
   - `fica.yaml`: 2027-03-01, "AML/CFT Bill B15B-2026 and FIC regulation changes".
   - `companies-act.yaml`: 2027-03-01, "Commencement of the remaining Companies Amendment Act 16 of 2024 provisions".
   - Other statute files: leave unset (default window applies).
   - Watchlist: set `next_check` per item from its status: a scheduled event date when the status names one (hearing, MPC, comment close, expected tabling), else last_checked + 90 days. The prescribed-rate item: 2027-01-29.
4. Bump the nine ZA plugins to 1.0.8 and kazi-legal-za to 0.2.4; run `scripts/sync-kazi-knowledge.py`.
5. Add check 10 to `test-za-overlays.sh`: run `za-due.py` (non-strict) and print its summary; PASS always (informational). Add a `--strict-due` flag to test-za-overlays.sh that makes it fail on overdue, used by the scheduled CI job.

## Task 2: Approved-text integrity check

Files: `scripts/check-signoff-integrity.py` (new), `project/signoff/superseded.yaml` (new), `scripts/test-za-overlays.sh`.

1. TDD first, with a scratch-copy mutation that removes one approved phrase and must fail.
2. For every item in `project/signoff/*.yaml` whose `decision` starts with "approved", and every edit in it: the text the edit added (the `proposed` text minus its `current` anchor where `current` is contained in `proposed`; else the whole `proposed`) must be present in the file at `path`, whitespace-normalised. Exceptions only through `project/signoff/superseded.yaml`: list of `{id, path, superseded_by, reason}`. Seed it with the known cases: P12 (e-commerce-and-digital.md) superseded by X13; X10 (dismissal.md) extended in the same approval. Find and list any other current failures; each must be a genuine later approved change (cite the superseding item), otherwise report it as a defect, not an exception.
3. Output: per failure, item id, sheet, path, first 80 chars of the missing text. Summary counts. Wire as check 11 in `test-za-overlays.sh` (FAIL on any unexplained missing text). It must not need `project/signoff/.sources` (CI has no sources).

## Task 3: Eval runner on `claude plugin eval`

Files: `scripts/build-za-evals.py` (new), `scripts/run-za-evals.sh` (new), `.gitignore` (root: ignore `*/evals-za/`), `jurisdictions/za/ARCHITECTURE.md` (section on evals).

1. `build-za-evals.py [--plugin P] [--case GLOB]`: for each `jurisdictions/za/evals/<plugin>/<skill>/<case>.yaml`, write `<plugin>/evals-za/<skill>--<case>/` containing:
   - `prompt.md`: frontmatter `name`, `tags: [za, <plugin>, <skill>]`, `runs: 1`, `max_turns: 25`, `timeout_seconds: 600`, `allowed_tools: [Read, Glob, Grep, Skill]`, `disallowed_tools: [WebFetch, WebSearch]`; body: "Use the <plugin> <skill> skill on the following matter." + the case `input` (+ `expected_questions` handling: none in prompt).
   - `case.yaml` (`schema_version: "1.1"`, `name`, `context.scaffold_script: setup.sh`) and `setup.sh` that writes, under `$HOME/.claude/plugins/config/claude-for-legal/`, `company-profile.md` (Primary jurisdiction: South Africa; neutral placeholder-free company facts) and `<plugin>/CLAUDE.md` = the plugin's ZA practice-profile template with every `[PLACEHOLDER...]` replaced by `none` (as the live tests in this repo did).
   - graders: one `regex` not_contains grader per `must_not_contain` entry (escaped, case-insensitive); one `tool_used` grader that the Skill tool was called with this skill; one `llm` grader whose criteria list the `expected_flags`, `expected_statutes` (as the substance, not exact wording), `must_not_ask`, and the case `notes` as the reference answer, and says to fail statements of law that contradict the notes.
   Generated dirs are git-ignored. Re-running is idempotent (clean the target dir first).
2. `run-za-evals.sh [plugin|all] [--case GLOB] [--max-cost-usd N]`: builds, then for each plugin runs `claude plugin eval ./<plugin> --eval-dir evals-za --trust-plugin --scaffold --ablation none --runs 1 --no-publish --json <out> --max-cost-usd N` (default 5) and prints a one-line summary per case and the results path. Model left to the CLI default; `--judge-model` default.
3. Smoke run (paid, capped `--max-cost-usd 3`): 3 cases: employment-legal termination-review case-01, litigation-legal one deadline case, privacy-legal one POPIA case. Report scores; investigate any failure (generator bug vs overlay error vs grader too strict) and fix generator bugs. Do not change overlay law; list suspected overlay errors in the report.
4. Document in ARCHITECTURE.md (how to run, cost, what graders check).

## Task 4: CI workflow

Files: `.github/workflows/za-checks.yml` (new), `jurisdictions/za/README.md` (short "How this stays current" section), `.claude/skills/za-statute-refresh/SKILL.md` (Step 1 uses `za-due.py`), full checks.

1. Workflow `za-checks`: on pull_request, push to main, weekly schedule (Mondays 06:00 UTC) and workflow_dispatch. ubuntu-latest, Python 3.12, `pip install pyyaml`. Steps: JSON sanity; `python3 scripts/lint-tool-scope.py`; `python3 scripts/sync-kazi-knowledge.py --check`; `bash scripts/test-za-overlays.sh` (install test will SKIP without the CLI; that is fine); on schedule and dispatch only: `bash scripts/test-za-overlays.sh --strict-due` so overdue reviews fail the weekly run. Pin actions to major versions (actions/checkout@v4, actions/setup-python@v5). No secrets used.
2. The delivery validator's version check uses `git merge-base HEAD origin/main`: make sure checkout uses `fetch-depth: 0` so it works in CI.
3. Docs: README section (what runs when, what a red weekly run means, how to clear it: run /za-statute-refresh, update the value with a sign-off sheet, then set the next date). za-statute-refresh Step 1: run `python3 scripts/za-due.py` first.
4. Full checks (versions were bumped in Task 1).
5. Verification after push (lead does it): the workflow runs green on the PR.
