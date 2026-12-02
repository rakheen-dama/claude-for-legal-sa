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
- [ ] Deadlines and forums: LRA s191, s189A, PAJA s7, prescription ss11/13/15, RAF, asylum, CPA s309B, PAIA s75, Arbitration s33, MCR summary judgment.
- [ ] Wrong or invented rules: POPIA ss17/35(2)/12(1)(d)/107, CPA 1962 s2, copyright s21, ECTA ss43/45, Companies Act ss60/94/164, takeover creep.
- [ ] Changed since July: Small Claims R30 000, prescribed rate, VAT R2.3m, Public Procurement Act invalid, Expropriation, EE litigation, FICA, King V, CPA opt-out, Copyright Bill, DBE fine.
- [ ] `earnings_threshold` pointers resolve to the superseded value. Fix by resolving "open entry" instead of a literal key.
- [ ] Evals that pin wrong law (written-consent/case-02).
- [ ] Re-sync `kazi-legal-za/data` (fica, lpa, lpc-rules, magistrates, prescription, superior-courts, contingency-fees are bundled copies with the same errors).
- [ ] Practitioner sign-off on each HIGH item.

## Phase 2: Evidence-based verification
- [ ] Schema: each section needs `verified_against: {source, locator, quote, date, kind}`; `[Gazette — confirmed]` only with a quote.
- [ ] `scripts/verify-za-quotes.py`: check quotes against a pinned lexifina commit for the allowlisted Acts; report "not covered" elsewhere, never "pass".
- [ ] Event-driven staleness (SARB MPC dates, NMW/threshold season, watchlist `next_check`), not age alone. Watchlist overdue (>90 days) must fail the check.
- [ ] Eval runner: 100+ case files have no runner today.

## Phase 3: Coverage
- [ ] Mediation (r41A + Gauteng directive), s197/s198A-D/s188A LRA, PRECCA s34A, costs scales, Court Online.
- [ ] ai-governance-legal SA overlay.
- [ ] Licensed consolidated source (Laws.Africa) for BCEA/EEA/LRA/Competition/IP/tax.

## Checked by hand this session
Install test and symlink fix; BCEA s41 vs LRA; LRA s191(1)(b), (5); POPIA ss12, 17, 21, 25, 35, 107, 109; PAIA ss75, 77A; PAJA s7; Prescription ss11-13; Companies Act ss45(2A), 60, 94, 164; CPA s16(1). By web search only: Small Claims R30 000, repo 7.25%, [2026] ZACC 37, [2026] ZACC 26, DBE.
Everything else in the audit file is agent-reported.
