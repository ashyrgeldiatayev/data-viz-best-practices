# Data best practices

Short, opinionated guides for people who turn data into charts, dashboards and reports.
Each guide lives in its own folder with its examples and the code that produced them.

| Guide | What it covers |
|---|---|
| [Charts & Graphs](charts-and-graphs/README.md) | Which chart fits which question, with examples and the common mistakes for each type. |
| [Insight-driven analysis](insight-driven-analysis/README.md) | How to present findings so the reader leaves with the point: claim first, chart as evidence, every number with a benchmark, and a report structure that follows from it. Includes a report template, a worked example and a small builder that produces Markdown and PDF reports from one script. |

## Layout

```
charts-and-graphs/          chart-type guide, generate_charts.py, images/
insight-driven-analysis/    style guide (README.md), report-template.md, images/
  builder/                  report_builder.py (Markdown + PNG + PDF from one list of blocks), demo_build.py
  examples/                 worked examples built with the builder
```

Charts in the guides use randomly generated data unless an example says otherwise.
