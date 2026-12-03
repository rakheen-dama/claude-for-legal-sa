# South African Jurisdiction Overlay — Architecture Guide

This document is the operating manual for the SA overlay system. It describes the directory layout, file schemas, wiring mechanism, and how to extend the system to new practice areas.

For the rationale behind these decisions, see `project/decisions/001-sa-overlay-architecture.md`.

---

## Directory Layout

```
jurisdictions/za/
├── ARCHITECTURE.md                        # This file
├── REVIEWER-GUIDE.md                      # Non-technical guide for SA legal practitioners reviewing content
├── watchlist.yaml                         # Pending-legislation tracker (bills, consultations, commencements)
├── statutes/                              # Shared YAML statute files (~50 files, all practice areas)
│   ├── bcea.yaml                          # Basic Conditions of Employment Act 75 of 1997
│   ├── lra.yaml                           # Labour Relations Act 66 of 1995
│   ├── eea.yaml                           # Employment Equity Act 55 of 1998
│   ├── sectoral-determinations.yaml       # Per-sector overrides (national minimum wage, EPWP, etc.)
│   ├── vat.yaml                           # Value-Added Tax Act 89 of 1991
│   ├── prescribed-rate-of-interest.yaml   # Prescribed Rate of Interest Act 55 of 1975
│   └── … (remaining ~44 YAML files)
│
├── evals/                                 # Scenario evaluation cases
│   ├── employment-legal/
│   ├── commercial-legal/
│   ├── corporate-legal/
│   ├── litigation-legal/
│   ├── privacy-legal/
│   ├── product-legal/
│   ├── ip-legal/
│   ├── legal-clinic/
│   └── regulatory-legal/
│
├── employment-legal/                      # Practice-area overlay
│   ├── practice-profile-template.md
│   ├── router.md
│   └── topics/                            # 6 topic files
│       ├── dismissal.md                   # LRA s188/s189, CCMA, 2025 Code of Good Practice: Dismissal, high-risk flags
│       ├── hiring.md                      # Restraint of trade, probation, EEA at hire
│       ├── classification.md              # BCEA s1 / LRA s213, common law control test, deemed employees
│       ├── leave-and-conditions.md        # BCEA leave (s20-28), above-minimum handling
│       ├── policy-and-handbook.md         # Disciplinary codes, grievance procedures, SA conventions
│       └── investigation-privilege.md     # SA legal professional privilege, Protected Disclosures Act, POPIA
│
├── commercial-legal/                      # Practice-area overlay (6 topic files)
├── corporate-legal/                       # Practice-area overlay (5 topic files)
├── litigation-legal/                      # Practice-area overlay (10 topic files)
├── privacy-legal/                         # Practice-area overlay (6 topic files)
├── product-legal/                         # Practice-area overlay (6 topic files)
├── ip-legal/                              # Practice-area overlay (6 topic files)
├── legal-clinic/                          # Practice-area overlay (7 topic files)
└── regulatory-legal/                      # Practice-area overlay (4 topic files)
```

Each practice-area directory contains `practice-profile-template.md`, `router.md`, and a
`topics/` subdirectory. Topic file counts are illustrative and grow over time.

### Shipping the overlay inside each plugin

The plugin installer copies only a plugin's own directory, so a repo-root
`jurisdictions/za/` would not exist on an installed machine. Each of the nine plugins
therefore carries two relative symlinks (git mode 120000) back to this tree:

```
<plugin>/jurisdictions/za/statutes   -> ../../../jurisdictions/za/statutes
<plugin>/jurisdictions/za/<plugin>   -> ../../../jurisdictions/za/<plugin>
```

The installer dereferences them, so the cached plugin holds real copies of its own
overlay plus the shared statutes, and nothing else (no other plugin's overlay, no
`evals/`). `jurisdictions/za/` at the repo root remains the single source of truth; never
edit through the links in a way that creates a second copy.

