# Telecom Leader's small-hospital business: the case on one page

*An independent interview case, November 2026. Built only on public sources and labelled estimates. “Telecom Leader” is a placeholder for a leading Indian telecom provider; the case is not affiliated with or endorsed by any telecom company. Money in ₹ (1 lakh = 100,000; 1 crore = 10 million). Indian fiscal years: FY28 = April 2027 to March 2028.*

**Files:** [Executive deck, 15 slides (PDF)](telecom-leader-small-hospital-gtm-deck.pdf) · [Backup document, 26 pages (PDF)](telecom-leader-small-hospital-gtm-backup.pdf) · [Excel model](../model/gtm_model.xlsx) · [Python models](../model/)

## The brief

Build Telecom Leader's business for small hospitals (fewer than 100 beds) around a hospital information management system: market opportunity, customer proposition, business model, go-to-market and scale-up plan, with assumptions, choices and data made explicit.

## The answer

1. **Where to play.** Hospitals with 10–100 beds: 29,644 of the roughly 35,000 small private hospitals. Start with about 11,100 insured nursing homes with 10–50 beds, where claim losses are sharpest and payers already require online claims.
2. **How to win.** Sell faster claims and fewer billing leaks, not software. A 30-bed hospital gains about ₹15.2 lakh a year for ₹3.6 lakh all-in, a 4.2× return, and recovers its cost in under three months.
3. **The offer.** One per-bed subscription in three tiers (₹500, ₹850 and ₹1,250 per bed a month), with Telecom Leader connectivity bundled. The recommended Growth tier costs a 30-bed hospital about ₹3.1 lakh a year, inside the ₹3–12 lakh market range for 25–100 beds.
4. **Go-to-market.** Certified local partners sell, install and give first-line support, growing from 45% to 60% of new hospitals; associations, insurers and state agencies supply leads; Telecom Leader's own sellers cover 50–100 bed hospitals and chains. Every hospital goes live in 14 days.
5. **Scale-up.** Three clusters, then 8 states, then 18 or more, with ₹90 crore released in three tranches only when each gate's tests are met.

## The numbers

| | Value | Basis |
|---|---|---|
| Market, FY32 | TAM ₹1,797 crore · SAM ₹1,096 crore · target ₹248 crore | Model output; Section 3 of the backup document |
| Revenue per hospital, FY30 | ₹2.8 lakh a year, 62% gross margin | Model output |
| Acquisition cost, all-in, FY30 | ₹90,200 blended; recovered in about six months | Model output |
| Five-year lifetime gross profit ÷ acquisition cost, FY30 | 8.8× (guardrail: at least 3×) | Model output |
| Hospitals live, FY32 | 7,755 (conservative 4,300; aggressive 11,294) | Model output |
| Revenue, FY32 | ₹248 crore (conservative ₹119 crore; aggressive ₹374 crore) | Model output |
| EBITDA, FY32 | ₹83 crore, positive from FY31 | Model output |
| Peak funding | ₹90 crore in FY30 (conservative ₹123 crore; aggressive ₹75 crore) | Model output |

The guardrails follow David Skok's widely used SaaS rules of thumb: lifetime value above three times acquisition cost, and acquisition cost recovered within 12 months ([SaaS Metrics 2.0](https://www.forentrepreneurs.com/saas-metrics-2/)). This case measures lifetime value in gross profit over five years, which is stricter than a revenue-based measure.

<img src="../assets/charts/tam_sam_som.png" alt="Bar chart: TAM 1,797 crore, SAM 1,096 crore and Telecom Leader's FY32 revenue of 248 crore" width="720">

<img src="../assets/charts/revenue_and_ebitda.png" alt="Bar charts: revenue rising to 248 crore and EBITDA turning positive in FY31, base case" width="720">

## Why this beachhead

| Segment | Hospitals | Role |
|---|---|---|
| Insured nursing homes, 10–50 beds | about 11,100 | **Beachhead from FY28**: sharpest claim losses; payback within one billing cycle |
| Cash-led nursing homes, 10–50 beds | about 13,600 | Wave 2 from FY29: owner dashboard, pharmacy and cash control |
| Established hospitals, 50–100 beds | about 5,000 | Telecom Leader direct sales from FY28 |
| Micro nursing homes, under 10 beds | about 5,400 | Not a target: the government's ₹299-a-month outpatient app sets the price |

Segment counts apply bed-size shares from NIPFP research to the 35,000 base case; the insured and digital shares are estimates to test (backup document, Sections 2 and 3).

