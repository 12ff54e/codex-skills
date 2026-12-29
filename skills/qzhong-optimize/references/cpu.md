# CPU optimization

Time the hot phase with one worker and with the usual team on the same
input. For single-core performance, start with the loop or library call
that takes the most time. If adding cores stops helping, check bandwidth,
waiting and thread placement. With [`perf stat`][stat], compare instructions,
cycles and branch misses per unit of work. Counts summed across threads can
grow even when wall time falls.

## Memory bandwidth and cache misses

- **Streaming loops.** Estimate useful bytes per second. For FP64
  `y[i] += a * x[i]`, two reads and one write cost 24 bytes per element.
  Divide `24 * n` by elapsed seconds. Compare with a [STREAM][stream] run
  using the same cores, memory placement and byte convention for arrays
  larger than cache. Cache reuse and write allocation affect actual DRAM
  traffic. If bandwidth is near the measured limit, fuse independent passes
  over the same data or keep a single-use temporary in a register. Check
  for dependencies between iterations and recheck vectorization.
- **Strided access.** Put the contiguous dimension in the inner loop when
  dependencies permit. For a row-major grid, walk across each row. If the
  loop reads one field from many large records, try a separate array for
  that field. Include any packing and unpacking in the timing.
- **Repeated cache misses.** If a later pass reuses data after eviction,
  [block the loops][blocking] so the passes share a cache-resident tile.
  Three dense 32 by 32 tiles of doubles need 24 KiB before padding, halos
  or scratch space. Allow for other data and workers sharing the cache.
  Sweep nearby sizes and check misses per cell and time on partial tiles.
  Blocking a single sequential pass offers little reuse.

## Missed SIMD and long dependency chains

Add vectorization reports to the optimized build for the hot source file.
Keep the production target and floating-point flags.

- [GCC][gcc] supports `-fopt-info-vec-optimized -fopt-info-vec-missed`.
- [Clang][llvm] supports `-Rpass=loop-vectorize -Rpass-missed=loop-vectorize`
  and `-Rpass-analysis=loop-vectorize`.

Match the report to the sampled loop. Inspect the generated code for a
scalar fallback, short vector runs, gathers or spills. A compiler can
emit both scalar and SIMD versions and select one at runtime.

- **Aliasing and alignment.** Check whether input and output slices can
  overlap. Only promise non-aliasing with `restrict` or its compiler
  equivalent when all callers meet that contract. Verify alignment after
  row and slice offsets. Keep a fallback for valid overlapping or unaligned
  inputs.
- **Reductions.** If each addition waits for the previous one, try two or
  four independent partial sums and combine them at the end. Check spills
  and time. This changes summation order. Preserve any required order and
  check cancellation, residuals and stopping decisions. Avoid enabling
  [`-ffast-math`][math] just to vectorize a reduction.
- **Branch misses.** If boundary checks disrupt a stencil loop, split the
  regular interior from the edges. For irregular work, try grouping cells
  by the path they take. Include regrouping time and check locality. Keep
  guards that prevent invalid loads or arithmetic.
- **CPU target.** If the build targets an older CPU, test a separate build
  on the deployment hardware. With [GCC on x86][target], `-mtune=native`
  tunes for the build host within the selected instruction set.
  `-march=native` can require instructions that other hosts lack. Keep a
  compatible path for those hosts. Recheck rounding if the compiler fuses
  multiplies and adds.

## Repeated setup and library calls

- If allocation or initialization dominates, reuse work buffers across
  iterations. Skip clearing only the elements that every path overwrites
  before reading. Track peak memory when each worker owns a buffer.
- If the same dense matrix multiplies several independent vectors, try
  batching the vectors as columns for one BLAS `GEMM` call. Compare with
  repeated `GEMV` calls, including packing time. If the matrix stays fixed
  across linear solves, reuse its factorization until its values change.

## Poor scaling across cores

- **Excess threads.** Count MPI ranks per node, workers per rank and threads
  inside each library call. Compare a parallel outer loop with single-threaded
  BLAS against a serial loop with threaded BLAS. For [OpenBLAS][blas],
  `OPENBLAS_NUM_THREADS=1` applies to non-OpenMP builds. OpenMP builds use
  `OMP_NUM_THREADS`, which can also change the outer team. Verify actual
  thread counts.
- **Uneven work.** Compare useful work and time waiting at barriers per
  thread. For uniform loops, try OpenMP [`schedule(static)`][schedule] for
  contiguous chunks. For uneven rows, partition by estimated cost or test
  `dynamic` and `guided` with several chunk sizes. Check scheduling cost
  and locality as well as idle time.
- **Shared writes.** Replace frequent atomic updates to a shared sum with
  thread-local sums and a final reduction when the order permits. If
  workers update distinct counters on one cache line, check for
  [false sharing][sharing] with `perf c2c` where supported. Accumulate in
  local variables and publish once, or separate the counters onto different
  cache lines. Measure the cost of padding.

## Thread placement and NUMA

Within the job's CPU allocation, compare one worker per physical core with
the same run using hardware threads. For OpenMP, try `OMP_PLACES=cores`
with [`OMP_PROC_BIND=close` or `spread`][binding] at a fixed thread count.
Check the mapping of a multithreaded run with `OMP_DISPLAY_AFFINITY=TRUE`.

If scaling drops across NUMA nodes, check where the array pages reside.
Under a [first-touch policy][numa], have the workers that will use each
partition initialize it in parallel. Earlier serial zeroing can already
have placed the pages. Check [`/proc/<pid>/numa_maps`][maps] on Linux
and repeat the timing with fresh allocations and the same thread binding.

## Boundary and numerical checks

Test lengths just below, at and above the SIMD width and tile size, plus
offset slices and uneven partitions. Test one thread and several. Where
results must repeat across thread counts, use fixed partitions and a fixed
reduction tree independent of worker count.

[stat]: https://man7.org/linux/man-pages/man1/perf-stat.1.html
[stream]: https://www.cs.virginia.edu/stream/ref.html
[blocking]: https://www.intel.com/content/www/us/en/developer/articles/technical/cache-blocking-techniques.html
[gcc]: https://gcc.gnu.org/onlinedocs/gcc/Developer-Options.html
[llvm]: https://llvm.org/docs/Vectorizers.html
[math]: https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html
[target]: https://gcc.gnu.org/onlinedocs/gcc/x86-Options.html
[blas]: https://www.openmathlib.org/OpenBLAS/docs/runtime_variables/
[schedule]: https://www.openmp.org/spec-html/5.1/openmpsu48.html
[sharing]: https://docs.kernel.org/kernel-hacking/false-sharing.html
[binding]: https://gcc.gnu.org/onlinedocs/libgomp/OMP_005fPROC_005fBIND.html
[numa]: https://docs.archer2.ac.uk/user-guide/tuning/
[maps]: https://man7.org/linux/man-pages/man5/numa_maps.5.html
