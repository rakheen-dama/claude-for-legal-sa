# E-Commerce and Digital — South African Framework

This overlay covers the Electronic Communications and Transactions Act 25 of 2002 (ECTA) and its interaction with the CPA and POPIA for digital transactions. It is loaded by launch-review, marketing-claims-review, and is-this-a-problem skills when jurisdiction = ZA.

---

## 1. ECTA mandatory disclosures (s43)

Any person who offers goods or services for sale by way of an electronic transaction must make the following information available to consumers on their website or platform in a manner that is easily accessible:

| Disclosure | ECTA section | Detail |
|---|---|---|
| Full name and legal status | s43(1)(a) | Company name, registration number, whether (Pty) Ltd, CC, sole proprietor, etc. |
| Physical address and telephone number | s43(1)(b) | Street address — not a PO Box; number where the supplier can be contacted |
| Website and email address | s43(1)(c) | Must be current and monitored |
| Membership of self-regulatory or accreditation body, with its contact details | s43(1)(d) | E.g., DMASA, ARB, industry association |
| Code of conduct to which the supplier subscribes, and how to access it | s43(1)(e) | If any |
| In the case of a legal person: registration number, names of office bearers, place of registration | s43(1)(f) | — |
| Physical address for receiving legal service of documents | s43(1)(g) | Must accept physical service |
| Description of main characteristics of goods or services | s43(1)(h) | Sufficient to enable informed decision |
| Full price including transport, taxes, fees | s43(1)(i) | All-inclusive price — no hidden charges at checkout |
| Payment method | s43(1)(j) | Accepted payment methods |
| Terms of agreement, including guarantees, and how to access, store and reproduce them | s43(1)(k) | Must be available before transaction |
| Time within which goods will be dispatched or services rendered | s43(1)(l) | Must state delivery timeline |
| How and for how long consumers can access a full record of the transaction | s43(1)(m) | Manner and period |
| Return, exchange, and refund policy | s43(1)(n) | Clear terms for returns |
| Alternative dispute resolution code to which the supplier subscribes | s43(1)(o) | If any, and how to access it |
| Security procedures and privacy policy | s43(1)(p) | How payment and personal data are secured |
| Minimum duration of ongoing or recurring agreements | s43(1)(q) | Where appropriate |
| Consumer's s44 cooling-off rights | s43(1)(r) | Where s44 applies |

### Remedy for non-compliance (s43(3)-(6))

Non-compliance with s43(1) or (2) is not a criminal offence under ECTA. If the supplier fails to make the disclosures or to give the review-and-correct opportunity, the consumer may cancel within 14 days of receiving the goods or services (s43(3)); the consumer returns the performance (or stops using the services) and the supplier refunds all payments less the direct cost of returning the goods (s43(4)). Separately, the supplier must use a sufficiently secure payment system (s43(5)) and is liable for damage the consumer suffers if it does not (s43(6)). Consumers may complain to the National Consumer Commission (s49). Beyond the statutory remedy, failure to make required disclosures may undermine the enforceability of the terms and conditions of the online transaction, as the consumer may argue they did not have the information necessary to make an informed decision.

---

## 2. Transaction mechanics

### Review and correct (s43(2))

Before a consumer completes an electronic transaction, the supplier must provide an opportunity for the consumer to:

1. Review the entire transaction.
2. Correct any mistakes.
3. Withdraw from the transaction before final confirmation.

A single "Place Order" button without a review step may violate this requirement. Best practice: a summary page showing all items, pricing, terms, and delivery details with an explicit "Confirm" action.

### Cooling-off period (s44)

A consumer may cancel an electronic transaction without reason or penalty within 7 days after receiving the goods or concluding the service agreement. The supplier must refund all payments within 30 days of cancellation.

This right cannot be excluded by contract (s48). It is not limited to direct marketing, but it does not apply to the transactions listed in s42(2) (e.g. financial services, auctions, everyday foodstuffs delivered to the home, services begun with consent within the 7 days, made-to-order or perishable goods, unsealed software, gaming and lottery services, date-specific travel, accommodation, catering and leisure). Where s44 applies, CPA s16 does not (CPA s16(1)).

### Performance within 30 days (s46)

Unless the parties have agreed otherwise, the supplier must execute the order within 30 days after the day on which the order was placed. If the supplier is unable to perform, the consumer must be notified and all payments refunded within 30 days.

### Refund obligations

Where a consumer exercises the cooling-off right or the supplier fails to perform within 30 days:

- The supplier must refund all amounts paid.
- Refund must be made within 30 days.
- The consumer bears only the direct cost of returning goods (unless the goods are defective or not as described).

---

## 3. Spam and unsolicited communications

The following frameworks regulate electronic direct marketing in South Africa. ECTA s45 (opt-out spam rule) was repealed by the POPIA Schedule with effect from 30 June 2021 and must not be relied on.

