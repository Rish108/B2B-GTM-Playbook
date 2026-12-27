# The playbook: how I build a B2B go-to-market strategy

This is the short form of my method: the order of work, 15 rules with the frameworks they build on, how the method changes by GTM motion, and how I keep the evidence honest. Each rule points to where it shows in the [Telecom Leader case](../case/README.md). The long form, with templates and research prompts, is the [full manual](https://github.com/Rish108/GTM-Manual).

## 1. The order of work

```mermaid
%%{init: {"themeVariables": {"clusterBkg": "#f7f9fc", "clusterBorder": "#d0d7e2", "lineColor": "#666666"}}}%%
flowchart LR
  subgraph F["1 · Frame"]
    direction TB
    a1["Clarify the decision<br/>and the audience"] --> a2["Write the answer<br/>you expect to test"]
  end
  subgraph E["2 · Evidence"]
    direction TB
    b1["Research, logged<br/>with source and date"] --> b2["One model<br/>for every number"]
  end
  subgraph O["3 · Outputs"]
    direction TB
    c1["Storyline:<br/>slide titles only"] --> c2["Deck and<br/>backup document"]
  end
  subgraph C["4 · Control"]
    direction TB
    d1{{"Five review passes"}} --> d2["Deliver, then<br/>update from the model"]
  end
  F --> E --> O --> C
  classDef key fill:#257de0,stroke:#1b64be,color:#ffffff
  classDef soft fill:#eef3fb,stroke:#84b9f3,color:#191919
  class b2 key
  class a1,a2,b1,c1,c2,d1,d2 soft
```

The model sits at the centre. A failed check or a changed input goes back to the model, never straight to the slides, so the deck, the document and the spreadsheet cannot drift apart.

## 2. Fifteen rules and where they come from

Where a rule builds on a published framework, the framework is named and linked. Where it does not, it is marked as my own practice.

| # | Rule | Builds on | What I add | In the Telecom Leader case |
|---|---|---|---|---|
| 1 | Lead with the answer | Minto's Pyramid Principle: conclusion first, then supporting arguments, then data ([think-cell summary](https://www.think-cell.com/en/resources/content-hub/using-the-pyramid-principle-to-build-better-powerpoint-presentations)) | Every slide title is a full sentence with a number | Deck slide 2 |
| 2 | Make choices and name what you reject | *Playing to Win*: strategy as five linked choices, including where to play and how to win ([Farnam Street summary](https://fs.blog/2013/03/playing-to-win-how-strategy-really-works/)) | Each rejected option is listed with the reason | Backup document, Sections 5 and 7 |
| 3 | Test the right to win | *Playing to Win*: the capabilities a winning choice needs | Split assets the customer values from gaps; partner or buy where a gap is slow to build | Deck slide 8 |
| 4 | Sell the customer's economics | *Monetizing Innovation*: find willingness to pay before designing the product ([First Round Review](https://review.firstround.com/its-price-before-product-period/)) | A return case that still clears 2× at half the benefit | Deck slide 6 |
| 5 | Win one beachhead first | *Crossing the Chasm*: a narrow beachhead, then adjacent segments ([Moore on Lenny's Podcast](https://www.lennysnewsletter.com/p/geoffrey-moore-on-finding-your-beachhead)) | Choose by pain × reachability × ability to pay, scored per segment | Deck slide 5 |
| 6 | Treat distribution as the strategy | Skok's HubSpot example: lifetime value to acquisition cost of 1.5 selling direct against 5 through resellers ([Skok, Web Summit 2018](https://de.slideshare.net/DavidSkok/websummit-2018-the-saas-business-model-metrics)) | Unit economics by channel, not only blended | Deck slides 10–11 |
| 7 | Test unit economics before the P&L | Skok's guidelines: lifetime value above 3× acquisition cost; cost recovered within 12 months ([SaaS Metrics 2.0](https://www.forentrepreneurs.com/saas-metrics-2/)) | Lifetime value in gross profit over five years, which is stricter | Deck slide 10 |
| 8 | Price on the value metric | *Monetizing Innovation*: price and packaging designed with the product | Per bed, the unit that grows with the customer's value; three tiers | Deck slide 9 |
| 9 | Triangulate big numbers | My practice | Two counting methods plus a floor check, then a stated range | Deck slide 3 |
| 10 | Separate facts, estimates and assumptions | My practice | A register with a confidence rating; every Low row has a pilot test | Backup document, Section 2 |
| 11 | Explain why now | My practice | Turn each regulation into a customer action and a product requirement | Deck slide 4 |
| 12 | Treat implementation as part of GTM | Winning by Design's Bowtie: one system for acquisition, retention and expansion ([Bowtie](https://winningbydesign.com/bowtie)) | Go-live in 14 days with capacity maths for implementers | Deck slide 12 |
| 13 | Release money in stages | Cooper's Stage-Gate: go or kill decisions at gates before more investment ([Cooper, Wiley encyclopedia entry](https://experts.mcmaster.ca/scholarly-works/2145988)) | Numeric release tests for each tranche | Deck slide 13 |
| 14 | Stress-test the plan | My practice | Scenarios plus one-at-a-time sensitivity, fixed costs included | Deck slide 14 |
| 15 | One model, reconciled everywhere | My practice | Python and Excel versions with automatic checks | [`model/`](../model/) |

## 3. How the method changes by GTM motion

The 15 rules hold for any B2B launch. What changes is where the money and the risk sit. This table is my view from practice, not a sourced benchmark.

| Motion | Typical buyer | What decides success | Metric I watch first | The Telecom Leader case |
|---|---|---|---|---|
| Partner-led, small businesses | Owner, short cycle, price-sensitive | Partner economics, go-live speed, cost to serve | Payback by channel | **This case** |
| Enterprise, sales-led | Buying committee, long cycle | Account selection, proof of value, references | Win rate and sales-cycle length | Telecom Leader direct sales to 50–100 bed hospitals and chains |
| Product-led | User first, then a budget holder | Time to first value, conversion from free to paid | Activation and conversion rates | Not used: owners buy after a claims audit, not a trial |
| Marketplace | Two sides with different needs | Liquidity on the scarcer side | Repeat transactions per participant | Not used |
| Services and AI-enabled services | Operations or functional head | Measured outcome, delivery capacity | Outcome per unit of cost and utilisation | Implementation and customer success |

## 4. Keeping the evidence honest

**Confidence ratings.** High: stated directly by an official or primary source. Medium: derived from sources, or a benchmark with a clear build-up. Low: judgement or a weak source. Every Low assumption gets a pilot test and a sensitivity row.

**AI-assisted, human-checked.** I use an AI research tool to find sources and draft. I then open every cited page before a number goes into the model. In the Telecom Leader case, that check found a figure credited to the National Health Claims Exchange that actually described a separate insurer-empanelment programme. The figure was corrected before submission.

**Five review passes before anything goes out.**

1. Story: read only the slide titles; they should make the full argument.
2. Numbers: every figure ties to the model run.
3. Sources: every cited page opened and the figure found on it.
4. Honesty: assumptions, limits and the weakest points stated.
5. Outsider: someone who did not build it reads it cold.

## 5. Go deeper

| Topic | Where |
|---|---|
| Section-by-section blueprint of a backup document | [Full manual, Section 4](https://github.com/Rish108/GTM-Manual/blob/main/GTM_STUDY_MANUAL.md#4-backup-document-blueprint-section-by-section) |
| Blank templates for every section | [TEMPLATES.md](https://github.com/Rish108/GTM-Manual/blob/main/TEMPLATES.md) |
| Research prompts for an AI research tool | [PROMPT_TEMPLATE.md](https://github.com/Rish108/GTM-Manual/blob/main/PROMPT_TEMPLATE.md) |
| Formulas and the dependency map | [Full manual, Sections 6–7](https://github.com/Rish108/GTM-Manual/blob/main/GTM_STUDY_MANUAL.md#6-formula-sheet-and-definitions) |
| Funnel, team and first 90 days | [OPERATING_MODEL.md](OPERATING_MODEL.md) |
