"""
gtm_model.py - reusable go-to-market business-plan model.

What it does
------------
1. Market sizing: triangulates the number of target customers, splits them into
   segments, and computes TAM / SAM / SOM from per-customer "wallets".
2. Customer ROI: the value case for a typical small and large customer.
3. Five-year projection: customers acquired, churned and live; revenue lines;
   gross profit; operating costs; EBITDA; cumulative cash; contribution margin.
4. Unit economics: revenue per account (ARPA), CAC by channel, payback,
   5-year LTV and LTV:CAC.
5. Scenarios (conservative / base / aggressive) and one-at-a-time sensitivity.

How to reuse it
---------------
Copy CONFIG, change the inputs for your company and segment, and run:

    python gtm_model.py                  # prints the full report
    python gtm_model.py --json out.json  # also writes every output to JSON

The default CONFIG is the worked example in case/README.md: Telecom Leader entering
the Indian small-hospital (<100 beds) segment with a hospital information
management system (HIMS), revision of 23 November 2026 (fixed costs halved).
It is an independent interview case built on public data; "Telecom Leader" is a placeholder for a
leading Indian telecom provider, and the case is not affiliated with or endorsed
by any telecom company.

operating_model.py builds on this file (funnel, coverage and GTM headcount), and
gtm_model.xlsx is a formula-driven Excel version of the plan for non-coders.

Conventions
-----------
- Money is in INR. L = 1 lakh (1e5), CR = 1 crore (1e7).
- "Unit" is the sizing unit of a customer (beds for hospitals; seats, stores,
  vehicles or outlets elsewhere). Prices are per unit per month.
- Year 1 of the plan is the first full year after launch (FY28 in the example).
- Customers lost in a year = churn x opening base + (churn / 2) x new customers.
- Every input in CONFIG is an assumption. Record each one, with its source and
  confidence, in an assumptions register. A blank register is in TEMPLATES.md of
  the full manual: https://github.com/Rish108/GTM-Manual/blob/main/TEMPLATES.md
"""

from __future__ import annotations

import argparse
import copy
import json

L = 1e5
CR = 1e7

