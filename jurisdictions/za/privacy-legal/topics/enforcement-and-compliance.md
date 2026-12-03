# Enforcement and Compliance — South African Framework

This overlay covers the Information Regulator's enforcement powers, the POPIA compliance framework, Information Officer registration, breach reporting, and related obligations under the Cybercrimes Act and the Promotion of Access to Information Act. It is loaded by reg-gap-analysis, policy-monitor, and dsar-response skills when jurisdiction = ZA.

**Terminology requirement:** When jurisdiction = ZA, use POPIA terminology exclusively.

| Do NOT use (GDPR/US) | Use instead (POPIA) |
|---|---|
| data controller | responsible party |
| data processor | operator |
| Data Protection Officer (DPO) | Information Officer (IO) |
| supervisory authority / Data Protection Authority | Information Regulator |
| Data Protection Impact Assessment (DPIA) | prior authorisation (s57) / personal information impact assessment |
| Standard Contractual Clauses (SCCs) | binding agreement (s72) or adapted data transfer agreement |
| data subject access request (DSAR) | request for access (s23) |
| right to portability | [no POPIA equivalent — do not reference] |
| Article [N] | [do not reference GDPR articles — cite POPIA sections] |
| CCPA / CPRA / state privacy law | [do not reference US privacy laws] |

---

## 1. Statutory framework

### Information Regulator — structure and mandate

The Information Regulator is an independent constitutional body established under POPIA s39, with a dual mandate:

| Mandate | Legislation | Functions |
|---|---|---|
| Data protection | POPIA (Act 4 of 2013) | Enforce POPIA conditions, handle complaints, conduct assessments, issue enforcement notices, grant prior authorisations, issue codes of conduct |
| Access to information | PAIA (Act 2 of 2000) | Monitor PAIA compliance, receive PAIA manual submissions, enforce access to information rights |

### IR composition

| Role | Function |
|---|---|
| Chairperson | Heads the IR, appointed by the President on recommendation of the National Assembly |
| Members (4) | Full-time members with expertise in law, information technology, or human rights |
| Enforcement Committee | Conducts investigations, issues enforcement notices, refers matters for prosecution |
| Staff | Investigators, legal officers, administrative support |

### IR powers

| Power | POPIA reference | Description |
|---|---|---|
| Conduct assessments | s89 | Own-initiative or complaint-based assessments of compliance |
| Request information | s90; s81(a) | Serve an information notice on a responsible party (s90); for a complaint investigation, summon persons to give evidence and produce records (s81(a)) |
| Enter and search premises | s82 | Enter and search premises under a warrant from a High Court judge, regional magistrate or magistrate |
| Issue enforcement notices | s95 | Direct a responsible party to take specified steps within a specified period |
| Issue infringement notices | s109 | Administrative fine up to R10M where a responsible party is alleged to have committed a POPIA offence, e.g. failing to comply with an enforcement notice (s103(1)) |
| Refer for prosecution | s107 | Criminal prosecution for offences under POPIA |
| Grant exemptions | s37 | Exempt responsible parties from conditions where public interest outweighs privacy |
| Issue codes of conduct | s60 | Sector-specific codes providing additional guidance |

---

## 2. Enforcement process

### Enforcement pipeline

The IR's enforcement process follows a structured pipeline from complaint or own-initiative investigation through to criminal prosecution:

| Stage | POPIA reference | Description | Timeline |
|---|---|---|---|
| 1. Initiation | s74 (complaint), s89 (assessment) | Complaint received or IR initiates own-initiative investigation | Complaint: 14-day acknowledgment (April 2025 regulations) |
| 2. Investigation | s76–s90 | Gather evidence, request information (s90 notice; s81(a) summons), interview relevant persons | Variable — weeks to months |
| 3. Assessment | s89 | Evaluate compliance against POPIA conditions | At conclusion of investigation |
| 4. Enforcement notice | s95 | Direct the responsible party to take specified corrective steps within a specified period | If non-compliance found |
| 5. Non-compliance with enforcement notice | s103(1) | Failure to comply with enforcement notice is an offence | After enforcement notice deadline |
| 6. Infringement notice | s109 | Administrative fine where an offence is alleged | Administrative fine up to R10M (s109(2)(c)); 30 days to pay, arrange instalments or elect trial (s109(2)(d)) |
| 7. Criminal prosecution | s107 | Referral to the NPA for prosecution | By offence: fine (by ratio, currently up to R400 000) or imprisonment up to 10 years or both (s107(a)); or fine (by ratio, currently up to R40 000) or up to 12 months or both (s107(b)) |

### Complaint process — April 2025 regulation amendments

The amended POPIA regulations (effective 17 April 2025) introduced significant changes to complaint handling:

| Amendment | Regulation | Effect |
|---|---|---|
| **14-day acknowledgment** | Regs 2025 Reg 7 | IR must provide a reference number within 14 days of receiving a complaint |
| **Expanded standing** | Regs 2025 Reg 7 | Complaints may be lodged by: the data subject, a person acting on behalf of the data subject, any person with sufficient personal interest, or any person acting in the **public interest** |
| **Language assistance** | Regs 2025 Reg 7 | Assistance must be provided to complainants in languages other than English |
| **Confidentiality** | Regs 2025 Reg 7 | Confidentiality protections aligned with the Protected Disclosures Act |
| **Instalment payments** | Regs 2025 | Administrative fines may be paid in instalments |

### Public interest complaints

The expansion of standing to include **public interest complaints** is significant:

- Any person may lodge a complaint in the public interest — they need not be the affected data subject
- This opens the door for civil society organisations, privacy advocacy groups, and competitors to lodge complaints
- The IR has signalled that public interest complaints will receive the same level of attention as individual complaints

---

## 3. Penalties and criminal offences

### Administrative penalties

| Contravention | Maximum penalty | POPIA reference |
|---|---|---|
| Any alleged POPIA offence by a responsible party, including non-compliance with an enforcement notice | Administrative fine up to R10M | s109(1), (2)(c) |
| Failure to comply with s95 enforcement notice | On conviction: fine (R400 000 by ratio, currently) or imprisonment up to 10 years, or both | s103(1), s107(a) |

### Criminal offences (ss100–106, penalties in s107)

s107 states no rand amount. The maximum fine follows by ratio from the Adjustment of Fines Act 101 of 1991 s1(1)(a): R120 000 to 3 years' imprisonment for district courts (Magistrates' Courts Act s92(1); GN 217, GG 37477 of 27 March 2014), i.e. R40 000 per year — currently R400 000 (s107(a), 10 years) and R40 000 (s107(b), 12 months). Any magistrates' court may impose the penalty (s108). This does not affect the separate R10M administrative-fine cap (s109(2)(c)). Check for a later s92(1)(b) determination.

| Offence | POPIA reference | Maximum penalty |
|---|---|---|
| Hindering, obstructing, or unlawfully influencing the IR | s100 | Fine (R400 000 by ratio) or imprisonment up to 10 years, or both (s107(a)) |
| Failure to comply with enforcement notice | s103(1) | Fine (R400 000 by ratio) or imprisonment up to 10 years, or both (s107(a)) |
| False evidence before the IR under oath or affirmation | s104(2) | Fine (R400 000 by ratio) or imprisonment up to 10 years, or both (s107(a)) |
| Account number offences (responsible party; third party) | s105(1); s106(1), (3), (4) | Fine (R400 000 by ratio) or imprisonment up to 10 years, or both (s107(a)) |
| Breach of confidentiality (s54) | s101 | Fine (R40 000 by ratio) or imprisonment up to 12 months, or both (s107(b)) |
| Obstruction of execution of a s82 warrant | s102 | Fine (R40 000 by ratio) or imprisonment up to 12 months, or both (s107(b)) |
| False statement in purported compliance with an information notice | s103(2) | Fine (R40 000 by ratio) or imprisonment up to 12 months, or both (s107(b)) |
| Failure by a summoned witness to attend, testify or produce documents | s104(1) | Fine (R40 000 by ratio) or imprisonment up to 12 months, or both (s107(b)) |

