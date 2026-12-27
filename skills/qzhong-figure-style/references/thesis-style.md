# Thesis figure measurements

The shared settings in `figures/utils.wl`, the four plotting notebooks, and
the exported figures inform this style. The filenames below identify examples
in the dissertation archive. The [preview](thesis-style.png) and
[Matplotlib module](../assets/qzhong_plot/__init__.py) work without the archive.

## Size at publication

| Feature | Evidence in the thesis | Matplotlib choice |
| --- | --- | --- |
| Canvas | `defaultHeight` is 210. Most cropped vector plots are 146–151 pt high. The raster exports are 840 px high. | Start at 3.2 × 2.1 inches for one panel. At 400 dpi this gives 840 px in height. |
| Lettering | The notebook's size 13 becomes 9.35 pt in the PDF. Subscripts are about 6.65 pt. | Use 9.35 pt Linux Biolinum, italic for variables and upright for ticks. Use Linux Libertine for roman legend text. Mathtext substitutes open glyphs for Wolfram symbols. |
| Frame | `itpa-alfven-continuum.pdf` has 0.144 pt strokes and tick lengths of 2.3 and 1.4 pt. | Use 0.2 pt strokes for a little more contrast at print size. |
| Curves | A common absolute stroke is 1.44 pt. The optional `defaultLineWidth[]` is 0.008 of the plot width. | Use 1.44 pt by default, or about 1.57 pt for the relative style on a 196 pt frame. |
| Points | `defaultPointSize[]` uses 0.02 of the plot width. The dispersion scans use larger symbols at 80% opacity. | Start at 4 pt diameter, or 4.6–4.8 pt for large symbols. Matplotlib's `plot` takes diameter in points and `scatter` takes size in points squared. |
| Panel mark | `subfigureMark` centers the letter at scaled coordinates (0.1, 0.9). It moves when a curve crosses that corner. | Use a small upright tag in axes coordinates. |

Set the canvas to the intended print dimensions before arranging panels.
The frame's height divided by its width is about 0.62 for ordinary profiles,
0.8 for the paired dispersion scans, 1 for square profiles, and 0.5 for long
transport traces. Use `ax.set_box_aspect(...)` for a specific frame shape.
Use `ax.set_aspect("equal")` for equal physical distances along both axes.
Allow room for labels and colorbars outside the frame. Tight cropping can
change the physical dimensions and misalign separately exported panels.

## Choose a close example

- **Overlaid curves.** Chapter 1's `distribution` contrasts a blue solid curve
  with an orange dashed one. Chapter 4's `alpha-density-scaling` uses three solid
  curves and a thin black zero line. Keep physical breaks in the data. A clipped
  or discontinuous branch should not acquire a connecting segment.
- **Theory and samples.** Chapter 3's `MHDScanShear` pairs a dashed approximation
  with discrete values and horizontal limits. `lower-KTAE-Omega-Imag` uses the
  muted palette with circles, squares, and diamonds. For comparable plots, reuse
  an explicit `color=qp.MUTED[i]` and `marker=qp.MARKERS[i]` for each series.
- **Related scans.** Chapter 5's `itpa-dispersion-relation-real` and
  `itpa-dispersion-relation-imag` share shapes, colors, and the horizontal scale.
  One shows dashed bounds, the other a light gray region. Explain the region in
  the caption. A physical range and a statistical uncertainty have different
  meanings.
- **Signed modes.** In `itpa-poloidal.png`, blue and red flank a white zero.
  For a symmetric scale use `cmap="bwr", vmin=-limit, vmax=limit` with a common
  magnitude limit for panels that share a scale. Draw physical boundaries as
  thin black curves. State any per-panel normalization.
- **Density maps.** `qp.THERMOMETER` approximates the blue-to-cream-to-red scale
  sampled from the vertical bar in `itpa-maxwell-power-pdf.png`. Here color
  represents magnitude. The pale midpoint has no special meaning. Keep the
  numeric scale, units, and any power of ten explicit. Use the source grid
  coordinates for nonuniform cells and check orientation against a known feature.