**Version bump.** Installed plugins are only replaced when the version in `plugin.json`
changes. Any overlay or statute edit therefore needs a version bump in every affected plugin,
or installs will not receive it: the plugin itself for `<plugin>/` or
`jurisdictions/za/<plugin>/`, and all ZA plugins for `jurisdictions/za/statutes/`.
`scripts/validate-za-delivery.py` fails if the version is not greater than at the merge base
with `origin/main` (or `main`).

**Windows caveat.** Git only creates symlinks when `core.symlinks=true` (and the OS allows
it). Otherwise the links check out as small text files, the overlay is missing from the
plugin, and `scripts/validate-za-delivery.py` fails. Clone with
`git clone -c core.symlinks=true` on Windows (Developer Mode or an elevated shell).

Planning documents live outside this tree:
- `project/decisions/001-sa-overlay-architecture.md` — ADR with rationale
- `project/mcp-requirements-za.md` — deferred MCP connector requirements
- `project/prd-sa-employment-overlay.md` — PRD for phase 1

## How It Works

### 1. Jurisdiction detection

Jurisdiction is determined from two sources, checked in order:

1. **Matter-level override** — if a matter workspace is active and has a `jurisdiction` field, use it.
2. **Company profile default** — the `jurisdiction` field in `~/.claude/plugins/config/claude-for-legal/company-profile.md`, set during cold-start.

If jurisdiction = `ZA`, the overlay system activates.

### 2. Overlay loading sequence

When a skill runs and jurisdiction = ZA:

1. Skill loads the practice profile as usual: `~/.claude/plugins/config/claude-for-legal/employment-legal/CLAUDE.md`
2. The ZA practice profile (written from `practice-profile-template.md`) carries the overlay block, copied unchanged by cold-start: JURISDICTION OVERLAY (read `jurisdictions/za/employment-legal/router.md` and load the listed overlays), OVERLAY LOCATION, IF THE ROUTER CANNOT BE READ and OVERLAY STATUS. Paths starting `jurisdictions/za/` resolve from the **installed plugin's root** (the directory containing `.claude-plugin/plugin.json`, two levels above the skill's base directory), not from the profile file or the working directory. If the router cannot be read the skill stops rather than falling back to US defaults.
3. The router maps the skill name to its relevant topic files and statute files.
4. The skill loads the listed topic overlays (markdown) and statute files (YAML).
5. The skill follows the SA overlay guidance instead of its US-default sections.

### 3. Router format

The router is a YAML mapping:

```yaml
termination-review:
  topics: [dismissal]
  statutes: [lra, bcea]

hiring-review:
  topics: [hiring]
  statutes: [bcea, eea]

worker-classification:
  topics: [classification]
  statutes: [bcea]

wage-hour-qa:
  topics: [leave-and-conditions]
  statutes: [bcea]

leave-tracker:
  topics: [leave-and-conditions]
  statutes: [bcea]

policy-drafting:
  topics: [policy-and-handbook, dismissal]
  statutes: [bcea, lra, eea]

cold-start-interview:
  topics: []
  statutes: [bcea, lra, eea]
```

Topic names resolve to `jurisdictions/za/employment-legal/topics/{name}.md`.
Statute names resolve to `jurisdictions/za/statutes/{name}.yaml`.

## File Schemas

### Statute YAML