# ---------------------------------------------------------------------------
# CONFIG - every number here is an input you must justify in the register
# ---------------------------------------------------------------------------
CONFIG = {
    "meta": {
        "name": "Telecom Leader small-hospital HIMS (worked example, v2: fixed costs halved)",
        "years": ["FY28", "FY29", "FY30", "FY31", "FY32"],
        "unit": "bed",
        "currency": "INR",
    },

    # ---- 1. Market sizing ---------------------------------------------------
    "market": {
        # Method A: count of all providers x share inside the target size band
        "method_a": {"total_providers": 43486, "share_in_scope": 1 - 857 / 10012},
        # Method B: total capacity x share of capacity in scope / average size
        "method_b": {"total_capacity": 1_180_000, "share_capacity_in_scope": 0.65},
        # Size bands (counts from the source sample; midpoints for the average)
        "bands": {
            "<10": {"sample_count": 586 + 815, "midpoint": 6},
            "10-30": {"sample_count": 4295, "midpoint": 20},
            "30-50": {"sample_count": 2164, "midpoint": 40},
            "50-100": {"sample_count": 1295, "midpoint": 75},
        },
        # Chosen base case after triangulation (state the range in the document)
        "base_count": 35000,
        # Segments: which bands they draw from and what share of those bands
        "segments": [
            {"id": "S1", "name": "Micro nursing homes (<10 beds)", "bands": ["<10"], "share": 1.00,
             "avg_units": 6, "maturity": (0.60, 0.30, 0.08, 0.02),
             "software_wallet": 0.6 * L, "adjacent_wallet": 0.5 * L, "in_sam": False},
            {"id": "S2", "name": "Insured nursing homes (10-50 beds)", "bands": ["10-30", "30-50"], "share": 0.45,
             "avg_units": 27, "maturity": (0.30, 0.40, 0.20, 0.10),
             "software_wallet": 2.4 * L, "adjacent_wallet": 1.6 * L, "in_sam": True},
            {"id": "S3", "name": "Cash-led nursing homes (10-50 beds)", "bands": ["10-30", "30-50"], "share": 0.55,
             "avg_units": 25, "maturity": (0.45, 0.35, 0.15, 0.05),
             "software_wallet": 1.9 * L, "adjacent_wallet": 1.3 * L, "in_sam": True},
            {"id": "S4", "name": "Established hospitals (50-100 beds)", "bands": ["50-100"], "share": 1.00,
             "avg_units": 75, "maturity": (0.10, 0.25, 0.45, 0.20),
             "software_wallet": 7.0 * L, "adjacent_wallet": 2.5 * L, "in_sam": True},
        ],
        # maturity = (paper, billing-only, legacy system, modern cloud); the last
        # share is treated as locked in and excluded from SAM
        "sam_connectivity_per_customer": 0.36 * L,  # bundled service counted in SAM
        "wallet_price_growth": 0.05,                 # a year, from the sizing year
        "years_to_target": 5,                        # sizing year -> final plan year
    },

    # ---- 2. Pricing ---------------------------------------------------------
    "pricing": {
        "tiers": {
            "Essential": {"per_unit_month": 500, "mix": 0.35, "onboarding": 25000},
            "Growth": {"per_unit_month": 850, "mix": 0.55, "onboarding": 50000},
            "Advanced": {"per_unit_month": 1250, "mix": 0.10, "onboarding": 50000},
        },
        "avg_units_per_customer": 30,
        "avg_discount": 0.10,
        "bundle_price_month": 2999,  # connectivity bundle (booked outside this P&L)
    },

    # ---- 3. Plan (base case) -----------------------------------------------
    "plan": {
        "new_customers": [600, 1500, 2200, 2500, 2600],
        "churn": [0.15, 0.12, 0.10, 0.10, 0.09],
        "arpa_growth": 0.06,              # price increases + upgrades, a year
        "price_mult": 1.0,
        "gross_margin": [0.50, 0.58, 0.62, 0.65, 0.67],  # on subscription revenue
        "cac": {"direct": 110000, "partner": 75000, "ecosystem": 45000},  # year-1 values
        "channel_mix": [
            {"direct": 0.30, "partner": 0.45, "ecosystem": 0.25},
            {"direct": 0.25, "partner": 0.52, "ecosystem": 0.23},
            {"direct": 0.22, "partner": 0.58, "ecosystem": 0.20},
            {"direct": 0.20, "partner": 0.60, "ecosystem": 0.20},
            {"direct": 0.20, "partner": 0.60, "ecosystem": 0.20},
        ],
        "cac_decline": 0.03,              # a year, from referrals and brand
        "cac_mult": 1.0,
        "implementation_cost": [55000, 52000, 48000, 46000, 45000],  # per new customer
        "onboarding_fee_collected": 30000,  # average actually collected
        # As submitted, onboarding fees count as revenue but not as gross profit,
        # while implementation is charged at full cost (conservative). Set True to
        # let the fee offset go-live work; report() prints the difference.
        "onboarding_fee_in_gross_profit": False,
        "vas_per_customer": [0, 20000, 28000, 35000, 40000],  # value-added services
        "vas_margin": 0.60,
        "bundle_attach": 0.60,
        "product_engineering_cr": [17.5, 20.0, 22.5, 25.0, 27.5],
        "ga_partner_cr": [5.0, 6.0, 7.0, 8.0, 9.0],
        "brand_cr": [8, 10, 10, 10, 10],
        "prelaunch_cr": 8,
        "golives_per_implementer": 25,  # 2 at a time, 3-4 weeks each (capacity check)
    },

    # ---- 4. Customer ROI ----------------------------------------------------
    "roi": {
        "levers": {
            "leakage_recovered": 0.010,      # share of customer revenue
            "claim_deductions_avoided": 0.015,  # share of insured revenue
            "receivable_days_saved": 15,
            "cost_of_capital": 0.12,
            "staff_cost_per_fte": 3.0 * L,
            "pharmacy_share_of_revenue": 0.20,
            "pharmacy_loss_avoided": 0.010,
        },
        "cases": [
            {"name": "30 beds", "units": 30, "occupancy": 0.55, "revenue_per_unit_day": 7500,
             "other_revenue_mult": 1.25, "insured_share": 0.35, "fte_saved": 1.5, "tier": "Growth"},
            {"name": "75 beds", "units": 75, "occupancy": 0.60, "revenue_per_unit_day": 11000,
             "other_revenue_mult": 1.30, "insured_share": 0.50, "fte_saved": 3.0, "tier": "Growth"},
        ],
    },

    # ---- 5. Scenarios and sensitivity ---------------------------------------
    "scenarios": {
        "conservative": {"new_customers_mult": 0.6, "price_mult": 0.90, "churn_add": 0.04,
                         "cac_mult": 1.20, "vas_mult": 0.5},
        "aggressive": {"new_customers_mult": 1.4, "price_mult": 1.05, "churn_add": -0.02,
                       "cac_mult": 0.90, "vas_mult": 1.0},
    },
    "sensitivity": [
        # (label, driver, low-case value, high-case value)
        ("New customers a year", "new_customers_mult", 0.70, 1.30),
        ("Price per unit", "price_mult", 0.85, 1.15),
        ("Annual churn", "churn_add", 0.04, -0.04),
        ("Fixed costs (product, G&A)", "fixed_mult", 1.20, 0.80),
        ("Acquisition cost", "cac_mult", 1.25, 0.75),
    ],
}


