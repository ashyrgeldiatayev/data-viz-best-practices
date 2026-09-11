"""Findings-first report builder: one list of blocks -> Markdown, PNG charts and an A4 PDF.

    from report_builder import Report

    r = Report("Quarterly review: attendance fell in the largest branches")
    r.p("Scope sentence.")
    r.h2("Headline")
    r.kpi([("Branches", "40", "6 more than last year"), ("Attendance", "91%", "-2 pts vs Q1")])
    r.h3("1. Attendance fell in 12 of 40 branches, most in the two largest")
    r.p("Evidence with numbers.")
    r.fig("attendance", plotly_figure, "Attendance change by branch")
    r.caveat("Branches opened this quarter are excluded.")
    r.build("out", "q2_review")          # out/q2_review.md, out/q2_review/*.png, out/q2_review.pdf

Charts may be Plotly figures, Matplotlib figures, or paths to existing PNG files. Plotly
charts are rendered by opening a single-chart HTML page in headless Chrome and taking a
screenshot, so no image-export package is required; Matplotlib figures are saved directly.
The PDF is printed by headless Chrome from a JS-free HTML that embeds the PNGs.

Requirements: pandas; plotly if you pass Plotly figures; matplotlib if you pass Matplotlib
figures; a Chrome or Chromium binary on PATH (or the CHROME environment variable) for Plotly
export and for the PDF. Everything else is the standard library.
"""
from __future__ import annotations

import base64
import html
import os
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

CHROME_CANDIDATES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge",
                     "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]


def find_chrome() -> str:
    env = os.environ.get("CHROME")
    if env and (shutil.which(env) or Path(env).exists()):
        return env
    for name in CHROME_CANDIDATES:
        found = shutil.which(name) or (name if Path(name).exists() else None)
        if found:
            return found
    raise RuntimeError("No Chrome/Chromium found. Install one or set CHROME=/path/to/chrome. "
                       "Without it, pass PNG paths instead of Plotly figures and build with pdf=False.")


@dataclass
class Style:
    font: str = "Noto Sans, DejaVu Sans, Helvetica, Arial, sans-serif"
    accent: str = "#149a80"
    text: str = "#1f2620"
    muted: str = "#6b756f"
    rule: str = "#cfe6df"
    soft: str = "#f1f7f4"
    line: str = "#e7ece9"
    page: str = "A4"
    margin: str = "16mm 16mm 18mm 16mm"
    chart_width: int = 760      # CSS px; fits the A4 content width at the default margins
    chart_height: int = 400
    scale: int = 2              # device scale factor for PNG export


