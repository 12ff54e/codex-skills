---
name: qzhong-figure-style
description: "Create, restyle, or review academic and scientific plots in QZhong's dissertation style. Use Python and Matplotlib for publication figures, including comparisons, parameter scans, mode structures, and field maps, or to translate Mathematica plots to open-source code."
---

# QZhong Figure Style

Use the project's data and notation. Follow the requested journal dimensions,
output formats, and explicit style choices. For a restyle, preserve the measured
values, sampling, uncertainties, axis scales, and physical normalization.
Distinguish numerical samples from analytic curves. Keep discontinuities and
missing data visible. Ask for missing inputs if they affect the scientific result.

## Make the plot

Use Python with NumPy and Matplotlib 3.5 or newer. The
[plotting module](assets/qzhong_plot/__init__.py) loads its own fonts.
It needs no Mathematica, external TeX, or system font installation.

- For a portable plotting script, put the entire `assets/qzhong_plot/` directory
  beside it, including `fonts/OFL.txt`. For one-off use, put this skill's
  `assets` directory on the Python import path for that run. Keep machine-specific
  paths out of the saved source.
- Wrap figure creation **and export** in the style context. Use ordinary
  Matplotlib calls for the data, labels, limits, legends, and panel layout.
  For example, given paired arrays of normalized radius and electron temperature
  in keV, use the following pattern.

```python
import matplotlib.pyplot as plt
import qzhong_plot as qp

with qp.style():
    fig, ax = plt.subplots()
    ax.plot(radius_over_a, temperature_kev)
    ax.set(xlabel=r"$r/a$", ylabel=r"$T_e\,(\mathrm{keV})$")
    fig.savefig("temperature.pdf")
    fig.savefig("temperature.png")
    plt.close(fig)
```

For a working example, run `python scripts/preview.py <output-directory>` from
the skill folder. The [example script](scripts/preview.py) draws the
[four-panel preview](references/thesis-style.png) from analytic functions.
Keep these examples separate from research results.

## Match the thesis

- Use a fine black frame, inward major and minor ticks on all sides, upright
  numbers on the left and bottom, and a white background. Omit the grid and
  leave the figure title and interpretation to the manuscript caption.
- Italicize variables in math mode. Keep units and descriptive subscripts upright,
  as in `r"$T_{\mathrm{EP}}\,(\mathrm{keV})$"`. Show normalization on the axis,
  as in `r"$r/a$"`. Keep the same symbols and units across panels.
- Start with blue, orange, and green. Use `qp.style(qp.MUTED)` for the softer
  linear-theory palette. Keep a series' color and marker consistent across
  plots. Use solid and dashed lines for close comparisons and filled circles,
  squares, and diamonds for distinct sample sets. Connect samples only when
  their ordering and meaning warrant it.
- Put short, frameless legends in open space. Use `ax.legend(prop={"style": "italic"})`
  for named models or `prop={"family": "serif"}` for upright explanatory text.
  Use a thin rule or gray band only for a defined reference or range.
- Mark related panels with `qp.panel(ax, "a")`, `qp.panel(ax, "b")`, and so on.
  Move the mark with `xy=(x, y)` in axes coordinates or use `color="white"`
  over a dark field. Align comparable axes and use common limits where useful.
- For signed fields, center a diverging scale on zero. Preserve spatial aspect
  and the physical domain. Use a narrow colorbar for quantitative maps. See
  [thesis examples and measurements](references/thesis-style.md) when choosing
  aspect ratios, line weights, marker sizes, or color scales.

## Check and deliver

Keep the script or notebook reproducible with the actual data source. Export
a vector PDF for the manuscript by default. Rasterize dense meshes selectively
and keep labels, curves, and boundaries sharp. Provide a PNG preview when useful.
Check the rendered export at its final size for clipped labels, missing glyphs,
obscured data, and legible line and marker differences. Check key plotted values,
units, limits, and colorbar normalization against the input. Deliver the source
and requested outputs, with any assumptions or checks that remain open.
