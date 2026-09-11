"""Demo: build a findings-first report from randomly generated data, and regenerate the
before/after images used by the style guide.

    python demo_build.py

Outputs:
    ../examples/demo/demo_report.md, demo_report.pdf, demo_report/*.png
    ../images/benchmark_before_after.png, distribution_before_after.png

All numbers are synthetic. The scenario: 48 units (branches) in 6 regions, each with a head
count and a number of successful outcomes over one period and the period before.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from report_builder import Report, Style

HERE = Path(__file__).resolve().parent
EXAMPLES = HERE.parent / "examples" / "demo"
IMAGES = HERE.parent / "images"

ACCENT = "#149a80"
GRAY = "#8a938e"
SERIES = ["#149a80", "#2a78d6", "#eb6834"]
BANDS = {"act": "#e34948", "watch": "#eda100", "good": "#149a80"}
FONT = "Noto Sans, DejaVu Sans, Helvetica, Arial, sans-serif"
W = 760


# ------------------------------------------------------------------------------ synthetic data
def make_data(seed=7):
    rng = np.random.default_rng(seed)
    # region: (units, head-count range, base success rate). Central is large with a middling
    # rate, so it wins on volume; Coast is small with a high rate, so it wins on rate.
    regions = {
        "North": (8, (600, 2500), 0.040),
        "South": (9, (500, 2200), 0.033),
        "East": (7, (600, 2600), 0.045),
        "West": (8, (500, 2400), 0.030),
        "Central": (10, (2500, 6000), 0.034),
        "Coast": (6, (300, 1200), 0.062),
    }
    rows = []
    for r, (n_units, (lo, hi), base_rate) in regions.items():
        for i in range(n_units):
            heads = int(rng.integers(lo, hi))
            rate = max(0.002, rng.normal(base_rate, 0.012))
            prev = max(0.002, rate + rng.normal(0, 0.008))
            rows.append({"region": r, "unit": f"{r}-{i + 1:02d}", "heads": heads,
                         "outcomes": int(rng.binomial(heads, rate)),
                         "outcomes_prev": int(rng.binomial(heads, prev)),
                         "score": float(np.clip(rng.normal(4.1, 0.45), 2.5, 5))})
    df = pd.DataFrame(rows)
    df["rate"] = df["outcomes"] / df["heads"] * 1000
    df["rate_prev"] = df["outcomes_prev"] / df["heads"] * 1000
    df["delta"] = df["rate"] - df["rate_prev"]
    return df


def _layout(fig, height=400, **kw):
    fig.update_layout(width=W, height=height, font=dict(family=FONT, size=13), paper_bgcolor="white",
                      plot_bgcolor="white", margin=dict(l=60, r=30, t=50, b=60),
                      legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0), **kw)
    fig.update_xaxes(gridcolor="#e7ece9", zerolinecolor="#d3dad6")
    fig.update_yaxes(gridcolor="#e7ece9", zerolinecolor="#d3dad6")
    return fig


# ------------------------------------------------------------------------------ guide images
def image_benchmark(reg, titles=("Before: outcomes (count)", "After: outcomes per 1,000, with benchmark")):
    """Left: counts only. Right: rate per 1,000 with the all-region benchmark."""
    by_count = reg.sort_values("outcomes", ascending=False)
    by_rate = reg.sort_values("rate", ascending=False)
    bench = reg["outcomes"].sum() / reg["heads"].sum() * 1000
    fig = make_subplots(rows=1, cols=2, subplot_titles=titles, horizontal_spacing=0.12)
    fig.add_trace(go.Bar(x=by_count.index, y=by_count["outcomes"], marker_color=ACCENT, showlegend=False,
                         text=by_count["outcomes"], textposition="outside"), row=1, col=1)
    colors = [ACCENT if v >= bench else GRAY for v in by_rate["rate"]]
    fig.add_trace(go.Bar(x=by_rate.index, y=by_rate["rate"].round(1), marker_color=colors, showlegend=False,
                         text=by_rate["rate"].round(0).astype(int), textposition="outside"), row=1, col=2)
    fig.add_hline(y=bench, line_dash="dash", line_color=GRAY, row=1, col=2,
                  annotation_text=f"all regions {bench:.0f}", annotation_position="top right", annotation_font_color=GRAY)
    fig.update_yaxes(title_text="Outcomes", range=[0, by_count["outcomes"].max() * 1.18], row=1, col=1)
    fig.update_yaxes(title_text="per 1,000 heads", range=[0, by_rate["rate"].max() * 1.22], row=1, col=2)
    return _layout(fig, 380)


def image_distribution(df):
    """Left: one average per region. Right: units by score band."""
    reg = df.groupby("region")["score"].mean().sort_values(ascending=False)
    band = pd.cut(df["score"], [0, 3.6, 4.0, 5.01], labels=["act", "watch", "good"])
    dist = pd.crosstab(df["region"], band).reindex(reg.index)
    share = dist.div(dist.sum(axis=1), axis=0) * 100
    fig = make_subplots(rows=1, cols=2, subplot_titles=("Before: average score by region", "After: units by band (act < 3.6, watch 3.6–4.0, good > 4.0)"),
                        horizontal_spacing=0.12)
    fig.add_trace(go.Bar(x=reg.index, y=reg.round(2), marker_color=ACCENT, showlegend=False,
                         text=reg.round(2), textposition="outside"), row=1, col=1)
    for b in ["act", "watch", "good"]:
        fig.add_trace(go.Bar(name=b, x=share.index, y=share[b].round(0), marker_color=BANDS[b],  # noqa: E501
                             text=dist[b].astype(str), textposition="inside", insidetextanchor="middle"), row=1, col=2)
    fig.update_yaxes(title_text="Average score", range=[0, 5.6], row=1, col=1)
    fig.update_yaxes(title_text="Share of units, %", range=[0, 100], row=1, col=2)
    fig.add_hline(y=df["score"].mean(), line_dash="dash", line_color=GRAY, row=1, col=1,
                  annotation_text=f"all units {df['score'].mean():.2f}", annotation_position="top right",
                  annotation_yshift=22, annotation_font_color=GRAY)
    fig = _layout(fig, 420, barmode="stack", legend_traceorder="normal")
    fig.update_layout(legend=dict(orientation="h", yanchor="top", y=-0.12, x=0.55), margin=dict(l=60, r=30, t=50, b=80))
    return fig


# ------------------------------------------------------------------------------ report charts
def fig_region(reg):
    return image_benchmark(reg, titles=("Outcomes by region", "Outcomes per 1,000 heads"))


def fig_concentration(df):
    u = df.sort_values("outcomes", ascending=False).reset_index(drop=True)
    cum = u["outcomes"].cumsum() / u["outcomes"].sum() * 100
    top10 = cum.iloc[9]
    fig = go.Figure()
    fig.add_trace(go.Bar(x=u.index + 1, y=u["outcomes"], marker_color=[ACCENT if i < 10 else GRAY for i in u.index],
                         name="Outcomes per unit"))
    fig.add_trace(go.Scatter(x=u.index + 1, y=cum, mode="lines", name="Cumulative share, %", yaxis="y2",
                             line=dict(color=SERIES[2], width=2)))
    fig.add_vline(x=10.5, line_dash="dash", line_color=GRAY,
                  annotation_text=f"top 10 units = {top10:.0f}%", annotation_position="top right", annotation_font_color=GRAY)
    fig.update_xaxes(title_text="Units, ranked by outcomes")
    fig.update_yaxes(title_text="Outcomes")
    fig.update_layout(yaxis2=dict(title="Cumulative share, %", overlaying="y", side="right", range=[0, 105], showgrid=False))
    return _layout(fig, 400)


def fig_change(df, n=12):
    d = df.sort_values("delta").head(n)
    fig = go.Figure(go.Bar(y=d["unit"], x=d["delta"].round(1), orientation="h",
                           marker_color=[BANDS["act"] if v < -5 else BANDS["watch"] for v in d["delta"]],
                           text=d["heads"].map("{:,} heads".format), textposition="outside"))
    fig.update_xaxes(title_text="Change in rate per 1,000 vs previous period", range=[d["delta"].min() * 1.5, 0])
    fig.update_yaxes(automargin=True)
    return _layout(fig, n * 28 + 110)


# ------------------------------------------------------------------------------ report
def build_report(df):
    reg = df.groupby("region").agg(units=("unit", "size"), heads=("heads", "sum"), outcomes=("outcomes", "sum"),
                                   outcomes_prev=("outcomes_prev", "sum"))
    reg["rate"] = reg["outcomes"] / reg["heads"] * 1000
    reg["rate_prev"] = reg["outcomes_prev"] / reg["heads"] * 1000
    bench = reg["outcomes"].sum() / reg["heads"].sum() * 1000
    bench_prev = reg["outcomes_prev"].sum() / reg["heads"].sum() * 1000
    top_count, top_rate = reg["outcomes"].idxmax(), reg["rate"].idxmax()
    low_rate = reg["rate"].idxmin()
    u = df.sort_values("outcomes", ascending=False)
    top10_share = u["outcomes"].head(10).sum() / u["outcomes"].sum() * 100
    band = pd.cut(df["score"], [0, 3.6, 4.0, 5.01], labels=["act", "watch", "good"])
    n_act = int((band == "act").sum())
    act_regions = df[band == "act"]["region"].value_counts()
    worst = df.sort_values("delta").head(3)
    fell = int((df["delta"] < 0).sum())

    r = Report(f"Period review: {top_count} leads on volume, {top_rate} on rate, and {n_act} units need action"
               if top_count != top_rate else f"Period review: {top_count} leads on volume and rate, and {n_act} units need action",
               style=Style(accent=ACCENT))
    r.p(f"Synthetic demo for the insight-driven analysis guide. {len(df)} units in {len(reg)} regions, one period "
        f"compared with the period before. All data is randomly generated.")

    r.h2("Headline")
    r.kpi([
        ("Units", f"{len(df)}", f"{len(reg)} regions"),
        ("Outcomes", f"{int(reg['outcomes'].sum()):,}", f"{int(reg['outcomes'].sum() - reg['outcomes_prev'].sum()):+,} vs previous period"),
        ("Rate per 1,000", f"{bench:.0f}", f"{bench - bench_prev:+.1f} vs previous period"),
        ("Units needing action", f"{n_act} of {len(df)}", f"score below 3.6; {act_regions.index[0]} has {act_regions.iloc[0]}"),
        ("Top 10 units hold", f"{top10_share:.0f}%", "of all outcomes"),
    ])
    r.p(f"{top_count} has the most outcomes because it has the most heads; per 1,000 heads it is "
        f"{'above' if reg.loc[top_count, 'rate'] > bench else 'below'} the all-region rate. {top_rate} has the best rate at "
        f"{reg.loc[top_rate, 'rate']:.0f} per 1,000, {reg.loc[top_rate, 'rate'] / reg.loc[low_rate, 'rate']:.1f}× {low_rate}. "
        f"Outcomes are concentrated: ten units hold {top10_share:.0f}%. {fell} of {len(df)} units have a lower rate than last "
        f"period, and {n_act} score below the acceptable band.")

    r.h2("Key findings")
    if top_count == top_rate:
        r.h3(f"1. {top_count} leads on both volume and rate, {reg.loc[top_rate, 'rate'] / reg.loc[low_rate, 'rate']:.1f}× the rate of {low_rate}")
    else:
        r.h3(f"1. {top_count} leads on volume, but {top_rate} produces {reg.loc[top_rate, 'rate'] / reg.loc[top_count, 'rate']:.1f}× as many outcomes per head")
    r.p(f"{top_count} has {int(reg.loc[top_count, 'outcomes']):,} outcomes from {int(reg.loc[top_count, 'heads']):,} heads, a rate of "
        f"{reg.loc[top_count, 'rate']:.0f} per 1,000. {top_rate} has {int(reg.loc[top_rate, 'outcomes']):,} from "
        f"{int(reg.loc[top_rate, 'heads']):,}, a rate of {reg.loc[top_rate, 'rate']:.0f}. The all-region rate is {bench:.0f}; "
        f"regions above it are coloured, regions below are grey. Read the left panel for volume and the right for rate.")
    r.fig("region", fig_region(reg), "Outcomes by region: count and rate per 1,000 heads with the all-region benchmark")
    r.caveat("Heads are the period-end head count; units that opened during the period are counted in full.")

    r.h3(f"2. Ten of {len(df)} units hold {top10_share:.0f}% of all outcomes")
    r.p(f"The largest unit, {u.iloc[0]['unit']}, has {int(u.iloc[0]['outcomes']):,} outcomes; the median unit has "
        f"{int(df['outcomes'].median()):,}. The bottom half of units together hold "
        f"{u['outcomes'].tail(len(df) // 2).sum() / u['outcomes'].sum() * 100:.0f}%. Regional totals therefore move with a few units.")
    r.fig("concentration", fig_concentration(df), "Outcomes per unit, ranked, with cumulative share")

    r.h3(f"3. {fell} units have a lower rate than last period; the three largest falls are in {', '.join(worst['region'].unique())}")
    r.p(f"{worst.iloc[0]['unit']} fell {abs(worst.iloc[0]['delta']):.1f} per 1,000 on a base of {int(worst.iloc[0]['heads']):,} heads; "
        f"{worst.iloc[1]['unit']} fell {abs(worst.iloc[1]['delta']):.1f}. Falls larger than 5 per 1,000 are coloured red. "
        f"The label on each bar gives the base, because a small base moves the rate easily.")
    r.fig("change", fig_change(df), "Twelve units with the largest fall in rate per 1,000 versus the previous period")

    r.h3(f"4. {n_act} units score below the acceptable band, {act_regions.iloc[0]} of them in {act_regions.index[0]}")
    r.p(f"The all-unit average score is {df['score'].mean():.2f}, which looks healthy. Split into bands, {n_act} units are below 3.6 "
        f"(act), {int((band == 'watch').sum())} are between 3.6 and 4.0 (watch), and {int((band == 'good').sum())} are above 4.0. "
        f"The left panel is what an average shows; the right panel is what it hides.")
    r.fig("distribution", image_distribution(df), "Average score by region versus the distribution of units by band")

    r.h2("Watchlist")
    r.bullets([f"**{w.unit}.** Rate fell {abs(w.delta):.1f} per 1,000 on {int(w.heads):,} heads." for w in worst.itertuples()] + [
        f"**{act_regions.index[0]}.** {act_regions.iloc[0]} of its {int(reg.loc[act_regions.index[0], 'units'])} units score below 3.6.",
        f"**{low_rate}.** Lowest rate, {reg.loc[low_rate, 'rate']:.0f} per 1,000, and {int((df[df['region'] == low_rate]['delta'] < 0).sum())} of its units fell.",
    ])

    r.h2("Method and data")
    r.bullets([
        "**Source.** Randomly generated with `numpy.random.default_rng(7)` in `demo_build.py`.",
        "**Rate.** Outcomes ÷ heads × 1,000. Regional rates use regional totals, not the mean of unit rates.",
        "**Bands.** Score < 3.6 act, 3.6–4.0 watch, > 4.0 good. Thresholds are illustrative.",
        "**Change.** Rate this period minus rate in the previous period, same heads.",
        "**Reproduce.** `python demo_build.py`.",
    ])

    r.pagebreak()
    r.h2("Appendix A. Regions")
    tbl = reg.reset_index()
    tbl["rate"] = tbl["rate"].round(1); tbl["rate_prev"] = tbl["rate_prev"].round(1)
    tbl.columns = ["Region", "Units", "Heads", "Outcomes", "Outcomes (prev)", "Rate / 1,000", "Rate (prev)"]
    r.table(tbl)
    r.h2("Appendix B. Units")
    ut = df.sort_values("rate", ascending=False)[["region", "unit", "heads", "outcomes", "rate", "delta", "score"]].copy()
    for c in ["rate", "delta", "score"]:
        ut[c] = ut[c].round(2)
    ut.columns = ["Region", "Unit", "Heads", "Outcomes", "Rate / 1,000", "Change", "Score"]
    r.table(ut)
    return r


def main():
    df = make_data()
    reg = df.groupby("region").agg(heads=("heads", "sum"), outcomes=("outcomes", "sum"))
    reg["rate"] = reg["outcomes"] / reg["heads"] * 1000

    report = build_report(df)
    paths = report.build(EXAMPLES, "demo_report")
    print("report:", *paths.values())

    # guide images: exported through the same Chrome path via a throwaway report
    IMAGES.mkdir(exist_ok=True)
    shots = Report("images")
    shots.fig("benchmark_before_after", image_benchmark(reg), "")
    shots.fig("distribution_before_after", image_distribution(df), "")
    out = shots.build(IMAGES.parent / "_tmp_images", "shots", pdf=False)
    for png in Path(out["charts"]).glob("*.png"):
        png.replace(IMAGES / png.name)
    for p in [out["markdown"], Path(out["charts"])]:
        p.rmdir() if p.is_dir() else p.unlink()
    (IMAGES.parent / "_tmp_images").rmdir()
    print("images:", sorted(p.name for p in IMAGES.glob("*.png")))


if __name__ == "__main__":
    main()
