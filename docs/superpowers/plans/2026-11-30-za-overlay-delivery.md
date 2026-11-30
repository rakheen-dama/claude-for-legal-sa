# ZA overlay delivery and honest labelling

**Goal:** An installed ZA plugin contains its South African overlay, its skills can find it, failure is loud, and nothing claims the content is verified.
**Spec:** `tasks/todo.md` Phase 0 and `project/za-audit-2026-11-30.md`.
**Branch:** `fix/za-overlay-delivery`. Merges of upstream/main and PR #13 are already done.

## Global Constraints

- No legal content changes: do not edit any `jurisdictions/za/statutes/*.yaml`, or change what any topic file says the law is. (Corrections are a later phase, with practitioner sign-off.)
- The nine ZA plugins: commercial-legal, corporate-legal, employment-legal, ip-legal, legal-clinic, litigation-legal, privacy-legal, product-legal, regulatory-legal.
- Do not touch kazi-legal-za, external_plugins, or the three plugins with no overlay.
- `claude plugin validate` must still pass for every plugin and the marketplace; `bash scripts/test-za-overlays.sh` must pass at the end of each task.
- Formatting: final newline, no trailing whitespace on lines you write, 2-space JSON indent.
- Never run `claude plugin` commands that install or add marketplaces without `CLAUDE_CONFIG_DIR` set to a fresh temp dir.
- `.serena/` must not be committed.
- Commit messages end with: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`

## Task 1: Ship the overlay and resolve it from the plugin root

**Files:** create `scripts/validate-za-delivery.py`, `scripts/test-za-install.sh`; modify `scripts/test-za-overlays.sh`; create `<plugin>/jurisdictions/za/` links in nine plugins; modify nine `skills/cold-start-interview/SKILL.md`, nine `jurisdictions/za/<plugin>/practice-profile-template.md`, `jurisdictions/za/ARCHITECTURE.md`.

**TDD: write both test scripts first, run them, and record the failing output in your report before changing anything else.**

1. `scripts/validate-za-delivery.py` (static; same style as `validate-za-router.py`; exit 1 on any failure). For each of the nine plugins:
   - `<plugin>/jurisdictions/za/statutes` and `<plugin>/jurisdictions/za/<plugin>` are symlinks, stored as relative paths, that resolve to the repo-root `jurisdictions/za/statutes` and `jurisdictions/za/<plugin>`.
   - No other plugin's overlay and no `evals` is linked in.
   - `<plugin>/skills/cold-start-interview/SKILL.md` contains the literal `${CLAUDE_PLUGIN_ROOT}/jurisdictions/za/<plugin>/practice-profile-template.md`; contains no `/../../../jurisdictions`; and every `jurisdictions/za/` occurrence in it is preceded by `${CLAUDE_PLUGIN_ROOT}/`, except inside the JURISDICTION OVERLAY block text if quoted.
   - The same SKILL.md instructs the writer to keep the overlay block (contains the string `JURISDICTION OVERLAY`).
   - The template contains the overlay block below, verbatim, with `<plugin>` substituted.
2. `scripts/test-za-install.sh`: if `claude` is not on PATH, print `SKIP: claude CLI not found, install test NOT run` and exit 0. Otherwise make a temp dir, export `CLAUDE_CONFIG_DIR` to it, remove it on exit (trap), `claude plugin marketplace add "$ROOT"`, install each of the nine as `<plugin>@<marketplace name read from .claude-plugin/marketplace.json>`, and assert in the cache directory that for each plugin: `jurisdictions/za/<plugin>/router.md`, `practice-profile-template.md`, a non-empty `topics/`, and `jurisdictions/za/statutes/` with the same number of yaml files as the source are real readable files; that no symlink in the cached `jurisdictions` tree points outside the cached plugin; and that no `evals` directory is present. Also assert every topic and statute named in the cached router resolves inside the cache. Failures are counted and listed; exit 1 if any.
3. Wire both into `test-za-overlays.sh` as checks 7 and 8, using the existing PASS/FAIL pattern. A SKIP must be shown as SKIP, not PASS.
4. Make them pass. Links are `ln -s` relative links committed to git (mode 120000): `<plugin>/jurisdictions/za/statutes -> ../../../jurisdictions/za/statutes`, `<plugin>/jurisdictions/za/<plugin> -> ../../../jurisdictions/za/<plugin>`. Check each plugin `.gitignore` does not ignore them.
5. Overlay block for every template (replaces the existing JURISDICTION OVERLAY paragraph; in corporate-legal it replaces the `**South African overlay.**` paragraph; keep it inside the HTML comment where it is now):

```
JURISDICTION OVERLAY: When jurisdiction = ZA, after loading this configuration, read the router at
jurisdictions/za/<plugin>/router.md and load the topic overlays and statute files listed for
the active skill.

