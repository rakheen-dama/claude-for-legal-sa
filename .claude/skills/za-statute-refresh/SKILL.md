---
name: za-statute-refresh
description: >
  Maintainer workflow for refreshing South African statute YAML files, prose overlays,
  and the pending-legislation watchlist. Use when asked to "refresh statutes",
  "statute refresh", "are the ZA values current", "update thresholds", or
  "check staleness".
---

# /za-statute-refresh

Maintainer workflow for keeping `jurisdictions/za/` statute data, prose overlays, and
the watchlist current. Run on a feature branch before raising a PR.

## Step 1 — Report: identify stale files and overdue watchlist items

```bash
python3 scripts/za-due.py
python3 scripts/validate-za-statutes.py --strict-staleness
```

`za-due.py` lists every statute file and watchlist item that is overdue or due within 30 days, with its trigger text and source URL. **Pick this pass's items from that list:** every OVERDUE entry must be refreshed, and DUE WITHIN 30 DAYS entries should be. A file is due on the earlier of its `next_review` date (if set) and `last_confirmed` plus its volatility window; a watchlist item is due on the earlier of its `next_check` (if set) and `last_checked` plus 90 days. The trigger line says which date applies.

`validate-za-statutes.py --strict-staleness` gives the age-only view of statute files and prints:
- `OK: {file} ({n} sections)` — file passed schema validation
- `WARN: {file}: last_confirmed {date} is {age} days old (volatility=…, window=…d)` — file's `last_confirmed` is older than the staleness window for its volatility level
- With `--strict-staleness`: WARN lines remain, and a summary `FAIL: stale files detected and --strict-staleness is set` line is appended; exit code becomes 1

Staleness windows by `volatility` field:
- `annual` → 12 months (366 days)
- `statutory` → 18 months (548 days)
- `stable` or absent → 36 months (1096 days)

List the items `za-due.py` reported, statute files first, then watchlist items. Statute
files go through Steps 2-4; watchlist items need a status check in Step 5.

## Step 2 — Research: verify values against authoritative sources

For each statute file listed in Step 1:

1. Read its `authority` and `source_url` fields.
2. Query Perplexity (`mcp__perplexity__perplexity_search` or
   `mcp__perplexity__perplexity_research`) scoped to that authority and URL:
   > "Current [section name] under [statute name], South Africa — confirm figure,
   > effective date, and Government Notice / Gazette reference"
3. Accept a value change **only** with a Government Gazette notice number, GN
   reference, or a direct authority-site URL. **Always distinguish draft/bill figures
   from gazetted finals before writing a value.**

   **Lesson from this repo:** When competition-act merger thresholds were refreshed,
   a draft target figure (R175m, GN 7029 GG 54020) differed from the gazetted final
   (R200m, GN 7458 GG 54640). The gazetted value shipped; the draft figure was discarded.
   Never accept a Perplexity-sourced draft value as confirmed.

4. Tag every proposed value:
   - `[Gazette — confirmed]` — GN reference verified against the Government Gazette.
   - `[Perplexity — verify]` — figure found but the specific GN could not be
     confirmed; requires expert review before the value is considered authoritative.

Do not apply any change that cannot be sourced to a Gazette ref or authority URL.

## Step 3 — Apply: append-only temporal edits

For each confirmed value change, edit the statute YAML. **Never overwrite a live entry.**

Rules:
- Set `effective_until` on the old entry to the day **before** the new value's
  `effective_from`.
- Add a `_YYYY` successor key (e.g., `earnings_threshold_2025`):
  - `effective_until: null`
  - Updated Gazette ref in `ref`
  - Confidence tag in `note`
- Bump the file's `last_confirmed` date **only** for entries confirmed with a Gazette ref.
- Add `volatility` at the top level if the field is missing.
- After confirming the file, set its top-level `next_review` (YYYY-MM-DD) and
  `review_trigger` (the event behind that date, e.g. the next MPC announcement or the
  annual threshold notice) to the next scheduled event. `za-due.py` uses the earlier of
  `next_review` and `last_confirmed` plus the volatility window, so a later date does not
  postpone the review. Leave both unset if no event is scheduled.

Illustrative example (close + append):

```yaml
  earnings_threshold:                       # Closed — superseded; retained for temporal queries
    ref: "BCEA s6(3), GN Rxxxx GG xxxxx"
    value: 250000.00
    currency: ZAR
    unit: per_annum
    effective_from: "2024-03-01"
    effective_until: "2025-02-28"           # Day before successor takes effect
    effect: "Employees above threshold excluded from ss9-16, 17(2), 18(3)."
    note: "Superseded by earnings_threshold_2025. Retained for temporal queries."

  earnings_threshold_2025:                  # _YYYY successor key — open entry
    ref: "BCEA s6(3), GN Rxxxx GG xxxxx [Gazette — confirmed]"
    value: 260000.00
    currency: ZAR
    unit: per_annum
    effective_from: "2025-03-01"
    effective_until: null
    effect: "Current threshold. Employees above this excluded from ss9-16, 17(2), 18(3)."
    gazette_date: "2025-02-28"
    note: "Confirmed against GN Rxxxx GG xxxxx."
```

## Step 4 — Prose sweep: retire stale literals

