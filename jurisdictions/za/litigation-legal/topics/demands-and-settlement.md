# Demands and Settlement — South African Framework

This overlay covers SA letters of demand, mora, without-prejudice rules, and settlement communication. Loaded by demand-draft, demand-intake, and demand-received when jurisdiction = ZA.

---

## 1. Letter of demand (interpellatio)

In SA law, a letter of demand is not just a strategic tool — it can be a **legal prerequisite** to completing a cause of action.

### When a demand is required

- **Mora ex persona (default by demand):** Where the contract does not specify a fixed due date for performance, the debtor must be placed in mora by a demand (interpellatio). Without the demand, the cause of action may be incomplete and summons premature.
- **Mora ex re (automatic default):** Where the contract sets a fixed due date and time is of the essence, default occurs automatically on non-performance. No demand is required, but one is still good practice.

### Legal consequences of a demand

1. **Places debtor in mora** — completes the cause of action (if mora ex persona)
2. **Starts running of interest** as damages for late performance (mora interest). Where no contractual rate applies, mora and judgment interest run at the statutory prescribed rate (repo + 3.5%; currently 10.75% p.a. from 1 November 2026, by force of s1(2) without a notice: *RAF v Sheriff* [2026] ZASCA 37 paras 41–43), fixed at the time interest began to run (s1(1)) — see `statutes/prescribed-rate-of-interest.yaml` for the current rate and the historical rate path for interest that began running earlier
3. **Evidence of notice** — demonstrates the creditor attempted amicable resolution
4. **Prescription awareness** — the demand date is relevant to prescription analysis (though the demand itself does not interrupt prescription — only service of process does under s15)

### Formal requirements

No rigid statutory form for most demands, but best practice:

| Element | Required content |
|---|---|
| Parties | Creditor and debtor clearly identified (names, addresses, contract reference) |
| Cause of action | Concise description of the legal basis, obligation, relevant dates and amounts |
| Demand | Clear demand for specific performance or payment, with a time period to comply (typically 7-14 days) |
| Consequences | That legal proceedings will or may be instituted without further notice |
| Costs | Demand for costs of the letter (recoverable on taxation in many cases) |
| Banking details | For payment demands |

### Special statutory requirements

- **Organs of state:** Institution of Legal Proceedings Against Organs of State Act — 6-month written notice with prescribed content before suing (s3)
- **National Credit Act (NCA):** an ordinary letter of demand is **not** a s129 notice. No proceedings to enforce a credit agreement may start until a s129(1)(a) notice has been delivered and the s130 periods have passed; the 7-14 days in the table above do not replace them. Detail: `statutes/nca.yaml` (`act_application` and the `enforcement_*` entries).
  - **Applies to** a consumer in default under a credit agreement, including an incidental credit agreement: an overdue account for goods or services with a late fee, interest or a higher late price (s1, s5). It applies to a guarantee only to the extent the Act applies to the principal agreement (s4(2)(c), s8(5)). Check every overdue invoice with an agreed late charge; if only mora interest is claimed, whether it is incidental credit needs its own check.
  - **Does not apply to** the state or an organ of state, parties not at arm's length, a juristic person with assets or turnover of R1 million or more, or a smaller one under a large agreement (s4(1), s9(4)). "Juristic person" includes a partnership and a trust with three or more individual trustees (s1). Other small juristic persons **are** entitled to the notice.
  - **Must state** the default with the actual amount of the arrears (*Amardien v Registrar of Deeds* [2018] ZACC 47 paras 61, 64), and propose that the consumer refer the agreement to a debt counsellor, alternative dispute resolution agent, consumer court or ombud with jurisdiction, to resolve any dispute or agree on a plan to bring payments up to date (s129(1)(a)).
  - **Waiting periods (s130(1)):** when the court is approached, at least **20 business days** in default *and* at least **10 business days** since the notice was delivered, *and* no response from the consumer or a rejection of the proposals. The text does not make one period follow the other. Count under s2(5).
  - **Delivery (s129(5)-(7)):** registered mail, or to an adult person at the location the consumer designated, whichever the consumer chose in writing (s129(6)). Keep proof of delivery to the relevant post office and that the post office notified the consumer, or the recipient's signature. Do not rely on e-mail alone.
  - **If skipped**, the court must adjourn and set out the steps to complete (s130(4)(b)). Where the agreement is under debt review, the notice is a s86(10) notice: only if the consumer is in default, at least 60 business days after the application, and not once the application is filed in a court or the Tribunal (s86(10)(a)-(b), Act 19 of 2014 s26); meanwhile s88(3) bars litigation.
- **Consumer Protection Act:** Notice requirements for certain consumer disputes

---

## 2. Without-prejudice communications

### SA common-law rule

Communications genuinely aimed at settlement are privileged from being tendered in evidence to prove admissions. This is a **common-law rule**, not a statutory rule like US FRE 408.

### Key principles

| Principle | SA position |
|---|---|
| Source | Common law (applied in civil proceedings by Civil Proceedings Evidence Act s42) |
| Label | "Without prejudice" label creates a **rebuttable presumption** of settlement intent, but is not decisive — court examines purpose and context |
| Scope | Covers communications genuinely aimed at settlement — not communications that merely carry the label |
| Waiver | Can be waived by agreement; may be waived impliedly by conduct |
| Exceptions | Without-prejudice communications may be used to prove that a settlement was concluded, or on the issue of costs. An acknowledgment of liability in a without-prejudice communication is admissible solely to show interruption of prescription (Prescription Act s14; *KLD Residential v Empire Earth* [2017] ZASCA 98 para 39) |

### Open vs without-prejudice

| Type | Effect | When to use |
|---|---|---|
| **Open letter** | Admissible in evidence. Admissions and positions stated can be used against the writer in court. | When you want the court to see the demand (e.g., to prove notice, mora, refusal to pay) |
| **Without prejudice** | Privileged from admission into evidence to prove admissions. | When making a settlement offer or inviting compromise — protects admissions made in the course of negotiation |
| **Without prejudice save as to costs** | Privileged on the merits, but may be disclosed on the issue of costs. | Calderbank-style offer: if the recipient rejects and achieves a worse result at trial, the court may penalise them on costs |

### Skill impact

- **demand-draft:** Toggle between open and without-prejudice marking. Default for pure payment demands: open (to prove mora and notice). Default for settlement offers: without prejudice.
- **demand-received:** Assess whether the incoming demand is open or WP. If WP, note that admissions cannot be used in evidence.
- **demand-intake:** Capture the intended marking and explain the consequences.

---

## 3. Prescription and demands

A letter of demand **does not interrupt prescription**. Only service of process interrupts prescription (Prescription Act s15).

However, demands are relevant to prescription analysis because:
- The demand date may establish when the creditor first knew about the claim (s12(3) knowledge)
- An acknowledgement of liability in response to a demand interrupts prescription (s14)
- The demand establishes the date the debtor was placed in mora, which may be relevant to when the cause of action was complete

**Critical point:** Do not rely on a demand letter to "stop the clock" on prescription. Only service of summons (or equivalent process) interrupts prescription.
