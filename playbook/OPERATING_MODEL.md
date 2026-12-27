# The operating model: what the plan takes on the ground

A plan says how many customers to win; an operating model says how many conversations, people and reviews that takes. This page turns the Telecom Leader base case into a funnel, a team, a cadence and a first 90 days. Numbers come from [`model/operating_model.py`](../model/operating_model.py) and the "Operating model" sheet of the [Excel model](../model/gtm_model.xlsx).

**What it shows**

- **Market coverage, not sales capacity, looks like the binding constraint.** From FY30 about half of all core-market hospitals must hear the pitch every year.
- **The team stays small because partners carry the field work.** Telecom Leader needs about 41 GTM staff at full pace in FY30 and 61 by FY32; partners supply about 100 implementers and 65 sellers.
- **Direct sales pay for themselves only above a productivity floor** of about 22 hospitals per seller a year.

The conversion and productivity inputs are my estimates (Low confidence). The pilot's first job is to replace them with measured rates.

## 1. The funnel, worked back from the plan

Stages follow the sales playbook in the case: an owner conversation, a free two-hour claims audit, a demo on the hospital's own data, a proposal, a signature.

| Stage | Conversion to next | FY28 | FY29 | FY30 | FY31 | FY32 |
|---|---|---:|---:|---:|---:|---:|
| Owner conversations | 50% accept the audit | 4,000 | 10,000 | 14,667 | 16,667 | 17,333 |
| Free claims audits | 80% go to a demo | 2,000 | 5,000 | 7,333 | 8,333 | 8,667 |
| Demos on own data | 75% get a proposal | 1,600 | 4,000 | 5,867 | 6,667 | 6,933 |
| Proposals | 50% sign | 1,200 | 3,000 | 4,400 | 5,000 | 5,200 |
| **Signed hospitals** | 15% of conversations | **600** | **1,500** | **2,200** | **2,500** | **2,600** |

## 2. The coverage check

| | FY28 | FY29 | FY30 | FY31 | FY32 |
|---|---:|---:|---:|---:|---:|
| Conversations ÷ core market (29,644 hospitals) | 13% | 34% | 49% | 56% | 58% |
| Same, if conversion is 10% | 20% | 51% | 74% | 84% | 88% |
| Same, if conversion is 25% | 8% | 20% | 30% | 34% | 35% |
| Hospitals ever signed ÷ core market | 2% | 7% | 15% | 23% | 32% |

<img src="../assets/charts/market_coverage.png" alt="Dot and range chart: owner conversations needed each year against the core market of 29,644 hospitals" width="720">

**What it means.** The plan signs 32% of the core market within five years. That is achievable only if conversion is at least in the mid-teens and referrals bring hospitals back for a second look. Conversion is the first number the pilot must measure; if it comes in near 10%, the FY30–FY32 targets should be cut before Gate 2.

## 3. The team

| People at full pace | FY28 | FY29 | FY30 | FY31 | FY32 | Basis |
|---|---:|---:|---:|---:|---:|---|
| Partner firms | 35 | 80 | 120 | 130 | 140 | Case roadmap to FY30; estimate after |
| Partner sellers | 14 | 36 | 54 | 63 | 65 | 40 wins a year each, less 20% for ramp-up and turnover |
| Certified implementers | 24 | 60 | 88 | 100 | 104 | 25 go-lives a year each (case backup document, Section 9) |
| **Telecom Leader direct sellers** | 7 | 14 | 17 | 18 | 19 | 36 wins a year each, less 20% |
| **Telecom Leader partner managers** | 4 | 8 | 12 | 13 | 14 | One per 10 partner firms |
| **Telecom Leader customer-success managers** | 2 | 5 | 12 | 20 | 28 | One per 250 live hospitals |
| **Telecom Leader GTM headcount** | **13** | **27** | **41** | **51** | **61** | Sum of the three Telecom Leader rows |

Implementers and partner sellers sit mostly with partners and are paid through partner margins (20% of year-1 fees plus a fixed fee per go-live), so they do not add to Telecom Leader's fixed costs.

<img src="../assets/charts/channel_mix.png" alt="Stacked bar chart: share of new hospitals by channel, with certified partners rising from 45% to 60%" width="720">

**Who does what**

R = responsible, A = accountable, C = consulted.

| Activity | Telecom Leader direct sales | Telecom Leader partner managers | Certified partners | Telecom Leader field team | Telecom Leader customer success | Product partner |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Leads from associations, insurers and state agencies | C | A | R | | | |
| Claims audit, demo, proposal: 10–50 beds | | A | R | | | C |
| Claims audit, demo, proposal: 50–100 beds and chains | A, R | | C | | | C |
| Connectivity and devices (days 1–3) | | | C | A, R | | |
| Set-up, data migration, training, go-live (days 3–14) | | A | R | C | | C |
| First-line support | | A | R | | C | |
| Second- and third-line support | | | | | A | R |
| Day-45 value review with the owner | C | | R | | A | |
| Renewals and upgrades | | | C | | A, R | |
| Partner certification, scorecards, commission clawback | | A, R | C | | C | |

