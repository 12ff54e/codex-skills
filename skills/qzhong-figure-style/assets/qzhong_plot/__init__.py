"""Matplotlib settings for QZhong's thesis figures. Use with style() through savefig."""

from functools import lru_cache
from pathlib import Path

from matplotlib import cycler, font_manager, style as mpl_style
from matplotlib.colors import LinearSegmentedColormap


# Line and marker colors from the simulation and linear-theory notebooks.
COLORS = (
    (0.24, 0.6, 0.8),
    (0.95, 0.627, 0.1425),
    (0.455, 0.7, 0.21),
    (0.922526, 0.385626, 0.209179),
    (0.578, 0.51, 0.85),
    (0.772079, 0.431554, 0.102387),
)
MUTED = (
    (0.368417, 0.506779, 0.709798),
    (0.880722, 0.611041, 0.142051),
    (0.560181, 0.691569, 0.194885),
    (0.922526, 0.385626, 0.209179),
    (0.528488, 0.470624, 0.701351),
    (0.772079, 0.431554, 0.102387),
)
MARKERS = ("o", "s", "D", "^", "v", "P")

# Approximate the vertical scale in the thesis power-density maps.
THERMOMETER = LinearSegmentedColormap.from_list(
    "thesis_thermometer",
    ["#291ecb", "#4456e5", "#7094f0", "#9dc5f1", "#c3dfe7", "#dce4d2",
     "#e7d3b3", "#e2af8f", "#d07c6b", "#b24347", "#88152a"],
)


@lru_cache(maxsize=1)
def _load_fonts():
    for path in sorted(Path(__file__).with_name("fonts").glob("*.ttf")):
        font_manager.fontManager.addfont(str(path))


def style(palette=COLORS):
    """Return a temporary style context for creating and exporting figures."""
    _load_fonts()
    # Match the physical EPS/PDF output of the original 210-unit canvas.
    params = {
        "figure.figsize": (3.2, 2.1),
        "figure.constrained_layout.use": True,
        "figure.constrained_layout.h_pad": 0.035,
        "figure.constrained_layout.w_pad": 0.035,
        "font.family": "Linux Biolinum",
        "font.serif": ["Linux Libertine"],
        "font.size": 9.35,
        "mathtext.fontset": "custom",
        "mathtext.rm": "Linux Biolinum",
        "mathtext.it": "Linux Biolinum:italic",
        "mathtext.sf": "Linux Biolinum",
        "mathtext.cal": "STIXGeneral:italic",
        "mathtext.fallback": "stix",
        "axes.prop_cycle": cycler(color=palette),
        "axes.linewidth": 0.2,
        "axes.labelpad": 3,
        "axes.xmargin": 0.02,
        "axes.formatter.use_mathtext": True,
        "xtick.top": True,
        "ytick.right": True,
        "lines.linewidth": 1.44,
        "lines.markersize": 4,
        "lines.markeredgewidth": 0.35,
        "lines.dashed_pattern": (3, 3),
        "legend.frameon": False,
        "legend.borderpad": 0.15,
        "legend.handlelength": 1.45,
        "legend.handletextpad": 0.55,
        "legend.labelspacing": 0.6,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "path",
        "savefig.dpi": 400,
    }
    for axis in ("xtick", "ytick"):
        params.update({
            f"{axis}.direction": "in",
            f"{axis}.major.size": 2.3,
            f"{axis}.major.width": 0.2,
            f"{axis}.major.pad": 2,
            f"{axis}.minor.visible": True,
            f"{axis}.minor.size": 1.4,
            f"{axis}.minor.width": 0.2,
        })
    return mpl_style.context(params, after_reset=True)


def panel(ax, letter, xy=(0.1, 0.9), *, color="black"):
    """Place a panel letter in axes coordinates, independent of data limits."""
    return ax.text(*xy, f"({letter})", transform=ax.transAxes, ha="center",
                   va="center", fontsize=7.2, color=color, zorder=10)
