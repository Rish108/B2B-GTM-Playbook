# AI-driven B2B GTM Playbook

**Sell claims, not software: a gated ₹90 crore plan to win India's small hospitals**

**Rishabh Tanwar** · Strategy Manager · B2B go-to-market across industrial product launches, platform GTM programmes and AI-enabled services (Siemens, IndiaMART, WNS)

[One-page site](https://rish108.github.io/B2B-GTM-Playbook/) · [LinkedIn](https://www.linkedin.com/in/rishabhtanwar) 

---

## The case in 60 seconds

**Problem Statement** How should Telecom Leader build a software business for India's roughly 35,000 private hospitals with fewer than 100 beds?

**Recommendation** Enter through insured nursing homes with 10–50 beds. Sell faster insurance claims and fewer billing leaks, not software. Scale through certified local partners. Release ₹90 crore in three gated tranches, starting with a ₹25 crore pilot.

| Base case | FY32 |
|---|---|
| Hospitals live | 7,755 |
| Revenue | ₹248 crore |
| EBITDA | ₹83 crore, positive from FY31 |
| Peak funding | ₹90 crore, in FY30 |
| Return for a 30-bed hospital | 4.2× in year 1 |

**[Read the one-page case →](case/README.md)** · [Executive deck, 15 slides (PDF)](case/telecom-leader-small-hospital-gtm-deck.pdf) · [Backup document, 26 pages (PDF)](case/telecom-leader-small-hospital-gtm-backup.pdf)

## Three things this case shows

### 1. Sell the customer's economics, not the product

A 30-bed hospital gains about ₹15.2 lakh a year from fewer billing leaks, fewer claim deductions, faster claim cash, freed staff time and fewer pharmacy losses, for ₹3.6 lakh all-in. The pitch is a free two-hour audit of the hospital's last 30 discharges, not a software demo.

<img src="assets/charts/roi_30_bed_hospital.png" alt="Waterfall chart: a 30-bed hospital gains 15.2 lakh rupees a year for 3.6 lakh, a 4.2 times return" width="720">

### 2. Distribution is the strategy

Small hospitals are many, scattered and owner-run, so who sells and installs matters more than features. Certified local partners grow from 45% to 60% of new hospitals. At steady state a partner-sold hospital costs ₹88,600 all-in to acquire and pays that back in 6.1 months; a Telecom Leader direct sale costs ₹1.21 lakh and takes 8.4 months.

<img src="assets/charts/unit_economics_by_channel.png" alt="Bar charts: payback and lifetime value to acquisition cost by channel, launch year and steady state" width="720">

### 3. Fund it gate by gate

The plan needs ₹90 crore at its lowest point, so the ask is ₹25 crore now and the rest only when the pilot proves go-live speed, retention and acquisition cost. Volume and price move the result most, so the pilot tests them first.

<img src="assets/charts/cumulative_cash.png" alt="Line chart: cumulative cash by scenario; base case bottoms at minus 90 crore in FY30 and turns positive in FY32" width="720">

## Where my plan is weakest

- **Volume against market size.** At a 15% conversation-to-signature rate (my estimate), 49% of the 29,644 core-market hospitals must hear the pitch in FY30, rising to 58% by FY32. The pilot has to prove conversion before the plan scales.
- **Thin evidence.** 14 of the 30 assumptions are rated Low, including the yearly new-hospital targets and four of the five drivers of the customer's return.
- **Price.** Hospitals refusing to pay is the top risk. A 15% price change moves FY32 EBITDA between ₹62 and ₹104 crore.

<img src="assets/charts/market_coverage.png" alt="Dot and range chart: owner conversations needed each year against the core market of 29,644 hospitals" width="720">

The full list, with what I would ask in week one, is in the [one-page case](case/README.md#where-my-plan-is-weakest).

## How I work

| Rule | Builds on |
|---|---|
| Lead with the answer; every slide title is a sentence | Minto's Pyramid Principle |
| Make explicit where-to-play and how-to-win choices | Lafley and Martin, *Playing to Win* |
| Win one beachhead before the next segment | Moore, *Crossing the Chasm* |
| Find willingness to pay before designing the offer | Ramanujam and Tacke, *Monetizing Innovation* |
| Test unit economics before the P&L | Skok, *SaaS Metrics 2.0* |
| Release money in stages against tests | Cooper, Stage-Gate |

The [playbook](playbook/PLAYBOOK.md) maps all 15 rules to their sources and says where I go further. The [operating model](playbook/OPERATING_MODEL.md) turns the plan into a funnel, a team and a 90-day start.

**AI-assisted, human-checked.** I used an AI research tool to gather sources and draft, then checked every figure against its source page. One check caught a figure credited to the National Health Claims Exchange that in fact described a separate insurer-empanelment programme. The prompts and the review steps are in the [full manual](https://github.com/Rish108/GTM-Manual).

## What's in this repository

| Path | What it is |
|---|---|
| [`case/`](case/) | One-page case, the 15-slide deck and the 26-page backup document |
| [`playbook/PLAYBOOK.md`](playbook/PLAYBOOK.md) | The method: 15 rules mapped to recognised frameworks, and how it changes by GTM motion |
| [`playbook/OPERATING_MODEL.md`](playbook/OPERATING_MODEL.md) | Funnel, market coverage, team size, operating cadence and the first 90 days |
| [`model/gtm_model.xlsx`](model/gtm_model.xlsx) | Excel version of the plan: change the blue cells, pick a scenario |
| [`model/`](model/) | Python models (`gtm_model.py`, `operating_model.py`) and the chart script |
| [One-page site](https://rish108.github.io/B2B-GTM-Playbook/) | The landing page, built from `index.html` and published with GitHub Pages |

Run the models (Python 3.9 or later):

```bash
python model/gtm_model.py          # market, customer return, plan, unit economics, scenarios, sensitivity
python model/operating_model.py    # funnel, coverage, team, direct-channel cost check
pip install -r requirements.txt && python model/make_charts.py   # redraw the charts
```

## The full manual

This repository is the short version. The full working manual, about 17,000 words with templates, research prompts, 14 charts and 26 diagrams, is in **[Rish108/GTM-Manual](https://github.com/Rish108/GTM-Manual)**.

## Disclaimer and licence

An independent interview case built only on public sources and labelled estimates. “Telecom Leader” is a placeholder for a leading Indian telecom provider; the case is not affiliated with or endorsed by any telecom company and uses no internal company data. Figures are model outputs unless a source is given; sources are listed in the [backup document](case/telecom-leader-small-hospital-gtm-backup.pdf), Section 12.

Code: [MIT](LICENSE). Documents, charts and PDFs: [CC BY 4.0](LICENSE-DOCS.md).
