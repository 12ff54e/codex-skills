---
name: qzhong-optimize
description: Profile, speed up, or reduce peak memory in numerical solvers, simulations, and CPU or GPU kernels, including CUDA. Use for performance work that needs reproducible benchmarks and numerical checks. Exclude requests that only optimize a physical objective or fit parameters.
---

# QZhong Solver Performance

Optimize the cost of producing a **valid result**. When asked to optimize,
implement and verify the change. For profiling or comparison alone, leave
the source, branch and index untouched.

## Work on a new branch

Before editing, identify the Git repository that owns the code. Record
`git rev-parse HEAD` and `git status --short --branch`. Create a fresh
local branch from the requested base or current HEAD with
`git switch -c perf/<workload>-<focus>`. Choose a unique suffix on collision.
Continue on that branch for the same task. If a change spans repositories,
branch in each one you edit and commit dependencies before parent pointers.

Preserve staged, unstaged and untracked user work. If it overlaps the task,
create the branch with `git worktree add -b <branch> <path> <base>` and
reproduce relevant local changes for both builds. Document any inputs the
commit alone cannot reproduce. Keep user edits out of the patch.

Commit each coherent, verified step as soon as it is ready, before moving to
the next optimization. A regression test, a benchmark fix and an independent
speedup can each stand alone. One focused change can take one commit.
Inspect the staged diff. In an isolated worktree, use `git add -p` to
separate your hunks from copied user edits. If unrelated files are staged,
`git commit --only -- <paths>` works when you own every change in the
named files. Include checks and measured effects in each commit message
when available. Keep raw traces and temporary probes out of Git. Leave
the branch local unless the user authorizes publication.

## Define success

- Identify the workload, primary metric, constraints and any time or compute
  budget. Use the requested timing scope. For a solver, default to wall time
  from the same starting state to verified convergence. For a kernel, also
  estimate how much of the full run it occupies.
- Use the project's benchmarks, accuracy checks and acceptance rules. Pick a
  representative case and a control case likely to expose a regression. State
  any assumptions. If no target is given, aim for a repeatable improvement
  beyond measured noise. For example, a 20% runtime cut means a 1.25× speedup.
- For cuMES, consult `docs/performance.md` and `docs/verification.md` in its
  checkout. For meow, also check its derivative and objective requirements.
  A fixed-iteration run cannot establish convergence, and convergence alone
  cannot establish derivative accuracy.

## Establish a baseline

Capture the actual starting code, including relevant uncommitted changes.
Keep a runnable baseline. Record the build, hardware, inputs, seed, precision,
grid, stopping rules, worker counts and commands. Verify the baseline before
tuning. Flag existing failures and keep them separate from regressions.

Measure unprofiled wall time first. Separate setup, iteration and output
where they matter. For CUDA, include completion of work on every relevant
stream. Record peak host and device memory separately, including workspaces.
Label estimates and unavailable measurements.

## Choose a profiler by question

Start with existing phase timings and counters. Identify which observation
would change the next edit. If the cause is uncertain, collect the cheapest
profile that can distinguish the likely causes. Inspect the result before
changing code.

| Question | What to collect |
| --- | --- |
| Where does CPU time go? | Use `perf stat` for selected counters. To find hot functions, sample an optimized build with symbols using `perf record` and inspect stacks with `perf report`. For Python orchestration, use `cProfile`. Trace waits separately when CPU use is low. |
| What if `perf` is unavailable or restricted? | Try `gprofng` clock sampling on the optimized binary before adding timers. Save the experiment in a fresh scratch directory with `gprofng collect app -p on -o "$run_dir/cpu.er" ./solver ...` and inspect `gprofng display text -functions "$run_dir/cpu.er"`. Use `-g` for source lines. No `-pg` rebuild is needed. Hardware counters may still require permission. |
| Why is the GPU idle or the solve slow? | Capture a short Nsight Systems (`nsys`) timeline with CUDA and existing NVTX ranges. Follow launches, transfers, stream dependencies and host waits on the critical path. A long synchronization call can reflect earlier GPU work. Avoid adding overlapping durations. |
| What limits one costly CUDA kernel? | On supported GPUs, filter Nsight Compute (`ncu`) to that kernel and a few representative launches after warmup. Select sections for the suspected limit, such as memory traffic or stalls. Collect more only if the findings warrant another replay. |
| What drives peak memory? | Start with allocator high-water marks and workspace sizes. Trace allocation lifetimes around the peak if ownership or overlap remains unclear. |

Check tool versions, hardware support and counter access before long runs.
Limit capture to the relevant phase, including startup if that is the target.
If tracing or counters are unavailable, use scoped timers, CUDA events with
correct stream dependencies, or controlled A/B runs. Avoid adding a fence to
each kernel. Record the limitation and which conclusions remain tentative.
Keep traces outside the source tree.

## Test a change

Choose an experiment and its checks from the reference that matches the
measured bottleneck.

- [CPU optimization](references/cpu.md) covers loops, cache use, SIMD,
  threading and NUMA.
- [CUDA optimization](references/cuda.md) covers kernels, launches and transfers.

Use the profile and prior experiments to choose a bottleneck. A phase that
takes 8% of the wall time cannot by itself deliver a 20% cut. Test a focused
change and reprofile when the bottleneck moves. Consider reuse, data movement
and synchronization alongside arithmetic. Preserve the requested problem,
precision, outputs and tolerances unless the user authorizes a tradeoff.

Match verification to the change. Check exact results where required. For
changed arithmetic, compare against a trusted reference at the project's
tolerances. Check all required residuals, finite values, physical invariants
and controller decisions. Report changes in iterations or restarts. Explain
whether gains come from cheaper steps, fewer steps or both.

## Verify the gain

Compare the final candidate against the original baseline on the same
hardware and inputs, with matching build settings except for the change
under test. Exclude profiler replay and instrumentation from speed claims.
Run competing benchmarks serially per GPU. For steady-state timing, warm
up both versions and alternate A/B and B/A order across repeated runs.
Measure cold starts separately when relevant.
Keep raw samples and record failures. Never drop a failed solve to make a
timing comparison pass. Estimate noise with repeated baseline runs. If noise
rivals the effect, check clock drift and contention, then repeat within budget.

Prefer the project's analysis. For simple paired timings, run
`python3 scripts/paired_times.py /path/to/pairs.csv --unit ms` from this
skill's directory. Use a CSV headed `baseline,candidate` with one valid pair
per row. Keep each workload, device and timing scope separate. The helper
reports the median of paired time reductions, the reciprocal of the median
candidate-to-baseline ratio, and a 95% bootstrap interval for the reduction
from five pairs onward. Small samples can give unreliable intervals. Check
numerical validity and acceptance separately.

## Decide and report

For profiling alone, rank bottlenecks by their impact on the requested
metric. Show the evidence, remaining uncertainty and the next experiment.

Judge the user's target and the project's acceptance rules separately. A
repeatable gain can fall short of the target. If it does, test another
approach while the profile and remaining budget justify it. Keep verified
improvements that meet the project's rules. Remove failed experiments you
introduced without disturbing the user's work. Report a missed target,
regression or inconclusive evidence plainly.

For implementation work, report the branch, baseline revision and commits.
Compare each case before and after. Include median time, spread, repeat count,
time reduction, speedup, peak memory and numerical differences against limits.
Distinguish local gains from full-solve gains. Cite the profile observation
that motivated each change and whether the predicted effect appeared.
Include reproduction commands, raw result paths and any outstanding checks.
