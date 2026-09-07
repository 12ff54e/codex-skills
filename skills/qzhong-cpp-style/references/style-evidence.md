# Evidence and interpretation

This profile was sampled on 2026-09-05 from the user's original
`BSplineInterpolation`, `mct` (including its libmeq
submodule), cuMES's `include/clap.h`, and cuMES's `AGENTS.md` (a symlink to
`CLAUDE.md`). The original BSpline checkout, rather than cuMES's vendored copy,
was used for the primary library examples. Paths below are provenance, not
runtime dependencies of the skill. Line numbers may move.

## Strong recurring signals

| Observation | Concrete evidence | Instruction inferred |
| --- | --- | --- |
| Identical formatting foundation | `.clang-format` in BSplineInterpolation, mct, mct/libmeq, and cuMES all specify Chromium, indent 4, limit 80, and short inline blocks/ifs/loops | Use that baseline only when the target has no formatter |
| Type-centered numerical design | `BSplineInterpolation/src/include/Interpolation.hpp`, `InterpolationFunction<T,D,O,U>`; `mct/libmeq/MagneticEquilibrium.h:18`, `MagneticEquilibrium<T,F1,F2>` | Represent real scalar/shape/callable variation in templates |
| Named type roles | `Interpolation.hpp:17` aliases spline/value/size/coordinate/difference types; `mct/include/Spdata.h:5` identifies `val_type` as the single precision choice | Expose role aliases; avoid repeated concrete scalar types |
| Small formulas as customization | `mct/src/Spdata.cpp:16` supplies lambdas that unpack raw fields and return arrays; `MagneticEquilibrium.h:41` derives field counts with `invoke_result_t` and `tuple_size_v` | Put domain expressions at the call site and derive their types |
| Reusable setup objects | `BSplineInterpolation/src/include/InterpolationTemplate.hpp:33` stores coordinate setup and solvers; `mct/src/Spdata.cpp` reuses poloidal and radial interpolation templates | Separate setup from repeated solves/evaluation when inputs permit reuse |
| Convenience without algorithm duplication | Delegating constructors in `Interpolation.hpp`; `BandLU.hpp:44` implements value-returning `solve` through `solve_in_place`; `InterpolationTemplate.hpp:117` provides lvalue/rvalue overloads | Offer ergonomic wrappers around one core operation |
| Static specialization | `BSplineInterpolation/src/include/BandLU.hpp:16`, `BandLUBase` plus ordinary/extended band specializations | CRTP can share implementation when specializations justify it |
| Storage wrapped in useful mathematical access | `BSplineInterpolation/src/include/Mesh.hpp`, flat vector plus multidimensional/strided access; `mct/include/Spdata.h`, arrays of interpolation functions | Keep layout explicit while presenting a mathematical interface |
| Practical small utilities | cuMES `include/clap.h`, `CLAP<Config>`, `CLAP_REGISTER_OPTION_WITH_DESCRIPTION`; `mct/src/main.cpp` maps a plain `Input` struct to CLI options | Value concise registration and typed application data; preserve an existing DSL |
| Behavioral numerical tests | `BSplineInterpolation/test/src/band-matrix-and-solver-test.cpp:11` checks the residual of the solved system; `mct/libmeq/test/util-test.cpp` checks roots and known integrals | Verify mathematical behavior, using the project's lightweight harness |

## Explicit preferences that settle older inconsistencies

The cuMES guide's Coding Conventions section is explicit; the historical code
is not completely uniform. The skill uses the following rules for new code,
while preserving source compatibility in established APIs:

- `PascalCase` types and `snake_case` functions/variables, with scientific
  abbreviations exempt. Historical `load_ctrlPts`, `Vec_base`, `use_SI`, and
  CLAP's all-caps types do not establish the new naming default.
- `CAPITAL_SNAKE_CASE` constants and enum members. BSpline's lowercase public
  `dim`/`order` and mct's lowercase constexpr locals remain valid existing names.
- A scalar template exposes `using val_type = T;` as its first public member.
  Older aliases appear in varying order; `Vec` also uses `value_type`.
- Host ownership uses containers/RAII and borrowing uses references/views;
  pointers are reserved for necessary low-level boundaries. Older Mesh
  iterators and clap.h's byte-offset assignment do not override this guidance.

Trailing underscores for private state are a strong observed preference
(`dim_size_`, `spline_`, `lu_store_`, `psi_delta_`), rather than an explicit
universal rule. Some private helpers use `_`, others use `_impl` or no suffix.
Preserve the immediate class's convention.

## Boundaries that must remain project-specific

- **Standard:** BSpline's README and CLAUDE.md require C++11 for the library
  (C++20 for tests). mct uses C++17-era facilities. cuMES requires strict C++20.
  SFINAE, polyfills, and version guards reflect compatibility requirements.
- **Includes:** BSpline/mct samples often place standard headers first. cuMES's
  formatter explicitly groups quoted headers, CUDA headers, standard headers,
  then other angle-bracket headers. Use the actual formatter.
- **Layout:** BSpline Mesh indexes with the last dimension contiguous;
  cuMES specifies column-major arrays. Neither layout is universal.
- **Packaging:** BSpline is header-only; mct splits Spdata declarations and
  implementation; cuMES splits CUDA kernels and scalar instantiations.
- **Runtime behavior:** Exceptions, assertions, optional debug checks, and CLI
  exit handling all occur. This is not an exception-free or macro-free style.
- **Performance:** Precomputation, compact band storage, capacity reservation,
  optional cell layouts, and phase timers support a preference for understanding
  cost. They do not justify adding thread pools, custom allocators, or caches
  to every task.

## What to preserve from the examples

The strongest design pattern is a short user-facing expression backed by a
substantial reusable implementation: an interpolant callable, a configured
solver, a field-transform lambda, or a registered option. Preserve that balance.
Avoid making the public API verbose merely to hide all internal complexity.

Do not reproduce questionable casts, unchecked extraction, commented-out code,
spelling mistakes, or incidental long functions as personal style. Equally,
do not reinterpret the code as a demand to avoid templates, macros, operators,
or metaprogramming: the projects use them deliberately. Choose these techniques
when they make the specific numerical interface or implementation better.