class Report:
    def __init__(self, title: str, style: Style | None = None):
        self.style = style or Style()
        self.blocks: list[tuple] = [("h1", title)]
        self.figs: dict[str, object] = {}

    # ---- blocks ---------------------------------------------------------------------------
    def h2(self, text):
        self.blocks.append(("h2", text)); return self

    def h3(self, text):
        self.blocks.append(("h3", text)); return self

    def p(self, text):
        self.blocks.append(("p", text)); return self

    def caveat(self, text):
        self.blocks.append(("caveat", text)); return self

    def kpi(self, items):
        """items: list of (label, value, comparison). The third slot is mandatory by design."""
        for it in items:
            if len(it) != 3:
                raise ValueError(f"KPI needs (label, value, comparison); got {it!r}. A value without a comparison is not a finding.")
        self.blocks.append(("kpi", list(items))); return self

    def fig(self, key, figure, caption):
        """figure: Plotly figure, Matplotlib figure, or path to a PNG."""
        self.figs[key] = figure
        self.blocks.append(("fig", key, caption)); return self

    def table(self, df: pd.DataFrame):
        self.blocks.append(("table", df.copy())); return self

    def bullets(self, items):
        self.blocks.append(("bullets", list(items))); return self

    def pagebreak(self):
        self.blocks.append(("pagebreak",)); return self

    # ---- build ---------------------------------------------------------------------------
    def build(self, out_dir, name, pdf=True) -> dict:
        out = Path(out_dir); img_dir = out / name
        out.mkdir(parents=True, exist_ok=True); img_dir.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            for key, figure in self.figs.items():
                self._export(key, figure, img_dir, tmp)
            (out / f"{name}.md").write_text(self._markdown(name), encoding="utf-8")
            paths = {"markdown": out / f"{name}.md", "charts": img_dir}
            if pdf:
                page = tmp / "report.html"
                page.write_text(self._html(img_dir), encoding="utf-8")
                self._chrome(["--no-pdf-header-footer", f"--print-to-pdf={out / (name + '.pdf')}", page.as_uri()])
                paths["pdf"] = out / f"{name}.pdf"
        return paths

    # ---- chart export --------------------------------------------------------------------
    def _export(self, key, figure, img_dir: Path, tmp: Path):
        target = img_dir / f"{key}.png"
        if isinstance(figure, (str, Path)):
            shutil.copyfile(figure, target)
        elif hasattr(figure, "to_html"):                       # plotly
            from plotly.offline import get_plotlyjs
            w = figure.layout.width or self.style.chart_width
            h = figure.layout.height or self.style.chart_height
            figure.update_layout(width=w, height=h)
            frag = figure.to_html(include_plotlyjs=False, full_html=False, config={"staticPlot": True})
            page = tmp / f"{key}.html"
            page.write_text(f"<!doctype html><html><head><meta charset='utf-8'><script>{get_plotlyjs()}</script></head>"
                            f"<body style='margin:0;background:#fff'>{frag}</body></html>", encoding="utf-8")
            self._chrome([f"--window-size={w},{h}", f"--force-device-scale-factor={self.style.scale}",
                          f"--screenshot={target}", page.as_uri()])
        elif hasattr(figure, "savefig"):                        # matplotlib
            figure.savefig(target, dpi=96 * self.style.scale, bbox_inches="tight", facecolor="white")
        else:
            raise TypeError(f"Unsupported figure for {key!r}: {type(figure)}")

    def _chrome(self, args, timeout=120):
        cmd = [find_chrome(), "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
               "--virtual-time-budget=6000"] + args
        subprocess.run(cmd, check=True, timeout=timeout, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # ---- markdown ------------------------------------------------------------------------
    def _markdown(self, name):
        out = []
        for kind, *rest in self.blocks:
            if kind in ("h1", "h2", "h3"):
                out.append("#" * int(kind[1]) + f" {rest[0]}\n")
            elif kind == "p":
                out.append(f"{rest[0]}\n")
            elif kind == "caveat":
                out.append(f"> {rest[0]}\n")
            elif kind == "kpi":
                items = rest[0]
                out.append("| " + " | ".join(l for l, _, _ in items) + " |")
                out.append("|" + "---|" * len(items))
                out.append("| " + " | ".join(f"**{v}**" for _, v, _ in items) + " |")
                out.append("| " + " | ".join(c for _, _, c in items) + " |\n")
            elif kind == "fig":
                key, caption = rest
                out.append(f"![{caption}]({name}/{key}.png)\n")
            elif kind == "table":
                df = rest[0]
                out.append("| " + " | ".join(map(str, df.columns)) + " |")
                out.append("|" + "---|" * len(df.columns))
                out.extend("| " + " | ".join(_fmt(v) for v in row) + " |" for row in df.itertuples(index=False))
                out.append("")
            elif kind == "bullets":
                out.extend(f"- {i}" for i in rest[0]); out.append("")
            elif kind == "pagebreak":
                out.append("---\n")
        return "\n".join(out)

    # ---- html / pdf ----------------------------------------------------------------------
    def _css(self):
        s = self.style
        return f"""
@page {{ size: {s.page}; margin: {s.margin}; }}
body {{ font-family: {s.font}; font-size: 10.5pt; color: {s.text}; line-height: 1.45; margin: 0; }}
h1 {{ font-size: 22pt; color: {s.accent}; margin: 0 0 6pt; line-height: 1.2; }}
h2 {{ font-size: 15pt; color: {s.accent}; margin: 20pt 0 6pt; border-bottom: 1.5px solid {s.rule}; padding-bottom: 3pt; }}
h3 {{ font-size: 12pt; margin: 16pt 0 4pt; page-break-after: avoid; }}
p {{ margin: 0 0 8pt; }}
.lead {{ color: #4a544d; font-size: 10pt; margin-bottom: 10pt; }}
.kpi {{ display: grid; gap: 8px; margin: 8pt 0 12pt; }}
.kpi div {{ border: 1px solid #d3dad6; border-radius: 6px; padding: 8px 10px; }}
.kpi .l {{ font-size: 8.5pt; color: #4a544d; }}
.kpi .v {{ font-size: 18pt; font-weight: 600; color: {s.accent}; line-height: 1.2; margin: 2px 0; }}
.kpi .n {{ font-size: 8pt; color: {s.muted}; }}
figure {{ margin: 6pt 0 10pt; page-break-inside: avoid; }}
figure img {{ width: 100%; display: block; }}
figcaption {{ font-size: 8.5pt; color: {s.muted}; margin-top: 3pt; }}
.caveat {{ font-size: 9pt; color: {s.muted}; border-left: 3px solid {s.rule}; padding: 2pt 8pt; margin: 0 0 10pt; }}
table {{ border-collapse: collapse; width: 100%; font-size: 8.8pt; margin: 6pt 0 12pt; }}
th, td {{ border-bottom: 1px solid {s.line}; padding: 3px 6px; text-align: right; white-space: nowrap; }}
.txt {{ text-align: left; }}
th {{ background: {s.soft}; font-weight: 600; }}
tr {{ page-break-inside: avoid; }}
ul {{ margin: 0 0 10pt 16pt; padding: 0; }} li {{ margin-bottom: 4pt; }}
code {{ font-family: DejaVu Sans Mono, Menlo, monospace; font-size: 8.5pt; background: {s.soft}; padding: 0 3px; }}
.pagebreak {{ page-break-before: always; }}
.keep {{ page-break-inside: avoid; }}
"""

    def _html(self, img_dir: Path):
        out = [f"<!doctype html><html><head><meta charset='utf-8'><style>{self._css()}</style></head><body>"]
        first_p, keep_open = True, False
        for kind, *rest in self.blocks:
            if kind in ("h1", "h2", "h3") and keep_open:
                out.append("</div>"); keep_open = False
            if kind == "h3":                     # keep a finding's heading with its first paragraph
                out.append("<div class='keep'>"); keep_open = True
            if kind in ("h1", "h2", "h3"):
                out.append(f"<{kind}>{_inline(rest[0])}</{kind}>")
            elif kind == "p":
                cls = " class='lead'" if first_p else ""; first_p = False
                out.append(f"<p{cls}>{_inline(rest[0])}</p>")
                if keep_open:
                    out.append("</div>"); keep_open = False
            elif kind == "caveat":
                out.append(f"<div class='caveat'>{_inline(rest[0])}</div>")
            elif kind == "kpi":
                items = rest[0]
                cards = "".join(f"<div><div class='l'>{html.escape(str(l))}</div><div class='v'>{html.escape(str(v))}</div>"
                                f"<div class='n'>{html.escape(str(c))}</div></div>" for l, v, c in items)
                out.append(f"<div class='kpi' style='grid-template-columns: repeat({len(items)}, 1fr)'>{cards}</div>")
            elif kind == "fig":
                key, caption = rest
                data = base64.b64encode((img_dir / f"{key}.png").read_bytes()).decode()
                out.append(f"<figure><img src='data:image/png;base64,{data}' alt='{html.escape(caption)}'>"
                           f"<figcaption>{html.escape(caption)}</figcaption></figure>")
            elif kind == "table":
                df = rest[0]
                text_cols = {c for c in df.columns if df[c].dtype == object}
                cls = {c: "txt" if c in text_cols else "num" for c in df.columns}
                head = "".join(f"<th class='{cls[c]}'>{html.escape(str(c))}</th>" for c in df.columns)
                rows = "".join("<tr>" + "".join(f"<td class='{cls[c]}'>{html.escape(_fmt(v))}</td>"
                                                for c, v in zip(df.columns, row)) + "</tr>"
                               for row in df.itertuples(index=False))
                out.append(f"<table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>")
            elif kind == "bullets":
                out.append("<ul>" + "".join(f"<li>{_inline(i)}</li>" for i in rest[0]) + "</ul>")
            elif kind == "pagebreak":
                out.append("<div class='pagebreak'></div>")
        if keep_open:
            out.append("</div>")
        out.append("</body></html>")
        return "\n".join(out)


# ---- helpers ------------------------------------------------------------------------------
def _fmt(v):
    if isinstance(v, (float, np.floating)):
        if np.isnan(v):
            return "—"
        return f"{v:,.1f}" if abs(v - round(v)) > 1e-9 else f"{int(round(v)):,}"
    if isinstance(v, (int, np.integer)) and not isinstance(v, bool):
        return f"{int(v):,}"
    return str(v)


def _inline(text):
    """Escape HTML, then turn **bold** and `code` spans into tags."""
    text = html.escape(str(text), quote=False)
    parts = text.split("**")
    text = "".join(p if i % 2 == 0 else f"<b>{p}</b>" for i, p in enumerate(parts))
    parts = text.split("`")
    return "".join(p if i % 2 == 0 else f"<code>{p}</code>" for i, p in enumerate(parts))
