# Charts & Graphs — Use Cases, Examples, and Common Issues

Knowing when to apply and when not to apply a particular chart or graph is more important than knowing how to do it and what it does. It is always best to keep it as simple and minimal as possible. This guide helps you match the right chart to your data and communicate insights clearly.

> **Disclaimer:** All charts in this guide use randomly generated data for illustration purposes only. The data does not represent any real-world values or events.

---

## Box Plot

**Use case:** Summarizing the distribution of a dataset at a glance.

**What it shows:**
- Median (50th percentile)
- Lower quartile (25th percentile) and upper quartile (75th percentile)
- Interquartile range (IQR = Q3 − Q1)
- Upper and lower adjacent values (whiskers)
- Outliers (individual points beyond the whiskers)

**Example:** Comparing exam score distributions across teams.

![Box Plot](images/box_plot.png)

---

## Scatter Plot

**Use case:** Showing the relationship between two continuous variables.

**What it shows:** Each point represents one observation with an x and y value.

**Example:** Height vs. weight across a population.

![Scatter Plot](images/scatter_plot.png)

**Common issues:**
- **Overplotting** — when many points overlap, making it hard to see density. Alternative: use a heatmap.
- **Correlation vs. causation** — a visible trend does not imply one variable causes the other.

**Useful options:**
- Add a trend line to highlight the direction of the relationship.
- Encode a third categorical variable using color or shape.

---

## Bubble Chart

**Use case:** Showing the relationship between three variables simultaneously.

**What it shows:** x-axis, y-axis, and a third variable encoded as the size of each bubble.

**Example:** Country GDP (x), life expectancy (y), and population (bubble size).

![Bubble Chart](images/bubble_chart.png)

---

## Line Graph

**Use case:** Displaying how a value changes over time (time series data).

**Example:** Monthly website traffic over a year.

![Line Graph](images/line_graph.png)

---

## Bar Chart

**Use case:** Comparing discrete categories against a numeric value.

**Example:** Sales per product category.

![Bar Chart](images/bar_chart.png)

**Good practices:**
- Use **vertical** bars by default.
- Use **horizontal** bars when category labels are long, to improve readability.
- Include **value annotations** in the middle or at the end of bars for quick reference.

---

## Histogram

**Use case:** Showing the distribution of a single continuous variable by grouping values into ranges (bins).

**Example:** Distribution of heights across a population.

![Histogram](images/histogram.png)

**Note:** When data is categorical (e.g., country, favorite movie), use a bar chart instead. Histograms are for continuous data only.

---

## Pie Chart

**Use case:** Showing how individual parts contribute to a whole (values must sum to 100%).

**Example:** Browser market share.

![Pie Chart](images/pie_chart.png)

**Good practice:** Ideally used with fewer than 7 categories — too many slices make it hard to compare.

---

## Stacked Bar Chart

**Use case:** Showing the composition of each primary bar based on a second categorical variable, while still allowing comparison of totals.

**Example:** Total sales per region, stacked by product type.

![Stacked Bar Chart](images/stacked_bar_chart.png)

**Variant — 100% Stacked Bar:** Use when you care only about relative proportions, not absolute values.

---

## Grouped Bar Chart

**Use case:** Comparing values across multiple categories and sub-categories side by side.

**Example:** Quarterly revenue per product line, with each quarter grouped together.

![Grouped Bar Chart](images/grouped_bar_chart.png)

---

## Heatmap

**Use case:** Visualizing the density or intensity of values across two dimensions. A good alternative to scatter plots when overplotting is an issue.

**Example:** Number of support tickets by day of week and hour of day.

![Heatmap](images/heatmap.png)

---

## Funnel Chart

**Use case:** Visualizing sequential steps in a process and the drop-off between each stage.

**Example:** E-commerce conversion funnel — visits → product views → add to cart → checkout → purchase.

![Funnel Chart](images/funnel_chart.png)

---

## References

1. [Data Analyst Roadmap](https://roadmap.sh/data-analyst) — roadmap.sh
2. [Bar Chart Complete Guide](https://www.atlassian.com/data/charts/bar-chart-complete-guide) — Atlassian
3. [Histogram](https://www.mathsisfun.com/data/histograms.html) — MathIsFun
4. [Line Graph](https://www.investopedia.com/terms/l/line-graph.asp) — Investopedia
5. [What is a Stacked Chart](https://www.spotfire.com/glossary/what-is-a-stacked-chart) — Spotfire
6. [Stacked Bar Chart Complete Guide](https://www.atlassian.com/data/charts/stacked-bar-chart-complete-guide) — Atlassian
7. [What is a Scatter Plot](https://www.atlassian.com/data/charts/what-is-a-scatter-plot) — Atlassian
8. [Heatmap Complete Guide](https://www.atlassian.com/data/charts/heatmap-complete-guide) — Atlassian
9. [Funnel Chart Complete Guide](https://www.atlassian.com/data/charts/funnel-chart-complete-guide) — Atlassian
10. [Pie Chart Complete Guide](https://www.atlassian.com/data/charts/pie-chart-complete-guide) — Atlassian
