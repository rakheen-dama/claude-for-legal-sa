# SA Overlay Status

Status of the South African jurisdiction overlay across all plugins in this fork.

**The overlay is a draft and has not been verified by a South African practitioner.** Treat every statement of law it produces as unverified until a practitioner has checked it.

## Plugin Status

| Plugin | ZA Status | SA Coverage | Cold-Start ZA Fork |
|---|---|---|---|
| `commercial-legal` | Draft, under verification | CPA/VAT/exchange-control/POPIA operator clauses; B-BBEE competition; restraint of trade | Yes |
| `privacy-legal` | Draft, under verification | POPIA/PAIA/Information Regulator; data subject rights; operator agreements; cross-border transfers | Yes |
| `product-legal` | Draft, under verification | CPA/advertising standards; NCA fintech/credit; sector regulatory map (FSCA, SARB, ICASA) | Yes |
| `corporate-legal` | Draft, under verification | Companies Act/CIPC/B-BBEE; fundamental transactions; Takeover Regulation Panel; SA diligence | Yes |
| `employment-legal` | Draft, under verification | LRA/BCEA/EEA; CCMA dismissal procedure; hiring/probation; leave; disciplinary codes | Yes |
| `regulatory-legal` | Draft, under verification | Government Gazette; FSCA/SARB/ICASA/sector regulators; regulatory process; rule-status verification | Yes |
| `litigation-legal` | Draft, under verification | Magistrates'/High Court procedure; prescription; CCMA; SA courts structure; privilege; advocacy | Yes |
| `ip-legal` | Draft, under verification | CIPC trade mark and patent registry; copyright fair dealing; IP enforcement; ownership clauses | Yes |
| `legal-clinic` | Draft, under verification | LPC rules; Legal Aid SA; university law clinic framework; SA court system; SA legal research | Yes |
| `ai-governance-legal` | US defaults | No SA overlay — AI governance frameworks are largely US/EU-based; usable with manual SA calibration | No |
| `law-student` | US defaults | No SA overlay — MBE/bar prep is US-specific; SA LLB students can use Socratic drilling and outlining skills with manual jurisdiction context | No |
| `legal-builder-hub` | US defaults | No SA overlay — skill discovery and trust layer are jurisdiction-neutral; functions as-is | No |
| `kazi-legal-za` | Kazi-tenant-required | SA-native Kazi practice management integration (fee notes, trust reconciliation, FICA, correspondence) — requires a Kazi tenant; bundles copies of seven of the same unverified statute files | N/A |
| `cocounsel-legal` | Vendor–US | Thomson Reuters / Westlaw Deep Research; US research tooling only; not adapted for SA | N/A |

## What Exists and What Does Not

The nine plugins marked **Draft, under verification** each have:

- a jurisdiction-specific router,
- topic overlay files written from SA statutes and procedure,
- a temporally-versioned statute YAML library, and
- a SA cold-start interview fork that writes a ZA practice profile.

The router, topics and statute files are shipped inside each plugin (`jurisdictions/za/` in the plugin root), and the cold-start fork copies an overlay block into the practice profile that tells skills where to find them. When `jurisdiction = ZA` is set in your company profile, skills load the overlay from there. See [ARCHITECTURE.md](ARCHITECTURE.md) for the overlay mechanics.

What does not exist yet: practitioner verification of the content. The validators in `scripts/` check structure (schema, cross-references, links, template wording). They do not check that the law is correct.

**Audit result (November 2026).** The audit compared the best-covered areas with statute text and official sources. Of about 218 statute entries there, about 88 (40%) were wrong, stale, mis-cited or materially incomplete. Separately, 67 rows in the audit's error tables, which also cover topic files, are rated HIGH. The 67 HIGH rows, and 9 changes in the law found since July 2026, were re-verified against quoted sources, approved by a practitioner and corrected on 1 December 2026 (see [project/signoff/](../../project/signoff/)). The 63 rows rated medium were corrected the same way on 2 December 2026. Further changes in the law since July 2026 that the audit did not rate, and the pending-legislation watchlist, were re-verified and approved the same day. Rows rated low are not yet corrected, and entries outside the audited set have not been checked. The full audit is in [project/za-audit-2026-11-30.md](../../project/za-audit-2026-11-30.md).

## What "US defaults" Means

Plugins marked **US defaults** have no ZA overlay. They remain usable — the skills are jurisdiction-neutral enough that a practitioner can direct them with manual context — but they will not automatically substitute SA law for US defaults. Do not rely on jurisdiction-specific guidance from these plugins without reviewing and correcting the output.

