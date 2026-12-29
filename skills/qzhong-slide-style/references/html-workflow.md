# HTML deck workflow

Use this reference when implementing HTML decks. The file map and named
scripts describe the existing `cumes-materials` implementation; adapt the
interaction and export behavior to the target project without requiring that
repository. The main skill also applies to other presentation formats.

## Find the authoritative source

Paths in this table are relative to the `cumes-materials` repository root.
Check the current README before relying on a path in a different checkout.

| Area | Edit here | Refresh or purpose |
| --- | --- | --- |
| Fixed/free-boundary run deck | `slides/cumes-run/index.html` | Directly authored HTML |
| Optimization history deck | `slides/cumes-optimization/scripts/build_deck.py` | Regenerate its `index.html` |
| Meow deck | `slides/meow/scripts/build_deck.py` | Regenerate its `index.html` |
| Meow scientific figures | `slides/meow/scripts/plot_results.py` | Render from frozen data in both themes |
| Shared figure fonts/scales | `scripts/figure_typography.py` | Reads the shared typography configuration |
| Shared typography | `typography.css`, `typography.js` | Fonts, scale variables, and Aa controls |
| Shared themes | `theme.css`, `theme.js` | Palette, toggle, preference, and figure switching |
| Landing page | `index.html`, `site.css` | Match the decks' visual language |
| Published site | `scripts/build_site.py` | Stage into ignored `_site/` |
| Offline decks | `scripts/export_standalone.py` | Embed assets into ignored `exports/` |

Keep new decks under `slides/<topic>/` with their assets and editing/preview
instructions. Preserve unrelated work and inspect the worktree before editing.
Rendering slides does not authorize permanent changes to sibling solver code.

## Reuse the existing implementation

Load shared theme and typography resources from the repository root. Use their
variables instead of scattering palette and font values throughout deck CSS.
Preserve role-specific scales in responsive and print rules. Redraw plots after
changing shared font or figure scales.

Use KaTeX to render the TeX in `data-tex` attributes. Keep the deck's existing
math classes and pass `displayMode: true` for display equations.

```html
<span class="math-inline" data-tex="\boldsymbol{B}"></span>
<div class="math-display" data-tex="\nabla \cdot \boldsymbol{B} = 0"></div>
```

Check that both inline and display math render without KaTeX errors on screen
and in print. Use the same KaTeX version for the script, stylesheet, and fonts.

Preserve `data-title`, `data-chapter`, `data-summary`, and `.speaker-notes` where
the deck uses them. Reuse semantic layout classes and code-native diagrams when
they fit the content.

The current theme implementation uses `data-theme` on the document root and
stores the choice under `cumes-materials:theme:v1`. Keep a shared preference
across the site and its decks, with a light fallback if storage is unavailable
or invalid. Apply the saved theme before the first paint. Use a real button
with an accessible name, visible focus, and an accurate pressed state. Toggling
with Enter or Space must not also advance the slide.

Where a plot needs separate assets, preserve its light `src` and provide
`data-dark-src` for the dark variant. Meow's plot script supports
`--theme light`, `--theme dark`, or `--theme both`; generate both after a shared
visual change. Keep data, colormap semantics, axis limits, and normalization
consistent between variants. Ensure staging and offline exports include both.

Preserve navigation, reloadable slide hashes, overview, notes, help, fullscreen,
and touch behavior. Keep range-input keyboard/touch gestures independent of
slide navigation. Preserve per-deck text/math sizing preferences. Responsive
layouts must keep content accessible without overlapping controls.

For a new presentation with main and reference pages:

- Previous/next navigation follows the main talk and skips optional references.
- A main slide links to its relevant reference pages; each reference page offers
  a clear return to its parent main slide.
- Each page has its own reloadable URL hash, including reference pages.
- The overview groups references beneath their main slide so the relationship
  is visible without opening every page.

Use this pattern when the talk needs optional detail. Preserve an existing
deck's working navigation and key bindings during a styling change.

## Hosting, print, and offline output

In `cumes-materials`, hosted decks use pinned CDN libraries with matching
integrity attributes. Keep library bytes unmodified and retain licenses. The
offline exporter embeds styles, scripts, fonts, and figures; the Pages site
does not vendor or embed third-party libraries. For another target project,
follow its dependency and delivery policy while preserving the visual design.

Maintain 16:9 print pages, hide interactive controls when printing, and check
figure/text contrast in the selected theme. Use light mode for normal PDF
exports. If the deck has optional reference pages, a useful PDF default is the
main talk followed by an appendix with working links. Refresh affected tracked
PDFs according to the deck's documented workflow.

## Proportionate validation

- Serve from the repository root so shared files resolve, for example with
  `python3 -m http.server 8000`. Build `_site/` when validating staged publishing.
- Inspect changed slides in both themes. A shared layout change warrants a
  full-deck pass. Useful screen sizes include 1600×900 and 1280×720, plus a narrow
  viewport to check the responsive layout. Check print when affected.
- Exercise the toggle, preference persistence, keyboard/touch behavior, and any
  changed navigation or Aa controls. Run `node --check` on changed JavaScript.
- Validate standalone output with browser networking disabled; it must load
  fonts, mathematics, figures, and both themes without remote requests.
- Check source/generated-output agreement and run `git diff --check`. Inspect
  new text files separately because that command omits untracked files.
- Documentation-only changes need path, consistency, and whitespace checks;
  browser checks and solver runs are unnecessary. Report any unavailable check
  and its specific limitation.
