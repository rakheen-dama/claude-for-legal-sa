# K batch: how to apply after approval

Nothing in `k-sheet.md` is applied until the practitioner decides. After approval ("approve all", or a list of exceptions):

1. Drop rejected or excepted items: remove their edits, or mark them `decision: "rejected ..."` and do not apply them. KE12 is already `rejected` (no edits).
2. Apply mechanically: for each edit in `k-employment.yaml k-commercial.yaml k-litigation.yaml k-clinic.yaml k-privacy.yaml k-ip.yaml k-lead.yaml`, replace `current` with `proposed` exactly once (each `current` occurs once; the edits do not overlap: checked 2026-12-03).
3. Add `decision: "approved <date> (practitioner); applied"` to each applied item and tick the boxes in `k-sheet.md`.
4. Append these entries to `superseded.yaml` (approved text that K items replace; without them check 11 fails). Drop an entry if its K item is not approved.

```yaml
- id: C05
  path: jurisdictions/za/statutes/precca.yaml
  missing: "value: \"directors, partners, CEOs, senior"
  superseded_by: KC06
  reason: KC06 (k-commercial) restated the s34(4) list of persons in positions of authority, including public-sector officers.
- id: X07
  path: jurisdictions/za/privacy-legal/topics/lawful-processing.md
  missing: "| One-message consent rule | s69(2) |"
  superseded_by: KP05
  reason: KP05 (k-privacy) aligned the one-message rule with the s69(2) words "has not previously withheld such consent".
- id: X07
  path: jurisdictions/za/privacy-legal/topics/lawful-processing.md
  missing: "| 4 | If no consent and no exception:"
  superseded_by: KP05
  reason: KP05 (k-privacy) aligned the one-message rule with the s69(2) words "has not previously withheld such consent".
- id: X07
  path: jurisdictions/za/privacy-legal/topics/operator-agreements.md
  missing: "3. **One-message rule:** A responsible"
  superseded_by: KP05
  reason: KP05 (k-privacy) aligned the one-message rule with the s69(2) words "has not previously withheld such consent".
- id: X07
  path: jurisdictions/za/privacy-legal/topics/data-subject-rights.md
  missing: "4. The one-message rule: a responsible"
  superseded_by: KP05
  reason: KP05 (k-privacy) aligned the one-message rule with the s69(2) words "has not previously withheld such consent".
- id: ME02
  path: jurisdictions/za/employment-legal/topics/dismissal.md
  missing: "Severance pay is prescribed for **operational"
  superseded_by: KE03
  reason: KE03 (k-employment) added Insolvency Act s38 terminations to the BCEA s41(2) severance sentence.
- id: ME11
  path: jurisdictions/za/evals/employment-legal/worker-classification/case-01-contractor-control.yaml
  missing: "- \"BCEA s1\" - \"BCEA s200A\""
  superseded_by: KE05
  reason: KE05 (k-employment) replaced the non-existent "BCEA s200A" with LRA s200A / BCEA s83A.
- id: ML01
  path: jurisdictions/za/legal-clinic/topics/clinic-practice-areas.md
  missing: "- Institution of Legal Proceedings Against"
  superseded_by: KF14
  reason: KF14 (k-clinic) corrected when the Act 40 of 2002 notice period runs (from the date the debt became due).
- id: UW07
  path: jurisdictions/za/watchlist.yaml
  missing: "status: \"Commenced 1 July 2026 (Proc 317,"
  superseded_by: KC23
  reason: KC23 (k-commercial) recorded that the FICA s30 cash-conveyance entry has been promoted to fica.yaml, as UW07 asked.
```

5. Bump versions: the nine ZA plugins 1.0.8 → 1.0.9; kazi-legal-za 0.2.4 → 0.2.5. Run `python3 scripts/sync-kazi-knowledge.py`; it re-syncs `contingency-fees`, `fica`, `lpa`, `lpc-rules`, `prescription` and `superior-courts`.
6. Run `bash scripts/test-za-overlays.sh`, `claude plugin validate` (marketplace and each plugin), `python3 scripts/lint-tool-scope.py`, `python3 scripts/sync-kazi-knowledge.py --check`, and the JSON check.

A trial of steps 2-6 in a scratch clone (2026-12-03, every item treated as approved) passed all checks: 103 files changed, integrity `checked=3009 explained=18 failed=0`.