```yaml
statute: "Basic Conditions of Employment Act 75 of 1997"  # Full Act name and number
authority: "Department of Employment and Labour"            # Governing body
last_confirmed: "2025-03-01"                                # When the file was last edited or checked; not proof of verification
source_url: "https://www.labour.gov.za/..."                 # Authoritative source for verification
volatility: annual                                          # annual | statutory | stable (tunes staleness window)
next_review: "2027-03-01"                                   # Optional: next scheduled review; due on the earlier of this
                                                            #   and last_confirmed + window (scripts/za-due.py)
review_trigger: "Annual earnings-threshold determination"   # Required with next_review: the event behind the date

sections:
  earnings_threshold:                      # Closed entry — superseded; retained for temporal queries
    ref: "BCEA s6(3), GN Rxxxx GG xxxxx"  # Statute section + Gazette reference
    value: 250000.00                       # Illustrative closed value
    currency: "ZAR"                        # Currency (if monetary)
    unit: "per_annum"                      # Unit of measurement
    effective_from: "2024-03-01"           # When this value took effect
    effective_until: "2025-02-28"          # Day before successor took effect
    effect: "Employees earning above threshold excluded from ss9-16, 17(2), 18(3)."
    gazette_date: "2024-03-01"            # Gazette publication date
    note: "Superseded by earnings_threshold_2025. Retained for temporal queries."

  earnings_threshold_2025:                 # _YYYY successor key — open entry (still current)
    ref: "BCEA s6(3), GN Rxxxx GG xxxxx [Gazette — confirmed]"
    value: 260000.00                       # Illustrative current value
    currency: "ZAR"
    unit: "per_annum"
    effective_from: "2025-03-01"
    effective_until: null                  # null = still current
    effect: "Current threshold. Employees earning above this excluded from ss9-16, 17(2), 18(3)."
    gazette_date: "2025-02-28"
    note: "Re-gazetted annually. Confirm against the latest Gazette before advising."
```

The `_YYYY` suffix pattern (e.g., `earnings_threshold_2025`) is the standard way to name
successor entries. The validator uses it to detect duplicate open entries sharing a base name.

Set `volatility` at the top level to tune the staleness window used by
`scripts/validate-za-statutes.py`:
- `annual` → 12-month window (366 days) — e.g. BCEA earnings threshold, minimum wages
- `statutory` → 18-month window (548 days) — e.g. values that change by Act amendment
- `stable` → 36-month window (1096 days) — e.g. original-statute constants unlikely to change
- absent → defaults to `stable` (36-month window)

Without `--strict-staleness`, stale files emit `WARN:` lines and the script exits 0.
Pass `--strict-staleness` to turn stale files into hard `FAIL:` errors (used in the
refresh workflow — see the `/za-statute-refresh` skill).

**Required fields:** `ref`, `value`, `effective_from`, `effective_until`, `effect`
**Monetary entries also require:** `currency`, `unit`
**Optional:** `gazette_date`, `note`

### Temporal rules

- `effective_from: null` means the value is from the original statute (no specific commencement date relevant).
- `effective_until: null` means the value is still current.
- When a threshold changes: add a new entry with the new `effective_from`, and set `effective_until` on the old entry to the day before the new value takes effect.
- Never overwrite an existing entry — append. Old values support historical queries ("what applied when this employee was dismissed 8 months ago?").

### Topic overlay markdown

Topic files are standard markdown with:
- A clear heading structure (H2 for major sections)
- SA statute references in the format `LRA s188`, `BCEA s9(1)`, `2025 Code of Good Practice: Dismissal`
- Flag tables matching the format used in the existing employment-legal skills
- No US-specific legal concepts (FMLA, FLSA, at-will, EEOC, NLRB, state-specific references)

### Practice profile template

Follows the same structure as `employment-legal/CLAUDE.md` but with SA-native sections:

| US template section | ZA template equivalent |
|---|---|
| `## Jurisdictional footprint` — US states with employees | Provinces, sectoral determinations, bargaining council coverage |
| `## Termination review` — FMLA, at-will flags | LRA s188 fairness, CCMA process, 2025 Code of Good Practice: Dismissal, SA high-risk flags |
| `## Hiring review` — state non-compete rules | Restraint of trade doctrine, probation (2025 Code of Good Practice: Dismissal, formerly LRA Schedule 8 Item 8), EEA obligations |
| `## Wage & hour` — FLSA exempt/non-exempt | BCEA earnings threshold, ordinary hours, overtime, sectoral minimums |
| `## Handbook` — state supplements | Disciplinary code, grievance procedure, SA policy conventions |
| `## Escalation` — EEOC, DOL references | CCMA, Labour Court, bargaining council, external labour consultants |

