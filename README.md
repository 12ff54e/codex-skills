# Codex Skills

Personal Codex skills by QZhong for code, scientific figures, and slides.

## Available skills

| Skill | Purpose |
| --- | --- |
| [qzhong-cpp-style](skills/qzhong-cpp-style/SKILL.md) | Write, refactor, and review C++ and CUDA C++ in my numerical-library style. |
| [qzhong-figure-style](skills/qzhong-figure-style/SKILL.md) | Plot publication figures in my thesis style with Python, NumPy, and Matplotlib. |
| [qzhong-slide-style](skills/qzhong-slide-style/SKILL.md) | Create scientific slides in my light/grey-dark style or use Report Style for matching HTML, Beamer TeX, and PowerPoint decks. |

The C++ style skill was developed from BSplineInterpolation, mct/libmeq,
clap.h, and the cuMES coding guide. It captures typed numerical components,
readable formulas, convenient APIs, deliberate ownership and precomputation,
and a compact Chromium-based formatting style.

It follows the target project's instructions and compatibility requirements.
The original projects are not required to use the skill. The included
[evidence notes](skills/qzhong-cpp-style/references/style-evidence.md) explain
which conventions recur and which remain project-specific.

## Install in Codex

Ask Codex to install the skill you want.

```text
$skill-installer install qzhong-cpp-style from https://github.com/12ff54e/codex-skills/tree/main/skills/qzhong-cpp-style
```

```text
$skill-installer install qzhong-figure-style from https://github.com/12ff54e/codex-skills/tree/main/skills/qzhong-figure-style
```

If the installed skill does not appear, restart Codex.

## Use

```text
Use $qzhong-cpp-style to implement this C++ change in my style.
```

For a review:

```text
Use $qzhong-cpp-style to review this C++ API for consistency with my style.
```

When adding or editing C++ or CUDA code, the skill follows the project's
formatter settings. If none apply, it copies its
[default `.clang-format`](skills/qzhong-cpp-style/assets/.clang-format)
to the project root.

For scientific figures, the skill includes a portable Matplotlib style and
the fonts used in my thesis. The [preview](skills/qzhong-figure-style/references/thesis-style.png)
shows curves, discrete samples, a signed mode, and a density map. The
[example script](skills/qzhong-figure-style/scripts/preview.py) regenerates it
without Mathematica or thesis data.

```text
Use $qzhong-figure-style to plot these simulation results alongside the analytic prediction. Save the Python source and a vector PDF.
```

For slides:

```text
Use $qzhong-slide-style to create or revise these slides in my preferred style.
```

For matching decks across formats, ask for Report Style.

```text
Use $qzhong-slide-style with Report Style to make editable HTML, TeX, and PowerPoint versions of this talk.
```

## Repository layout

```text
skills/
├── qzhong-cpp-style/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── assets/.clang-format
│   └── references/style-evidence.md
├── qzhong-figure-style/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── assets/qzhong_plot/
│   ├── references/thesis-style.md
│   ├── references/thesis-style.png
│   └── scripts/preview.py
└── qzhong-slide-style/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── assets/report-style/
    ├── references/report-style.md
    └── references/html-workflow.md
```

## License

The skills use the [MIT license](LICENSE). The bundled fonts carry their own
licenses for [Linux Biolinum and Linux Libertine in figures](skills/qzhong-figure-style/assets/qzhong_plot/fonts/OFL.txt),
[Libertine in slides](skills/qzhong-slide-style/assets/report-style/fonts/Libertine-LICENCE.txt),
[Libertinus in slides](skills/qzhong-slide-style/assets/report-style/fonts/Libertinus-OFL.txt)
and [Fira Code](skills/qzhong-slide-style/assets/report-style/fonts/FiraCode-OFL.txt).
