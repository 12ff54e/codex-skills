# Codex Skills

Personal coding and presentation skills by QZhong, capturing my conventions for
code and slides.

## Available skills

| Skill | Purpose |
| --- | --- |
| [qzhong-cpp-style](skills/qzhong-cpp-style/SKILL.md) | Write, refactor, and review C++ and CUDA C++ in my numerical-library style. |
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

Ask Codex:

```text
$skill-installer install qzhong-cpp-style from https://github.com/12ff54e/codex-skills/tree/main/skills/qzhong-cpp-style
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

The skill includes a [formatter baseline](skills/qzhong-cpp-style/assets/clang-format)
for new projects without an existing `.clang-format`.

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
│   ├── assets/clang-format
│   └── references/style-evidence.md
└── qzhong-slide-style/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── assets/report-style/
    ├── references/report-style.md
    └── references/html-workflow.md
```

## License

The skills use the [MIT license](LICENSE). The bundled fonts carry their own licenses for
[Libertine](skills/qzhong-slide-style/assets/report-style/fonts/Libertine-LICENCE.txt),
[Libertinus](skills/qzhong-slide-style/assets/report-style/fonts/Libertinus-OFL.txt) and
[Fira Code](skills/qzhong-slide-style/assets/report-style/fonts/FiraCode-OFL.txt).