## Adding a New Practice Area

To adapt another plugin (e.g., commercial-legal) for SA:

### Step 1: Create the directory structure

```
jurisdictions/za/commercial-legal/
├── practice-profile-template.md
├── router.md
└── topics/
    ├── <topic-1>.md
    └── <topic-2>.md
```

### Step 2: Add statute files (if needed)

If the practice area references statutes not already in `jurisdictions/za/statutes/`, add new YAML files following the statute schema above. Statutes shared across practice areas (e.g., BCEA is used by employment-legal and could be relevant to commercial-legal) live in the shared `statutes/` directory.

### Step 3: Identify skills needing overlays

Assess each skill in the plugin for SA divergence:
- **HIGH:** US defaults produce wrong legal guidance → needs overlay
- **MEDIUM:** Process is portable but legal framing differs → may need overlay
- **LOW:** Jurisdiction-neutral infrastructure → no overlay needed

### Step 4: Write topic overlays

Organize by legal topic, not by skill. A topic file referenced by multiple skills avoids duplication. Include:
- SA statutory framework and references
- Procedural checklists (e.g., hearing steps, filing timelines)
- Flag tables (high-risk indicators)
- Differences from the US default the skill assumes

### Step 5: Write the router

Map each skill to its relevant topic files and statute files.

### Step 6: Write the practice profile template

Replace US-specific sections with SA equivalents. Keep jurisdiction-neutral sections (output formatting, guardrails, matter workspaces) unchanged.

### Step 7: Fork the cold-start interview (if not already forked)

If the plugin's cold-start interview hasn't been forked for ZA yet, add a jurisdiction branch after Part 0 that asks SA-specific configuration questions and writes to the ZA practice profile template.

### Step 8: Ship the overlay inside the plugin

1. Link: create the two relative symlinks `<plugin>/jurisdictions/za/statutes` and `<plugin>/jurisdictions/za/<plugin>` (see "Shipping the overlay inside each plugin").
2. Block: put the overlay block from `scripts/validate-za-delivery.py` (`OVERLAY_BLOCK`) in the practice profile template, verbatim, and add the copy sentence and quick-start sentence the same script checks to the cold-start SKILL.md.
3. Version: raise the version in the plugin's `plugin.json`. Append " SA overlay: draft, unverified." to its description in `plugin.json` and `marketplace.json`.

The delivery validator and install test pick up the plugin from its `router.md`.

### Step 9: Add tests

- Structural: YAML schema validation, router cross-references, template completeness
- Scenario evals: 3-5 golden-path cases per overlaid skill
- Expert review: SA practitioner reviews overlay content before release

## Validation

### Structural (CI)

Run before every PR using the orchestrator script:

```bash
bash scripts/test-za-overlays.sh
```

This runs every check, including:

```bash
python3 scripts/validate-za-statutes.py     # Statute YAML schema + staleness
python3 scripts/validate-za-router.py       # Router cross-reference check
python3 scripts/validate-za-templates.py    # Template completeness
# US-concept leak check (grep inline in test-za-overlays.sh)
python3 scripts/validate-za-watchlist.py    # Watchlist schema + statute refs
# Retired-literal check (grep against RETIRED_LITERALS in test-za-overlays.sh)
python3 scripts/validate-za-delivery.py     # Check 7: links, ${CLAUDE_PLUGIN_ROOT} paths, template block, version bump
bash scripts/test-za-install.sh             # Check 8: real install into a temp CLAUDE_CONFIG_DIR
# Check 9: no readiness or verification claims in README, QUICKSTART, za/README and REVIEWER-GUIDE (grep inline)
python3 scripts/test-za-due.py              # Check 10: due-date rule unit test (synthetic files)
python3 scripts/za-due.py                   # Check 10: what is overdue or due within 30 days (informational;
                                            #   fails on overdue only with test-za-overlays.sh --strict-due)
python3 scripts/check-signoff-integrity.py  # Check 11: approved sign-off text still present, in approved
                                            #   order; exceptions only through project/signoff/superseded.yaml
python3 scripts/test-check-signoff-integrity.py  # Check 11: order-rule unit test (synthetic sheet)
python3 scripts/test-za-eval-summary.py     # Check 12: eval PASS/NOTE/FAIL/SKIPPED gate on synthetic results
```

