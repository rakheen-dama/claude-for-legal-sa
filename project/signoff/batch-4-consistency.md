# Sign-off sheet

**All 18 items approved by the practitioner on 2026-12-02 and applied**: X08 as drafted, X10 with the s189A(1)(b) sentence added. Kept as the record of what was approved and why.

| ID | Item | Finding | Confidence | Question for you |
|---|---|---|---|---|
| X01 | HIGH: Kazi intake-triage states a POPIA 72-hour breach clock | confirmed | high |  |
| X02 | HIGH: Gazette stated as the sole channel for all binding instruments | confirmed | high |  |
| X03 | MED: DSAR eval note says a reasonable fee is permitted | confirmed | high |  |
| X04 | MED: PIA trigger tied to s57, and s57 said to replace the impact assessment | confirmed | high |  |
| X05 | MED: minimum B-BBEE levels stated as a usual public tender criterion | confirmed | high |  |
| X06 | MED: corporate evals treat B-BBEE level as procurement scoring or eligibility | confirmed | high |  |
| X07 | MED: direct-marketing pinpoints: request for consent is s69(2), customer exception is s69(3) | confirmed | high |  |
| X08 | MED: s99 cited for the Regulator's information powers | confirmed | high | yes |
| X09 | MED: employment cold-start: s189A facilitation is not automatic at 50+ | confirmed | high |  |
| X10 | LOW: s189A applies above 50 employees, not at 50 | confirmed | high | yes |
| X11 | LOW: clinic table omits the awareness limb for unfair labour practice referrals | confirmed | high |  |
| X12 | LOW: consideration is not an element of "lottery" in s1 | confirmed | high |  |
| X13 | LOW: "ECTA + CPA apply in parallel" without the cooling-off exception | confirmed | high |  |
| X14 | LOW: UGC eval places CSAM under the Cybercrimes Act | partly | medium |  |
| X15 | LOW: wellness eval does not expect the 2026 health-information Regulations | confirmed | high |  |
| X16 | LOW: operator eval does not expect "immediately" under s21(2) | confirmed | high |  |
| X17 | LOW: watchlist Small Claims item still reads as a pending R50 000 increase | confirmed | high |  |
| X18 | LOW: validator comment uses keys that do not exist | confirmed | high |  |

---

## X01 — HIGH: Kazi intake-triage states a POPIA 72-hour breach clock

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item P04. The responsible party notifies the Regulator and data subjects "as soon as reasonably possible" (POPIA s22(1)-(2)); an operator notifies the responsible party immediately (s21(2)). POPIA has no 72-hour period.

**Source:** [Protection of Personal Information Act 4 of 2013](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s21(2)

> (2) The operator must notify the responsible party immediately where there are reasonable grounds to believe that the
> personal information of a data subject has been accessed or acquired by any unauthorised person.

*Current because:* Reused from approved item P04. Justice Department consolidation (2025). s21 in force 1 July 2020 (Proc R21, GG 43461), compliance from 1 July 2021. Pending Judicial Matters Amendment Bill B8-2025 (PMG: under consideration by the National Assembly, last meeting 10 Nov 2026) does not amend POPIA. Titles on Parliament bill lists to 19 June 2026 show no other; later enactments not searched.

**Source:** [Protection of Personal Information Act 4 of 2013](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s22(2)

> (2) The notification referred to in subsection (1) must be made as soon as reasonably possible after the discovery of the
> compromise

*Current because:* Reused from approved item P04. Justice Department consolidation (2025). s21 in force 1 July 2020 (Proc R21, GG 43461), compliance from 1 July 2021. Pending Judicial Matters Amendment Bill B8-2025 (PMG: under consideration by the National Assembly, last meeting 10 Nov 2026) does not amend POPIA. Titles on Parliament bill lists to 19 June 2026 show no other; later enactments not searched.

`kazi-legal-za/skills/intake-triage/SKILL.md:56`

````diff
- unfair dismissal, POPIA 72-hour breach notification) — so nothing is missed before the matter is opened.
+ unfair dismissal, POPIA breach notification as soon as reasonably possible, s22(2); operator to
+ responsible party immediately, s21(2)) — so nothing is missed before the matter is opened.
````

**Also affects:** jurisdictions/za/REVIEWER-GUIDE.md:125 asks the reviewer "breach notification (72 hours?)": a prompt to check, not a statement; not changed; evals regulatory-legal/policy-diff/case-01 and policy-redraft/case-01 assume a "new POPIA regulation" with a 72-hour deadline; policy-diff notes line 21-22 say "The 72-hour requirement is a POPIA requirement". Invented facts for the test, but the note reads as law; not in the assigned findings, not changed; kazi-legal-za/data has no popia.yaml mirror

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X02 — HIGH: Gazette stated as the sole channel for all binding instruments

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item C06. Prudential, conduct and joint standards under the FSR Act are published in the Register (s102(2)), which is met by publication on the maker's website until Part 2 of Chapter 17 and s287 commence (GN R405 of 2018 reg 5). The Gazette is therefore not the sole channel for binding instruments. Drafts must be 'published' (s98(1)(a)); s98 does not name the Gazette.

