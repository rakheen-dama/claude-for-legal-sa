# Handover: South African overlay for claude-for-legal-sa (as at 2026-12-25)

Read this first, then `CLAUDE.md` (repo rules), `tasks/todo.md` (open items) and `jurisdictions/za/README.md` (status, "How this stays current").

## What this repo is

A fork of `anthropics/claude-for-legal`, published as the public GitHub fork `rakheen-dama/claude-for-legal-sa`. The South African layer lives in `jurisdictions/za/`:
- `statutes/*.yaml`: 50 statute files with dated (temporal) entries.
- `<plugin>/topics/*.md`: topic overlays.
- `<plugin>/router.md`: which topics and statutes each skill loads.
- `<plugin>/practice-profile-template.md`: the template a cold-start skill copies into the user's profile.
- `watchlist.yaml`: pending legislation and events.
- `evals/`: 171 eval cases.

The nine plugins with an SA overlay (commercial, corporate, employment, ip, legal-clinic, litigation, privacy, product, regulatory) each ship it through two symlinks, `<plugin>/jurisdictions/za/{statutes,<plugin>}`. The installer copies the targets. `kazi-legal-za` bundles copies of seven statute files in `kazi-legal-za/data/za/statutes/` (`scripts/sync-kazi-knowledge.py`).

The user is a South African practitioner with deep employment-law knowledge. They also own a separate SA practice-management SaaS (Kazi). They approve every legal correction themselves.

## What was done (Nov 30 - Dec 25, 2026), all merged to main

| PR | Merge commit | What |
|---|---|---|
| #14 | 06daa5e | Overlay ships inside installed plugins; fail-loud overlay block; "draft" labels; install test |
| #15 | a6bcbb7 | 94 signed-off corrections (all 67 HIGH audit rows, 9 changes since July, 18 consistency fixes) |
| #16 | 2fec095 | 63 MED audit rows, signed off |
| #17 | 7468c3f | Overlay block: closed (historical) statute entries are history only |
| #18 | 3946b39 | Unrated law changes since July 2026 (VAT, King V, FICA s30, court rules, etc.) and watchlist rebuilt (38 entries) |
| #19 | 5d71919 | Keep-current: due dates + `za-due.py`, approved-text integrity check, eval runner, CI workflow |
| #22, #23 | 14b6d8e, 4b140f8 | LOW audit rows and knock-ons (K batch); eval reasons, EV01, EV02 |
| #25 | 7ac00d7 | Watchlist: B-BBEE and LPC drafts re-checked |
| #26, #29 | 0e0954f, f44ce41 | kazi-legal-za 0.2.7 and 0.2.8: matches the current Kazi MCP server; fee-note drafts say what the figures leave out |
| #27 | 408cddf | Court rules: 21 corrections (`hc-rules.yaml`) |
| #28 | c073175 | Counterclaim pleas and the December exclusion after *Mosima* (`mo-mosima.yaml`) |
| #30 | d7926a0 | National Credit Act s129 notice and waiting periods (`nca-s129.yaml`) |
| #31 | 2e59365 | pmg.org.za added to the sites agents must never fetch |
| #32 | 569e78f | National Credit Act interest caps and charges on overdue accounts (`int-interest.yaml`) |