Check 8 installs every ZA plugin into a throwaway config dir and asserts the router,
template, topics and statutes are real files in the cache, that no cached symlink points
outside the plugin, that no `evals/` ships, and that every router reference resolves. It
prints `SKIP` (not PASS) when the `claude` CLI is absent. Pass a path or git URL as the
first argument to test a different marketplace source.

For the full refresh workflow (stale-file report, Perplexity research, append-only edits,
prose sweep, watchlist pass, reviewer summary), run `/za-statute-refresh`.

### Scenario evaluation

Golden-path test cases in `jurisdictions/za/evals/`:

```
jurisdictions/za/evals/
├── employment-legal/
│   ├── termination-review/
│   │   ├── case-01-misconduct-no-hearing.yaml
│   │   ├── case-02-retrenchment-large-scale.yaml
│   │   └── case-03-auto-unfair-pregnancy.yaml
│   ├── hiring-review/
│   │   └── ...
│   └── ...
```

Each case specifies:
- `input`: fact pattern description
- `expected_flags`: list of flags that must fire
- `expected_statutes`: statute references that must appear
- `must_not_contain`: US concepts that must not appear (FMLA, FLSA, at-will, etc.)
- `notes`: the reference answer (the correct South African position)
- optional `expected_questions` / `must_not_ask` (cold-start interview cases)

#### Running the cases with `claude plugin eval` (paid)

The cases are data; `scripts/build-za-evals.py` turns them into suites that
`claude plugin eval` runs against a copy of the plugin in its installed shape:

```bash
# Free dry run: build, stage and let the CLI validate every case without running any
bash scripts/run-za-evals.sh all --max-cost-usd 0      # "✗" lines in the .log = invalid case

# Paid: build and run (one plugin, some cases, or everything)
bash scripts/run-za-evals.sh employment-legal --case 'termination-review--*' --max-cost-usd 5
bash scripts/run-za-evals.sh all --case 'termination-review--case-01*' \
  --case 'dsar-response--case-01*' --max-cost-usd 3

# Build only (to inspect the files), then remove the generated suites again
python3 scripts/build-za-evals.py --case 'termination-review--case-01*'
python3 scripts/build-za-evals.py --clean
```

`build-za-evals.py [--plugin P] [--case GLOB ...]` writes one directory per case,
`<plugin>/evals-za/<skill>--<case>/`, marked with a `.za-eval-generated` file. The
directories are git-ignored, and each build first removes every marked directory, so
the suite holds exactly the selected cases. Only marked directories are ever removed.
`--clean` removes them, the CLI's `results/` and then `evals-za/` itself if nothing else
is left. A case directory holds:

- `prompt.md`: "Use the `<plugin>` `<skill>` skill on the following matter." plus the
  case `input`; 1 run, 25 turns, 600 s; tools `Read, Glob, Grep, Skill` (WebFetch and
  WebSearch withheld, so the answer comes from the overlay, not the web).
  `append_system_prompt` says that no user will answer, that the scaffolded profiles are
  the configuration and that `none` fields are empty on purpose. **This deliberately
  bypasses the skills' setup gate** ("if the profile is missing or has placeholders, stop and
  run cold-start"). Without it every skill stops before doing the work. So the evals test
  the analysis, not the setup gate or the cold-start flow.