### POPIA s69

- Direct marketing by means of unsolicited electronic communications (including email, SMS, push notifications) is prohibited unless:
  - The data subject has given consent (opt-in), **or**
  - The data subject is a customer whose contact details were obtained in the context of the sale of a product or service, the marketing is for the responsible party's own similar products or services, and the data subject was given a reasonable opportunity to object, free of charge, when the information was collected and on each marketing communication (s69(3)).
- This "existing customer" exception is the SA equivalent of a soft opt-in.
- Where consent is needed, the responsible party may approach a data subject who has not previously withheld consent only once to request it (s69(2)), on a form substantially similar to Form 4 or in any other expedient manner, free of charge (POPIA Regulations reg 6.1, as amended in 2025). Opt-out is not consent (reg 6.4).
- The data subject must be able to opt out at no cost and with no conditions.
- Every direct marketing communication must identify the sender (or the person on whose behalf it is sent) and give an address or other contact details to which an opt-out request may be sent (s69(4)).

### CPA s11 and Regulation 4 (opt-out registry)

- Under the CPA Amendment Regulations, 2026 (GN R7380, GG 54521, effective 15 April 2026), a direct marketer must register with the National Consumer Commission (NCC), renew annually, cleanse its database monthly and not market to a consumer with a relevant pre-emptive block (reg 4(7)); it may not contact consumers for direct marketing unless registered (reg 4(7)(j)).
- NCC phasing: registration 15 September to December 2026; cleansing December 2026 to April 2027; consumer blocks from May 2027. NCC compliance guidelines are draft (GG 55465).
- This applies in addition to POPIA s69 consent.

### DMASA Code of Conduct

The Direct Marketing Association of Southern Africa administers a code of practice aligned with POPIA. Membership is voluntary but widely adopted. The DMASA Code adds operational standards for suppression list management, frequency caps, and consent record-keeping.

### Practical overlap

| Scenario | POPIA s69 | DMASA Code |
|---|---|---|
| New prospect, no prior relationship | Requires prior opt-in consent; sender identity + opt-out contact details | Consent record required |
| Existing customer, similar product | Soft opt-in permitted; must offer opt-out; sender identity + opt-out contact details | Suppression list check |
| Customer who opted out | Prohibited | Suppression list enforced |
| SMS/push notification (not email) | POPIA s69 applies (any electronic medium) | DMASA covers all direct marketing channels |

---

## 4. The triple-compliance problem

For any online business operating in South Africa, three statutes apply in parallel to digital transactions:

- **ECTA** — governs the electronic transaction mechanics, disclosures, and cooling-off.
- **CPA** — governs the consumer protection aspects: unfair terms, product quality, misleading marketing, plain language.
- **POPIA** — governs the collection, processing, and storage of personal information.

Compliance with one does not excuse non-compliance with the others. A common mistake is assuming that an ECTA-compliant checkout also satisfies CPA s49 (notice of adverse terms) or POPIA s18 (notification to data subject). Each has its own requirements.

### Practical compliance checklist

| Requirement | ECTA | CPA | POPIA |
|---|---|---|---|
| Disclosure of identity and contact details | s43(1)(a-g) | s22 (plain language) | s18(1)(a) (responsible party identity) |
| Full pricing disclosed before transaction | s43(1)(i) | s23 (right to information in plain language) | — |
| Terms and conditions available before transaction | s43(1)(k) | s49 (adverse terms conspicuously drawn to attention) | — |
| Right to cancel / cooling-off | s44 (7 days, e-commerce; s42(2) exclusions) | s16 (5 business days, direct marketing; not where ECTA s44 applies) | — |
| Privacy policy / data processing notice | s43(1)(p) (security + privacy) | — | s18 (full data subject notification) |
| Complaint mechanism | s43(1)(o) (ADR code, if any); s49 (complaint to NCC) | s69-71 (complaint resolution) | s74 (complaint to Information Regulator) |
| Consent for marketing | — (s45 repealed) | — | s69 (opt-in or existing customer exception) |
| Record-keeping | s16 (data messages) | s26 (sales records) | s14 (retention limitation) |

---

## 5. High-risk flag checklist

| Flag | Why high-risk | What to check |
|---|---|---|
| **ECTA e-commerce disclosure failures (s43-49)** | Consumer may cancel within 14 days and recover payments (s43(3)-(4)); civil liability for insecure payment system (s43(5)-(6)). Not a criminal offence. Non-compliance undermines T&C enforceability. ECTA and CPA otherwise apply in parallel, but CPA s16 does not apply where ECTA s44 applies (CPA s16(1)). | Physical address disclosed? Full pricing? Complaint procedure? Security/privacy disclosures? Review-and-correct step? Cooling-off honoured? 30-day performance? |