Versions (after PR #32): legal-clinic and litigation-legal 1.0.13; commercial-legal and privacy-legal 1.0.12; the other five SA plugins 1.0.11; kazi-legal-za 0.2.8. The overlay is still labelled "Draft, under verification", deliberately.

**Evidence trail:**
- `project/za-audit-2026-11-30.md`: the original audit (leads, not law).
- `project/signoff/*.yaml` and the rendered `*.md` sheets: every approved item, with verbatim source quotes and the decision.
- `project/signoff/superseded.yaml`: approved text later replaced by another approved item.
- Saved source texts: `project/signoff/.sources/` (about 350 MB). Git-ignored and local to the main checkout only. Worktrees reach it through a symlink (see "How to work").

## How to work here (conventions that matter)

- **Legal changes go through a sign-off sheet:**
  1. Register the items.
  2. Agents prepare YAML following `tasks/signoff-agent-brief.md`.
  3. Run `python3 -B project/signoff/check.py <out.md> <yaml...>`, which checks quotes and current texts and renders the sheet.
  4. Trial-apply in a scratch clone and run all checks.
  5. Get Fable (and/or Perplexity) second opinions on open questions. Verify their claims in primary text: both have erred. Perplexity misread cases and a Gazette layout. Fable missed *RAF v Sheriff* [2026] ZASCA 37 and wrongly doubted a Bill date.
  6. The user approves ("approve all" or exceptions).
  7. Apply mechanically: each `current` replaced by `proposed`, exactly once.
  8. Add `decision: "approved <date> (practitioner); applied"` to each item and tick the boxes in the rendered sheet.
- **Version bump:** any change to shipped files (overlay, statutes, templates, plugin skills) needs a `plugin.json` version bump, or installs never update. Check 7 enforces it against `origin/main`. Re-sync the Kazi mirror if a mirrored statute changes.
- **Replacing approved text** needs a new approved item plus a `superseded.yaml` entry (`id`, `path`, `superseded_by`, `missing` prefix, `reason`). Check 11 fails otherwise.
- **Never fetch saflii.org, lawlibrary.org.za or pmg.org.za** with any agent (they restrict AI use or block Anthropic's crawlers). Copies the user downloads may be read. Put no user or project names in external queries.
- **Git:**
  - Work on a branch in a worktree: `git worktree add -b <branch> ../claude-for-legal-sa-<name> main`, then `ln -s <main checkout>/project/signoff/.sources <worktree>/project/signoff/.sources`.
  - `gh pr create` needs `--repo rakheen-dama/claude-for-legal-sa`; otherwise it targets the upstream parent.
  - Squash-merge. After merging, check that main's tree equals the approved branch's, pull into the main checkout, and remove the worktree and local branch.
  - Never commit `.serena/` (the Serena tool rewrites `project.yml`) or `.sources`.
  - Commit and PR trailers are in the repo's history; copy them.
- **Merging:** the user decides each merge. Open PRs, report, and ask.
- **Agents:**
  - The user prefers subagent-driven execution, with a review per task and a final whole-branch review.
  - Agents sometimes write outside their worktree. One wrote a sheet into the main checkout and another left `.playwright-mcp/` logs there. Check `git status` in the main checkout after agent runs.
- **Live behaviour tests:**
  1. Install into a temporary config: `CLAUDE_CONFIG_DIR=$(mktemp -d) claude plugin marketplace add <worktree>`, then `claude plugin install <plugin>@claude-for-legal-sa`.
  2. Make a profile from the cached template with `[PLACEHOLDER...]` replaced by `none`.
  3. Run `claude -p --plugin-dir <cache path> --allowedTools "Read,Glob,Grep,Skill" "<prompt naming the profile path>"`.
  - Never run marketplace or install commands without a temporary `CLAUDE_CONFIG_DIR`.

## Checks and tools

- `bash scripts/test-za-overlays.sh [--strict-due]` runs 12 checks: statute schema, routers, templates, US-term leaks, watchlist, retired literals, delivery (links, block, version), install test (skips without the CLI), status wording, due dates, approved-text integrity, eval-gate unit test.
- `python3 scripts/za-due.py [--as-of D] [--strict] [--json]` lists overdue and due-soon statute files and watchlist items.
- `python3 scripts/check-signoff-integrity.py` is check 11.
- `bash scripts/run-za-evals.sh <plugin|all> [--case GLOB] [--max-cost-usd N]` is **paid** and needs explicit user approval each time. It costs about $0.6-0.9 per case, with a Sonnet judge; each case ends PASS, NOTE, FAIL or SKIPPED. `--max-cost-usd 0` is a free validation.
- CI: `.github/workflows/za-checks.yml` runs on every PR and push. Weekly (Mon 06:00 UTC) it also runs `--strict-due`. Issues are disabled, so a red scheduled run, emailed by GitHub, is the alert.
- Other validation: `claude plugin validate .claude-plugin/marketplace.json`, `claude plugin validate <plugin>`, `python3 scripts/lint-tool-scope.py`, `python3 scripts/sync-kazi-knowledge.py --check`, `python3 scripts/validate-kazi-skill-grounding.py`.
- Global law MCP (lexifina) is available but holds no SA case law, and its citation resolver does not parse SA citations.

## Open items (most important first)

1. **Next due dates:** NMW 2027 comment (11 Jan 2027); VAT Bill B34-2026 (15 Jan 2027); B-BBEE drafts and the prescribed rate after the SARB MPC (29 Jan 2027); LPC draft rules, Act 7 of 2019 and the *Faku* appeal (24 Mar 2027). `python3 scripts/za-due.py` lists them. An overdue item turns the Monday run red.
2. **Judgments the practitioner still has to supply:** *Maphosa* [2026] ZALAC 9 and *Naidoo* [2026] ZALAC 20 (they replace third-party copies behind UE03: re-verify that item when they arrive), and *MTN v Sugarberry* [2023] ZANWHC 3 (December exclusion). Agents read copies the practitioner downloads; they never fetch SAFLII.
3. **Paid eval run**, awaiting a budget (about $0.60-0.90 a case). Only a three-case smoke run exists since the December corrections. Start with litigation-legal, whose rules changed most: `bash scripts/run-za-evals.sh litigation-legal --max-cost-usd N`. Never run it without approval.
4. **kazi-legal-za has not been run against a live tenant**, and has no evals. Its skills were checked against the server's code only.
5. **Lower-confidence approved items to re-verify when official copies appear:**
   - P27: SCA leave in DBE v Information Regulator rests on a party statement and press; confirm with the SCA registry.
   - UE03: the LAC fixed-term cases were read on a third-party site and are cited by case number.
   - UL01: the Gauteng mediation directive amendments are from practitioner sites.
   - UL06: Legal Sector Code set aside; no official judgment copy.
   - UL07: the Legal Aid means test rests on an SAnews article only.
   - Three watchlist statuses flagged unverified.
6. **Phase 2 and 3 in `tasks/todo.md`:**
   - `verified_against` metadata on statute sections;
   - quote verification in CI (possible by hand now with the source library, below);
   - the integrity check's remaining edge case (an edit's first and last piece are pinned on one side only);
   - an SA overlay for `ai-governance-legal`;
   - a Laws.Africa licence for consolidated BCEA, EEA, LRA, Competition, IP and tax text (SAFLII and LawLibrary are off-limits);
   - an SA variant of the `reg-monitor` cookbook (Gazette and regulator feeds).
   - Mediation, costs scales and Court Online were covered in #18; s197, s198A-D, s188A LRA and PRECCA s34A are partly covered.
7. **Housekeeping:**
   - The `CLAAssistant` check fails on every PR. No branch protection requires it, and it hasn't been investigated.
   - Users with existing SA profiles must run `/<plugin>:cold-start-interview --redo` to pick up the profile block changes from 1.0.3 and 1.0.6.

## Source library

A separate private repo, `za-law-library` (local: `~/Projects/za-law-library`, run by its own session), holds the source texts with their provenance. From any folder:
- `library verify --doc <path under .sources, id or URL> --quote "..."`: is this quote really there? Use it for every quote in a new sheet.
- `library lookup "NCA s 129"`: finds the text, says which version it is, and lists held laws that later changed it (`amended_by`, `wider_changes`). An empty list means nothing held says so, not that the section is unamended.
- `library stale`: approved quotes changed by a later held law. KC01 (NCA ss150, 151) was the only real find; #32 refreshed its evidence, so the library needs to re-import the sign-off sources.
It is read-only for this repo, except `stale --accept`. Report problems to its session.

## Where else context lives

- Private handover for the work shared with the Kazi product: `~/Projects/2026/kazi-legal-working/HANDOVER.md`. **This repo is public: Kazi's text and that file's content never go in it.**

- Claude's auto-memory for this project (`~/.claude/projects/-Users-rakheendama-Projects-2026-claude-for-legal-sa/memory/`): `za-audit-2026-11.md` and others.
- `jurisdictions/za/ARCHITECTURE.md`: overlay mechanics, the checks, and the eval runner.
- `docs/superpowers/plans/`: the plans for #14 (2026-11-30) and #19 (2026-12-03).