# ---------------------------------------------------------------------------
# 1. Market sizing
# ---------------------------------------------------------------------------
def size_market(cfg: dict) -> dict:
    m = cfg["market"]
    bands = m["bands"]
    total_sample = sum(b["sample_count"] for b in bands.values())
    avg_size = sum(b["sample_count"] * b["midpoint"] for b in bands.values()) / total_sample
    method_a = m["method_a"]["total_providers"] * m["method_a"]["share_in_scope"]
    method_b = m["method_b"]["total_capacity"] * m["method_b"]["share_capacity_in_scope"] / avg_size
    band_count = {k: m["base_count"] * b["sample_count"] / total_sample for k, b in bands.items()}

    growth = (1 + m["wallet_price_growth"]) ** m["years_to_target"]
    segs, tam_sw, tam_adj, sam = [], 0.0, 0.0, 0.0
    for s in m["segments"]:
        count = sum(band_count[b] for b in s["bands"]) * s["share"]
        sw, adj = count * s["software_wallet"], count * s["adjacent_wallet"]
        tam_sw += sw
        tam_adj += adj
        seg_sam = 0.0
        if s["in_sam"]:
            switchable = 1 - s["maturity"][3]
            seg_sam = count * switchable * (s["software_wallet"] + m["sam_connectivity_per_customer"])
            sam += seg_sam
        segs.append({"id": s["id"], "name": s["name"], "count": count, "avg_units": s["avg_units"],
                     "software_wallet": s["software_wallet"], "adjacent_wallet": s["adjacent_wallet"],
                     "implied_price_per_unit_month": s["software_wallet"] / (s["avg_units"] * 12),
                     "sam": seg_sam})
    core = sum(band_count[k] for k in band_count if k != "<10")
    return {
        "method_a": method_a, "method_b": method_b, "avg_size": avg_size,
        "base_count": m["base_count"], "band_count": band_count, "core_market": core,
        "segments": segs,
        "tam_now_cr": (tam_sw + tam_adj) / CR, "tam_software_now_cr": tam_sw / CR,
        "tam_adjacent_now_cr": tam_adj / CR, "tam_target_cr": (tam_sw + tam_adj) * growth / CR,
        "sam_now_cr": sam / CR, "sam_target_cr": sam * growth / CR,
    }


# ---------------------------------------------------------------------------
# 2. Pricing and customer ROI
# ---------------------------------------------------------------------------
def arpa_year1(cfg: dict, price_mult: float = 1.0) -> float:
    """Average subscription revenue per customer in year 1 (a year)."""
    p = cfg["pricing"]
    blended = sum(t["per_unit_month"] * t["mix"] for t in p["tiers"].values())
    return blended * (1 - p["avg_discount"]) * p["avg_units_per_customer"] * 12 * price_mult


