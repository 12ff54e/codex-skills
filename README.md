# Codex Skills

Personal coding skills by QZhong. It makes the code more "me", not necessarily better.

## Available skills

| Skill | Purpose |
| --- | --- |
| [qzhong-cpp-style](skills/qzhong-cpp-style/SKILL.md) | Write, refactor, and review C++ and CUDA C++ in my numerical-library style. |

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

## Repository layout

```text
skills/
└── qzhong-cpp-style/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── assets/clang-format
    └── references/style-evidence.md
```

## License

[MIT](LICENSE).