### Prior authorisation offence (s59)

Failing to notify the Regulator of s57 processing (s58(1)), or carrying it out before the Regulator is done (s58(2)), is a separate offence:

- **Fine** (by ratio, currently up to R40 000) **or imprisonment** up to 12 months, **or both** (s107(b))
- **Or** an infringement notice with an administrative fine up to R10M (s109)

### Civil remedies

Data subjects may also pursue civil remedies:

| Remedy | POPIA reference | Forum |
|---|---|---|
| Damages claim | s99(3) read with common law | High Court |
| Interdict | Common law | High Court |
| Correction, destruction or deletion of PI | s24 (request); s95 (enforcement notice) | Responsible party; Information Regulator |
| Appeal by complainant against the result of an investigation | s97(2), within 180 days | High Court |
| Complaint to IR | s74 | Information Regulator |

---

## 4. IR enforcement action precedent table

| Entity | Year | Issue | Outcome |
|---|---|---|---|
| DOJ&CD | 2023 | Failed to renew security software licenses, 1,204 files lost in ransomware attack | Enforcement notice; R5M fine (3 Jul 2023) for not complying with it; **public body; contested** (challenged in court, not finally decided) |
| Dis-Chem | 2023 | Weak password policies, insufficient access controls, no written operator agreement with Grapevine, 3.6 million customer records breached | Enforcement notice, Dis-Chem complied |
| TransUnion | 2024 | Multiple security failures identified following N4ughtySec breach affecting 54 million records | Enforcement notice |
| FT Rams | 2024–25 | Direct marketing non-compliance, ignored opt-out requests, continued marketing after objection | Enforcement notice (Feb 2024); R100K fine for not complying¹; unpaid, recovery proceedings |
| Lancet Laboratories | 2024–25 | Failed to notify IR and data subjects of security compromises | Enforcement notice (Sep 2024); R100K fine for not complying with it, paid |
| Blouberg Municipality | 2024–26 | Former employee's personal information exposed on the internet | Enforcement notice; R500K fine for not complying; High Court order (s109(5)) reduced it to R250K, April 2026 |
| Department of Basic Education | 2024–26 | Publishing matric examination results in newspapers by examination number; R5M fine was for not complying with the enforcement notice | Notice and R5M fine **set aside** by full court, 12 Dec 2025 (case 148459/24); leave refused 3 Jun 2026; SCA granted leave, reported by a party 18 Sep 2026 (confirm with the SCA registry before relying); appeal pending — public body; contested, do not cite as a final fine |
| WhatsApp | 2024–25 | 2021 privacy policy update found to breach POPIA | Enforcement notice (10 Sep 2024); settled: enhanced transparency information to SA users, announced Nov 2025 as to be made a court order (order not found) |
| Independent Electoral Commission | 2024–25 | Security compromise | Enforcement notice (Sep 2024); R100K fine for not complying with it, paid |
| SABS | 2026 | 2024 ransomware attack; multiple conditions breached (excessive information, weak safeguards, no incident response plans) | Enforcement notice (Aug 2026), 90 days to comply; no fine |
| Central Johannesburg TVET College (CJC) | 2026 | Personal information of three people shared without justification; enforcement notice (22 May 2026) not complied with | R500K fine (announced 26 Oct 2026) |
| First National Bank (FNB) | 2026 | Account numbers exposed via digital home-loan platform; s19 failures; s105(1) account-number offence found | Enforcement notice and R1M fine (announced 26 Oct 2026) |

¹ R100K per the Regulator's 13 November 2025 briefing; its 2024/25 Annual Report says R200K.

### Key enforcement patterns

