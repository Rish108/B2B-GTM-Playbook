"""
make_charts.py - draws the charts used in README.md, index.html and case/README.md.

Every chart reads its numbers from gtm_model.py and operating_model.py, so the
charts always match the models. Rerun this script whenever you change an input.

    python model/make_charts.py            # writes PNGs to assets/charts/

Requires matplotlib (pip install matplotlib).

Design rules (from a validated data-visualisation method):
- One axis per chart; no dual axes. Two measures -> two panels.
- Categorical colours in a fixed order: blue, orange, aqua, yellow.
  Validated for colour-vision deficiency; orange, aqua and yellow fall below
  3:1 contrast on white, so every chart that uses them carries direct labels.
- Positive / negative values use a blue / red diverging pair, and the sign is
  always printed, so colour never carries meaning alone.
- Thin bars, hairline solid gridlines, text in neutral inks (never the series colour).
"""

from __future__ import annotations

import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gtm_model as gm  # noqa: E402
import operating_model as om  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "charts")

# ---- palette (light mode, validated) ---------------------------------------
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
RED = "#ec4647"                    # negative pole of the diverging pair
DEEP = "#0f4a96"                   # totals in a waterfall (blue ramp step 650)
LIGHT_BLUE, MID_BLUE = "#84b9f3", "#1b64be"  # ordinal pair: earlier vs later year
GREY = "#a8a8a8"                   # de-emphasised marks
BAND = "#eef3fb"                   # range bands
INK, INK2 = "#191919", "#666666"   # primary and secondary text
GRID, AXIS = "#e7e7e7", "#c2c2c2"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": AXIS,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.titlecolor": INK, "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.facecolor": "white", "axes.spines.top": False, "axes.spines.right": False,
})

CR, L = gm.CR, gm.L


def rupee_cr(x, _=None):
    return f"₹{x:,.0f} cr"


def fmt_signed(v):
    return f"+{v:,.0f}" if v > 0 else f"−{abs(v):,.0f}"


def style(ax, grid="y"):
    ax.grid(axis=grid, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    if grid == "y":
        ax.spines["left"].set_visible(False)
    else:
        ax.spines["bottom"].set_visible(False)


def title(fig, main, sub):
    fig.text(0.02, 0.965, main, fontsize=13, fontweight="bold", color=INK, va="top")
    fig.text(0.02, 0.905, sub, fontsize=9.5, color=INK2, va="top")


def share_words(x):
    """Plain-language share for titles: 0.26 -> 'about a quarter'."""
    words = [(0.1, "a tenth"), (0.2, "a fifth"), (0.25, "a quarter"), (1 / 3, "a third"), (0.5, "half"),
             (2 / 3, "two-thirds"), (0.75, "three-quarters")]
    v, w = min(words, key=lambda vw: abs(x - vw[0]))
    return f"about {w}" if abs(x - v) <= 0.03 else f"{x:.0%}"


def save(fig, name):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=180)
    plt.close(fig)
    print("wrote", os.path.relpath(path))