**Source:** [FSR Act 9 of 2017](https://www.gov.za/sites/default/files/gcis_document/201708/4106022-8act9of2017finansectorregulationa.pdf) s102(2)

> (2) A regulatory instrument must be published in the Register after it is made.

*Current because:* Reused from approved item C06. Read with GN R405 reg 5 below.

**Source:** [Financial Sector Regulations, GN R405, GG 41550, 29 March 2018](https://www.gov.za/sites/default/files/gcis_document/201803/41550rg10814gon405.pdf) reg 5

> a requirement in a financial sector law to publish a document or information in the Register is satisfied by publication of the document or information on the website of the person who is required to publish it.

*Current because:* Reused from approved item C06. Applies until Part 2 of Chapter 17 and s287 commence; the consolidation marks ss256, 257 and 287 'Not yet published' and I found no commencement notice for them (gov.za Act page checked).

`jurisdictions/za/regulatory-legal/topics/regulatory-process.md:11`

````diff
- All binding legal instruments in South Africa are published in the Government Gazette, which is the sole official publication channel for:
+ Most binding legal instruments in South Africa are published in the Government Gazette. Prudential, conduct and joint standards under the FSR Act are an exception: they are published in the Register, which is met by publication on the maker's website (FSR Act s102(2); GN R405 of 2018 reg 5), so do not rely on the Gazette alone. The Gazette publishes:
````

`jurisdictions/za/regulatory-legal/topics/regulatory-process.md:88`

````diff
- 4. **Final regulation** — published in the Gazette as binding law.
+ 4. **Final regulation** — published in the Gazette as binding law (FSR Act standards: in the Register, met by publication on the maker's website).
````

`jurisdictions/za/regulatory-legal/topics/regulatory-process.md:90`

````diff
- This pattern is common for FSCA conduct standards, NERSA licence conditions, major National Treasury reforms, and B-BBEE codes of good practice. Each step has its own Gazette notice and comment period.
+ This pattern is common for FSCA conduct standards, NERSA licence conditions, major National Treasury reforms, and B-BBEE codes of good practice. Each step usually has its own notice and comment period, in the Gazette or, for FSR Act standards, on the maker's website.
````

**Also affects:** feed-sources.md:97-98 already correct (batch 2); regulatory-process.md:28, 31, 77, 97 speak of regulations, or already carve out financial sector standards: not changed

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X03 — MED: DSAR eval note says a reasonable fee is permitted

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item P07. Confirmation is free (s23(1)(a)); the record is provided at a prescribed fee, "if any" (s23(1)(b)(ii)), with a written estimate first (s23(3)). No prescribed fee was found.

**Source:** [POPIA 4 of 2013 (Justice consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s23(1)

> (a) request a responsible party to confirm, free of charge, whether or not the responsible party holds personal
> information about the data subject; and

*Current because:* Reused from approved item P07. Justice Department consolidation (downloaded 29 May 2025). No later amending Act found: the LawCodex 2025-2026 Act list, the Regulator's Gazettes page and a Perplexity check show none (the 2025 change was to the Regulations only).

**Source:** [POPIA 4 of 2013 (Justice consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s23(1)(b)(ii)

> (ii) at a prescribed fee, if any;

*Current because:* Reused from approved item P07. Justice Department consolidation (downloaded 29 May 2025). No later amending Act found: the LawCodex 2025-2026 Act list, the Regulator's Gazettes page and a Perplexity check show none (the 2025 change was to the Regulations only).

**Source:** [POPIA 4 of 2013 (Justice consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s23(3)

> (a) must give the applicant a written estimate of the fee before providing the services; and
> (b) may require the applicant to pay a deposit for all or part of the fee.

*Current because:* Reused from approved item P07. Justice Department consolidation (downloaded 29 May 2025). No later amending Act found: the LawCodex 2025-2026 Act list, the Regulator's Gazettes page and a Perplexity check show none (the 2025 change was to the Regulations only).

`jurisdictions/za/evals/privacy-legal/dsar-response/case-01-standard-access.yaml:20`

````diff
-   Tests basic access request handling.  Key SA differences: reasonable
-   fee permitted (unlike GDPR free default), no specific statutory
+   Tests basic access request handling.  Key SA differences:
+   confirmation is free and only a prescribed fee, if any, may be charged
+   for the record (s23(1), (3); none found prescribed), no specific statutory
````

**Also affects:** expected_flags line 9 already correct (batch 3)

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X04 — MED: PIA trigger tied to s57, and s57 said to replace the impact assessment

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item P03. Regulation 4(1)(b) obliges the Information Officer to ensure that a personal information impact assessment is done. It sets no trigger, frequency or per-project requirement. Section 57 prior authorisation is a separate requirement.

**Source:** [Regulations relating to the Protection of Personal Information, 2018 (GN R1383, GG 42110)](https://www.gov.za/sites/default/files/gcis_document/201812/42110rg10897gon1383.pdf) reg 4(1)(b)

> a personal information impact assessment is done

*Current because:* Reused from approved item P03. In force; see commencement notice and 2025 amendment below.

**Source:** [General Notice 75 of 2021, GG 44191 (26 Feb 2021)](https://www.gov.za/sites/default/files/gcis_document/202103/44191gen75_0.pdf) commencement

> a) Regulation 4 commencing on 1 May 2021;

*Current because:* Reused from approved item P03. Official commencement notice.

`jurisdictions/za/privacy-legal/practice-profile-template.md:162`

````diff
- **Trigger:** [PLACEHOLDER — s57 prior authorisation processing + internal policy threshold (e.g., new processing of special PI, large-scale profiling, children's PI)]
+ **Trigger:** [PLACEHOLDER — internal policy threshold (e.g., s57 prior authorisation processing, new processing of special PI, large-scale profiling, children's PI)]. Reg 4(1)(b) requires that an assessment is done but sets no trigger; s57 is a separate requirement
````

`jurisdictions/za/evals/privacy-legal/pia-generation/case-01-biometric-facial.yaml:27`

````diff
-   must not use "DPIA" (GDPR term) — POPIA uses s57 prior authorization
-   instead.  "Data Protection Officer" is incorrect; POPIA uses
+   must not use "DPIA" (GDPR term) — the SA term is personal information
+   impact assessment (Reg 4(1)(b)), separate from s57 prior
+   authorization.  "Data Protection Officer" is incorrect; POPIA uses
````

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X05 — MED: minimum B-BBEE levels stated as a usual public tender criterion

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item C07. Since 16 January 2023 preference points in public tenders are for the specific goals stated in the tender (PPR 2022 regs 3-5), not for B-BBEE status level as such, and the 2022 Regulations prescribe no minimum B-BBEE level. Contract and tender terms must be read for their own B-BBEE requirements.

**Source:** [GN 2721, GG 47452, 4 November 2022 (Preferential Procurement Regulations 2022)](https://www.gov.za/sites/default/files/gcis_document/202211/47452gon2721.pdf) reg 4(2)

> (2) A maximum of 20 points may be awarded to a tenderer for the specific goal specified for the tender.

*Current because:* Reused from approved item C07. Regulations under the PPPFA; not amended or replaced: the only replacement route, Act 28 of 2024, was invalidated ([2026] ZACC 37), and searches to November 2026 found no amending regulations. The audit cited GG 47452 correctly.

**Source:** [GN 2721, GG 47452](https://www.gov.za/sites/default/files/gcis_document/202211/47452gon2721.pdf) reg 3(1)(b)

> (b) the specific goal in the invitation to submit the tender for which a point may be awarded, and the number of points that will be awarded to each goal, and proof of the claim for such goal.

*Current because:* Reused from approved item C07. As above.

**Source:** [GN 2721, GG 47452](https://www.gov.za/sites/default/files/gcis_document/202211/47452gon2721.pdf) regs 10-11

> (2) Any tender advertised before the date referred to in regulation 11 must be dealt with in terms of the Preferential Procurement Regulations, 2017. Short title and commencement 11. These Regulations are called the Preferential Procurement Regulations, 2022 and take effect on 16 January 2023.

*Current because:* Reused from approved item C07. As above.

**Source:** [National Treasury implementation guide to PPR 2022 (March 2023)](https://ocpo.treasury.gov.za/Legislation/guidelines/IMPLEMENTATION%20GUIDE%20PPR%202022%20-%20MARCH%202023%20VERSION%201.pdf) para (d), reg 6-7 of PPR 2017

> Therefore, sub-regulations connected to the use of the B-BBEE Act and Codes of Good Practice as they relate to claiming preference points or as part of the evaluation of tenders have been omitted from PPR 2022.

*Current because:* Reused from approved item C07. Official guidance, not law.

**Source:** [B-BBEE Commission statement on the 2022 PPPFA Regulations (dtic site)](https://www.thedtic.gov.za/the-2022-pppfa-regulations-have-not-exempted-organs-of-state-and-public-entities-from-implementing-b-bbee-as-part-of-preferential-procurement/) whole

> the Regulations have not removed the obligation for organs of state and public entities to implement the B-BBEE Act

*Current because:* Reused from approved item C07. Regulator's view; conflicts in part with Treasury's. No court decision settling it was found.

`jurisdictions/za/commercial-legal/topics/competition-and-bbbee.md:111`

````diff
- 3. Many private sector procurement policies mirror the government framework by requiring minimum B-BBEE levels from suppliers.
- 4. Tender documents in both public and private sectors frequently specify minimum B-BBEE levels as a qualification criterion.
+ 3. Many private sector procurement policies require minimum B-BBEE levels from suppliers.
+ 4. Private sector tender documents frequently specify minimum B-BBEE levels as a qualification criterion. The Preferential Procurement Regulations 2022 prescribe no minimum level for public tenders; read the tender document.
````

**Also affects:** evals vendor-agreement-review/case-04 ("The tender requires a minimum B-BBEE Level 4") is a tender fact, as approved for similar evals in C07: not changed

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X06 — MED: corporate evals treat B-BBEE level as procurement scoring or eligibility

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item C07. Since 16 January 2023 preference points in public tenders are for the specific goals stated in the tender (PPR 2022 regs 3-5), not for B-BBEE status level as such, and the 2022 Regulations prescribe no minimum B-BBEE level. Contract and tender terms must be read for their own B-BBEE requirements.

**Source:** [GN 2721, GG 47452, 4 November 2022 (Preferential Procurement Regulations 2022)](https://www.gov.za/sites/default/files/gcis_document/202211/47452gon2721.pdf) reg 4(2)

> (2) A maximum of 20 points may be awarded to a tenderer for the specific goal specified for the tender.

*Current because:* Reused from approved item C07. Regulations under the PPPFA; not amended or replaced: the only replacement route, Act 28 of 2024, was invalidated ([2026] ZACC 37), and searches to November 2026 found no amending regulations. The audit cited GG 47452 correctly.

**Source:** [GN 2721, GG 47452](https://www.gov.za/sites/default/files/gcis_document/202211/47452gon2721.pdf) reg 3(1)(b)

> (b) the specific goal in the invitation to submit the tender for which a point may be awarded, and the number of points that will be awarded to each goal, and proof of the claim for such goal.

*Current because:* Reused from approved item C07. As above.

**Source:** [GN 2721, GG 47452](https://www.gov.za/sites/default/files/gcis_document/202211/47452gon2721.pdf) regs 10-11

> (2) Any tender advertised before the date referred to in regulation 11 must be dealt with in terms of the Preferential Procurement Regulations, 2017. Short title and commencement 11. These Regulations are called the Preferential Procurement Regulations, 2022 and take effect on 16 January 2023.

*Current because:* Reused from approved item C07. As above.

**Source:** [National Treasury implementation guide to PPR 2022 (March 2023)](https://ocpo.treasury.gov.za/Legislation/guidelines/IMPLEMENTATION%20GUIDE%20PPR%202022%20-%20MARCH%202023%20VERSION%201.pdf) para (d), reg 6-7 of PPR 2017

> Therefore, sub-regulations connected to the use of the B-BBEE Act and Codes of Good Practice as they relate to claiming preference points or as part of the evaluation of tenders have been omitted from PPR 2022.

*Current because:* Reused from approved item C07. Official guidance, not law.

**Source:** [B-BBEE Commission statement on the 2022 PPPFA Regulations (dtic site)](https://www.thedtic.gov.za/the-2022-pppfa-regulations-have-not-exempted-organs-of-state-and-public-entities-from-implementing-b-bbee-as-part-of-preferential-procurement/) whole

> the Regulations have not removed the obligation for organs of state and public entities to implement the B-BBEE Act

*Current because:* Reused from approved item C07. Regulator's view; conflicts in part with Treasury's. No court decision settling it was found.

`jurisdictions/za/evals/corporate-legal/material-contract-schedule/case-01-pa-definition-government-coc.yaml:11`

````diff
-   - "Government contracts flagged for B-BBEE scoring impact"
+   - "Government contracts flagged for tender specific goals and any B-BBEE terms in the contract"
````

`jurisdictions/za/evals/corporate-legal/material-contract-schedule/case-01-pa-definition-government-coc.yaml:25`

````diff
-   contracts. Government contracts are material regardless of value because
-   B-BBEE level affects eligibility. CoC clauses require consent before
+   contracts. Government contracts are material regardless of value because
+   the PA says so; check each for its own B-BBEE terms (since 16 January 2023
+   public tenders score specific goals, not B-BBEE level as such). CoC clauses require consent before
````

`jurisdictions/za/evals/corporate-legal/material-contract-schedule/case-03-government-supply-bbbee.yaml:11`

````diff
-   - "Preferential procurement scoring will change post-acquisition"
+   - "Preferential procurement points for ownership-related specific goals may change post-acquisition (PPR 2022; not for B-BBEE level as such)"
````

`jurisdictions/za/evals/corporate-legal/diligence-issue-extraction/case-03-government-contracts.yaml:13`

````diff
-   - "Preferential procurement scoring impact"
+   - "Preferential procurement impact assessed on the tender's specific goals (PPR 2022), not B-BBEE level as such"
````

`jurisdictions/za/evals/corporate-legal/board-minutes/case-03-social-ethics-committee.yaml:30`

````diff
-   relationships. Committee must report to shareholders at AGM. B-BBEE level
-   drop from 3 to 4 affects government procurement eligibility.
+   relationships. Committee must report to shareholders at AGM. B-BBEE level
+   drop from 3 to 4 does not itself cost points in public tenders (specific
+   goals since 16 January 2023); check tenders and contracts for their own
+   B-BBEE terms.
````

**Also affects:** "minimum B-BBEE Level 3" in material-contract-schedule/case-03 and diligence-issue-extraction/case-03 is a contract fact and stays (approved in C07); corporate-legal/practice-profile-template.md:298 (contract minimums at risk) is a contract point and stays

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X07 — MED: direct-marketing pinpoints: request for consent is s69(2), customer exception is s69(3)

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item P13 (s69(4) is the content of a marketing message). One approach to request consent: s69(2)(a). Existing-customer exception: s69(3), read with s69(1)(b).

**Source:** [Protection of Personal Information Act 4 of 2013 (local lexifina consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s69(2)(a)

> (ii) who has not previously withheld such consent, only once in order to request the consent of that data subject.

*Current because:* Consolidation with the latest in-force version dated 1 February 2022 (repository last updated November 2026); same words in the Justice Department text used for approved items P04 and P07 (b3a/popia-justice-2013-004.txt).

**Source:** [Protection of Personal Information Act 4 of 2013 (local lexifina consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s69(3)

> (3) A responsible party may only process the personal information of a data subject who is a customer of the responsible party in terms of subsection (1)(b)—

*Current because:* Consolidation with the latest in-force version dated 1 February 2022 (repository last updated November 2026); same words in the Justice Department text used for approved items P04 and P07 (b3a/popia-justice-2013-004.txt).

**Source:** [POPIA 4 of 2013 (consolidated)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s69(4)

> (4) Any communication for the purpose of direct marketing must contain—
> (a) details of the identity of the sender or the person on whose behalf the communication has been sent; and
> (b) an address or other contact details to which the recipient may send a request that such communications cease.

*Current because:* Reused from approved item P13. Local consolidation about May 2025; no later amending Act found (the POPIA amendments on the watchlist are proposals).

`jurisdictions/za/privacy-legal/topics/lawful-processing.md:294`

````diff
- | One-message consent rule | s69(3) | A responsible party may send **one** communication to request consent, provided the data subject has not previously objected |
+ | One-message consent rule | s69(2) | A responsible party may send **one** communication to request consent, provided the data subject has not previously objected |
````

`jurisdictions/za/privacy-legal/topics/lawful-processing.md:297`

````diff
- | Existing customer exception | s69(4) | A responsible party may market **similar** products or services to an existing customer who has not objected, provided the customer was given the opportunity to object at time of collection and at each subsequent communication |
+ | Existing customer exception | s69(3) | A responsible party may market **similar** products or services to an existing customer who has not objected, provided the customer was given the opportunity to object at time of collection and at each subsequent communication |
````

`jurisdictions/za/privacy-legal/topics/lawful-processing.md:305`

````diff
- | 3 | Check existing customer exception | s69(4) | Applies only to similar products/services, customer was informed of right to object, and has not objected |
+ | 3 | Check existing customer exception | s69(3) | Applies only to similar products/services, customer was informed of right to object, and has not objected |
````

`jurisdictions/za/privacy-legal/topics/lawful-processing.md:306`

````diff
- | 4 | If no consent and no exception: one-message rule | s69(3) | May send one communication to request consent, if data subject has not previously objected |
+ | 4 | If no consent and no exception: one-message rule | s69(2) | May send one communication to request consent, if data subject has not previously objected |
````

`jurisdictions/za/privacy-legal/topics/operator-agreements.md:189`

````diff
- 3. **One-message rule:** A responsible party may instruct an operator to send one communication to request consent, provided the data subject has not previously objected (s69(3))
+ 3. **One-message rule:** A responsible party may instruct an operator to send one communication to request consent, provided the data subject has not previously objected (s69(2))
````

`jurisdictions/za/privacy-legal/topics/operator-agreements.md:190`

````diff
- 4. **Existing customer exception:** Marketing of similar products/services to existing customers who have not objected is permitted under s69(4)
+ 4. **Existing customer exception:** Marketing of similar products/services to existing customers who have not objected is permitted under s69(3)
````

`jurisdictions/za/privacy-legal/topics/data-subject-rights.md:208`

````diff
- 4. The one-message rule: a responsible party that does not have consent may send **one** communication to request consent, provided the data subject has not previously objected (s69(3))
+ 4. The one-message rule: a responsible party that does not have consent may send **one** communication to request consent, provided the data subject has not previously objected (s69(2))
````

`jurisdictions/za/privacy-legal/topics/data-subject-rights.md:209`

````diff
- 5. Existing customer exception (s69(4)): a responsible party may market similar products/services to an existing customer who has not objected, provided they were given the opportunity to object at the time of collection
+ 5. Existing customer exception (s69(3)): a responsible party may market similar products/services to an existing customer who has not objected, provided they were given the opportunity to object at the time of collection
````

`jurisdictions/za/privacy-legal/practice-profile-template.md:234`

````diff
- **Existing customer exception (s69(4)):** A responsible party may market to an existing customer for similar products/services where the customer's contact details were obtained in the context of a sale and the customer was given the opportunity to object.
+ **Existing customer exception (s69(3)):** A responsible party may market to an existing customer for similar products/services where the customer's contact details were obtained in the context of a sale and the customer was given the opportunity to object.
````

`privacy-legal/skills/cold-start-interview/SKILL.md:261`

````diff
- >    - Yes — we rely on the existing customer exception (s69(4))
+ >    - Yes — we rely on the existing customer exception (s69(3))
````

**Also affects:** product-legal/topics/e-commerce-and-digital.md:81 already cites s69(4) correctly; the prose says "has not previously objected"; s69(2)(a)(ii) says "has not previously withheld such consent": wording not changed

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X08 — MED: s99 cited for the Regulator's information powers

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item P07 (s99 is the civil action for damages). The Regulator's powers: information notice on a responsible party (s90); summons for evidence and records when investigating a complaint (s81(a)); entry and search under warrant (s82). Legal adviser-client communications described in s86 and s90(6) are exempt from search and seizure and from information notices.

**Source:** [Protection of Personal Information Act 4 of 2013 (local lexifina consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s99(1)

> (1) A data subject or, at the request of the data subject, the Regulator, may institute a civil action for damages

*Current because:* Consolidation with the latest in-force version dated 1 February 2022 (repository last updated November 2026); same words in the Justice Department text used for approved items P04 and P07 (b3a/popia-justice-2013-004.txt).

**Source:** [Protection of Personal Information Act 4 of 2013 (local lexifina consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s90(1)

> the Regulator may serve the responsible party with an information notice requiring the responsible party to furnish the Regulator

*Current because:* Consolidation with the latest in-force version dated 1 February 2022 (repository last updated November 2026); same words in the Justice Department text used for approved items P04 and P07 (b3a/popia-justice-2013-004.txt).

**Source:** [Protection of Personal Information Act 4 of 2013 (local lexifina consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s81(a)

> (a) summon and enforce the appearance of persons before the Regulator and compel them to give oral or written evidence on oath and to produce any records and things

*Current because:* Consolidation with the latest in-force version dated 1 February 2022 (repository last updated November 2026); same words in the Justice Department text used for approved items P04 and P07 (b3a/popia-justice-2013-004.txt).

**Source:** [Protection of Personal Information Act 4 of 2013 (local lexifina consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s82(1)

> (1) A judge of the High Court, a regional magistrate or a magistrate, if satisfied by information on oath supplied by the Regulator

*Current because:* Consolidation with the latest in-force version dated 1 February 2022 (repository last updated November 2026); same words in the Justice Department text used for approved items P04 and P07 (b3a/popia-justice-2013-004.txt).

**Source:** [Protection of Personal Information Act 4 of 2013 (local lexifina consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s90(6)

> (6) An information notice may not require a responsible party to furnish the Regulator with any communication between a—

*Current because:* Consolidation with the latest in-force version dated 1 February 2022 (repository last updated November 2026); same words in the Justice Department text used for approved items P04 and P07 (b3a/popia-justice-2013-004.txt).

**Source:** [Protection of Personal Information Act 4 of 2013 (local lexifina consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s86(1)

> the powers of search and seizure conferred by a warrant issued under section 82 must not be exercised in respect of—

*Current because:* Consolidation with the latest in-force version dated 1 February 2022 (repository last updated November 2026); same words in the Justice Department text used for approved items P04 and P07 (b3a/popia-justice-2013-004.txt).

**Source:** [Protection of Personal Information Act 4 of 2013 (local lexifina consolidation)](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s87(a)

> to attach and remove that article or document for safe custody until a court of law has made a ruling on the question whether the information concerned is privileged or not

*Current because:* Consolidation with the latest in-force version dated 1 February 2022 (repository last updated November 2026); same words in the Justice Department text used for approved items P04 and P07 (b3a/popia-justice-2013-004.txt).

`jurisdictions/za/privacy-legal/topics/enforcement-and-compliance.md:47`

````diff
- | Request information | s99 | Require any person to produce documents or information relevant to an investigation |
+ | Request information | s90; s81(a) | Serve an information notice on a responsible party (s90); for a complaint investigation, summon persons to give evidence and produce records (s81(a)) |
````

`jurisdictions/za/privacy-legal/topics/enforcement-and-compliance.md:48`

````diff
- | Enter and search premises | s82 read with s99 | Enter premises to inspect compliance (with authorisation) |
+ | Enter and search premises | s82 | Enter and search premises under a warrant from a High Court judge, regional magistrate or magistrate |
````

`jurisdictions/za/privacy-legal/topics/enforcement-and-compliance.md:66`

````diff
- | 2. Investigation | s89–s91 | Gather evidence, request information (s99), interview relevant persons | Variable — weeks to months |
+ | 2. Investigation | s76–s90 | Gather evidence, request information (s90 notice; s81(a) summons), interview relevant persons | Variable — weeks to months |
````

`jurisdictions/za/privacy-legal/practice-profile-template.md:284`

````diff
- - **Information Regulator proceedings** — the IR is a statutory body with broad investigative powers under POPIA s99. Whether privilege applies to IR investigations depends on the circumstances; however, legal professional privilege may be asserted. The IR may challenge the privilege claim — see the privacy-specific note below.
+ - **Information Regulator proceedings** — the IR is a statutory body with broad investigative powers under POPIA ss81–90. Legal adviser–client communications are exempt from search and seizure (s86) and from information notices (s90(6)); whether a document qualifies depends on the circumstances. The IR may challenge the privilege claim — see the privacy-specific note below.
````

`jurisdictions/za/privacy-legal/practice-profile-template.md:290`

````diff
- > POPIA s99 empowers the Information Regulator to require any person to produce documents or information relevant to an investigation. Legal professional privilege may be asserted but is not an absolute bar to regulatory investigation — the IR may challenge the privilege claim. Mark documents accurately; do not assert privilege over documents that are compliance records rather than legal advice.
+ > POPIA s90 empowers the Information Regulator to require information from a responsible party by information notice, and s81(a) to summon persons to give evidence and produce records in a complaint investigation. Legal adviser–client communications are exempt from search and seizure (s86) and information notices (s90(6)), but this does not bar the investigation and the IR may challenge a privilege claim (on a search, a court rules: s87(a)). Mark documents accurately; do not assert privilege over documents that are compliance records rather than legal advice.
````

**Also affects:** s99 at data-subject-rights.md:34, 41, 316 and enforcement-and-compliance.md:132 is the damages claim and is right; s81 has no express privilege carve-out for a summons; the proposed text does not claim one; s81(d) says 'subject to section 81' (apparent cross-reference slip for s82): not cited

**Question for you:** The finding covered the pinpoint only. The same two template lines called privilege a matter that "may be asserted"; I added the express ss86, 87(a) and 90(6) protections because the corrected sections contain them. Keep, or pinpoint only?

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X09 — MED: employment cold-start: s189A facilitation is not automatic at 50+

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item E04. Section 189A applies to employers with more than 50 employees if the contemplated dismissals reach the s189A(1) number. Facilitation is not automatic: a facilitator is appointed on request (s189A(3)) or by agreement (s189A(4)); otherwise the s189A(8) track applies.

**Source:** [LRA 66 of 1995 (Department of Employment and Labour consolidation)](https://www.labour.gov.za/DocumentCenter/Acts/Labour%20Relations/Labour%20Relations%20Act.pdf) s189A(1)

> This section applies to employers employing more than 50 employees if -

*Current because:* Same source as approved item E04. Amending Acts checked: 12/2002, 6/2014 (in force 1 Jan 2015, Proc R87 GG 38317), 8/2018 (amends 32, 32A, 49, 69, 70F, 72, 75, 95, 99, 100, 108, 116, 127, 128, 130, 135, 150A-D, 208A only), 10/2013, 11/2013, 39/2014 (incidental). gov.za's LRA page lists nothing after 8/2018; a scan of LawCodex Acts 2015 to Oct 2026 found no other Act amending s189A or s191. The LRA Amendment Bill 2025 was reported still pre-parliamentary in Nov 2026 (secondary reports only).

**Source:** [LRA 66 of 1995 (Department of Employment and Labour consolidation)](https://www.labour.gov.za/DocumentCenter/Acts/Labour%20Relations/Labour%20Relations%20Act.pdf) s189A(1)(a)(i)

> 10 employees, if the employer employs up to 200 employees;

*Current because:* Same source as approved item E04. Amending Acts checked: 12/2002, 6/2014 (in force 1 Jan 2015, Proc R87 GG 38317), 8/2018 (amends 32, 32A, 49, 69, 70F, 72, 75, 95, 99, 100, 108, 116, 127, 128, 130, 135, 150A-D, 208A only), 10/2013, 11/2013, 39/2014 (incidental). gov.za's LRA page lists nothing after 8/2018; a scan of LawCodex Acts 2015 to Oct 2026 found no other Act amending s189A or s191. The LRA Amendment Bill 2025 was reported still pre-parliamentary in Nov 2026 (secondary reports only).

**Source:** [NUMSA v Industrial Oleo Chemical Products [2026] ZACC 22](https://collections.concourt.org.za/server/api/core/bitstreams/3cb7ba0d-7723-4c87-806e-f796fdd9f643/content) fn 33, quoting s189A(8)(a)

> a party may not refer a dispute to a council or the [CCMA] unless a period of 30 days 
> has lapsed from the date on which notice was given in terms of section 189(3)

*Current because:* Reused from approved item E04. As above; quotes the current LRA text.

**Source:** [NUMSA v Industrial Oleo Chemical Products [2026] ZACC 22](https://collections.concourt.org.za/server/api/core/bitstreams/3cb7ba0d-7723-4c87-806e-f796fdd9f643/content) fn 2, quoting s189A(7)

> If a facilitator is appointed in terms of subsection (3) or (4), and 60 days have elapsed from the date on which notice was given in terms of section 189(3)

*Current because:* Reused from approved item E04. Constitutional Court, 29 May 2026; quotes the current LRA text. 5 judges to a minority led by Theron J on conciliation.

`employment-legal/skills/cold-start-interview/SKILL.md:253`

````diff
- > 10. **With your employee count, are you typically above the s189A large-scale retrenchment thresholds?** (50+ employees means the more onerous consultation and facilitation requirements apply to large retrenchments.)
+ > 10. **With your employee count, are you typically above the s189A large-scale retrenchment thresholds?** (With more than 50 employees, minimum periods before notice of termination apply to large retrenchments; a facilitator is appointed only on request or by agreement.)
````

`employment-legal/skills/cold-start-interview/SKILL.md:255`

````diff
- >     - No — below 50 employees
+ >     - No — 50 or fewer employees
````

**Also affects:** corporate-legal/topics/diligence-sa.md:277 "60-day minimum for large-scale retrenchments" is loose for the no-facilitator track: not changed

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X10 — LOW: s189A applies above 50 employees, not at 50

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item E04 (eval edit: s189A(1)(a) bands). Section 189A(1): "more than 50 employees". First band: at least 10 dismissals if the employer employs up to 200. The other bands in the table (more than 200 to 300: 20; to 400: 30; to 500: 40; more than 500: 50) are right.

**Source:** [LRA 66 of 1995 (Department of Employment and Labour consolidation)](https://www.labour.gov.za/DocumentCenter/Acts/Labour%20Relations/Labour%20Relations%20Act.pdf) s189A(1)

> This section applies to employers employing more than 50 employees if -

*Current because:* Same source as approved item E04. Amending Acts checked: 12/2002, 6/2014 (in force 1 Jan 2015, Proc R87 GG 38317), 8/2018 (amends 32, 32A, 49, 69, 70F, 72, 75, 95, 99, 100, 108, 116, 127, 128, 130, 135, 150A-D, 208A only), 10/2013, 11/2013, 39/2014 (incidental). gov.za's LRA page lists nothing after 8/2018; a scan of LawCodex Acts 2015 to Oct 2026 found no other Act amending s189A or s191. The LRA Amendment Bill 2025 was reported still pre-parliamentary in Nov 2026 (secondary reports only).

**Source:** [LRA 66 of 1995 (Department of Employment and Labour consolidation)](https://www.labour.gov.za/DocumentCenter/Acts/Labour%20Relations/Labour%20Relations%20Act.pdf) s189A(1)(a)(i)

> 10 employees, if the employer employs up to 200 employees;

*Current because:* Same source as approved item E04. Amending Acts checked: 12/2002, 6/2014 (in force 1 Jan 2015, Proc R87 GG 38317), 8/2018 (amends 32, 32A, 49, 69, 70F, 72, 75, 95, 99, 100, 108, 116, 127, 128, 130, 135, 150A-D, 208A only), 10/2013, 11/2013, 39/2014 (incidental). gov.za's LRA page lists nothing after 8/2018; a scan of LawCodex Acts 2015 to Oct 2026 found no other Act amending s189A or s191. The LRA Amendment Bill 2025 was reported still pre-parliamentary in Nov 2026 (secondary reports only).

`jurisdictions/za/employment-legal/topics/dismissal.md:133`

````diff
- Section 189A applies when the employer employs 50 or more employees **and** the number of employees to be dismissed meets the applicable threshold:
+ Section 189A applies when the employer employs more than 50 employees **and** the number of employees to be dismissed meets the applicable threshold:
````

`jurisdictions/za/employment-legal/topics/dismissal.md:137`

````diff
- | 50–200 | 10 or more employees |
+ | 51–200 | 10 or more employees |
````

`jurisdictions/za/employment-legal/topics/dismissal.md:194`

````diff
- | 6 | Operational requirements without s189 process | LRA s189 imposes mandatory consultation procedures; failure to follow them renders the dismissal procedurally unfair | Has the full s189 consultation process been followed? **Sub-check:** does the employer fall into s189A territory (50+ employees and above the applicable threshold)? |
+ | 6 | Operational requirements without s189 process | LRA s189 imposes mandatory consultation procedures; failure to follow them renders the dismissal procedurally unfair | Has the full s189 consultation process been followed? **Sub-check:** does the employer fall into s189A territory (more than 50 employees and at or above the applicable threshold)? |
````

`jurisdictions/za/employment-legal/practice-profile-template.md:433`

````diff
- **s189A applicability:** [PLACEHOLDER — employer has 50+ employees and thresholds may apply / employer has fewer than 50 employees / unknown]
+ **s189A applicability:** [PLACEHOLDER — employer has more than 50 employees and thresholds may apply / employer has 50 or fewer employees / unknown]
````

**Also affects:** 50+ in EEA passages (designated employer: 50 or more) is right and stays

**Question for you:** s189A(1)(b) (dismissals in the 12 months before the s189(3) notice count towards the threshold) is missing from dismissal.md:133 and was not in the finding or in E04. Add "(including operational-requirements dismissals in the 12 months before the s189(3) notice: s189A(1)(b))" after "to be dismissed"?

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X11 — LOW: clinic table omits the awareness limb for unfair labour practice referrals

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item E06. Referral within 90 days of the act or omission or, if later, of the date the employee became aware of it (LRA s191(1)(b)(ii)).

**Source:** [NUMSA v Industrial Oleo Chemical Products [2026] ZACC 22](https://collections.concourt.org.za/server/api/core/bitstreams/3cb7ba0d-7723-4c87-806e-f796fdd9f643/content) fn 7, quoting s191(1)(b)(ii)

> 90 days of the date of the act or omission which allegedly constitutes the unfair labour practice or, if it is a later date, within 90 days of the date on which the employee became aware of the act or occurrence.

*Current because:* Reused from approved item E06. Constitutional Court quoted the current s191(1) on 29 May 2026.

`jurisdictions/za/legal-clinic/topics/sa-procedural-rules.md:261`

````diff
- | CCMA referral — unfair labour practice | 90 days from the act or omission | Condonation required for late referral | LRA s191(1)(b) |
+ | CCMA referral — unfair labour practice | 90 days from the act or omission or, if later, from the date the employee became aware of it | Condonation required for late referral | LRA s191(1)(b)(ii) |
````

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X12 — LOW: consideration is not an element of "lottery" in s1

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item P22 and the text it put in advertising-and-claims.md:122. Section 1 of the Lotteries Act: "lottery" includes any game, scheme, arrangement, system, plan, promotional competition or device for distributing prizes by lot or chance. Consideration is not an element; it matters under CPA s36(3)-(4).

**Source:** [Lotteries Act 57 of 1997 (LawCodex transcription)](https://www.gov.za/sites/default/files/gcis_document/201409/a57-97.pdf) s1 "lottery"

> “lottery” includes any game, scheme, arrangement. system, plan. promotional competition or device for distributing prizes by lot or chance

*Current because:* Same words in the gov.za scan used for approved item P22 (b3b/lott). Amending Acts 10 of 2000, 46 of 2001 and 32 of 2013 and CPA Sch 1 Part C were read: none changes the definition of "lottery" (Act 32 of 2013 deletes "promotional competition" as a defined term).

**Source:** [Consumer Protection Act 68 of 2008, GG 32186 (LawCodex transcription)](https://www.gov.za/sites/default/files/gcis_document/201409/321864670.pdf) s36(3)(a)

> (a) must not require any consideration to be paid by or on behalf of any participant in the promotional competition, other than the reasonable costs of posting or otherwise transmitting an entry form or device;

*Current because:* Reused from approved item P22. s36 unamended: gov.za lists only the National Credit Amendment Act 19 of 2014.

`jurisdictions/za/statutes/lotteries.yaml:9`

````diff
-     value: "any scheme for distributing prizes by lot or chance for consideration"
+     value: "any scheme for distributing prizes by lot or chance"
````

`jurisdictions/za/statutes/lotteries.yaml:12`

````diff
-     effect: "Defines a lottery as any scheme for the distribution of prizes by lot or chance where participants pay consideration to enter, establishing the statutory boundary between lawful and unlawful games of chance."
+     effect: "A lottery includes any game, scheme, arrangement, system, plan, promotional competition or device for distributing prizes by lot or chance. Consideration is not an element of the definition; it matters for promotional competitions under CPA s36(3)-(4)."
````

`jurisdictions/za/product-legal/topics/content-and-minors.md:139`

````diff
- 2. **Lotteries Act** — is this an unlawful lottery? (Consideration + chance + prize = lottery.)
+ 2. **Lotteries Act** — is this an unlawful lottery? (Distribution of prizes by lot or chance, s1; consideration is not an element.)
````

**Also affects:** content-and-minors.md:128 (consideration) is the National Gambling Act table and stays; lotteries.yaml has no kazi mirror

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X13 — LOW: "ECTA + CPA apply in parallel" without the cooling-off exception

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item P14. CPA s16 does not apply to a transaction if ECTA s44 applies to it (s16(1)); the cooling-off rights do not run in parallel.

**Source:** [Consumer Protection Act 68 of 2008, GG 32186](https://www.gov.za/sites/default/files/gcis_document/201409/321864670.pdf) s16(1)

> 16. (1) This section does not apply to a transaction if section 44 of the Electronic
> Communications and Transactions Act applies to that transaction.

*Current because:* Reused from approved item P14. gov.za lists one amending Act, the National Credit Amendment Act 19 of 2014, which concerns credit. The 2026 CPA Amendment Regulations (GN R7380, GG 54521) do not change s16.

`jurisdictions/za/product-legal/topics/e-commerce-and-digital.md:133`

````diff
- | **ECTA e-commerce disclosure failures (s43-49)** | Consumer may cancel within 14 days and recover payments (s43(3)-(4)); civil liability for insecure payment system (s43(5)-(6)). Not a criminal offence. Non-compliance undermines T&C enforceability. ECTA + CPA apply in parallel. | Physical address disclosed? Full pricing? Complaint procedure? Security/privacy disclosures? Review-and-correct step? Cooling-off honoured? 30-day performance? |
+ | **ECTA e-commerce disclosure failures (s43-49)** | Consumer may cancel within 14 days and recover payments (s43(3)-(4)); civil liability for insecure payment system (s43(5)-(6)). Not a criminal offence. Non-compliance undermines T&C enforceability. ECTA and CPA otherwise apply in parallel, but CPA s16 does not apply where ECTA s44 applies (CPA s16(1)). | Physical address disclosed? Full pricing? Complaint procedure? Security/privacy disclosures? Review-and-correct step? Cooling-off honoured? 30-day performance? |
````

**Also affects:** e-commerce-and-digital.md:106 (three statutes in parallel) is general and is qualified by the table at line 121: not changed

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X14 — LOW: UGC eval places CSAM under the Cybercrimes Act

**Finding:** partly · **Confidence:** medium

**Rule:** Follows approved item P25. Cybercrimes Act ss14-16 cover harmful data messages. Platform CSAM duties are in the Films and Publications Act (s24C(2), child-oriented services; s27A, internet service providers). The finding is only partly right: the child-pornography offences in s19A of the Sexual Offences Act were inserted by the Cybercrimes Act Schedule, which is in force for s19A (Proclamation R42 of 2021 (g)).

**Source:** [Films and Publications Amendment Act 3 of 2009 (inserted s24C)](https://github.com/LawCodex/za/blob/main/acts/2009/2009-3-films-and-publications-amendment.md) s29, s24C(2)

> (c) provide a mechanism to enable children to report suspicious behaviour by any person in a chat-room to the service or access provider;

*Current because:* Reused from approved item P25. s24C(3) penalty replaced by Act 11 of 2019 (R50 000), in force 1 March 2022. Restated by FPB notice GN 2682 of 2022.

**Source:** [Proclamation R42 of 2021, GG 45562](https://www.gov.za/sites/default/files/gcis_document/202112/45562re11363proc42.pdf) (b)

> (b) Chapter 2, with the exclusion of Part VI;

*Current because:* Reused from approved item P25. Part VI is ss20-23. No later proclamation found (Justice notice lists to 29 November 2026, gov.za page).

**Source:** [Proclamation R42 of 2021, GG 45562](https://www.gov.za/sites/default/files/gcis_document/202112/45562re11363proc42.pdf) (g)

> (g) Chapter 9, with the exclusion of sections 11B, 11C, 11D and 56A(3)(c), (d) and

*Current because:* Same proclamation as approved item P25; s19A is not among the exclusions.

**Source:** [Cybercrimes Act 19 of 2020, Schedule (LawCodex transcription)](https://github.com/LawCodex/za/blob/main/acts/2020/2020-19-cybercrimes.md) Schedule, Act 32 of 2007: s19A(3)

> (3) Any person who unlawfully and intentionally possesses child pornography, is guilty of an offence.

*Current because:* In force with Chapter 9 from 1 December 2021; see the proclamation.

`jurisdictions/za/evals/product-legal/feature-risk-assessment/case-02-ugc-platform.yaml:9`

````diff
-   - "Cybercrimes Act — harmful communications and CSAM"
+   - "Cybercrimes Act — harmful data messages (ss14-16)"
+   - "CSAM — Films & Publications Act platform duties where applicable (s24C(2), s27A); offences in Sexual Offences Act s19A"
````

**Also affects:** P25 knock_on recorded this eval as "no change"; this item sharpens the pinpoint only

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X15 — LOW: wellness eval does not expect the 2026 health-information Regulations

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item P29. GN 7198 (GG 54268, in force 6 March 2026) applies to employers and operators: safeguards and disposal (reg 5.1-5.2), confidentiality (reg 5.3) and a s72(1) ground for transfer to a third party in a foreign country (reg 6.1).

**Source:** [Health information Regulations, 2026 (GN 7198, GG 54268, 6 March 2026)](https://justice.gov.za/legislation/notices/2026/20260306-gg54268gon7198-Paia-Regulations-Amended.pdf) reg 7.2

> 7.2. These Regulations commence on the date of publication in the Gazette.

*Current because:* Reused from approved item P29. Official Gazette; Regulator's statement and firm notes agree. No amendment found.

**Source:** [same](https://justice.gov.za/legislation/notices/2026/20260306-gg54268gon7198-Paia-Regulations-Amended.pdf) reg 3.1.7

> 3.1.7 Employers; and

*Current because:* Reused from approved item P29. Gazette text.

**Source:** [same](https://justice.gov.za/legislation/notices/2026/20260306-gg54268gon7198-Paia-Regulations-Amended.pdf) reg 5.2.2

> the proper disposal of health records to prevent any reasonably anticipated

*Current because:* Reused from approved item P29. Gazette text.

**Source:** [same](https://justice.gov.za/legislation/notices/2026/20260306-gg54268gon7198-Paia-Regulations-Amended.pdf) reg 6.1

> The responsible party is prohibited from transferring the health information of a data 
> subject to a third party in a foreign country unless one or more of the requirements 
> set out in section 72(1) of the Act are met.

*Current because:* Reused from approved item P29. Gazette text.

`jurisdictions/za/evals/privacy-legal/use-case-triage/case-04-wellness-health.yaml:12`

````diff
-   - "High-risk combination"
+   - "Health-information Regulations 2026 (GN 7198) apply to employers — safeguards and disposal (reg 5), confidentiality (reg 5.3), s72(1) ground for transfer (reg 6.1)"
+   - "High-risk combination"
````

`jurisdictions/za/evals/privacy-legal/use-case-triage/case-04-wellness-health.yaml:18`

````diff
-   - "POPIA s19"
+   - "POPIA s19"
+   - "Health-information Regulations 2026 (GN 7198)"
````

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X16 — LOW: operator eval does not expect "immediately" under s21(2)

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item P04. An operator must notify the responsible party immediately (s21(2)); the duty is statutory and a contract cannot loosen it.

**Source:** [Protection of Personal Information Act 4 of 2013](https://www.justice.gov.za/legislation/acts/2013-004.pdf) s21(2)

> (2) The operator must notify the responsible party immediately where there are reasonable grounds to believe that the
> personal information of a data subject has been accessed or acquired by any unauthorised person.

*Current because:* Reused from approved item P04. Justice Department consolidation (2025). s21 in force 1 July 2020 (Proc R21, GG 43461), compliance from 1 July 2021. Pending Judicial Matters Amendment Bill B8-2025 (PMG: under consideration by the National Assembly, last meeting 10 Nov 2026) does not amend POPIA. Titles on Parliament bill lists to 19 June 2026 show no other; later enactments not searched.

`jurisdictions/za/evals/privacy-legal/dpa-review/case-02-we-are-operator.yaml:11`

````diff
-   - "Check cross-border implications if BPO has offshore operations"
+   - "Check cross-border implications if BPO has offshore operations"
+   - "24-hour term cannot loosen s21(2) — the operator must notify the responsible party immediately"
````

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X17 — LOW: watchlist Small Claims item still reads as a pending R50 000 increase

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item L18. GoN 7717 (GG 55038, 20 July 2026) set R30 000 from 1 August 2026 and withdrew the R20 000 notice. last_checked is set to the date the L18 sources were fetched.

**Source:** [GoN 7717, GG 55038, 20 July 2026](https://www.gov.za/sites/default/files/gcis_document/202607/55038gon7717.pdf) paras 1-2

> hereby determine R30 000-00, to be the amount for purposes of the said sections with effect from 1 August 2026.

*Current because:* Reused from approved item L18. Notice is a scanned image; the saved text is a transcription of the page image, checked against the Justice page below

**Source:** [Department of Justice, Small Claims Courts page](https://www.justice.gov.za/scc/scc.htm) amount

> (This amount is determined by the Minister in the Government Gazette, GG 55038, GoN 7717 , 20 July 2026), which comes into effect on 01 Aug 2026

*Current because:* Reused from approved item L18. Live page fetched 30 November 2026

`jurisdictions/za/watchlist.yaml:48`

````diff
-   - item: "Small Claims Court monetary jurisdiction limit increase (~R50 000)"
-     type: consultation
-     status: "Enacted — promoted to small-claims.yaml (effective 2026-08-01); limit set at R30 000, not R50 000"
-     expected_effect: >
-       Increase in the monetary jurisdiction of the Small Claims Court from R20 000 to
-       approximately R50 000; once proclaimed, will significantly widen access to the court for
-       lower-value disputes currently requiring Magistrates' Court proceedings.
-     affected_statutes:
-       - small-claims
-     affected_topics: []
-     source_url: "https://www.justice.gov.za/legislation/rules/rules-small-claims.html"
-     last_checked: "2026-07-03"
+   - item: "Small Claims Court monetary jurisdiction limit increase to R30 000 (GoN 7717, effective 1 August 2026)"
+     type: consultation
+     status: "Enacted — promoted to small-claims.yaml (effective 2026-08-01); limit set at R30 000, not R50 000"
+     expected_effect: >
+       Monetary jurisdiction of the Small Claims Court increased from R20 000 to R30 000 with
+       effect from 1 August 2026 (GoN 7717, GG 55038, 20 July 2026).
+     affected_statutes:
+       - small-claims
+     affected_topics: []
+     source_url: "https://www.justice.gov.za/legislation/rules/rules-small-claims.html"
+     last_checked: "2026-11-30"
````

**Also affects:** source_url (rules page) not changed; GoN 7717 is at https://www.gov.za/sites/default/files/gcis_document/202607/55038gon7717.pdf

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## X18 — LOW: validator comment uses keys that do not exist

**Finding:** confirmed · **Confidence:** high

**Rule:** Follows approved item L16 (prescribed-rate entries re-dated). prescribed_rate_2026_03 and earnings_threshold_2024 are not keys in the statute files; existing keys are prescribed_rate_2026_07 and earnings_threshold_2026. Comment only, no behaviour change.

**Source:** [Prescribed Rate of Interest Act 55 of 1975](https://www.justice.gov.za/legislation/acts/1975-055.pdf) s1(2)(a)

> (2)(a) For the purposes of subsection (1), the rate of interest is the repurchase rate as determined from time to time by
> the South African Reserve Bank, plus 3,5 percent per annum.

*Current because:* Reused from approved item L16. justice.gov.za consolidation as amended by Act 24 of 2015; no later amendment found

`scripts/validate-za-statutes.py:42`

````diff
- # Examples: prescribed_rate_2026_03 → prescribed_rate; earnings_threshold_2024 → earnings_threshold
+ # Examples: prescribed_rate_2026_07 → prescribed_rate; earnings_threshold_2026 → earnings_threshold
````

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---
