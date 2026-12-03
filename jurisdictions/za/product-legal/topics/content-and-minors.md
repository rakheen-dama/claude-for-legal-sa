# Content and Minors — South African Framework

This overlay covers the Films & Publications Act 65 of 1996, Children's Act 38 of 2005, POPIA children's data provisions, gambling/gamification regulation, and online safety obligations. It is conditionally loaded by launch-review (children/gaming sectors) and feature-risk-assessment skills when jurisdiction = ZA and product touches children, content, or gaming.

---

## 1. Films & Publications Act framework

### Content classification

The Films & Publications Act establishes a mandatory content classification system administered by the Film and Publication Board (FPB). All films, games, and certain publications distributed in South Africa must be classified before distribution.

Classification categories:

| Rating | Meaning | Restriction |
|---|---|---|
| A | All ages | None |
| PG | Parental guidance | Advisory — not restricted |
| 7-9PG | Not suitable for children under 7-9; parental guidance | Advisory |
| 10 | Not suitable for children under 10 | Advisory |
| 10-12PG | Not suitable for children under 10-12; parental guidance | Advisory |
| 13 | Not suitable for children under 13 | Restricted |
| 16 | Not suitable for persons under 16 | Restricted — age verification required |
| 18 | Not suitable for persons under 18 | Restricted — age verification required |
| X18 | Restricted to adults only | May only be distributed through licensed premises |
| XX | Refused classification — prohibited | Distribution is a criminal offence |

### Online content amendments (2019)

The Films and Publications Amendment Act 11 of 2019 (in force 1 March 2022) extended the classification framework to online content:

- **Online distributors** must register with the FPB if they distribute or exhibit content to the public in South Africa.
- **Content that must be classified** includes films, games, and certain user-generated content that contains classifiable elements (violence, sexual content, language, drug use).
- **Pre-classification exemption** — certain categories of online content are exempt from pre-classification but remain subject to complaint-driven classification.

### Age-gating obligations

Platforms distributing classified content must implement age-gating mechanisms appropriate to the classification:

- Content rated 16 or 18 — age verification before access.
- Content rated X18 — distribution only through licensed premises (physical or online equivalent with robust age verification).
- The FPB has not prescribed specific age verification technology, but the obligation is to take reasonable steps to prevent minors from accessing restricted content.

### Takedown obligations

Online platforms must comply with takedown procedures for:

- Content classified XX (prohibited).
- Child sexual abuse material (CSAM) — zero tolerance; immediate removal and reporting to SAPS and FPB.
- Revenge pornography / non-consensual intimate images — criminalised under the Cybercrimes Act.

---

## 2. Children's Act obligations

### Best interests standard

The Children's Act 38 of 2005 establishes that the best interests of the child are paramount in all matters concerning the child (s9). This constitutional standard applies to product design decisions affecting children.

### Parental consent and capacity

