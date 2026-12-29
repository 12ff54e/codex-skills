---
name: qzhong-slide-style
description: "Create, restyle, or review QZhong's scientific presentations. Use Report Style for editable HTML, Beamer TeX, and PowerPoint matching the customized Frankfurt theme, or the flexible teal and terracotta profile for light and grey-dark decks."
---

# QZhong Slide Style

## Choose the profile

Use **Report Style** when the user asks for report style, the strict style,
the customized Frankfurt theme, or matching versions of a new talk in HTML,
TeX, and PowerPoint. Start with the native templates
and follow the [Report Style guide](references/report-style.md) for
TeX, HTML, and PowerPoint. Keep the visual frame consistent. Choose each
slide's body layout from its reading order and the space its figures need.
Carry that arrangement across all requested formats.

Use **flexible scientific slides** for the established teal and terracotta
style, interactive light/grey-dark decks, or a new talk with no stated visual
preference. For that profile, follow the visual language, typography, and HTML
workflow below. When revising a deck, retain its profile and delivery format
unless the user asks for a change.

Use **Fira Code** for all monospace text in both profiles, including code,
paths, source references and labels in diagrams.

Both profiles share the story, mathematics, and evidence guidance. Preserve the
author's scientific claims, notation, data, and speaker notes during a restyle.

## Structure the story

1. Establish the problem, scope, and why the result matters. Introduce the method
   or architecture only to the depth needed to understand the evidence.
2. Give each main slide one clear purpose. Prefer a specific takeaway as its
   title, one large figure or two related figures, and a short interpretation.
   Use equations, diagrams, or comparison tables when they explain the point
   better than prose. Avoid a fixed template that forces a chart onto every slide.
3. Build toward results, comparisons, limitations, and the next useful step.
   Use chapter labels or divider slides when they help the audience keep place.
4. Move long derivations, algorithm details, extra experiments, and provenance
   into optional reference pages, speaker notes, or an evidence ledger. Reference
   pages should be self-contained enough to read after the talk; notes should
   support speaking without carrying the only copy of an essential argument.

For a new interactive talk with substantial supporting detail, link reference
pages to their main slide and provide a clear return action. Keep the main
navigation sequence focused on the talk. An existing long technical deck may
retain its structure; adding a reference-page system is not a routine restyle.
Preserve slide titles, chapter/summary metadata, and useful speaker notes.

## Flexible profile visual language

- Use a 16:9 canvas, consistent generous margins, strong alignment, and enough
  whitespace to separate ideas. Favor flat surfaces and fine rules over heavy
  containers. Avoid decorative grids, glows, and prominent gradients.
- Use a small section label, a large regular-weight heading, a dominant content
  region, and quiet source/page information at the bottom. Cover slides may use
  a larger title. Keep supporting labels readable at presentation size.
- Let the content determine the layout: a full-width scientific figure, a paired
  comparison, a linear process, an equation with explanation, or a compact table.
  Simplify or split an overcrowded main slide before shrinking all its text.
- Use color consistently for scientific roles across slides and figures. Teal
  is the primary accent; terracotta is the contrasting accent. Use additional
  colors only when the data or semantic distinctions require them.

For a new deck, these proportions are a useful starting point on a 1440×810
canvas. Scale them together for another resolution and adjust for content;
they are not fixed clipping boxes:

| Element | Starting point |
| --- | --- |
| Outer spacing | About 64 px on each side, 43 px above, and 28 px below |
| Section label | 16 px, teal, modest letter spacing, above the title |
| Main title | 49 px, regular weight, about 1.1 line height; preferably one line |
| Cover title | About 72 px with generous space around it |
| Main visual | Roughly 500 px high, centered below the heading |
| Paired figures | Equal-width columns with about a 30 px gap |
| Body/caption/takeaway | About 24–28 px, with comfortable line spacing |
| Footer | About 14 px, muted source at left and page number at right |

Place a short takeaway beneath the visual when the interpretation needs to be
made explicit. Fit figures without stretching or cropping scientific axes and
legends. For a figure with an explanation beside it, give most of the width to
the figure and keep the aside narrow. Draw processes as simple aligned steps
joined by arrows, with fine rules and sparse labels. Use light horizontal rules
and aligned numbers in tables.

