# Report builder

`report_builder.py` turns one list of blocks into three outputs with the same content:

- `<name>.md` — Markdown, charts referenced as PNG files;
- `<name>/*.png` — the charts, exported at 2× scale;
- `<name>.pdf` — an A4 PDF printed from an HTML build.

It enforces the structure in the [style guide](../README.md#3-report-structure): a KPI
without a comparison is rejected, a finding's heading stays on the same page as its first
paragraph, and every figure carries a caption.

```python
from report_builder import Report

r = Report("Attendance fell in the largest branches this quarter")
r.p("Scope: 40 branches, Q2 2026, data extracted 1 July.")
r.h2("Headline")
r.kpi([("Branches", "40", "6 more than last year"),
       ("Attendance", "91%", "−2 pts vs Q1"),
       ("Below target", "12 of 40", "8 of 34 in Q1")])
r.h3("1. Attendance fell in 12 of 40 branches, most in the two largest")
r.p("Evidence with the numbers, the benchmark and the base.")
r.fig("attendance", plotly_or_matplotlib_figure_or_png_path, "Attendance change by branch")
r.caveat("Branches opened this quarter are excluded.")
r.h2("Watchlist")
r.bullets(["**Branch A.** −6 pts, largest cohort.", "**Branch B.** −5 pts."])
r.build("out", "q2_attendance")
```

## Requirements

- Python 3.10+, `pandas`, `numpy`.
- `plotly` if you pass Plotly figures; `matplotlib` if you pass Matplotlib figures.
- A Chrome or Chromium binary for Plotly export and for the PDF. It is found on `PATH`
  (`google-chrome`, `chromium`, `chromium-browser`, `chrome`, `msedge`) or via the `CHROME`
  environment variable. No `kaleido`, `weasyprint` or `wkhtmltopdf` is needed.
- Without Chrome: pass PNG paths or Matplotlib figures and call `build(..., pdf=False)`.

## How the export works

Plotly figures are written to a single-chart HTML page with the `plotly.min.js` that ships
inside the `plotly` package, then screenshotted with headless Chrome at the figure's width
and height. The PDF is printed by Chrome from a JS-free HTML that embeds the PNGs as data
URIs, so the same image appears in the Markdown and the PDF.

Plotly's default margins are fine for static export. If your project template uses tight
margins for on-screen use, set `margin=` or `yaxis.automargin=True` on report figures.

## Demo

`demo_build.py` builds a report from randomly generated data into `../examples/demo/` and
regenerates the before/after images used by the guide in `../images/`:

```bash
pip install pandas numpy plotly
python demo_build.py
```

## Styling

`Style` holds the font stack, accent colour, page size, margins and default chart size. Pass
your own: `Report(title, style=Style(accent="#2a78d6", page="Letter"))`.