- A child is any person under the age of 18 (Children's Act s1).
- Children have evolving capacity — the Act recognises that children of different ages have different levels of understanding and decision-making ability.
- For significant decisions affecting children, the consent of a parent, guardian, or care-giver is required.
- This intersects with POPIA's "competent person" concept (see section 3 below).

### Reporting obligations

Any person who has knowledge, reasonable belief, or suspicion that a child has been abused or is in need of care and protection must report this to a designated child protection organisation, the provincial Department of Social Development, or a police official (s110). This obligation applies to platform operators who become aware of child exploitation through their systems.

---

## 3. POPIA children's data (s34-35)

### Special processing conditions

POPIA imposes heightened requirements for processing personal information of children:

- **Definition of child** — a natural person under the age of 18 years who is not legally competent, without the assistance of a competent person, to take any action or decision in respect of any matter concerning him- or herself (s1).
- **Prohibition** — processing of a child's personal information is prohibited unless specific conditions are met (s34).
- **Competent person consent** — processing is permitted if a competent person (parent, guardian, or other person with legal authority) consents on behalf of the child (s35(1)(a)).
- **Other grounds** — processing may also be permitted if necessary for the establishment, exercise or defence of a right or obligation in law (s35(1)(b)), to comply with an obligation of international public law (s35(1)(c)), for historical, statistical, or research purposes where the s35(1)(d) safeguards are met, or if the information was deliberately made public by the child with consent of a competent person (s35(1)(e)).

### Prior authorisation from Information Regulator

Prior authorisation is required before transferring children's personal information to a third party in a foreign country that does not provide an adequate level of protection (s57(1)(d), read with s72). Section 57 does not require it for processing children's data within South Africa: s57(1)(c) is about credit reporting. Processing that meets none of the s35(1) grounds needs a separate authorisation from the Information Regulator under s35(2) (public interest and appropriate safeguards, by notice in the Gazette).

### Practical implications for product design

- **Age screening** — products accessible to children must implement mechanisms to identify child users and obtain competent person consent before processing their personal information.
- **Consent architecture** — the consent mechanism must be designed to obtain verifiable consent from a competent person, not merely the child clicking "I agree."
- **Data minimisation** — heightened obligation to collect only the minimum personal information necessary when the data subject is a child.
- **Purpose limitation** — personal information of children must not be processed for purposes beyond what was consented to, particularly for marketing, profiling, or behavioural targeting.

---

## 4. Gambling and gamification

### National Gambling Act 7/2004

The National Gambling Act has no list of permitted games. It defines gambling activities (bets and wagers, totalisator bets, bingo and other gambling games, and amusement games where provincial law requires a licence: s3) and makes any gambling activity unlawful unless it is licensed, permitted social gambling, or an informal bet (s8). The main licensed forms are:

- Casino games (licensed by provincial boards).
- Horse racing and betting (licensed by provincial boards).
- Limited payout machines (licensed by provincial boards).
- Bingo (licensed by provincial boards).
- Sports betting (licensed by provincial boards).
- National lottery and other lotteries (regulated by the Lotteries Act, not the National Gambling Act: NGA s2).

### Online gambling

Section 11 of the National Gambling Act 7 of 2004 prohibits engaging in or making available an "interactive game" (a gambling game played over the internet) except as authorised by that Act or another national law. No national law authorises it: the National Gambling Amendment Act 10 of 2008 has never been brought into operation and the Interactive Gambling Regulations were published only as a draft in 2009 (GG 31956). Online casino-style gaming offered to SA users, including from offshore, is therefore unlawful (ss8 and 11; *Casino Enterprises v Gauteng Gambling Board* [2011] ZASCA 155), with a fine of up to R10 million or 10 years' imprisonment (ss82-83). Advertising it is prohibited (s15(1)).

Betting is treated differently. A bet or wager with a bookmaker is not a "gambling game" (s5(2)(a)), so s11 does not reach it; it needs a provincial licence (s8). The NGB treats online sports betting with a licensed bookmaker as an exception to the prohibition.

Bets on casino-game outcomes (e.g., roulette) are unlawful for Gauteng bookmakers under the Gauteng Gambling Act (*Portapa v Casino Association of South Africa* [2025] ZASCA 158; leave to appeal refused by the Constitutional Court, CCT 343/25, 18 December 2025). Outside Gauteng the position is unsettled: the NGB treats such offerings as prohibited, at least one provincial board (Eastern Cape) disagrees, and the dispute has been escalated to the National Gambling Policy Council. Check the provincial law, the licence and current NGB notices.

### Gambling advertising (s15)

A gambling activity may not be advertised in a false or misleading way, if it is unlawful, or in a manner intended to target or attract minors; advertisements must carry the prescribed warning (s15, regulation 3). Section 16 deals with gambling debts, not advertising.

### Loot box risk analysis framework

Loot boxes and similar randomised in-game purchase mechanics occupy a grey area under SA law. The analysis turns on whether the mechanic constitutes "gambling" under the National Gambling Act:

| Element | Gambling Act definition | Loot box analysis |
|---|---|---|
| **Consideration** | Payment or stake | Purchase price of loot box = consideration |
| **Chance** | Outcome determined by chance | Randomised contents = chance element |
| **Prize** | Money or money's worth | In-game items with no cash-out = weaker; tradeable/sellable items = stronger |

If loot box contents can be traded, sold, or converted to real-world value, the mechanic more closely resembles gambling. If contents are purely cosmetic and non-transferable, the gambling classification is weaker but not eliminated.

### Prize mechanics

Any mechanic where users pay to participate and may win prizes of value must be assessed against:

1. **National Gambling Act** — is this a gambling activity (s3)? A gambling game is played for consideration with a chance of a pay-out, the result decided by skill, chance or both (s5). If yes, it is unlawful without a licence (s8).
2. **Lotteries Act** — is this an unlawful lottery? (Distribution of prizes by lot or chance, s1; consideration is not an element.)
3. **CPA s36** — can this be structured as a lawful promotional competition? (No consideration beyond an ordinary-price purchase or entry transmission cost + rules + disclosure = lawful.)

The safest approach: comply with CPA s36 and regulation 11, and avoid any mechanic that requires payment for a chance to win beyond an ordinary-price purchase of goods or services.

---

## 5. Online safety features

### Protection from Harassment Act 17/2011

The Act allows victims of harassment, including cyberbullying and online harassment, to obtain protection orders from a Magistrate's Court. It does not require platforms to provide reporting, blocking or muting tools. A court may direct an electronic communications service provider (as defined in the Act: licensed or exempt under the Electronic Communications Act) to furnish information identifying the sender, by affidavit, within five ordinary court days (s4). Platforms must comply with court directions addressed to them. Reporting, blocking and muting features are good practice, not a requirement of this Act.

### Cybercrimes Act 19/2020 — harmful communications

The Cybercrimes Act criminalises the disclosure of harmful data messages, including:

- Messages inciting damage to property or violence (s14).
- Messages threatening persons with damage to property or violence (s15).
- Non-consensual disclosure of data messages of intimate images (s16).

The Act does not require platforms to provide reporting or blocking tools or to moderate content. Court orders to remove or disable access, and to furnish particulars (ss20-23), and the reporting duty in s54 are not yet in force (Proclamation R42 of 2021); s54 will not require monitoring (s54(4)).

### Films and Publications Act — where moderation and reporting duties do apply

- **Child-oriented services (s24C(2))** — a contact service (including chat rooms) or content service specifically targeted at children must moderate and take reasonable steps against its use for offences against children, display safety messages children understand, provide a mechanism for children to report suspicious behaviour in a chat room, report information indicating an offence against a child to SAPS and, where technically feasible, provide information on filtering and blocking tools. Breach: fine up to R50 000 or six months, or both.
- **Internet service providers (s27A)** — registration with the FPB and reasonable steps against child pornography; on knowledge of listed prohibited content, prevent access, report to SAPS and preserve evidence.

For other user-generated content platforms, reporting, blocking, moderation and SAPS co-operation processes are good practice rather than a requirement of these Acts.

### Platform design considerations

Products directed at or accessible to children should implement safety-by-design principles:

- Default privacy settings (profiles not publicly visible).
- Restricted direct messaging capabilities for minor users.
- Content filtering appropriate to the user's age.
- Parental controls and oversight mechanisms.
- Clear and accessible reporting mechanisms designed for children.
- Response protocols for CSAM discovery (immediate removal, FPB and SAPS notification).