Reference pages may use two text/equation columns, smaller headings, and denser
tables. Keep clear subheadings and enough space around formulas; their purpose
is detailed reading, while main slides remain legible at presentation distance.

Use these current palette defaults, preferably through shared theme variables:

| Role | Light | Grey dark |
| --- | --- | --- |
| Canvas | `#faf9f6` | `#383838` |
| Main text | `#202b30` | `#f0eee9` |
| Secondary text | `#707b7f` | `#c3c4c0` |
| Teal accent | `#007f82` | `#79c9c7` |
| Terracotta accent | `#bb6438` | `#edab81` |
| Fine rules | `#dce0db` | `#5c5c5c` |
| Panel surface | `#edf2ec` | `#414141` |

For interactive decks, expose an accessible theme toggle and remember the
choice. Start in light mode when no preference exists. The dark canvas must
remain visibly neutral grey, with enough separation between surfaces and text.
Theme figures, captions, tables, equations, overlays, and controls as well as the
page background. Preserve scientific colormaps and normalization; do not use a
blanket image-inversion filter. Use light mode for generated PDFs by default,
while ensuring either theme can print legibly when selected.

## Flexible profile typography

- Use Linux Libertine for prose and Linux Biolinum for headings and labels.
  Keep headings regular weight and reserve emphasis for meaningful distinctions.
- Reuse shared font and role-specific size scales. Apply them consistently to
  screen, responsive, print, and generated-figure typography. Let the math
  renderer retain its own glyphs and metrics.

## Mathematics in both profiles

- In HTML slides, use **KaTeX** for all inline and display math. Keep the TeX
  source editable. Include the KaTeX stylesheet, fonts, and any scripts the
  deck needs in offline exports.
- Typeset mathematical variable names and numerical quantities in prose, titles,
  tables, captions, and notes. Keep literal code, paths, commit IDs, versions,
  dates, and navigation labels in ordinary text or code formatting.
- Use `\boldsymbol{...}` for physical vectors, state/residual/step vectors, and
  vector-valued functions. Keep scalar magnitudes, components, Fourier
  coefficients, and indices unbolded: `\boldsymbol{B}` is the vector and
  `B=|\boldsymbol{B}|` its magnitude. Use equivalent bold italic vector glyphs
  in figure renderers that cannot support `\boldsymbol`.
- Define unfamiliar symbols near their first use. Give figures readable axis
  labels, units, legends, and captions using the same notation as the slides.

## Keep evidence usable

Distinguish physical equations, numerical methods, and implementation choices.
For solver material, also distinguish fixed/free-boundary behavior and execution
speed from changes to the convergence trajectory. Verify current claims against
current code and historical claims against the relevant revision and evidence.

Label archived measurements, newly reproduced results, and derived estimates.
Performance comparisons should identify the workload, revision, hardware,
precision, and timing method where recorded. Keep iteration counts, per-pass
latency, kernel time, stream elapsed time, and process wall time distinct.
Retain source paths, commit IDs, measurement conditions, and uncertainty in
footers, notes, or an evidence ledger. Never fill gaps with invented numbers or
combine unrelated timings into an apparent total speedup.

Reuse adequate evidence and frozen data. A style or rendering change does not
require rerunning benchmarks. Redraw affected figures when their typography or
theme changes, keeping the underlying scientific data unchanged.

## Work and validate

Inspect the deck's README, local guidance, and source/generator relationship
before editing. Change the authoritative source and regenerate affected outputs.
For flexible-profile HTML interactions, theme handling, and exports, read
[HTML workflow](references/html-workflow.md). Its repository file map applies
only when working in that existing project.

Inspect affected slides for clipping, hierarchy, readable figures/tables, and
correct equations. In the flexible profile, check both themes. Review the full
deck when a shared layout change affects it. Exercise changed interactions and check 16:9 print output
when relevant. Keep generated HTML, figures, exports, and evidence consistent.
Use the checks appropriate to the change; report unavailable visual checks
plainly. Finish with deliverable links and a concise account of what changed
and what was actually verified.
