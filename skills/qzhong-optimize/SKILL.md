---
name: qzhong-optimize
description: Profile, speed up, or reduce peak memory in numerical solvers, simulations, and CPU or GPU kernels, including CUDA. Use for performance work that needs reproducible benchmarks and numerical checks. Exclude requests that only optimize a physical objective or fit parameters.
---

# QZhong Solver Performance

Optimize the cost of producing a **valid result**. When asked to optimize,
implement and verify the change. For profiling or comparison alone, deliver
the measurements and diagnosis without changing the solver.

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

Measure where time and memory go. Separate setup, iteration, transfers,
host waits and output where they matter. For CUDA, time completed work
across all participating streams. Use events for device phases and wall
time for the full solve. Check peak host and device memory separately,
including workspaces. Label estimates and unavailable measurements.

## Test a change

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
under test. Run competing benchmarks serially per GPU. Warm up both versions
for steady-state measurements, alternate A/B and B/A order, and repeat
without profiling overhead. Measure cold starts separately when relevant.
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

Judge the user's target and the project's acceptance rules separately. A
repeatable gain can fall short of the target. If it does, test another
approach while the profile and remaining budget justify it. Keep verified
improvements that meet the project's rules. Remove failed experiments you
introduced without disturbing the user's work. Report a missed target,
regression or inconclusive evidence plainly.

Show before and after results by case, including median time, spread, repeat
count, time reduction, speedup, peak memory and numerical differences against
limits. Distinguish local gains from full-solve gains. Include the cause,
reproduction commands, raw result paths and any checks still outstanding.
