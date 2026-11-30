# Skill Router — South African Product Law Overlay

When jurisdiction = ZA, skills load the topic overlays and statute files listed below.

Topic files resolve to: `jurisdictions/za/product-legal/topics/{name}.md`
Statute files resolve to: `jurisdictions/za/statutes/{name}.yaml`

```yaml
launch-review:
  topics: [consumer-protection, advertising-and-claims, e-commerce-and-digital, sector-regulatory-map, content-and-minors, fintech-and-credit]
  statutes: [cpa, ecta, popia, competition, lotteries, merchandise-marks, films-publications, childrens-act, national-gambling, nca, fica, fsr]

marketing-claims-review:
  topics: [advertising-and-claims, e-commerce-and-digital]
  statutes: [cpa, ecta, lotteries, merchandise-marks, competition]

feature-risk-assessment:
  topics: [consumer-protection, sector-regulatory-map, content-and-minors, fintech-and-credit]
  statutes: [cpa, popia, ecta, films-publications, childrens-act, national-gambling, nca, fica, fsr]

is-this-a-problem:
  topics: [consumer-protection, advertising-and-claims, sector-regulatory-map, fintech-and-credit]
  statutes: [cpa, popia, ecta, competition, nca, fica, fsr]

cold-start-interview:
  topics: []
  statutes: [cpa, ecta, popia, nca, fica, competition]
```