def main():
    cfg = gm.CONFIG
    mk = gm.size_market(cfg)
    sc = gm.run_scenarios(cfg)
    base = sc["base"]
    years = cfg["meta"]["years"]
    sens = gm.run_sensitivity(cfg)
    ue = [gm.unit_economics(cfg, 0), gm.unit_economics(cfg, 2)]
    roi30 = gm.roi_case(cfg, cfg["roi"]["cases"][0])

    # 03 TAM / SAM / SOM ---------------------------------------------------------
    som = base["revenue"][-1] / CR
    items = [("TAM", mk["tam_target_cr"], "All 35,000 hospitals: software\n+ connectivity, devices, services"),
             ("SAM", mk["sam_target_cr"], "10–100 beds, not on a modern\ncloud system: software + connectivity"),
             ("SOM", som, f"Telecom Leader base-case revenue\n({base['end'][-1]:,.0f} hospitals)")]
    fig, ax = plt.subplots(figsize=(9, 3.8))
    fig.subplots_adjust(left=0.36, right=0.93, top=0.76, bottom=0.12)
    title(fig, f"Telecom Leader's {years[-1]} revenue target is {share_words(som / mk['sam_target_cr'])} of the serviceable market",
          "Market value in FY32, ₹ crore a year (model output)")
    y = [2, 1, 0]
    ax.barh(y, [i[1] for i in items], height=0.42, color=[DEEP, BLUE, LIGHT_BLUE])
    for yi, (lab, v, d) in zip(y, items):
        ax.text(v + 25, yi, rupee_cr(v), va="center", color=INK, fontsize=10, fontweight="bold")
    ax.set_yticks(y, [f"{i[0]}  {i[2]}" for i in items], color=INK, fontsize=9)
    ax.set_xlim(0, 2150)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
    style(ax, "x")
    save(fig, "tam_sam_som.png")

    # 05 Customer ROI waterfall (30 beds) ---------------------------------------
    steps = list(roi30["lines"].items())
    fig, ax = plt.subplots(figsize=(9, 4.6))
    fig.subplots_adjust(left=0.08, right=0.97, top=0.80, bottom=0.2)
    title(fig, f"A 30-bed hospital gains ₹{roi30['benefit']/L:.1f} lakh a year for ₹{roi30['cost']/L:.1f} lakh: "
               f"a {roi30['roi_x']:.1f}× return",
          "Year-1 value case, ₹ lakh (model output; four of the five benefit drivers are Low-confidence assumptions to test in the pilot)")
    short = ["Billing leakage\nrecovered", "Fewer claim\ndeductions", "Faster claim\ncash", "Staff time\nfreed",
             "Pharmacy\nlosses avoided"]
    run = 0
    xs, labels = [], []
    for i, ((_, v), lab) in enumerate(zip(steps, short)):
        ax.bar(i, v / L, bottom=run, width=0.5, color=BLUE)
        ax.text(i, run + v / L + 0.25, f"+{v/L:.1f}", ha="center", color=INK, fontsize=9.5)
        run += v / L
        labels.append(lab)
    i += 1
    ax.bar(i, run, width=0.5, color=DEEP)
    ax.text(i, run + 0.25, f"{run:.1f}", ha="center", color=INK, fontsize=10, fontweight="bold")
    labels.append("Total\nbenefit")
    i += 1
    cost = roi30["cost"] / L
    ax.bar(i, cost, bottom=run - cost, width=0.5, color=RED)
    ax.text(i, run + 0.25, f"−{cost:.1f}", ha="center", color=INK, fontsize=9.5)
    labels.append("Telecom Leader\ncost (all-in)")
    i += 1
    ax.bar(i, run - cost, width=0.5, color=DEEP)
    ax.text(i, run - cost + 0.25, f"{run - cost:.1f}", ha="center", color=INK, fontsize=10, fontweight="bold")
    labels.append("Net gain")
    ax.set_xticks(range(len(labels)), labels, fontsize=8.8, color=INK)
    ax.set_ylim(0, 17.5)
    style(ax, "y")
    save(fig, "roi_30_bed_hospital.png")

    # 07 Unit economics by channel (two panels) ----------------------------------
    chans = [("partner", "Certified partners"), ("ecosystem", "Ecosystem referrals"), ("direct", "Telecom Leader\ndirect sales")]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
    fig.subplots_adjust(left=0.17, right=0.97, top=0.76, bottom=0.12, wspace=0.55)
    names = {"partner": "certified partners", "ecosystem": "ecosystem referrals", "direct": "direct sales"}
    def passes(u, c):
        return u["channels"][c]["payback_months"] <= 12 and u["channels"][c]["ltv_cac"] >= 3
    all_steady = all(passes(ue[1], c) for c, _ in chans)
    launch_miss = [names[c] for c, _ in chans if not passes(ue[0], c)]
    missed = {("payback" if ue[0]["channels"][c]["payback_months"] > 12 else "LTV:CAC")
              for c, _ in chans if not passes(ue[0], c)}
    t7 = (f"Every channel clears the guardrails by {ue[1]['year']}" if all_steady
          else f"Not every channel clears the guardrails by {ue[1]['year']}")
    t7 += (f"; {', '.join(launch_miss)} miss{'es' if len(launch_miss) == 1 else ''} {' and '.join(sorted(missed))} "
           f"only at launch" if launch_miss and all_steady else "")
    title(fig, t7,
          "Unit economics by channel, launch year (FY28) vs steady state (FY30) (model output)")
    for ax, key, guard, lab, fmt in [(axes[0], "payback_months", 12, "Payback, months (guardrail ≤ 12)", "{:.1f}"),
                                     (axes[1], "ltv_cac", 3, "5-year LTV ÷ CAC (guardrail ≥ 3×)", "{:.1f}×")]:
        rows = chans + [("blended", "Blended")]
        for j, (u, col, yoff) in enumerate([(ue[0], LIGHT_BLUE, 0.17), (ue[1], MID_BLUE, -0.17)]):
            for i, (c, _) in enumerate(rows):
                v = u["blended"][key] if c == "blended" else u["channels"][c][key]
                yi = len(rows) - 1 - i + yoff
                ax.barh(yi, v, height=0.3, color=col)
                ax.text(v + (0.25 if key == "payback_months" else 0.2), yi, fmt.format(v), va="center",
                        fontsize=8.5, color=INK)
        ax.axvline(guard, color=INK2, linewidth=1)
        ax.set_yticks(range(len(rows))[::-1], [r[1] for r in rows], color=INK, fontsize=9)
        ax.set_title(lab, fontsize=9.5, color=INK, loc="left")
        ax.set_xlim(0, 15.5 if key == "payback_months" else 15)
        style(ax, "x")
    fig.legend(handles=[Patch(color=LIGHT_BLUE, label="FY28 (launch)"),
                        Patch(color=MID_BLUE, label="FY30 (steady state)")],
               loc="upper right", bbox_to_anchor=(0.98, 0.93), ncol=2, frameon=False, fontsize=8.5)
    save(fig, "unit_economics_by_channel.png")

    # 08 Channel mix (100% stacked) ----------------------------------------------
    mix = cfg["plan"]["channel_mix"]
    fig, ax = plt.subplots(figsize=(9, 4.4))
    fig.subplots_adjust(left=0.08, right=0.80, top=0.80, bottom=0.10)
    title(fig, "Partners take over from Telecom Leader's own sales force as the business scales",
          "Share of new hospitals by channel (model input)")
    order = [("partner", "Certified partners", BLUE), ("ecosystem", "Ecosystem referrals", ORANGE),
             ("direct", "Telecom Leader direct sales", AQUA)]
    for i, m in enumerate(mix):
        bottom = 0
        for key, name, col in order:
            v = m[key] * 100
            ax.bar(i, v, bottom=bottom, width=0.5, color=col, edgecolor="white", linewidth=2)
            ax.text(i, bottom + v / 2, f"{v:.0f}%", ha="center", va="center",
                    color="white" if col == BLUE else INK, fontsize=9, fontweight="bold")
            bottom += v
    last = mix[-1]
    bottom = 0
    for key, name, col in order:
        v = last[key] * 100
        ax.text(len(mix) - 0.6, bottom + v / 2, name, va="center", fontsize=9, color=INK)
        bottom += v
    ax.set_xticks(range(len(years)), years, color=INK)
    ax.set_ylim(0, 100)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.0f}%"))
    style(ax, "y")
    save(fig, "channel_mix.png")

    # 11 Revenue and EBITDA (two panels, one axis each) ---------------------------
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
    fig.subplots_adjust(left=0.07, right=0.98, top=0.76, bottom=0.10, wspace=0.25)
    title(fig, f"Revenue reaches ₹{base['revenue'][-1] / CR:,.0f} crore in {years[-1]}; "
               f"EBITDA turns positive in {base['first_positive_ebitda']}",
          "Base case, ₹ crore (model output)")
    rev = [x / CR for x in base["revenue"]]
    axes[0].bar(years, rev, width=0.5, color=BLUE)
    for x, v in zip(years, rev):
        axes[0].text(x, v + 4, f"{v:,.0f}" if v >= 10 else f"{v:.1f}", ha="center", fontsize=9, color=INK)
    axes[0].set_title("Revenue", fontsize=10, color=INK, loc="left")
    axes[0].set_ylim(0, 280)
    eb = [x / CR for x in base["ebitda"]]
    axes[1].bar(years, eb, width=0.5, color=[RED if v < 0 else BLUE for v in eb])
    for x, v in zip(years, eb):
        axes[1].text(x, v + (3 if v >= 0 else -9), fmt_signed(v), ha="center", fontsize=9, color=INK)
    axes[1].axhline(0, color=AXIS, linewidth=1)
    axes[1].set_title("EBITDA (red = loss, blue = profit)", fontsize=10, color=INK, loc="left")
    axes[1].set_ylim(-55, 100)
    for a in axes:
        style(a, "y")
    save(fig, "revenue_and_ebitda.png")

    # 12 Cumulative cash -----------------------------------------------------------
    pre = -cfg["plan"]["prelaunch_cr"]
    xs = ["FY27\n(pre-launch)"] + years
    fig, ax = plt.subplots(figsize=(9, 4.8))
    fig.subplots_adjust(left=0.1, right=0.82, top=0.80, bottom=0.14)
    cc = [x / CR for x in base["cumulative_cash"]]
    low = min(range(len(cc)), key=lambda i: cc[i])
    repaid = next((years[i] for i in range(low, len(cc)) if cc[i] >= 0), None)
    title(fig, f"Base-case funding peaks at ₹{-cc[low]:.0f} crore in {years[low]}"
               + (f" and is repaid in {repaid}" if repaid else " and is not repaid within the plan"),
          "Cumulative cash including pre-launch spend, ₹ crore (model output)")
    ax.axhline(0, color=AXIS, linewidth=1)
    for name, col in [("base", BLUE), ("conservative", ORANGE), ("aggressive", AQUA)]:
        v = [pre] + [x / CR for x in sc[name]["cumulative_cash"]]
        ax.plot(xs, v, color=col, linewidth=2, marker="o", markersize=5, markeredgecolor="white",
                markeredgewidth=1.5)
        ax.text(5.15, v[-1], f"{name.capitalize()}  {fmt_signed(v[-1])}", va="center", fontsize=9.5, color=INK)
    b = [pre] + [x / CR for x in base["cumulative_cash"]]
    trough = min(range(len(b)), key=lambda i: b[i])
    ax.plot(trough, b[trough], "o", markersize=10, color=BLUE, markeredgecolor="white", markeredgewidth=2, zorder=5)
    ax.annotate(f"Base-case peak funding ₹{-b[trough]:.0f} cr", (trough, b[trough]), (trough - 0.25, -150),
                ha="right", fontsize=9.5, color=INK, fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.set_ylim(-165, 190)
    style(ax, "y")
    save(fig, "cumulative_cash.png")

    # 14 Tornado -----------------------------------------------------------------
    rows = sorted(sens["rows"], key=lambda r: abs(r["final_ebitda_high_cr"] - r["final_ebitda_low_cr"]))
    b0 = sens["base_final_ebitda_cr"]
    fig, ax = plt.subplots(figsize=(9, 4.4))
    fig.subplots_adjust(left=0.27, right=0.95, top=0.78, bottom=0.14)
    short = {"New customers a year": "volume", "Price per unit": "price", "Annual churn": "churn",
             "Fixed costs (product, G&A)": "fixed costs", "Acquisition cost": "acquisition cost"}
    top, nxt, least = short[rows[-1]["driver"]], short[rows[-2]["driver"]], short[rows[0]["driver"]]
    title(fig, f"{top.capitalize()} and {nxt} move {years[-1]} EBITDA most; {least} matters least",
          f"FY32 EBITDA, ₹ crore, when one driver changes (base ₹{b0:.0f} crore; model output)")
    ranges = {"New customers a year": "±30%", "Price per unit": "±15%", "Annual churn": "±4 points",
              "Fixed costs (product, G&A)": "±20%", "Acquisition cost": "±25%"}
    for i, r in enumerate(rows):
        lo, hi = r["final_ebitda_low_cr"], r["final_ebitda_high_cr"]
        ax.barh(i, lo - b0, left=b0, height=0.45, color=RED)
        ax.barh(i, hi - b0, left=b0, height=0.45, color=BLUE)
        ax.text(lo - 1.5, i, f"{lo:.0f}", va="center", ha="right", fontsize=9, color=INK)
        ax.text(hi + 1.5, i, f"{hi:.0f}", va="center", ha="left", fontsize=9, color=INK)
    ax.axvline(b0, color=INK2, linewidth=1)
    ax.set_yticks(range(len(rows)), [f"{r['driver'].replace('customers', 'hospitals').replace('unit', 'bed')} "
                                     f"({ranges[r['driver']]})" for r in rows], color=INK, fontsize=9)
    ax.text(b0, len(rows) - 0.35, f"Base {b0:.0f}", ha="center", fontsize=9, color=INK2)
    ax.legend(handles=[Patch(color=RED, label="Worse case"), Patch(color=BLUE, label="Better case")],
              loc="lower right", frameon=False, fontsize=8.5)
    ax.set_xlim(25, 140)
    style(ax, "x")
    ax.spines["left"].set_visible(False)
    save(fig, "sensitivity_tornado.png")

    # Market coverage (operating model) ---------------------------------------------
    opm = om.run_operating_model(cfg)
    rows = opm["rows"]
    core = opm["core_market"]
    conv = opm["overall_conversion"]
    lo_k, hi_k = [f"{c:.0%}" for c in sorted(om.OPERATING["coverage_cases"], reverse=True)]
    first = next(i for i, r in enumerate(rows) if r["conversations_share_of_core"] >= 0.45)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    fig.subplots_adjust(left=0.09, right=0.80, top=0.78, bottom=0.10)
    title(fig, f"The plan needs {rows[first]['conversations_share_of_core']:.0%} of the core market to hear the pitch "
               f"in {years[first]}, {rows[-1]['conversations_share_of_core']:.0%} by {years[-1]}",
          f"Owner conversations needed a year: dot at {conv:.0%} conversation-to-signature, range at {hi_k}–{lo_k} "
          f"(model output;\nconversion rates are the author's estimates, to be measured in the pilot)")
    ax.axhline(core, color=INK2, linewidth=1)
    ax.text(4.25, core, f"Core market\n{core:,.0f} hospitals", va="center", fontsize=9, color=INK)
    for i, r in enumerate(rows):
        lo = r["coverage_cases"][lo_k] * core
        hi = r["coverage_cases"][hi_k] * core
        mid = r["funnel"][om.OPERATING["funnel"][0][0]]
        ax.plot([i, i], [lo, hi], color=LIGHT_BLUE, linewidth=8, solid_capstyle="round", zorder=2)
        ax.plot(i, mid, "o", markersize=9, color=BLUE, markeredgecolor="white", markeredgewidth=2, zorder=3)
        ax.text(i + 0.12, mid, f"{mid:,.0f}", va="center", fontsize=9.5, color=INK)
    ax.set_xticks(range(len(years)), years, color=INK)
    ax.set_xlim(-0.4, 4.2)
    ax.set_ylim(0, 33000)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
    style(ax, "y")
    save(fig, "market_coverage.png")

if __name__ == "__main__":
    main()