## Statute Library

The ~50 YAML files in `statutes/` carry temporally-versioned threshold values (monetary limits, notice periods, rates) drawn from Government Gazette notices. The audit above found errors in these files too. Files may carry a `volatility` field that sets the staleness window; absent `volatility` defaults to `stable` (36-month review window). The staleness check measures age only; it does not test whether a value is correct:

| Volatility | Window | Examples |
|---|---|---|
| `annual` | 12 months | BCEA earnings threshold, national minimum wage, sectoral determination rates |
| `statutory` | 18 months | Values that change only by Act amendment |
| `stable` (default) | 36 months | Original-statute constants unlikely to change |

`last_confirmed` in a statute file records when the file was last edited or checked. It is not proof that the content was verified.

To refresh stale statute values: run `/za-statute-refresh`. To check staleness without refreshing: `python3 scripts/validate-za-statutes.py`.

## How This Stays Current

Statute files carry an optional `next_review` date and `review_trigger`; watchlist items carry `next_check` and `check_trigger`. `python3 scripts/za-due.py` lists what is overdue or due within 30 days. An item is due on the earlier of its scheduled date and its age limit (`last_confirmed` plus the file's volatility window; `last_checked` plus 90 days), so a far-future date cannot hide a stale entry.

The `za-checks` workflow (`.github/workflows/za-checks.yml`) runs:

- on every pull request and push to `main`: a JSON parse of every tracked `.json` file, the tool-scope lint, the Kazi knowledge sync check and `scripts/test-za-overlays.sh`. Overdue reviews are shown but do not fail these runs: they do not use `--strict-due`.
- every Monday at 06:00 UTC, and on manual dispatch: the same checks plus `--strict-due`, which fails if any review date has passed.

A red weekly run usually means a review is overdue, but it can also mean `main` itself is broken (any check fails, not only the due check); read the failing step. To clear an overdue review: run `/za-statute-refresh`, update the value with a sign-off sheet, then set the next `next_review` or `next_check` date. Because pull request runs do not use `--strict-due`, after merging a refresh run `python3 scripts/za-due.py --strict` locally, or dispatch the workflow manually from the Actions tab, to confirm nothing is still overdue.

Alerts: GitHub emails a failed scheduled run to the person who last changed the workflow's `cron` schedule, subject to their notification settings; nobody else is told. GitHub disables scheduled workflows in a public repository after 60 days without repository activity; re-enable it from the Actions tab.

**Replacing approved text.** Check 11 of `test-za-overlays.sh` (`scripts/check-signoff-integrity.py`) fails if text a practitioner approved in `project/signoff/*.yaml` is no longer in the file. Review-date lines in YAML files (`last_checked`, `last_confirmed`, `next_check`, `next_review` and the triggers) are not checked, so a date-only refresh needs no sign-off. A refresh that replaces approved text needs: (1) a new approved item in `project/signoff/<sheet>.yaml` with a unique id, the edits, a source quote and the practitioner's decision; (2) an entry in `project/signoff/superseded.yaml` (`id` of the earlier item, `path`, `missing`, `superseded_by` the new item, `reason`); (3) a re-run of check 11, which must pass.

The paid eval run (`scripts/run-za-evals.sh`) is on demand only and never runs in CI.

## Research Connectors (Deferred)

No live SA research connectors are included in this release. The CourtListener, Trellis, and Descrybe connectors in the upstream plugins are US-only and will not return SA case law.

SA connector requirements are documented in [project/mcp-requirements-za.md](../../project/mcp-requirements-za.md). Priority order:
1. **SAFLII** (saflii.org) — SA case law (Labour Court, LAC, Constitutional Court, CCMA awards)
2. **Department of Employment and Labour** (labour.gov.za) — Government Gazette, threshold updates
3. **CCMA** (ccma.org.za) — arbitration awards
4. **LexisNexis SA / Juta** — commercial annotated statutes (vendor plugin, equivalent to CoCounsel)

The robots.txt files of SAFLII and LawLibrary signal that AI use is not permitted, so a connector to either needs the operator's permission or a licence (for example from Laws.Africa) first.

Until these connectors are available, statute values come from the YAML library and citations are tagged `[model knowledge — verify]`. Connect the research tool manually (paste a judgment, link a Gazette notice) and Claude will tag the source appropriately.