OVERLAY LOCATION: Paths starting with jurisdictions/za/ are relative to the installed plugin's root
directory (the directory that contains .claude-plugin/plugin.json, two levels above the active
skill's base directory). They are not relative to this file or to the working directory.

IF THE ROUTER CANNOT BE READ: STOP before substantive work and say: "The South African overlay could
not be loaded, so I can't apply South African law reliably. Reinstall or update this plugin." Do NOT
fall back to US defaults. If the router loads but does not list the active skill, say that this skill
has no South African overlay and tag every legal statement in the output [no ZA overlay - verify].

OVERLAY STATUS - DRAFT, UNDER VERIFICATION: A November 2026 audit found errors in the overlay,
including deadlines and forums. Tag every statement of law taken from the overlay
[ZA overlay draft - verify], and confirm every deadline, forum, threshold and section reference
against the official text before anyone relies on it.
```

6. Cold-start SKILL.md edits: template paths become `${CLAUDE_PLUGIN_ROOT}/jurisdictions/za/<plugin>/practice-profile-template.md`; other reads get the `${CLAUDE_PLUGIN_ROOT}/` prefix; where the fork says which template to use, add one sentence: `Copy the template's JURISDICTION OVERLAY, OVERLAY LOCATION, IF THE ROUTER CANNOT BE READ and OVERLAY STATUS paragraphs into the written profile unchanged.` Replace any shorter router instruction the skill tells the writer to include (ip, litigation, product) with that sentence. Change nothing else; these files are merged from upstream.
7. ARCHITECTURE.md: update the loading sequence, the directory layout and the "Nine upstream file modifications" note to describe the links, plugin-root resolution, the Windows caveat (git needs `core.symlinks=true` or the links check out as text files, and the validator will fail) and checks 7 and 8.
8. Also verify by hand and record in the report: the git route (clone the branch to a temp dir, add that clone as the marketplace, run the same assertions), and `claude plugin validate` for all plugins.

## Task 2: Route orphan topics and remove dead path references

**Files:** `scripts/validate-za-router.py`, `jurisdictions/za/employment-legal/router.md`, `jurisdictions/za/product-legal/router.md`, `jurisdictions/za/legal-clinic/topics/supervision-and-ethics.md`, `jurisdictions/za/legal-clinic/topics/clinic-regulatory-framework.md`.

1. TDD: in `validate-za-router.py`, turn the orphaned-topic WARN into an error, and add a check that every literal `jurisdictions/za/...` file path in `jurisdictions/za/*/{router.md,practice-profile-template.md,topics/*.md}` exists (skip paths containing `{`, `<` or `*`; strip trailing punctuation). Run it and record the failures.
2. `employment-legal/router.md`: add internal-investigation, investigation-open, investigation-add, investigation-memo, investigation-query, investigation-summary, each `topics: [investigation-privilege]`, `statutes: [lra, popia]`.
3. `product-legal/router.md`, following each topic's own opening paragraph: add content-and-minors to launch-review and feature-risk-assessment (statutes films-publications, childrens-act, national-gambling, popia); add fintech-and-credit to launch-review, feature-risk-assessment and is-this-a-problem (statutes nca, fica, fsr). No duplicates.
4. Dead references in legal-clinic (lines about `jurisdictions/za/legal-clinic/statutes/...` and `case-law/...`): point to the existing files `jurisdictions/za/statutes/popia.yaml`, `lpa.yaml`, `lpc-rules.yaml` where they cover the subject; remove the claim that a file has "full text and annotations" or "full text" because those files do not; for the privilege case-law line keep the case names but drop the nonexistent path and append `[no source file - verify]`. If an ARCHITECTURE.md router example conflicts with the new router, leave it.
5. Validator and `test-za-overlays.sh` pass with no WARN about orphans.

## Task 3: Stop claiming the overlay is ready

**Files:** `jurisdictions/za/README.md`, `README.md`, `QUICKSTART.md`, `jurisdictions/za/REVIEWER-GUIDE.md`, `scripts/test-za-overlays.sh`.

1. TDD: add check 9 to `test-za-overlays.sh`: fail if `jurisdictions/za/README.md` has a table row with `| Ready |`, or if README.md, QUICKSTART.md or the ZA README contain `ZA-ready`, `SA-readiness`, `re-verified July 2026` or `Last verified:`. Record it failing.
2. ZA README: status for the nine plugins becomes `Draft, under verification`; rename the "What Ready Means" section to say what exists (router, topics, statutes, cold-start fork, now shipped inside the plugin) and what does not (practitioner verification; the validators check structure, not law). State the audit result: of about 218 entries in the best-checked areas, about 88 (40%) were wrong, stale, mis-cited or materially incomplete, with 67 high-severity rows; link `../../project/za-audit-2026-11-30.md`; say some are agent-reported and awaiting sign-off. Replace the "Last verified" line with one saying `last_confirmed` records when a file was last edited or checked and is not proof of verification. In the statute-library paragraph, say the staleness check measures age only. Research connectors section: SAFLII and LawLibrary signal no AI use in their robots.txt, so they need permission or a licence (Laws.Africa) before any connector.
3. README.md and QUICKSTART.md: same status wording, links kept; in QUICKSTART's ZA checklist add that the profile must contain `OVERLAY LOCATION`, and that a profile written before this change must be regenerated with `/<plugin>:cold-start-interview`.
4. REVIEWER-GUIDE.md: change only the "readiness matrix" wording and any statement that content is ready or verified.
