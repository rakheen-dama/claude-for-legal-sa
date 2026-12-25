# SA overlay: make it reachable, make it right, keep it right

Status: Phase 0 done on branch `fix/za-overlay-delivery` except the open items below; PR not yet opened. Phases 1-3 PROPOSED 2026-11-30, awaiting sign-off. Evidence: `project/za-audit-2026-11-30.md`.

## Phase 0: Delivery and honesty (about a day)
- [x] Two nested relative links in each of the 9 ZA plugins: `<plugin>/jurisdictions/za/statutes` and `<plugin>/jurisdictions/za/<plugin>`, each to the matching folder in the repo-root `jurisdictions/za/` (tested from a local marketplace: the installer copies the targets into the cache).
- [ ] Check a Windows clone and a remote install from the GitHub marketplace (both untested).
- [x] Replace the `${CLAUDE_PLUGIN_ROOT}/../../../jurisdictions` and bare `jurisdictions/za` paths in 9 cold-start skills with `${CLAUDE_PLUGIN_ROOT}/jurisdictions/za`. The written practice profile carries an overlay block that resolves paths from the installed plugin root.
- [x] Smoke test in `test-za-overlays.sh`: install into a temporary CLAUDE_CONFIG_DIR, assert router, topics and statutes resolve.
- [x] Route unrouted topics: investigation-privilege, content-and-minors, fintech-and-credit.
- [x] Downgrade "Ready" to "Draft, under verification" in `jurisdictions/za/README.md`, README and QUICKSTART until Phase 1 closes.
- [x] Merge upstream/main (1 commit, 0 conflicts) and PR #13.
- [x] Bump the 9 ZA plugins and law-student to 1.0.3 so existing installs get the overlay; the delivery validator checks the bump.
- [ ] Open the PR.

## Phase 1: Correct the law (67 HIGH error rows first)

- [x] Batch 1: deadlines and forums (26 items), signed off and applied 2026-12-01.
- [x] Batch 2: wrong or invented rules (21 items), signed off and applied 2026-12-01.
- [x] Batch 3: privacy, e-commerce, IP, product (29 items), signed off and applied 2026-12-01.
- [x] `earnings_threshold` pointers, written-consent eval, Kazi mirrors re-synced.
- [x] Batch 4: consistency follow-ups (18 items), signed off and applied 2026-12-02.
- [x] Unrated changes and watchlist (63 items), signed off and applied 2026-12-02 (`project/signoff/unrated-sheet.md`).
- [x] 63 MED rows, signed off and applied 2026-12-02 (`project/signoff/med-sheet.md`).
- [x] LOW rows and the knock-on notes in the sign-off sheets: K batch (branch `fix/za-low-rows`).
  - [x] Triage 2026-12-03: 527 knock-on notes checked against main a999861; 79 still outstanding, about 46 coverage gaps deferred (`project/signoff/k-register.md`).
  - [x] Register: 89 K items (8 LOW audit rows, 79 knock-ons, the termination-review eval note, the 72-hour evals).
  - [x] Six preparation agents (KE, KC, KL, KF, KP, KI) re-verified from primary text and wrote `project/signoff/k-*.yaml`; the lead added KW01 (watchlist). 76 items: 68 confirmed, 7 partly, 1 rejected.
  - [x] `check.py` renders `project/signoff/k-sheet.md`; full trial apply passed all checks; Fable second opinion on 14 items: no disagreement (two additions adopted in KE04 and KW01). Apply steps: `project/signoff/k-apply-notes.md`.
  - [x] Practitioner approved all 76 items 2026-12-03; applied mechanically (104 files), nine superseded.yaml entries, ZA plugins 1.0.9, kazi-legal-za 0.2.5, Kazi mirror re-synced; all checks pass (PR 22).

## Phase 2: Evidence-based verification
- [ ] Schema: each section needs `verified_against: {source, locator, quote, date, kind}`; `[Gazette — confirmed]` only with a quote.
- [ ] `scripts/verify-za-quotes.py`: check quotes against a pinned lexifina commit for the allowlisted Acts; report "not covered" elsewhere, never "pass".
- [x] Event-driven staleness (SARB MPC dates, NMW/threshold season, watchlist `next_check`), not age alone: `next_review`/`next_check` plus `scripts/za-due.py` (due on the earlier of the scheduled date and the age limit). Overdue fails only the weekly/manual `--strict-due` run of `za-checks`; PR and push runs only report it.
- [x] Eval runner: `scripts/run-za-evals.sh` on `claude plugin eval` (paid, on demand only).
- [x] (K batch, KE01) Fix the `employment-legal/termination-review` case-01 note through sign-off: it ties notice and severance to the BCEA earnings threshold; BCEA ss37 and 41 do not depend on it.
- [x] Paid smoke re-run (2026-12-03, $2.73): 3 FAIL on `substance`. Re-judged with reasons: employment answer omits the LRA s188 cite; litigation answer likely failed on recent law the judge does not know (Act 40 "debt", 10.50% rate; both sourced overlay entries); privacy case expectations were wrong (fixed, EV01). Runner now writes `<plugin>.reasons.md` for failed cases.
- [x] EV02 (approved and applied 2026-12-03): privacy template cited POPIA s55(1) for the head being the IO; now POPIA s1 with PAIA s1 ("head"). privacy-legal 1.0.10.
- [ ] Wider eval run, plugin by plugin, each with approval.
- [x] `check-signoff-integrity.py` matched pieces against the whole file: a piece whose text also occurs elsewhere in the same file could be deleted at its approved place unnoticed. Now each edit's pieces must appear in approved order, so a duplicated piece is pinned between its neighbours (unit test `scripts/test-check-signoff-integrity.py`, run in check 11). Remaining gap: an edit's first and last piece are pinned on one side only.

## Phase 3: Coverage
- [ ] Mediation (r41A + Gauteng directive), s197/s198A-D/s188A LRA, PRECCA s34A, costs scales, Court Online.
- [ ] ai-governance-legal SA overlay.
- [ ] Licensed consolidated source (Laws.Africa) for BCEA/EEA/LRA/Competition/IP/tax.

## Checked by hand this session
Install test and symlink fix; BCEA s41 vs LRA; LRA s191(1)(b), (5); POPIA ss12, 17, 21, 25, 35, 107, 109; PAIA ss75, 77A; PAJA s7; Prescription ss11-13; Companies Act ss45(2A), 60, 94, 164; CPA s16(1). By web search only: Small Claims R30 000, repo 7.25%, [2026] ZACC 37, [2026] ZACC 26, DBE.
Everything else in the audit file is agent-reported.

## Session 2026-12-25 (PRs 25-32)
- [x] Overdue watchlist items; plugin sync with Kazi; court rules; *Mosima*; NCA s129; NCA interest caps. Each legal change approved by the practitioner first.
- [x] Source library built in its own repo and tested from here (see `tasks/HANDOVER.md`).
- [ ] Open items: see "Open items" in `tasks/HANDOVER.md`.
- Lesson: check a surprising test result before reporting it. A 100% failure rate on 25 December was a fault in the test, not in the tool.
- Lesson: a YAML load and dump drops comments. Keep header notes when a sheet is rewritten by script.