## The plan, gate by gate

```mermaid
%%{init: {"themeVariables": {"lineColor": "#666666"}}}%%
flowchart TB
  G1["Gate 1 · Pilot<br/>₹25 crore · Dec 2026 – Sep 2027<br/>150 hospitals · 3 clusters"] --> T1("Release test<br/>median go-live ≤ 21 days<br/>3-month retention ≥ 95%<br/>NPS ≥ 40<br/>acquisition cost ≤ ₹1.2 lakh")
  T1 -- met --> G2["Gate 2 · Scale<br/>₹35 crore · Oct 2027 – Sep 2028<br/>1,200 hospitals · 8 states"]
  G2 --> T2("Release test<br/>partners bring ≥ 50% of new<br/>payback ≤ 12 months<br/>annual churn ≤ 12%<br/>gross margin ≥ 55%")
  T2 -- met --> G3["Gate 3 · National<br/>₹30 crore · Oct 2028 – Mar 2030<br/>3,800 hospitals · 18+ states"]
  T1 -- missed --> FIX["Fix the offer or stop<br/>before more money<br/>is released"]
  T2 -- missed --> FIX
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  classDef warn fill:#fdecec,stroke:#ec4647,color:#191919
  class G1,G2,G3 key
  class T1,T2 soft
  class FIX warn
```

The full release tests for each gate are in the backup document, Section 10.

## Where my plan is weakest

1. **The volume targets are aggressive for the size of the market.** The plan signs 9,400 hospitals in five years, 32% of the core market. At a 15% conversation-to-signature rate, 49% of core-market hospitals must hear the pitch in FY30 and 58% in FY32; at 10%, it is 74% and 88% ([operating model](../playbook/OPERATING_MODEL.md)). The conversion rates are my estimates. If the pilot shows lower conversion, the targets should come down before Gate 2, not the other way round.
2. **The evidence is thin where it matters most.** 14 of the 30 assumptions are rated Low, including the yearly new-hospital targets and four of the five drivers of the customer's return. Each one is tied to a pilot measurement.
3. **Price is the biggest single risk.** If hospitals will not pay, nothing else works. A 15% price change moves FY32 EBITDA between ₹62 and ₹104 crore; a 30% change in new hospitals moves it between ₹44 and ₹122 crore.

   <img src="../assets/charts/sensitivity_tornado.png" alt="Tornado chart: FY32 EBITDA when one driver changes; volume and price move it most" width="680">

4. **One accounting choice is conservative.** Onboarding fees count as revenue but not as gross profit, while implementation is charged at full cost. Letting the fee offset go-live work would raise FY32 EBITDA from ₹83 to ₹91 crore and cut peak funding from ₹90 to ₹77 crore. Both figures are shown so the reader can choose.
5. **Direct sales economics depend on seller productivity.** The direct-channel acquisition budget covers sellers' pay only if each seller closes about 22 or more hospitals a year at about ₹18 lakh loaded cost (my estimates). That is a pilot measurement, not a given.

## What I would ask in week one

1. Which product partner, and on what terms: exclusivity below 100 beds, roadmap commitments, and who owns the customer and the data?
2. How many hospitals in the three pilot clusters already buy Telecom Leader connectivity, and through which sales teams?
3. What do Telecom Leader's existing enterprise and SME sellers already sell to hospitals, and at what win rates?
4. Which insurers and third-party administrators would co-fund claims readiness, given that cleaner claims cut their own costs?
5. Can Telecom Leader's field teams install connectivity within three days in tier-2 and tier-3 towns?
6. What payback period and funding limits does the group set for new small-business ventures?
7. Which data-protection commitments will hospitals ask for in contracts?

## How the work was done

- Research from public sources only, logged with dates; every figure is either sourced or labelled as an estimate with a confidence rating.
- One model behind every number: [`gtm_model.py`](../model/gtm_model.py), with an [Excel version](../model/gtm_model.xlsx) that matches it in all three scenarios.
- An AI research tool helped gather sources and draft; every figure was checked against its source page before submission.
- The method is in the [playbook](../playbook/PLAYBOOK.md); the full working manual is in [Rish108/GTM-Manual](https://github.com/Rish108/GTM-Manual).

**Sources:** listed in full in the [backup document](telecom-leader-small-hospital-gtm-backup.pdf), Section 12, and in the [full manual](https://github.com/Rish108/GTM-Manual/blob/main/GTM_STUDY_MANUAL.md#12-sources), Section 12.
