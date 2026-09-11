# Insight-driven analysis — a style guide

Most dashboards and reports are chart catalogues. A heading names the chart, a caption
explains how to read it, and the reader is left to find the point. This guide describes the
opposite order: **state the finding, then show the chart that proves it.**

It applies to dashboard pages, KPI rows, written reports and slide decks alike. The
principles come first, then how to write the claim sentence, a report structure, a
checklist, and a small [builder](builder/) that turns one script into a Markdown and PDF
report in this style.

> All charts in this guide use randomly generated data.

---

## 1. Principles

### 1.1 Claim first, chart as evidence

Every chart is preceded by one sentence that states the conclusion. The chart proves it. A
reader who skips the chart should still leave with the point.

| Catalogue style (avoid) | Insight style (use) |
|---|---|
| **Winners by region** — bar chart | **Two regions tie on winners, but per student one of them produces twice as many.** Then the chart. |
| **Absence rate by branch** | **Nine branches drive 40% of all absences.** Then the chart. |
| **Monthly revenue** | **Revenue turned in March and has grown for five months since.** Then the chart. |

On a dashboard the heading carries the claim and the caption carries the caveat or the
reading aid, not the other way round. Where the claim depends on data that refreshes, build
the sentence from the data (look up the maximum, the minimum, the share, and format them
into text) so it stays true after the next refresh.

### 1.2 Every number has a benchmark

A value alone is not a finding. Pair it with at least one of:

- **the average** of the group it belongs to — a reference line on ranking charts, a delta on KPI cards;
- **the previous period** — change with direction and size;
- **the expected value** — share of population versus share of outcome, rates per 1,000 instead of counts;
- **the distribution** — where this entity sits among all entities.

A KPI card has three slots: label, value, comparison. Never ship one with the third slot empty.

![Counts alone versus rate with a benchmark](images/benchmark_before_after.png)

*Left: the same six regions ranked by count. Right: ranked by rate per 1,000 with the group
average marked. The ranking changes and the reader can now see who is above and below.*

### 1.3 Look under the aggregate

An average hides the spread. When reporting a figure for a group, also show how its members
are distributed: how many sit above, near and below the benchmark. A banded distribution
bar or an entity-level grid says more than a single mean.

![One average versus the distribution behind it](images/distribution_before_after.png)

*Left: regional averages, all close to the group mean. Right: the same units by band.
Regions with near-identical averages differ in how many units sit in the "act" band.*

### 1.4 A named score with traffic lights

Decision-makers read a ranked, colour-coded list faster than five charts. When several
metrics describe one entity, combine them into a named composite with explicit criteria, and
colour by band. Rules:

- name the criteria and their weights where the score is shown;
- use three bands at most: good, watch, act;
- show the sample size next to the score.

### 1.5 Narrate change, not state

Where a time axis exists, say what changed and when: which entities improved since last
period, where a trend turned. Annotate the turning points on the chart itself. A trend
badge (rising, flat, falling, with the slope) next to a KPI is the smallest version of this.

### 1.6 A watchlist of outliers

End every section with a short, named list of what to watch: units with zero results,
units whose rate worsened most, categories with no entry in a region. A list of five names
beats a chart of fifty bars.

### 1.7 One-page drill-down

For a single entity, open with a scorecard: its rank on each criterion, its band, its
trend. Then the supporting charts. The scorecard is what gets read.

### 1.8 What not to do

- **No causal language the data cannot support.** Avoid "because" and "leads to". Use "coincides with", "is associated with", or state the two facts side by side.
- **No result without its denominator.** Compare counts as rates, and state the base of every rate.
- **No hiding small samples.** A unit with a base of 300 and one success is not "top rate". Flag or exclude small bases, and state the rule.
- **No colour without meaning.** Colour encodes category, band or magnitude. It is never decoration, and it has one meaning per figure.
- **No chart title inside the figure.** The claim is the heading above it.

---

## 2. Writing the claim

A claim sentence has three parts: **the entity, the comparison, the magnitude.**

| Weak | Strong |
|---|---|
| Sales by region. | The North region sells 30% less per store than the average. |
| Attendance has changed. | Attendance fell in 12 of 40 branches since last quarter, most in the two largest. |
| Distribution of scores. | A third of units score below the acceptable band, all of them in two districts. |

Tests for a good claim:

1. It is one sentence.
2. It contains a comparison (against a benchmark, a period, an expectation or a distribution).
3. It names the entity, not the chart type.
4. Someone could disagree with it. "Sales by region" cannot be wrong, so it is not a claim.
5. It is generated from the data if the data refreshes.

---

## 3. Report structure

A written report follows this order. Each report is produced by one script that reads the
same data as the dashboard, so the numbers never diverge between the two.

1. **Title block** — subject, period, data date, one-line scope.
2. **Headline** — three to six KPIs, each with its comparison, then one paragraph saying what the period looked like overall.
3. **Key findings** — numbered. Each finding is:
   - a bold one-sentence claim;
   - two or three sentences of evidence with the numbers;
   - one chart or one small table that proves it;
   - a caveat line if the finding has one.
4. **Watchlist** — named entities that need attention, with the reason.
5. **Method and data** — sources, definitions, denominators, known gaps.
6. **Appendix tables** — full rankings for readers who want to look up their own entity.

A blank [report template](report-template.md) follows this structure. The
[builder](builder/) produces Markdown, PNG charts and a PDF from one list of blocks in this
order; the [examples](examples/) folder shows the output.

---

## 4. Checklist

Before shipping a dashboard page or a report:

- [ ] Every chart has a claim sentence above it that a reader could accept without the chart.
- [ ] Every KPI has a comparison: average, previous period, expected value, or distribution.
- [ ] Rates are used where entities differ in size, and the denominator is stated.
- [ ] Sample size is visible wherever a rate or a rank is shown.
- [ ] Small-sample entities are flagged or excluded, and the rule is stated.
- [ ] Colour has one meaning per figure: categorical, sequential or banded, never mixed.
- [ ] Each section ends with a named watchlist or a concrete "look here next".
- [ ] No causal wording beyond what the data supports.
- [ ] The report can be regenerated from the data by running one script.

---

## 5. Glossary

- **Benchmark** — the value a number is compared against: an average, a previous period, an expected value.
- **Denominator** — the base a rate is computed on. A rate without its denominator is a count in disguise.
- **Band** — a named range of a score with a colour and a meaning (good, watch, act).
- **Scorecard** — the one-screen summary of a single entity: rank on each criterion, band, trend.
- **Watchlist** — a short, named list of entities that need attention, each with the reason.
- **Concentration** — how much of an outcome sits in how few entities. Report it as "top ten hold N%" or as a Gini coefficient with a Lorenz curve.

---

## 6. Further reading

- Cole Nussbaumer Knaflic, *Storytelling with Data* (2015) — the claim-then-chart discipline for business audiences.
- Barbara Minto, *The Pyramid Principle* — lead with the conclusion, support below.
- Stephen Few, *Show Me the Numbers* — table and graph design for analysis.
- Edward Tufte, *The Visual Display of Quantitative Information* — data-ink and the case against decoration.
