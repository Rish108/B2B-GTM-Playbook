"""
operating_model.py - turns the GTM plan into a sales funnel and a GTM team.

gtm_model.py says how many customers the business must win each year. This file
asks what that takes on the ground:

1. Funnel: owner conversations -> claims audits -> demos -> proposals -> signed.
2. Coverage: how much of the core market must hear the pitch each year.
3. Capacity: partner sellers, Telecom Leader direct sellers, partner managers,
   implementers and customer-success managers needed each year.
4. A cost check: does the direct-channel acquisition budget (CAC) cover the
   direct sellers' pay, and how productive must each seller be for it to do so?

Every input in OPERATING below is the author's estimate (Low confidence) unless
a comment names a source. Replace them with pilot data before scaling.

    python model/operating_model.py                  # print the report
    python model/operating_model.py --json out.json  # also write outputs to JSON
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gtm_model as gm  # noqa: E402

OPERATING = {
    # Funnel conversion rates (author's estimates; Low confidence; measure in the pilot).
    # Stages follow the sales playbook in the case: owner conversation, free claims
    # audit, demo on the hospital's own data, proposal, signature.
    "funnel": [
        ("Owner conversations", None),
        ("Claims audits", 0.50),   # share of conversations that accept the free audit
        ("Demos on own data", 0.80),
        ("Proposals", 0.75),
        ("Signed hospitals", 0.50),
    ],
    # Sales productivity (author's estimates; Low confidence).
    "partner_seller_wins_a_year": 40,   # partner and ecosystem deals are closed by partner sellers
    "direct_seller_wins_a_year": 36,    # Telecom Leader sellers, larger hospitals and chains
    "ramp_and_attrition_drag": 0.20,    # share of capacity lost to ramp-up and turnover
    "direct_seller_loaded_cost": 1_800_000,  # INR a year, salary + incentive + travel
    # Partner network at each year end. FY28-FY30 follow the roadmap in the case
    # (15 partners by Sep 2027, 60 by Sep 2028, 120 by Mar 2030); FY31-FY32 are estimates.
    "partner_firms": [35, 80, 120, 130, 140],
    "partner_firms_per_manager": 10,
    # Delivery (golives_per_implementer comes from gtm_model CONFIG, set in the case).
    "live_hospitals_per_csm": 250,      # pooled customer success for small hospitals
    # Conversion cases for the coverage check (overall conversation-to-signature rate).
    "coverage_cases": [0.10, 0.25],
}


def overall_conversion(op: dict) -> float:
    rate = 1.0
    for _, r in op["funnel"][1:]:
        rate *= r
    return rate


def run_operating_model(cfg: dict = gm.CONFIG, op: dict = OPERATING) -> dict:
    plan = gm.run_plan(cfg)
    mk = gm.size_market(cfg)
    p = cfg["plan"]
    years = cfg["meta"]["years"]
    core = mk["core_market"]
    conv = overall_conversion(op)
    drag = 1 - op["ramp_and_attrition_drag"]

    rows = []
    cum_conversations = cum_signed = 0.0
    for i, year in enumerate(years):
        new = plan["new"][i]
        mix = p["channel_mix"][i]
        direct = new * mix["direct"]
        partner_led = new * (mix["partner"] + mix["ecosystem"])

        # Funnel, worked backwards from signatures.
        stages, n = {}, float(new)
        for name, rate in reversed(op["funnel"]):
            stages[name] = n
            if rate:
                n = n / rate
        stages = dict(reversed(list(stages.items())))
        conversations = stages[op["funnel"][0][0]]
        cum_conversations += conversations
        cum_signed += new

        partner_sellers = partner_led / (op["partner_seller_wins_a_year"] * drag)
        direct_sellers = direct / (op["direct_seller_wins_a_year"] * drag)
        partner_managers = op["partner_firms"][i] / op["partner_firms_per_manager"]
        implementers = new / p.get("golives_per_implementer", 25)
        csms = plan["avg"][i] / op["live_hospitals_per_csm"]

        direct_cac = p["cac"]["direct"] * (1 - p["cac_decline"]) ** i * p["cac_mult"]
        direct_budget = direct * direct_cac
        direct_payroll = math.ceil(direct_sellers) * op["direct_seller_loaded_cost"]
        breakeven_wins = op["direct_seller_loaded_cost"] / direct_cac / drag  # gross wins a seller must close

        rows.append({
            "year": year, "new": new, "direct": direct, "partner_led": partner_led,
            "funnel": stages,
            "conversations_share_of_core": conversations / core,
            "cumulative_conversations_x_core": cum_conversations / core,
            "cumulative_signed_share_of_core": cum_signed / core,
            "coverage_cases": {f"{c:.0%}": new / c / core for c in op["coverage_cases"]},
            "partner_firms": op["partner_firms"][i],
            "partner_sellers": math.ceil(partner_sellers),
            "partner_sellers_per_firm": partner_sellers / op["partner_firms"][i],
            "direct_sellers": math.ceil(direct_sellers),
            "partner_managers": math.ceil(partner_managers),
            "implementers": math.ceil(implementers),
            "csms": math.ceil(csms),
            "company_gtm_headcount": math.ceil(direct_sellers) + math.ceil(partner_managers) + math.ceil(csms),
            "direct_budget": direct_budget,
            "direct_payroll": direct_payroll,
            "direct_payroll_share": direct_payroll / direct_budget if direct_budget else 0.0,
            "breakeven_direct_wins_a_year": breakeven_wins,
        })
    return {"core_market": core, "overall_conversion": conv, "rows": rows}


def report(cfg: dict = gm.CONFIG, op: dict = OPERATING) -> dict:
    res = run_operating_model(cfg, op)
    rows = res["rows"]
    years = [r["year"] for r in rows]

    def line(label, values, spec="", suffix=""):
        cells = "".join(format(format(v, spec) + suffix, ">10") for v in values)
        print(format(label, "32") + cells)

    print("\n=== Operating model: " + cfg["meta"]["name"] + " ===")
    print("Core market {:,.0f} hospitals; overall conversion, conversation to signature {:.1%} "
          "(author's estimate)".format(res["core_market"], res["overall_conversion"]))
    print("\n-- Funnel (per year) --")
    line("", years)
    for name, _ in op["funnel"]:
        line(name, [r["funnel"][name] for r in rows], ",.0f")
    print("\n-- Coverage --")
    line("Conversations / core market", [r["conversations_share_of_core"] for r in rows], ".0%")
    line("Cumulative conversations", [r["cumulative_conversations_x_core"] for r in rows], ".1f", "x")
    line("Ever signed / core market", [r["cumulative_signed_share_of_core"] for r in rows], ".0%")
    for c in op["coverage_cases"]:
        k = "{:.0%}".format(c)
        line("  at " + k + " conversion", [r["coverage_cases"][k] for r in rows], ".0%")
    print("\n-- Capacity (people at full pace) --")
    for key, label in [("partner_firms", "Partner firms"), ("partner_sellers", "Partner sellers"),
                       ("direct_sellers", "Telecom Leader direct sellers"), ("partner_managers", "Telecom Leader partner managers"),
                       ("implementers", "Certified implementers"), ("csms", "Customer-success managers"),
                       ("company_gtm_headcount", "Telecom Leader GTM headcount*")]:
        line(label, [r[key] for r in rows])
    print("  * Telecom Leader direct sellers + partner managers + customer success; "
          "implementers and partner sellers sit mostly with partners")
    print("\n-- Direct-channel cost check --")
    line("Direct budget (cr)", [r["direct_budget"] / gm.CR for r in rows], ".2f")
    line("Direct sellers pay (cr)", [r["direct_payroll"] / gm.CR for r in rows], ".2f")
    line("Pay / budget", [r["direct_payroll_share"] for r in rows], ".0%")
    line("Break-even wins a seller", [r["breakeven_direct_wins_a_year"] for r in rows], ".0f")
    return res


def main():
    ap = argparse.ArgumentParser(description="GTM operating model: funnel, coverage and team")
    ap.add_argument("--json", help="write all outputs to this JSON file")
    args = ap.parse_args()
    res = report()
    if args.json:
        with open(args.json, "w") as f:
            json.dump(res, f, indent=1, default=float)
        print(f"\nWrote {args.json}")


if __name__ == "__main__":
    main()