def roi_case(cfg: dict, case: dict) -> dict:
    lv = cfg["roi"]["levers"]
    revenue = case["units"] * case["occupancy"] * 365 * case["revenue_per_unit_day"] * case["other_revenue_mult"]
    insured = revenue * case["insured_share"]
    lines = {
        "Billing leakage recovered": revenue * lv["leakage_recovered"],
        "Fewer claim deductions": insured * lv["claim_deductions_avoided"],
        "Faster claim cash": insured / 365 * lv["receivable_days_saved"] * lv["cost_of_capital"],
        "Staff time freed": case["fte_saved"] * lv["staff_cost_per_fte"],
        "Pharmacy expiry and pilferage": revenue * lv["pharmacy_share_of_revenue"] * lv["pharmacy_loss_avoided"],
    }
    benefit = sum(lines.values())
    tier = cfg["pricing"]["tiers"][case["tier"]]
    software = case["units"] * tier["per_unit_month"] * 12
    bundle = cfg["pricing"]["bundle_price_month"] * 12
    onboarding = tier["onboarding"] / 3  # spread over 3 years
    cost = software + bundle + onboarding
    return {"name": case["name"], "revenue": revenue, "lines": lines, "benefit": benefit,
            "software": software, "bundle": bundle, "onboarding_amortised": onboarding, "cost": cost,
            "roi_x": benefit / cost, "roi_half_benefit_x": 0.5 * benefit / cost,
            "payback_months": cost / (benefit / 12)}


# ---------------------------------------------------------------------------
# 3. Five-year projection
# ---------------------------------------------------------------------------
def run_plan(cfg: dict) -> dict:
    p = cfg["plan"]
    years = cfg["meta"]["years"]
    out = {k: [] for k in ["start", "new", "lost", "end", "avg", "arpa", "rev_subscription",
                           "rev_onboarding", "rev_vas", "revenue", "gross_profit", "sales_marketing",
                           "implementation", "product_engineering", "ga_partner", "opex", "ebitda",
                           "cumulative_cash", "contribution", "bundle_revenue", "cac_blended"]}
    start = 0.0
    arpa = arpa_year1(cfg, p["price_mult"])
    cum = -p["prelaunch_cr"] * CR
    for i, _ in enumerate(years):
        new, churn = p["new_customers"][i], p["churn"][i]
        lost = start * churn + new * churn / 2
        end = start + new - lost
        avg = (start + end) / 2
        if i > 0:
            arpa *= 1 + p["arpa_growth"]
        rev_sub = avg * arpa
        rev_onb = new * p["onboarding_fee_collected"]
        rev_vas = avg * p["vas_per_customer"][i]
        revenue = rev_sub + rev_onb + rev_vas
        gp = rev_sub * p["gross_margin"][i] + rev_vas * p["vas_margin"]
        if p.get("onboarding_fee_in_gross_profit", False):
            gp += rev_onb  # the fee offsets go-live work charged under implementation
        cac = sum(p["cac"][c] * p["channel_mix"][i][c] for c in p["cac"]) * (1 - p["cac_decline"]) ** i * p["cac_mult"]
        acquisition = new * cac
        sm = acquisition + p["brand_cr"][i] * CR
        impl = new * p["implementation_cost"][i]
        pe, ga = p["product_engineering_cr"][i] * CR, p["ga_partner_cr"][i] * CR
        opex = sm + impl + pe + ga
        ebitda = gp - opex
        cum += ebitda
        row = {"start": start, "new": new, "lost": lost, "end": end, "avg": avg, "arpa": arpa,
               "rev_subscription": rev_sub, "rev_onboarding": rev_onb, "rev_vas": rev_vas,
               "revenue": revenue, "gross_profit": gp, "sales_marketing": sm, "implementation": impl,
               "product_engineering": pe, "ga_partner": ga, "opex": opex, "ebitda": ebitda,
               "cumulative_cash": cum, "contribution": gp - acquisition - impl,
               "bundle_revenue": avg * p["bundle_attach"] * cfg["pricing"]["bundle_price_month"] * 12,
               "cac_blended": cac}
        for k, v in row.items():
            out[k].append(v)
        start = end
    out["first_positive_ebitda"] = next((years[i] for i, e in enumerate(out["ebitda"]) if e > 0), "after plan")
    out["peak_funding"] = -min(out["cumulative_cash"] + [-p["prelaunch_cr"] * CR])
    out["exit_arr"] = out["end"][-1] * out["arpa"][-1]
    return out