## 4. Does the direct channel pay for itself?

| | FY28 | FY29 | FY30 | FY31 | FY32 |
|---|---:|---:|---:|---:|---:|
| Direct-channel acquisition budget (₹ crore) | 1.98 | 4.00 | 5.01 | 5.02 | 5.06 |
| Direct sellers' pay at ₹18 lakh loaded cost (₹ crore) | 1.26 | 2.52 | 3.06 | 3.24 | 3.42 |
| Pay as a share of the budget | 64% | 63% | 61% | 65% | 68% |
| Break-even wins a year per seller | 20 | 21 | 22 | 22 | 23 |

The budget is the plan's direct acquisition cost (₹1.1 lakh per hospital in FY28, falling 3% a year) times direct wins. Pay takes about two-thirds of it, leaving the rest for travel, demos and events. If a direct seller closes fewer than about 22 hospitals a year, the plan's direct acquisition cost is understated.

## 5. Operating cadence

| Forum | When | Who | Decides |
|---|---|---|---|
| Cluster pipeline and go-live review | Weekly | Cluster lead, partner managers, partners | Stuck deals, go-lives at risk, field capacity |
| Partner scorecard review | Monthly | Partner managers | Certification, incentives, clawbacks |
| Business review | Monthly | Business head and functional leads | Leading and lagging KPIs against plan; corrective actions |
| Gate review | At each gate | Business head, group finance, sponsor | Release, hold or stop the next tranche against the release tests |

**The KPI tree.** Leading indicators (left, light boxes) move the lagging results (middle, darker boxes), which drive EBITDA and the funding need. The monthly review reads it left to right.

```mermaid
%%{init: {"themeVariables": {"lineColor": "#666666"}}}%%
flowchart LR
  l1["Owner conversations"] --> g1["New hospitals"]
  l2["Audit and demo-to-close rates"] --> g1
  l3["Days to go-live"] --> g2["Churn and net<br/>revenue retention"]
  l4["Share of bills raised<br/>in the system"] --> g2
  l5["Module adoption"] --> g3["Revenue per hospital"]
  g1 --> E{{"EBITDA and<br/>peak funding"}}
  g2 --> E
  g3 --> E
  g4["Contribution margin"] --> E
  classDef lead fill:#eef3fb,stroke:#84b9f3,color:#191919
  classDef lag fill:#c9dcf5,stroke:#1b64be,color:#191919
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  class l1,l2,l3,l4,l5 lead
  class g1,g2,g3,g4 lag
  class E key
```

## 6. The first 90 days (December 2026 – February 2027)

From the case (deck slide 15):

1. Appoint a business head and a core team of about 20.
2. Sign the product agreement and the price book.
3. Confirm the three pilot clusters (Pune–Nashik, Lucknow–Kanpur, Hyderabad–Warangal) with hospital-registry and insurer-registry data.
4. Sign 15 partners, the hospital association and two third-party administrators.
5. Line up 30 lighthouse hospitals for April 2027.

Added by the operating model:

6. Set up the pipeline in a CRM with the five funnel stages above, so conversion is measured from the first conversation.
7. Publish the partner certification standard, scorecard and commission terms before the first partner is signed.
8. Stand up the weekly cluster review and the monthly KPI pack, with the coverage check as a standing item.

## Assumptions

| Assumption | Value | If it is wrong |
|---|---|---|
| Overall conversion, conversation to signature | 15% (50% × 80% × 75% × 50%) | At 10%, FY32 needs 88% of the core market to hear the pitch: cut volume targets. At 25%, coverage falls to 35% and the plan is comfortable. |
| Partner seller productivity | 40 wins a year | Lower productivity means more partner sellers or slower growth; partner economics need rechecking. |
| Telecom Leader direct seller productivity and cost | 36 wins a year at ₹18 lakh loaded | Below about 22 wins a year, direct acquisition cost in the plan is understated. |
| Capacity lost to ramp-up and turnover | 20% | Higher turnover raises headcount roughly in proportion. |
| Customer-success coverage | 250 live hospitals per manager | At 150, FY32 needs about 46 managers instead of 28. |
| Partner firms per manager | 10 | At 6, FY32 needs about 24 partner managers instead of 14. |

All six are my estimates and rated Low. The model recalculates every table on this page when you change them: edit `OPERATING` in `operating_model.py`, or the operating-model inputs in the Excel model.