Scan prose files for values that are now superseded. The scope matches the
retired-literal check in `scripts/test-za-overlays.sh`:

```bash
# Prose files in scope
find jurisdictions/za -name "*.md" -not -path "*/statutes/*" -not -path "*/docs/*"
find . -maxdepth 4 -path "*/skills/cold-start-interview/SKILL.md"
```

For each retired numeric value, percentage, or threshold:

1. Grep the prose files for the old figure.
2. Replace prose references with a pointer to the YAML entry by date, never by a
   literal key that the next close-and-append will supersede (e.g., "see `bcea.yaml` →
   the `earnings_threshold*` entry whose dates span the relevant date") or remove.
3. Append the old literal as an extended-regex pattern to `RETIRED_LITERALS` in
   `scripts/test-za-overlays.sh`, following the precision convention already
   documented there (escape `.` and `,`; use ` ?` for optional spacing around units).

Also check `jurisdictions/za/evals/**/*.yaml`: if any eval's `expected_statutes` or
`must_not_contain` list pins a stale figure, update it to match the current YAML key.

## Step 5 — Watchlist pass: update status and promote enacted items

For each watchlist item that `za-due.py` listed in Step 1:

1. Research its current status via Perplexity, scoped to its `source_url`.
2. If a bill or consultation has progressed, update the `status` field.
3. If an item is **enacted and commenced** (proclamation date confirmed in the
   Gazette — not just assented to): promote it into the relevant statute YAML using
   the close+append pattern (Step 3), then set the watchlist `status` to
   `"Enacted — promoted to {statute}.yaml (effective YYYY-MM-DD)"`.
   Do not delete the item; leave it as a closed record.
4. After confirming the status, set `last_checked` to today's date and set `next_check`
   (YYYY-MM-DD) and `check_trigger` to the next scheduled event named in the status
   (hearing, comment close, expected tabling, MPC date), or `last_checked` plus 90 days
   if none is named. `za-due.py` uses the earlier of `next_check` and `last_checked`
   plus 90 days.

## Step 6 — Sign-off: replacing practitioner-approved text

Check 11 of `test-za-overlays.sh` (`scripts/check-signoff-integrity.py`) fails if text a
practitioner approved in `project/signoff/*.yaml` is no longer in the file it was applied
to. Review-date lines (`last_checked`, `last_confirmed`, `next_check`, `next_review`,
`check_trigger`, `review_trigger`) in YAML files are not checked, so a date-only refresh
needs none of this. If a refresh replaces or removes approved text (a value, a status, a
prose passage):

1. Add an item to a sign-off sheet, `project/signoff/<sheet>.yaml`, with a new unique `id`
   (ids must be unique across all sheets), the `edits` (`path`, `current`, `proposed`), the
   `sources` with a `quote` from the authority that supports the change, and the
   practitioner's `decision` (`approved YYYY-MM-DD (practitioner)`). Apply the edit only
   after the decision is recorded.
2. Add an entry to `project/signoff/superseded.yaml` for each earlier approved item whose
   text the change replaces: `id` (the earlier item), `path`, `missing` (the leading 30-40
   characters of the replaced text, whitespace-normalised), `superseded_by` (the new item's
   id) and `reason`.
3. Re-run `python3 scripts/check-signoff-integrity.py`. It must exit 0; it also fails on
   an entry that no longer matches missing text, so remove stale entries.

## Step 7 — Exit gate: validate and produce the reviewer summary

```bash
bash scripts/test-za-overlays.sh
python3 scripts/za-due.py --strict
```

All twelve checks must pass: statute schema, router cross-references, template
completeness, US-concept leak check, watchlist validation, retired-literal check, overlay
delivery, install test, status wording, what's due (`za-due.py` and its unit test),
approved sign-off text (`check-signoff-integrity.py`), and the eval summary gate.
`python3 scripts/za-due.py --strict` must also exit 0 (nothing overdue) before the
refresh is closed; `test-za-overlays.sh` alone only reports overdue items.

**Version bump.** Any overlay or statute edit needs a version bump in the `plugin.json` of
every affected plugin, or installs will not receive it. An edit in `jurisdictions/za/statutes/`
affects all ZA plugins; an edit in `jurisdictions/za/<plugin>/` affects that plugin. The
delivery check fails without it.

**Do not declare the refresh done without a reviewer-facing change summary.** Format
per `jurisdictions/za/REVIEWER-GUIDE.md`. For each value changed:

```
## Statute changes

| File | Key | Change | Ref | Confidence |
|------|-----|--------|-----|------------|
| `bcea.yaml` | `earnings_threshold_2025` | closed 250000.00; opened 260000.00 | GN Rxxxx GG xxxxx | [Gazette — confirmed] |
| `prescribed-rate-of-interest.yaml` | `prescribed_rate_YYYY_MM` | rate: N.NN% p.a. | statutory formula | [Perplexity — verify] |

## Watchlist changes

| Item | Old status | New status |
|------|-----------|------------|
| … | … | … |

## Prose changes

- `{file}.md`: removed reference to old value; replaced with YAML key pointer.
- `scripts/test-za-overlays.sh`: appended retired literal pattern to RETIRED_LITERALS.
```

Post this summary to the PR description. The skill is not complete until
`test-za-overlays.sh` and `za-due.py --strict` pass and the reviewer summary is written.