1. **Security failures are the most common trigger** — DOJ&CD, Dis-Chem, TransUnion, SABS and FNB all involved inadequate security safeguards
2. **Fines usually follow non-compliance with an enforcement notice** — DOJ&CD, Lancet, FT Rams, Blouberg, IEC and CJC; FNB's R1M fine was instead for a s105(1) account-number offence
3. **Direct marketing is an active enforcement area** — FT Rams established this as a standalone enforcement category
4. **Children's PI receives heightened enforcement** — the DBE notice and R5M fine were set aside in December 2025 (SCA appeal pending)
5. **Operator failures are attributed to the responsible party** — Dis-Chem bore responsibility for Grapevine's security failures
6. **Do not treat R5M as the settled top of the range** — the DBE fine was set aside (SCA appeal pending) and DOJ&CD's is under challenge; Blouberg was halved by the court; other announced fines run from R100K to R1M (FNB; payment or challenge not found)

---

## 5. Information Officer registration and duties

### s55 — IO registration

| Requirement | Detail |
|---|---|
| Who must register | Every responsible party — no exceptions based on size, turnover, or sector |
| Default IO | The head of the organisation (CEO, executive director, or equivalent) is the default IO for private bodies |
| Registration mechanism | eServices portal (https://eservices.inforegulator.org.za) |
| When duties commence | IO may only take up duties after registration with the IR (s55(2)) |
| Not registering | Not a criminal offence, but the head of the organisation is personally liable for IO duties |

### s56 — Deputy IO

| Requirement | Detail |
|---|---|
| Designation | May be designated in writing by the responsible party |
| Registration | Deputy IOs must also be registered with the IR via eServices portal |
| Multiple deputies | Multiple deputy IOs may be designated |
| Purpose | Handle day-to-day compliance; IO retains overall accountability |

### IO duties (s55(1) read with Reg 4)

| Duty | POPIA reference | Detail |
|---|---|---|
| Encourage compliance | s55(1)(a) | Promote awareness of POPIA within the organisation |
| Deal with requests | s55(1)(b) | Handle data subject requests under s23, s24, s11(3) |
| Work with IR | s55(1)(c) | Cooperate with IR on investigations, assessments, complaints |
| Compliance framework | s55(1)(d) | Ensure a compliance framework is developed, implemented, monitored, and maintained |
| Impact assessment | Reg 4(1)(b) | Ensure a personal information impact assessment is done so that adequate measures and standards exist to comply with the conditions |
| Dual mandate | s55(1) read with PAIA s17 | IO also has duties under PAIA — information access requests, PAIA manual maintenance |

### April 2025 regulation amendments — IO duties

The amended regulations expanded IO duties to include:

- **Continuous improvement** of the compliance framework (not just maintenance)
- **Regular reporting** to the head of the responsible party on compliance status
- **Proactive engagement** with the IR on emerging issues and guidance

### Practical IO considerations

| Issue | Guidance |
|---|---|
| IO must be in SA | IR guidance: the IO must be based in South Africa, even for multinational organisations with SA operations |
| IO for multinationals | SA subsidiary/branch must register its own IO; cannot rely on group-level DPO in another country |
| IO capacity | IO need not be a lawyer, but must have sufficient knowledge of POPIA and the organisation's processing activities |
| IO conflicts | IO should not have a role that creates a conflict of interest with compliance oversight (e.g., IT director who is also IO may create a conflict) |

### Compliance rate

No Information Officer registration compliance rate published by the IR was found (checked: IR annual report 2024/25; IR media briefing 31 August 2026). The "~33%" figure sometimes quoted is the public-body PAIA annual-report rate for 2024/25, not IO registration: see section 9.

A body cannot submit its PAIA annual report on the IR portal unless its IO (or head of private body) and deputy IOs are registered with the IR (IR notice for 2024/25 reports).

---

## 6. Compliance framework

### s8 accountability requirement

POPIA s8 requires the responsible party to ensure compliance with all conditions and to demonstrate that compliance. A documented POPIA compliance framework is the primary mechanism for satisfying this obligation.

### Compliance framework components

| Component | Description | POPIA basis |
|---|---|---|
| PI inventory | Map of all PI processing activities — categories, purposes, lawful bases, recipients, retention periods | s8 read with s13, s14 |
| Lawful basis register | Documentation of the lawful basis (s11) for each processing activity | s11 |
| Policies and procedures | Internal policies covering each of the 8 conditions | s8 |
| Privacy notices | Notices to data subjects at collection per s18 | s18 |
| Operator agreements | Written contracts with all operators per s21 | s21 |
| Data subject request procedures | Processes for handling s23 access, s24 correction, s11(3) objection requests | s23–s25 |
| Breach response plan | Plan for notifying IR and data subjects per s22 | s22 |
| Training programme | Regular training for all persons processing PI | s8 |
| Monitoring and audit | Regular review of compliance measures | s8 |
| Incident register | Record of all security compromises and responses | s22 |
| Retention schedule | PI retention periods aligned with s14 and applicable legislation | s14 |
| Cross-border transfer register | Record of all cross-border transfers with s72 mechanisms | s72 |
| Prior authorisation register | Record of s57 processing types and authorisation status | s57 |

### Continuous improvement (April 2025 regulations)

The amended regulations require the compliance framework to be **"continuously improved"**:

1. **Annual review** — the framework must be reviewed at least annually (recommended, not strictly prescribed)
2. **Update triggers** — the framework must be updated in response to:
   - New regulatory guidance from the IR
   - Enforcement precedent affecting the responsible party's sector
   - Changes to processing activities
   - Security incidents
   - Legislative amendments
3. **Documentation** — review dates, findings, and updates must be documented
4. **IO oversight** — the IO must actively monitor the framework's effectiveness and report to the head of the organisation

---

## 7. Breach reporting

### s22 notification requirements

| Requirement | Detail |
|---|---|
| When to notify | Where there are reasonable grounds to believe PI has been accessed or acquired by an unauthorised person |
| Who decides | The responsible party — the operator must notify the responsible party, who decides on IR and data subject notification |
| IR notification | **As soon as reasonably possible** via eServices portal (mandatory since 1 April 2025) |
| Data subject notification | **As soon as reasonably possible** after discovery of the compromise — the same s22(2) standard as for the IR; it need not wait for the IR notification |
| May delay notification | Only notification of the data subject, and only if a public body responsible for the prevention, detection or investigation of offences, or the IR, determines that notification will impede a criminal investigation by that public body (s22(3)). Notification of the IR is not covered by s22(3) |

### eServices portal — mandatory since 1 April 2025

| Aspect | Detail |
|---|---|
| Portal URL | https://eservices.inforegulator.org.za |
| Email submissions | **No longer accepted** for breach reporting |
| Registration | Responsible parties must register on the portal before they can submit breach notifications |
| Pre-registration | Recommended — register before a breach occurs to avoid delays during incident response |

### s22 notification content

The notification to the IR and data subjects must include:

| Item | s22 reference | Detail |
|---|---|---|
| Sufficient information | s22(5) | Enough information to allow the data subject to take protective measures against the potential consequences of the compromise — in practice, what happened |
| Possible consequences | s22(5)(a) | The possible consequences of the security compromise for the data subject |
| Measures taken | s22(5)(b) | Measures the responsible party intends to take or has taken to address the compromise |
| Recommendations | s22(5)(c) | Recommendations on what the data subject can do to mitigate the adverse effects |
| Identity of unauthorised person | s22(5)(d) | If known — the identity of the unauthorised person who accessed or acquired the PI |
| Form (data subject) | s22(4) | In writing, by mail, e-mail, prominent website notice, news media, or as the IR directs |

### Breach response procedural checklist

| Step | Action | Timeline | Notes |
|---|---|---|---|
| 1 | Detect and contain | Immediately | Technical containment — isolate affected systems, preserve evidence |
| 2 | Assess severity | Within hours | Determine scope: what PI, how many data subjects, nature of compromise |
| 3 | Convene response team | Within hours | IO, IT security, legal, communications, business unit |
| 4 | Determine if notification required | Same day | "Reasonable grounds to believe" — low threshold |
| 5 | Notify IR via eServices portal | **As soon as reasonably possible** | Complete the portal form with all available information |
| 6 | Notify data subjects | **As soon as reasonably possible** after discovery (s22(2)); need not wait for step 5 | Written notice — clear, plain language |
| 7 | Consider SAPS notification | If applicable | Cybercrimes Act s54 (when in force) — 72 hours for ESPs/FIs. Financial institutions listed in Joint Standard 2 of 2024: notify the PA or FSCA within 24 hours of classifying the incident as material (section 8A) |
| 8 | Document and review | Post-incident | Record the incident, response, lessons learned; update breach response plan |
| 9 | Report to IO | Post-incident | IO must include in compliance monitoring and report to head of organisation |

---

## 8. Cybercrimes Act — parallel reporting obligation

### Cybercrimes Act 19 of 2020 — s54

POPIA is not the only statute creating breach reporting obligations. The Cybercrimes Act s54 establishes a **parallel reporting obligation to the South African Police Service (SAPS)** for certain entities.

| Aspect | Detail |
|---|---|
| Who must report | Electronic communications service providers (ESPs) and financial institutions (FIs) |
| What must be reported | Offences in the categories or classes (from Part I of Chapter 2) prescribed by the Minister of Police by Gazette notice (s54(2)) |
| Timeline | Without undue delay and, where feasible, not later than **72 hours** after becoming aware of the offence |
| Reporting to | SAPS, in the prescribed form and manner. There is no CSIRT reporting duty in the Act |
| Status | **Not yet in force** — excluded from commencement by Proclamation R42 of 2021 (GG 45562); no later proclamation. The Minister of Police must also prescribe the offence categories and the reporting form |
| Penalty for failure | Fine not exceeding R50 000 (s54(3)). The s19 sentences (up to 15 years, for s11(1) only) are for the cybercrimes themselves |

### Practical implications

When s54 commences:

1. ESPs and FIs will face **dual reporting obligations** — POPIA s22 (IR notification, "as soon as reasonably possible") and Cybercrimes Act s54 (SAPS notification, 72 hours)
2. The timelines may conflict — POPIA's "as soon as reasonably possible" and the Cybercrimes Act's 72 hours have different starting points and standards
3. Breach response plans must be updated to include SAPS notification procedures
4. s54(1)(b) will require the ESP or FI to preserve information that may assist SAPS. The preservation and disclosure directions in ss41–44 (s41: designated police official, 21 days; s42: magistrate or judge, up to 90 days) are also not yet in force

---

## 8A. Financial-sector incident notification

This is a further obligation, separate from POPIA s22 and Cybercrimes Act s54.

Financial institutions named in **Joint Standard 1 of 2023** (IT governance, in force 15 November 2024) and **Joint Standard 2 of 2024** (cybersecurity and cyber resilience, in force 1 June 2025) must notify the responsible authority of an incident once they classify it as material (JS 2 of 2024 para 9.1). **Joint Notice 2 of 2026**, effective 1 September 2026, sets the form and timing:

- **Within 24 hours** (ordinary hours) after the incident is classified as material — not after detection. A material incident is one with a severe and widespread impact on the institution's operations, its services to customers or the broader financial system and economy.
- **Within 14 calendar days** of that notification — the impact part of the template.
- **Full report and final investigation report** — on timelines agreed with the authority.

Portal: banks (including branches and controlling companies), mutual banks, insurers and controlling companies use the PA's Umoja Portal; collective investment scheme managers, market infrastructures, discretionary and administrative FSPs, Category I FSPs providing investment fund administration services, pension funds, OTC derivative providers, section 13B administrators and credit rating agencies use the FSCA Joint Standards Submission Portal. Being an FSP, credit provider or accountable institution is not enough by itself: check the list. Payment institutions and operators have a separate duty to the SARB: 24 hours, with a report within 48 hours (NPS Directive 1 of 2024). These are separate from POPIA s22.

---

## 9. PAIA manual requirements

### Dual POIA/PAIA mandate

The IO has duties under both POPIA and PAIA. PAIA manual compliance is relevant to the privacy-legal overlay because:

1. The same IO manages both POPIA and PAIA obligations
2. PAIA manual non-compliance indicates broader compliance culture issues
3. PAIA access requests may overlap with POPIA data subject requests

### PAIA manual requirements

| Body type | PAIA section | Requirement |
|---|---|---|
| Public body | s14 | Must compile and make available a manual describing: functions, PI held, access request process, applicable legislation |
| Private body | s51 | Must compile and make available a manual describing: contact details of IO, processing activities, PI held, access request process |

### Compliance rates (PAIA annual reports)

| Body type | Reports submitted | Source |
|---|---|---|
| Public bodies (s32, mandatory) | 2024/25: 358 bodies (33%); 2025/26: 417 of 853 (about 52%) | IR media briefing, 31 August 2026 |
| Private bodies (s83(4), on request) | 2023/24: 34,460; 2024/25: 91,096 (no percentage published) | IR annual report 2024/25 |

No PAIA manual compliance rate published by the IR was found.

### Practical implications

- The IR has conducted assessments of PAIA manual compliance across sectors (including law firms)
- PAIA manual non-compliance is a common finding that weakens the responsible party's overall compliance posture
- The IO must ensure the PAIA manual is current, publicly available, and includes IO contact details

---

## 10. High-risk flags

| # | Flag | Statute | What to check | Enforcement precedent |
|---|---|---|---|---|
| 1 | Breach notification failure or delay | POPIA s22(1) | Was the IR notified via eServices portal? Were data subjects notified? Was notification "as soon as reasonably possible"? | Lancet Labs (R100K fine), DOJ&CD (R5M fine, challenged) |
| 2 | Inadequate security safeguards | POPIA s19(1) | Are technical measures current (patching, encryption, access controls)? Are organisational measures documented? Has a PI impact assessment been conducted? | DOJ&CD (expired security licenses), Dis-Chem (3.6M records, weak passwords), TransUnion (multiple security failures) |
| 3 | IO not registered | POPIA s55(2), s56 | Is the IO registered on the eServices portal? Is a deputy IO designated and registered? Is the IO based in SA? | ~2% private body compliance — IR enforcement focus area |
| 4 | Compliance framework absent or stale | POPIA s8, Regs 2025 | Does a documented compliance framework exist? When was it last reviewed? Does it cover all 8 conditions? Is it "continuously improved" per April 2025 regulations? | DOJ&CD and Dis-Chem ordered to implement compliance frameworks |
| 5 | PAIA manual missing | PAIA s14 (public), s51 (private) | Does a PAIA manual exist? Is it publicly available? Does it include IO contact details? Has an annual PAIA report been submitted? | OUTA assessment, SSA assessment, 17 law firms assessed by IR |
| 6 | eServices portal not registered | IR operational directive | Has the responsible party registered on the eServices portal? Can breach notifications be submitted immediately if needed? | Mandatory since 1 April 2025 — pre-registration recommended |
| 7 | No breach response plan | POPIA s22 | Does a documented breach response plan exist? Does it include IR notification procedures, data subject notification, SAPS notification (for when Cybercrimes Act s54 commences)? | Lancet Labs (R100K fine for not complying with a notice issued over missed notification) |
| 8 | Cybercrimes Act readiness (ESPs/FIs) | Cybercrimes Act s54 | If the entity is an ESP or FI: is a parallel SAPS reporting process documented? Can the 72-hour timeline be met when s54 commences? | Not yet in force — but readiness expected |
