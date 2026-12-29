"""Plot helpers: one consistent visual identity for every figure in the project."""
from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter

# ---- colour system -------------------------------------------------------------------
PRIMARY = "#2E5EAA"   # key colour: what the reader should notice
ACCENT = "#E4572E"    # contrast / warning colour
GREEN = "#2FA37A"
MUTED = "#B8C4D6"     # everything that is "context"
DARK = "#222B38"
GREY = "#5B6573"
GRID = "#E6EAF0"


def apply_style() -> None:
    """Apply the project's matplotlib / seaborn theme."""
    sns.set_theme(style="white", context="notebook")
    plt.rcParams.update({
        "figure.dpi": 100,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#C9CFD8",
        "axes.labelcolor": GREY,
        "xtick.color": GREY,
        "ytick.color": GREY,
        "font.size": 10,
        "savefig.facecolor": "white",
    })


def human(x, pos=None) -> str:
    """Format numbers for axes and labels: 1234 -> 1.2K, 3400000 -> 3.4M, 0.25 -> 0.25."""
    x = float(x)
    a = abs(x)

    def trim(v: float) -> str:
        text = f"{v:.1f}"
        return text[:-2] if text.endswith(".0") else text

    if a >= 1e9:
        return trim(x / 1e9) + "B"
    if a >= 1e6:
        return trim(x / 1e6) + "M"
    if a >= 1e3:
        return trim(x / 1e3) + "K"
    if a < 1 and a != 0:
        return f"{x:.2f}"
    return f"{x:,.0f}" if x.is_integer() else f"{x:,.1f}"


human_formatter = FuncFormatter(human)


def style(ax, title: str, subtitle: str | None = None, xlabel: str | None = None,
          ylabel: str | None = None, wrap_width: int = 70) -> None:
    """Headline (the finding) in bold plus a small grey subtitle that says what is plotted."""
    offset = 8
    if subtitle:
        sub = textwrap.fill(subtitle, int(wrap_width * 1.45))
        ax.annotate(sub, xy=(0, 1), xycoords="axes fraction", xytext=(0, 6), textcoords="offset points",
                    ha="left", va="bottom", fontsize=9, color=GREY)
        offset = 6 + 12 * (sub.count("\n") + 1) + 6
    ax.annotate(textwrap.fill(title, wrap_width), xy=(0, 1), xycoords="axes fraction",
                xytext=(0, offset), textcoords="offset points", ha="left", va="bottom",
                fontsize=13, fontweight="bold", color=DARK)
    if xlabel is not None:
        ax.set_xlabel(xlabel)
    if ylabel is not None:
        ax.set_ylabel(ylabel)


def save_figure(fig, path, dpi: int = 200) -> Path:
    """Save a figure as PNG (creating the folder if needed) and return the path."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi, bbox_inches="tight", facecolor="white")
    return path