# ---------------------------------------------------------------------------
# 4. Unit economics
# ---------------------------------------------------------------------------
def unit_economics(cfg: dict, year_index: int) -> dict:
    p = cfg["plan"]
    plan = run_plan(cfg)
    arpa = plan["arpa"][year_index]
    gm = p["gross_margin"][year_index]
    churn = p["churn"][year_index]
    impl_net = p["implementation_cost"][year_index] - p["onboarding_fee_collected"]
    # 5-year gross-profit lifetime value, with ARPA growth and survival
    ltv5, survive, a = 0.0, 1.0, arpa
    for _ in range(5):
        ltv5 += a * gm * survive
        survive *= 1 - churn
        a *= 1 + p["arpa_growth"]
    monthly_gp = arpa / 12 * gm

    def econ(cac: float) -> dict:
        acq = cac + impl_net
        return {"cac": cac, "acquisition_all_in": acq, "payback_months": acq / monthly_gp, "ltv_cac": ltv5 / acq}

    decline = (1 - p["cac_decline"]) ** year_index * p["cac_mult"]
    channels = {c: econ(v * decline) for c, v in p["cac"].items()}
    blended = econ(plan["cac_blended"][year_index])
    return {"year": cfg["meta"]["years"][year_index], "arpa": arpa, "gross_margin": gm, "churn": churn,
            "implementation_net": impl_net, "ltv5": ltv5,
            "net_revenue_retention": (1 + p["arpa_growth"]) * (1 - churn),
            "blended": blended, "channels": channels}


# ---------------------------------------------------------------------------
# 5. Scenarios and sensitivity
# ---------------------------------------------------------------------------
def apply_overrides(cfg: dict, ov: dict) -> dict:
    c = copy.deepcopy(cfg)
    p = c["plan"]
    if "new_customers_mult" in ov:
        p["new_customers"] = [round(x * ov["new_customers_mult"]) for x in p["new_customers"]]
    if "price_mult" in ov:
        p["price_mult"] = ov["price_mult"]
    if "churn_add" in ov:
        p["churn"] = [max(x + ov["churn_add"], 0.03) for x in p["churn"]]  # 3% floor
    if "cac_mult" in ov:
        p["cac_mult"] = ov["cac_mult"]
    if "vas_mult" in ov:
        p["vas_per_customer"] = [x * ov["vas_mult"] for x in p["vas_per_customer"]]
    if "fixed_mult" in ov:
        p["product_engineering_cr"] = [x * ov["fixed_mult"] for x in p["product_engineering_cr"]]
        p["ga_partner_cr"] = [x * ov["fixed_mult"] for x in p["ga_partner_cr"]]
    return c


def run_scenarios(cfg: dict) -> dict:
    res = {"base": run_plan(cfg)}
    for name, ov in cfg["scenarios"].items():
        res[name] = run_plan(apply_overrides(cfg, ov))
    return res


def run_sensitivity(cfg: dict) -> list:
    base = run_plan(cfg)
    rows = []
    for label, driver, lo, hi in cfg["sensitivity"]:
        lo_r, hi_r = run_plan(apply_overrides(cfg, {driver: lo})), run_plan(apply_overrides(cfg, {driver: hi}))
        rows.append({"driver": label, "low_case": lo, "high_case": hi,
                     "final_ebitda_low_cr": lo_r["ebitda"][-1] / CR, "final_ebitda_high_cr": hi_r["ebitda"][-1] / CR,
                     "peak_funding_low_cr": lo_r["peak_funding"] / CR, "peak_funding_high_cr": hi_r["peak_funding"] / CR,
                     "first_positive_low": lo_r["first_positive_ebitda"],
                     "first_positive_high": hi_r["first_positive_ebitda"]})
    return {"base_final_ebitda_cr": base["ebitda"][-1] / CR, "rows": rows}


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------
def _cr(xs):
    return [round(x / CR, 1) for x in xs]