- `setup.sh` (the case's `scaffold_script`): writes a fictional South African
  `company-profile.md` and the plugin's ZA practice profile under the run's fresh
  `$HOME/.claude/plugins/config/claude-for-legal/`, where the skills read them. The
  practice profile is the template with every `[PLACEHOLDER…]` (including ones with nested
  brackets) set to `none`. The CLI gives every run a new HOME and config dir, and passes that
  HOME to the scaffold.
- `graders/`: what a case checks.

| Grader | Type (weight) | Passes when |
|---|---|---|
| `must-not-contain-NN-*` | `regex`, `not_contains`, case-insensitive (1 each) | the final answer never contains that `must_not_contain` term (one grader per term) |
| `skill-invoked` | `tool_used` (1) | the run called the Skill tool with this skill |
| `substance` | `llm` (1) | the answer raises every `expected_flags` issue, relies on every `expected_statutes` source (substance, not wording), asks the `expected_questions` and none of `must_not_ask`, and is legally sound under South African law. It does not see the case notes. |
| `matches-notes` | `llm` (0.25) | the answer is consistent with the case `notes`; where they conflict, it fails only if the judge is confident the answer, not the notes, is wrong |

**The case notes are a reference, not an authority.** They are a practitioner's summary
and can be incomplete, out of date or wrong. For example, the note of
`employment-legal/termination-review/case-01-misconduct-no-hearing.yaml` tied notice and
severance to the BCEA earnings threshold, though BCEA s37 and s41 do not depend on it
(corrected by KE01, 2026-12-03). The `expected_flags` and `expected_statutes` can be wrong
too: `privacy-legal/dsar-response/case-01` expected "POPIA s18" (corrected by EV01). That is
why the notes feed only the
low-weight `matches-notes` grader. A `matches-notes` failure is a prompt to compare the
answer and the note by hand. Correct a wrong note through sign-off; never change law, or a
note, just to make an eval pass.

`run-za-evals.sh [plugin|all] [--case GLOB ...] [--max-cost-usd N] [--judge-model M]
[--keep-suites] [--no-reasons]` works in three steps:

1. **Build** the suites.
2. **Stage and run.** For each plugin with built cases, copy the plugin and its suite into a
   `mktemp -d` directory with the overlay symlinks dereferenced, as the installer does. Run
   `claude plugin eval` on the copy, then delete it (the copy is also removed on exit).
   Running the in-repo plugin directly does not work: the eval sandbox refuses reads that
   resolve outside the plugin under test, so the skills cannot read the overlay through the
   links and stop.
3. **Clean up.** Remove the generated suites from the plugin directories, unless
   `--keep-suites` is given.

The CLI flags are `--ablation none` (no no-plugin baseline arm), `--scaffold`,
`--trust-plugin`, `--runs 1`, `--no-publish` and `--threshold 0`, plus:

- **Agent model:** the CLI default.
- **Judge model:** `--judge-model sonnet` by default; override with `--judge-model`. The
  CLI's own default judge is Haiku. The CLI's authoring guidance is to use a sonnet-tier or
  larger judge, because small judges miss nuance.
- **Budget:** N (default 5) covers the whole call. Each plugin gets what is left, and because
  the CLI checks its ceiling before each run starts, the overrun is at most one run.
  `--max-cost-usd 0` is the free dry run.

The script keeps only `<plugin>.json`, `<plugin>.log`, `<plugin>.html` (the CLI's report)
and `<plugin>.reasons.md` under `logs/za-evals/<timestamp>/` (git-ignored).

**Why a case failed.** The CLI records an llm grader's votes ("judge votes: FAIL FAIL FAIL")
but not its reasons. After each plugin, unless `--no-reasons` or a dry run,
`scripts/za-eval-reasons.py` re-asks the judge model, with no tools, to apply the same
criteria to the same answer and give a verdict and reason per check, quoting any statement it
thinks is wrong. It writes `<plugin>.reasons.md`. It is a fresh sample, so it can disagree
with the original votes: treat it as the likely reasoning and check any claimed error in
primary text. It spends from the same budget, at most $0.50 a plugin (about $0.04 per failed
grader in the 2026-12-03 test). `scripts/test-za-eval-reasons.py` (check 12) tests it with a
fake judge.

**Pass and fail.** The CLI scores a case as the weighted share of graders that passed, and
by default fails any case below 1.0. With a variable number of regex graders, no single
threshold can tell a notes-only miss apart from a real failure. So the runner passes
`--threshold 0`, and `scripts/za-eval-summary.py` grades each case from the result JSON:

| Status | When | Affects the exit code |
|---|---|---|
| `PASS` | every grader passed in every run | no |
| `NOTE` | only `matches-notes` failed: the answer disagrees with the case notes | no (compare by hand) |
| `FAIL` | any other grader failed, or a run errored or timed out | yes |
| `SKIPPED` | not run, or its llm graders skipped, because the budget ran out | yes |
| `VALIDATED` | dry run (`--max-cost-usd 0`): the case loaded and was not meant to run | no |

The script prints one line per case and the totals. It exits 1 if any case is `FAIL` or
`SKIPPED`, a case file is invalid (`✗` in the log), the build fails, or the CLI exits with
anything other than 0 or 2 (2 means the cost ceiling stopped it). `scripts/test-za-eval-summary.py`
(check 12 of `test-za-overlays.sh`) tests the gate on synthetic results.

Costs and limits:

- Each case is a real Claude Code session on your own credential plus judge calls.
  In the 2026-12-03 smoke runs, a case's agent run cost $0.29–$0.64. The one run that
  loaded the overlay and did the full review cost $0.63; its Haiku judge cost under one
  cent. Two Sonnet graders with three votes each add roughly $0.05–$0.15 a case
  (estimate). Budget about $0.75 a case, so all 171 cases cost roughly $130. Run single
  plugins or `--case` subsets.
- The plugins' MCP servers (Slack, Google Drive, …) are not started: there are no
  mocks, so a skill falls back to its no-integration path.
- The results record the judge's votes, not its reasons. Read the answer in the report
  (`<plugin>.html`, "Evidence") before treating a failure as an overlay error.
- A `FAIL` on `substance` can mean the overlay is wrong, the skill ignored it, or the judge
  erred. A `NOTE` can also mean the note is wrong.

### Expert review

Before release, an SA employment law practitioner reviews:
- Statute YAML values against current Government Gazette
- Topic overlay procedures against current LRA/BCEA/EEA
- High-risk flag table against current CCMA referral patterns
- Practice profile template for completeness and correctness

## MCP Connectors (Deferred)

Requirements documented in `project/mcp-requirements-za.md`. Priority order:

1. **SAFLII** (saflii.org) — free SA case law (Labour Court, Labour Appeal Court, Constitutional Court)
2. **Department of Employment and Labour** (labour.gov.za) — Gazette notices, sectoral determinations, BCEA amendments
3. **CCMA** (ccma.org.za) — arbitration awards, case outcomes
4. **LexisNexis SA / Juta** — commercial annotated statutes and case law (equivalent to Westlaw)

## Watchlist

`jurisdictions/za/watchlist.yaml` tracks pending legislation, consultations, and
commencements that may affect the statute files. Validate with:

```bash
python3 scripts/validate-za-watchlist.py
```

### Schema

Each item requires:

| Field | Type | Notes |
|-------|------|-------|
| `item` | string | Short descriptive name |
| `type` | enum | `bill` \| `regulation` \| `case` \| `commencement` \| `consultation` |
| `status` | string | Current legislative stage |
| `expected_effect` | string | What changes if enacted |
| `affected_statutes` | list | Base names of affected `statutes/*.yaml` files |
| `affected_topics` | list | Affected topic overlay file names |
| `source_url` | URL | Authoritative tracking URL |
| `last_checked` | YYYY-MM-DD | Date status was last verified |

Optional, set together: `next_check` (YYYY-MM-DD, the next scheduled event) and
`check_trigger` (the event behind it). `scripts/za-due.py` treats an item as due on the
earlier of `next_check` and `last_checked` plus 90 days.

### Promote-on-enactment rule

When an item is **enacted and commenced** (proclamation date confirmed in the Gazette):

1. Add the new provision to the relevant statute YAML using the close+append pattern.
2. Set the watchlist item's `status` to `"Enacted — promoted to {statute}.yaml (effective YYYY-MM-DD)"`.
3. Do not delete the item — leave it as a closed record.

Do not promote on assent alone; wait for a proclaimed commencement date.

---

## Retired-Literal Check

When a statute value is updated, old figures must not remain in prose files — they would
give wrong advice to users running at runtime.

The check is maintained in `scripts/test-za-overlays.sh` as the `RETIRED_LITERALS` array.
Each entry is an extended-regex pattern. Scope:

- `jurisdictions/za/**/*.md` excluding `*/statutes/*.yaml` and `*/docs/`
- The 9 adapted plugins' `*/skills/cold-start-interview/SKILL.md` files

When you replace a prose reference to an old figure, append its pattern to `RETIRED_LITERALS`
in `scripts/test-za-overlays.sh`. Follow the precision convention already documented there:
escape `.` and `,`; use ` ?` for optional spacing around units; be specific enough to avoid
false positives (e.g., `254371\.67` not just `254371`).

Statute YAML files (closed historical entries) and `docs/` planning records are excluded
from the scan — old values in those locations are legitimate.

---

## Refresh Workflow

Run `/za-statute-refresh` (`.claude/skills/za-statute-refresh/SKILL.md`) for the full
maintainer refresh loop:

1. Staleness report (`validate-za-statutes.py --strict-staleness`) + overdue watchlist items
2. Perplexity research per stale file against `authority` / `source_url`
3. Append-only temporal edits (close+append pattern, bump `last_confirmed` only for verified values)
4. Prose sweep — retire old literals in topic files and cold-start SKILL.md files; update evals
5. Watchlist pass — update status, promote enacted items
6. Exit gate — version bump in every affected plugin, `bash scripts/test-za-overlays.sh` + reviewer-facing change summary

### Review Cadence

| Volatility | Window | Trigger |
|------------|--------|---------|
| `annual` | 12 months | e.g. BCEA earnings threshold, national minimum wage |
| `statutory` | 18 months | e.g. values that change only by Act amendment |
| `stable` / absent | 36 months | e.g. original-statute constants unlikely to change |

Running `validate-za-statutes.py` without flags emits `WARN:` and exits 0. Pass
`--strict-staleness` to treat stale files as hard errors (used in the refresh skill and
recommended for pre-PR checks).

---

## Key Constraints

- **No US legal concepts in ZA outputs.** When jurisdiction = ZA, skills must not reference FMLA, FLSA, at-will employment, EEOC, NLRB, state-specific rules, or US case law.
- **Nine upstream file modifications.** The 9 adapted plugins' `*/skills/cold-start-interview/SKILL.md` files each carry a ZA jurisdiction fork (employment-legal, commercial-legal, corporate-legal, litigation-legal, privacy-legal, product-legal, ip-legal, legal-clinic, regulatory-legal). Their template and overlay reads use `${CLAUDE_PLUGIN_ROOT}/jurisdictions/za/...`, which resolves through the per-plugin links described above. All other changes are additive in `jurisdictions/za/` plus the 18 links under `<plugin>/jurisdictions/za/`.
- **Temporal fields are mandatory.** Every statute entry must have `effective_from` and `effective_until`, even if both are null.
- **Multi-jurisdiction is out of scope.** The system serves SA-only companies in v1.
