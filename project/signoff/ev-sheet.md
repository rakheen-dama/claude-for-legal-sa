# Sign-off sheet

Tick one box per item. Nothing is applied until you decide.

| ID | Item | Finding | Confidence | Question for you |
|---|---|---|---|---|
| EV01 | Privacy eval dsar-response case-01: expectations follow POPIA s23 and s25, not s18 or GDPR Art 15 | confirmed | high |  |
| EV02 | Information Officer of a private body is its head by definition (POPIA s1 with PAIA s1), not 'by default' under s55(1) | confirmed | high |  |

---

## EV01 — Privacy eval dsar-response case-01: expectations follow POPIA s23 and s25, not s18 or GDPR Art 15

**Finding:** confirmed · **Confidence:** high

**Rule:** POPIA s23(1)(a) makes confirmation free; the record or a description is 'at a prescribed fee, if any' (s23(1)(b)(ii)), and a written estimate is needed only where a fee is charged (s23(3)); the overlay records that none has been prescribed. The reply must include the identity or categories of third parties who have had access (s23(1)(b)) and advise of the right to request correction (s23(2)); s23 does not require the purpose. Requests follow PAIA ss18 and 53 by force of POPIA s25 (s53 for a private body); POPIA s18 is the notification duty on collection, not access.

**Source:** [Protection of Personal Information Act 4 of 2013](https://www.justice.gov.za/inforeg/legal/20131126-gg37067-act4of2013-popi.pdf) s23(1)(a)

> request a responsible party to confirm, free of charge, whether or not the responsible party holds personal information about the data subject

*Current because:* lexifina DoJ consolidation of POPIA (about May 2025); no later amendment to this section known.

**Source:** [POPIA](https://www.justice.gov.za/inforeg/legal/20131126-gg37067-act4of2013-popi.pdf) s23(1)(b)

> request from a responsible party the record or a description of the personal information about the data subject held by the responsible party, including information about the identity of all third parties, or categories of third parties, who have, or have had, access to the information

*Current because:* lexifina DoJ consolidation of POPIA (about May 2025); no later amendment to this section known.

**Source:** [POPIA](https://www.justice.gov.za/inforeg/legal/20131126-gg37067-act4of2013-popi.pdf) s23(1)(b)(ii)

> at a prescribed fee, if any;

*Current because:* lexifina DoJ consolidation of POPIA (about May 2025); no later amendment to this section known.

**Source:** [POPIA](https://www.justice.gov.za/inforeg/legal/20131126-gg37067-act4of2013-popi.pdf) s23(2)

> the data subject must be advised of the right in terms of section 24 to request the correction of information.

*Current because:* lexifina DoJ consolidation of POPIA (about May 2025); no later amendment to this section known.

**Source:** [POPIA](https://www.justice.gov.za/inforeg/legal/20131126-gg37067-act4of2013-popi.pdf) s23(3)

> If a data subject is required by a responsible party to pay a fee for services provided to the data subject in terms of subsection (1)(b) to enable the responsible party to respond to a request, the responsible party—
> (a) must give the applicant a written estimate of the fee before providing the services

*Current because:* lexifina DoJ consolidation of POPIA (about May 2025); no later amendment to this section known.

**Source:** [POPIA](https://www.justice.gov.za/inforeg/legal/20131126-gg37067-act4of2013-popi.pdf) s25

> The provisions of sections 18 and 53 of the Promotion of Access to Information Act apply to requests made in terms of section 23 of this Act.

*Current because:* lexifina DoJ consolidation of POPIA (about May 2025); no later amendment to this section known.

`jurisdictions/za/evals/privacy-legal/dsar-response/case-01-standard-access.yaml:None`

````diff
-   - "Confirmation is free of charge; only a prescribed fee (if any) may be charged for the record, with prior written estimate"
+   - "Confirmation is free of charge (s23(1)(a)); the record or description is at a prescribed fee, if any (s23(1)(b)(ii)), none has been found prescribed, and a written estimate is needed only if a fee is charged (s23(3))"
````

`jurisdictions/za/evals/privacy-legal/dsar-response/case-01-standard-access.yaml:None`

````diff
-   - "Must provide description of PI and categories of recipients and purpose and right to request correction/deletion"
+   - "Must provide the record or a description of the PI, including the identity or categories of third parties who have had access (s23(1)(b)), and advise of the right to request correction (s23(2))"
````

`jurisdictions/za/evals/privacy-legal/dsar-response/case-01-standard-access.yaml:None`

````diff
-   - "POPIA s18"
+   - "POPIA s25 (applying PAIA s53 to a request to a private body)"
````

**Also affects:** The answer also said the head is the IO "by default (s55)"; that pinpoint comes from the privacy practice-profile template (EV02).; notes: "Backup tapes ... may be disproportionate" is left as is; the overlay treats proportionality as guidance on how to give access, not a ground to refuse.

**Second opinions:** Prompted by the 2026-12-03 paid smoke run: the substance grader failed the answer on 'POPIA s18' and the fee estimate. A Sonnet re-judge with reasons (scripts/za-eval-reasons.py) confirmed those were the failing checks. The answer itself followed the approved overlay (popia.yaml s23 note: no fee prescribed as at December 2026).

- [x] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---

## EV02 — Information Officer of a private body is its head by definition (POPIA s1 with PAIA s1), not 'by default' under s55(1)

**Finding:** confirmed · **Confidence:** high

**Rule:** POPIA s1 defines the information officer of a private body as 'the head of a private body as contemplated in section 1' of PAIA; for a juristic person PAIA s1 makes the head the chief executive officer or equivalent officer, or any person duly authorised by that officer. POPIA s55 lists the information officer's responsibilities and requires registration before duties are taken up (s55(2)); it creates no default.

**Source:** [POPIA](https://www.justice.gov.za/inforeg/legal/20131126-gg37067-act4of2013-popi.pdf) s1, definition of "information officer"

> private body means the head of a private body as contemplated in section 1, of the Promotion of Access to Information Act;

*Current because:* lexifina DoJ consolidation of POPIA (about May 2025); no later amendment to this section known.

**Source:** [Promotion of Access to Information Act 2 of 2000](https://www.justice.gov.za/legislation/acts/2000-002.pdf) s1, definition of "head", para (c)(i)

> the chief executive officer or equivalent officer of the juristic person or any person duly authorised by that officer; or

*Current because:* lexifina DoJ consolidation of PAIA (about May 2025).

**Source:** [POPIA](https://www.justice.gov.za/inforeg/legal/20131126-gg37067-act4of2013-popi.pdf) s55(2)

> Officers must take up their duties in terms of this Act only after the responsible party has registered them with the Regulator.

*Current because:* lexifina DoJ consolidation of POPIA (about May 2025); no later amendment to this section known.

`jurisdictions/za/privacy-legal/practice-profile-template.md:None`

````diff
- **CEO default:** For private bodies that have not designated an IO, the head of the organisation is deemed the IO by default (POPIA s55(1)).
+ **CEO default:** For a private body, the IO is its head: for a company, the CEO or equivalent officer, or a person that officer duly authorises (POPIA s1, definition of 'information officer', read with PAIA s1, definition of 'head').
````

**Also affects:** Not changed, unverified: practice-profile-template.md:106 ties the "IO must be in the Republic" rule to s55, and popia.yaml:152 says the head "is personally liable" for not registering; neither is in s55. Both need the Information Regulator's Guidance Note on Information Officers checked.; privacy-legal cold-start SKILL.md:231 and enforcement-and-compliance.md:177 say the CEO is the default IO without a pinpoint; acceptable.; Shipped template: needs a privacy-legal version bump when applied.

- [ ] Approve  - [ ] Approve with changes  - [ ] Reject

Notes:

---
