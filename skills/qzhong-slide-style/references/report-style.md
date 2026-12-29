# Report Style

Use the same slide order, titles, section and subsection boundaries, figures,
equations, and captions in each requested format. The template slides show the
same short talk in three native formats. Edit the topic, author, and date.
On an existing talk, apply the theme to its authoritative source. Compare
the three starters in the [rendered preview](report-style-preview.png).

## Native starting points

| Format | Source and use |
| --- | --- |
| TeX | Copy [report.tex](../assets/report-style/report.tex), [theme.tex](../assets/report-style/theme.tex) and the [fonts folder](../assets/report-style/fonts/) together. Edit Beamer frames and compile with `latexmk -pdf report.tex`. Repeated pdfLaTeX runs also populate the navigation and frame totals. |
| HTML | Copy [report.html](../assets/report-style/report.html) with its [fonts](../assets/report-style/fonts/) and [KaTeX](../assets/report-style/katex/) folders. Edit the HTML sections, text, TeX formulas, and SVG elements. Give each slide a unique ID. Set its short section and subsection names in the data attributes. The page builds its own navigation and supports keyboard, direct links, and print. |
| PowerPoint | Open the [editable starter](../assets/report-style/report.pptx). For a new slide sequence, adapt [report_pptx.py](../assets/report-style/report_pptx.py) with its adjacent fonts folder. Add each content frame to `frames` with a body drawing function, then run `python3 report_pptx.py talk.pptx` with `python-pptx` and Pillow installed. The builder updates section links, dots, and counts. In a hand-edited file, refresh those objects after inserting or moving slides. |

For a multi-format talk, draft the outline once and use the same figure data
for all versions. Copy the starters into the delivery project before editing.
Use Fira Code for all monospace text. HTML reads the bundled fonts locally.
The Beamer theme uses the bundled TrueType font and T1 metrics for `\texttt`.
In the PowerPoint builder, pass `family="Fira Code"` for code and paths.
Install the bundled fonts on the viewing machine or embed them in PowerPoint.
Keep the font license files with any fonts you distribute.

## Visual rules

Use a 16 cm × 9 cm canvas. The bundled TeX preamble defines the theme.
Use fictional examples and neutral placeholders in reference files, including
slide previews and document metadata. Keep source documents, speaker names,
meeting dates, project paths, and unpublished results out of the reference.

| Element | Appearance at 1200 × 675, scaled as a unit |
| --- | --- |
| Headline | Black field with small bold Libertinus Sans section names. Start 23 px from the left. Use red for the current section, grey for other sections, and grey for every section on the cover. |
| Mini frames | Place a filled white dot on the current frame, white rings in its subsection, and muted rings elsewhere. Use roughly 8 px dots on a 10 px grid. Each section wraps at 12 positions per row. A subsection rule takes one position. When only one position remains, start the new subsection on the next row. Reserve the widest row in each section and enough height for the tallest section across the deck. |
| Frame title | Full-width blue band (`#3333b2`), short shaded edges, white bold Linux Libertine serif text. Inset the title about 23 px. Allow about 56 px for one 38 px title line and grow the band for wrapped titles. |
| Body | White background, black 29 px Libertinus Sans prose, Fira Code for monospace text, typeset mathematics. Start prose about 75 px from the left and first-level list text about 133 px from the left. Use small blue bullets. Let short content sit near the vertical middle as Beamer does. |
| Cover | Keep the headline and footer. Center a bold white serif title in a rounded blue panel with a small lower-right shadow, inset about 64 px on either side. Center the author and date on separate lines below it. |
| Footer and captions | Set a bold black current / total frame count at bottom right, about 32 px from the right edge. Captions contain only the caption text. Omit Beamer's navigation toolbar. |

Frankfurt, whale, and structurebold supply the base styling. Report Style changes
the title fonts, enables colored links, wraps section-wide navigation, and
enlarges the frame count. Use the slide roles above even when a different
format has its own theme defaults. For long section names, use the same short
label in every format.

## Arrange figures and text in the body

Keep the body margins and type scale. Preserve each figure's aspect ratio,
keep its caption with it, and leave room for axis labels, legends, and the
footer. Within those bounds, decide what the audience should see first. Place
that element on the left in a side-by-side layout or above in a stacked layout.
Let the figure's shape and the length of the explanation guide the choice.

| What the audience needs | Possible arrangement |
| --- | --- |
| Understand a construction before seeing it | A short derivation can sit beside a tall diagram. A sentence above a wide diagram gives the same reading order. |
| Inspect a result before interpreting it | Give a wide plot the full body width and put the interpretation below. A compact plot can sit beside a short explanation. |
| Compare two figures | Align the plot areas and use common scales where the quantities allow it. Side-by-side panels suit narrow figures. Stacked panels give long horizontal axes more room. |
| Follow an argument through equations | A single text column keeps each displayed equation close to the sentence that introduces it. |

For two columns, a 55:45 split of the width left after the gap is one starting
point. Adjust it for the longest equation or the smallest plot label. If a
label becomes hard to read at presentation size, give the plot a full row or
split the slide.

Choose the arrangement once per slide. Carry its reading order, proportions,
and caption placement across HTML, TeX, and PowerPoint. When successive slides
compare the same quantities, reuse the plot positions and dimensions so the
audience can see what changed.

## Preserve editability and check the result

- Keep headings, prose, tables, and captions as native content. In HTML, put
  editable TeX in `data-tex` attributes. The starter uses KaTeX to render
  inline math by default and display math on elements with `class="math-display"`.
  Use LaTeX math in Beamer and native equations in PowerPoint. Simple inline
  expressions in PowerPoint can use styled text runs.
- Build diagrams from TikZ paths, inline SVG elements, and PowerPoint shapes.
  For plots built from data, retain the data and plotting source. Use a native
  PowerPoint chart with its workbook when it can express the result. For a
  supplied image, keep it as a separate replaceable picture with an editable
  caption. Keep scientific labels, units, and scales consistent.
- For a deck with overlays, match the order of visible states. Count and link
  logical frames, keeping the same footer and active dot through each reveal.
  The starters use one visible state per frame. When adapting an existing
  deck, read its frame counters and overlay settings from the source.
- Render the same cover, text, and figure slides in each requested format and
  compare them at the same 16:9 size. Check the band edges, title baselines,
  figure bounds, captions, font substitution, and footer. Check the longest
  title and any wrapped dot rows. Split an overflowing frame or shorten its
  text before changing the type scale.
- Open HTML offline. Check KaTeX rendering, section links, arrow keys, and one
  slide per printed page. In PowerPoint, check a section jump, select and
  edit a text box, and inspect the objects or data that make up a figure.
  State which viewer you used when reporting the comparison.