def report(cfg: dict) -> dict:
    years = cfg["meta"]["years"]
    mk = size_market(cfg)
    sc = run_scenarios(cfg)
    sens = run_sensitivity(cfg)
    ue_first, ue_steady = unit_economics(cfg, 0), unit_economics(cfg, 2)
    rois = [roi_case(cfg, c) for c in cfg["roi"]["cases"]]

    print(f"\n=== {cfg['meta']['name']} ===")
    print("\n-- Market sizing --")
    print(f"Method A {mk['method_a']:,.0f} | Method B {mk['method_b']:,.0f} | base {mk['base_count']:,} "
          f"| core market {mk['core_market']:,.0f} | average size {mk['avg_size']:.1f} {cfg['meta']['unit']}s")
    for s in mk["segments"]:
        print(f"  {s['id']} {s['name']}: {s['count']:,.0f} customers; software wallet {s['software_wallet']/L:.1f} L "
              f"(= {s['implied_price_per_unit_month']:,.0f} per {cfg['meta']['unit']} a month); adjacent {s['adjacent_wallet']/L:.1f} L")
    print(f"TAM now {mk['tam_now_cr']:,.0f} cr (software {mk['tam_software_now_cr']:,.0f} + adjacent {mk['tam_adjacent_now_cr']:,.0f}); "
          f"TAM target year {mk['tam_target_cr']:,.0f} cr; SAM now {mk['sam_now_cr']:,.0f} cr; SAM target year {mk['sam_target_cr']:,.0f} cr")

    print("\n-- Customer ROI --")
    for r in rois:
        parts = ", ".join(f"{k} {v/L:.1f} L" for k, v in r["lines"].items())
        print(f"  {r['name']}: revenue {r['revenue']/CR:.2f} cr; benefit {r['benefit']/L:.1f} L ({parts}); "
              f"cost {r['cost']/L:.2f} L; ROI {r['roi_x']:.1f}x (half benefit {r['roi_half_benefit_x']:.1f}x); "
              f"payback {r['payback_months']:.1f} months")

    for name in ["conservative", "base", "aggressive"]:
        o = sc[name]
        print(f"\n-- Plan: {name} --")
        print("year            ", years)
        print("customers end   ", [round(x) for x in o["end"]])
        print("new customers   ", o["new"])
        print("revenue cr      ", _cr(o["revenue"]))
        print("gross profit cr ", _cr(o["gross_profit"]))
        print("opex cr         ", _cr(o["opex"]))
        print("EBITDA cr       ", _cr(o["ebitda"]))
        print("cumulative cash ", _cr(o["cumulative_cash"]))
        print("contribution cr ", _cr(o["contribution"]))
        print(f"first positive EBITDA {o['first_positive_ebitda']}; peak funding {o['peak_funding']/CR:.1f} cr; "
              f"exit ARR {o['exit_arr']/CR:.1f} cr")

    print("\n-- Unit economics --")
    for ue in (ue_first, ue_steady):
        b = ue["blended"]
        print(f"  {ue['year']}: ARPA {ue['arpa']/L:.2f} L, GM {ue['gross_margin']:.0%}, CAC {b['cac']:,.0f}, "
              f"all-in {b['acquisition_all_in']:,.0f}, payback {b['payback_months']:.1f} m, "
              f"LTV5 {ue['ltv5']/L:.1f} L, LTV:CAC {b['ltv_cac']:.1f}x, NRR {ue['net_revenue_retention']:.0%}")
        for c, v in ue["channels"].items():
            print(f"      {c}: all-in {v['acquisition_all_in']:,.0f}, payback {v['payback_months']:.1f} m, LTV:CAC {v['ltv_cac']:.1f}x")

    alt = copy.deepcopy(cfg)
    alt["plan"]["onboarding_fee_in_gross_profit"] = not cfg["plan"].get("onboarding_fee_in_gross_profit", False)
    alt_plan, base_plan = run_plan(alt), sc["base"]
    print("\n-- Onboarding-fee treatment (base case) --")
    print(f"  as configured: final-year EBITDA {base_plan['ebitda'][-1]/CR:.1f} cr, peak funding {base_plan['peak_funding']/CR:.1f} cr")
    print(f"  switched:      final-year EBITDA {alt_plan['ebitda'][-1]/CR:.1f} cr, peak funding {alt_plan['peak_funding']/CR:.1f} cr")

    print(f"\n-- Sensitivity of final-year EBITDA (base {sens['base_final_ebitda_cr']:.1f} cr) --")
    for r in sens["rows"]:
        print(f"  {r['driver']}: {r['final_ebitda_low_cr']:.1f} to {r['final_ebitda_high_cr']:.1f} cr; "
              f"peak funding {r['peak_funding_low_cr']:.0f} to {r['peak_funding_high_cr']:.0f} cr")

    return {"market": mk, "roi": rois, "scenarios": sc, "unit_economics": [ue_first, ue_steady],
            "sensitivity": sens}


def main():
    ap = argparse.ArgumentParser(description="GTM business-plan model")
    ap.add_argument("--json", help="write all outputs to this JSON file")
    args = ap.parse_args()
    results = report(CONFIG)
    if args.json:
        with open(args.json, "w") as f:
            json.dump(results, f, indent=1, default=float)
        print(f"\nWrote {args.json}")


if __name__ == "__main__":
    main()
