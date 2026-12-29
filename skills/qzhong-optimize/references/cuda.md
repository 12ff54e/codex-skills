# CUDA optimization

Start with the part of the critical path that costs the most time. Use the
Nsight Systems timeline to distinguish gaps between launches from time in
kernels or copies. For a hot kernel, use [Nsight Compute][ncu] to test the
suspected cause. Predict which measurement should change, then check the
effect on unprofiled wall time.

## Launch gaps and intermediate arrays

- **CPU launch overhead.** If the GPU waits for the host to submit the same
  short sequence each iteration, capture it in a [CUDA Graph][graphs].
  Join all captured streams back to the original stream before ending
  capture. Instantiate once and replay. Preserve the timing of convergence
  checks. If buffers swap roles, update the kernel arguments or use a graph
  for each ordering. Test odd and even iteration counts. Include capture and
  setup costs when estimating how many replays justify the change.
- **Kernel fusion.** If one kernel writes a temporary only for the next
  elementwise update, keep the value in a register. Removing one FP64 store
  and load cuts requested traffic by 16 bytes per element. Cache hits can
  reduce the savings at DRAM. Check traffic, spills and combined runtime.
  Preserve any ordering that other blocks depend on. `__syncthreads()`
  only synchronizes threads in one block.

## Transfers on the critical path

Keep reusable arrays on the GPU and batch small copies. If independent
chunks remain, try two sets of buffers and two nonblocking streams. In each
stream, queue the input copy, kernel and output copy in order. Use
[`cudaMemcpyAsync` with pinned host buffers][streams]. Record an event after
each chunk. Wait for completion before the host reads the result or reuses
the buffers. Use `cudaStreamWaitEvent` for dependencies across streams.

Check for actual copy and compute overlap on the timeline. Vary chunk size
and include the first input and last output in the timing. Account for the
extra pinned and device memory.

## Excess memory traffic or load instructions

- **Coalescing.** Map adjacent lanes to adjacent elements, often by assigning
  `threadIdx.x` to the contiguous dimension. Check row pitch and subarray
  offsets. For one full warp loading consecutive values from a 32-byte
  boundary, expect four 32-byte L1 sectors per request for `float` or eight
  for `double`. Starting one float later takes five sectors for 32 floats.
  Compare accesses of the same width and active lane count.
- **Vectorized loads and stores.** If accesses already coalesce but load or
  store instructions dominate, try [wider accesses][vectors] such as
  `double2` or `float4` when each thread uses all components. Both require
  16-byte alignment. Check each pointer after offsets and each row start.
  Use scalar code for misaligned data and tails. Inspect generated GPU
  instructions for wider loads and check whether register use grew.
- **Shared-memory tiling.** When threads reuse data or read with a large
  stride, load a tile cooperatively in contiguous rows. Synchronize the
  block before other warps read it and before overwriting it. For a
  transpose where lanes access a column of `float tile[32][32]`, try
  `tile[32][33]` to spread accesses across banks. Check [bank conflicts][best],
  global loads and how many blocks still fit on each multiprocessor.

## Register pressure, spilling and occupancy

If `SchedulerStats` shows frequent cycles with no eligible warp, check
`Occupancy` for limits on resident blocks and `WarpStateStats` for stalls.
Use `nvcc -Xptxas=-v` to check registers per thread, static shared memory
and spill loads and stores. Compare with local memory traffic in the
profile. Dynamically indexed arrays can also cause that traffic.

If registers limit resident blocks, try less unrolling, fewer independent
accumulators or shorter variable lifetimes. Compare a few legal block sizes
such as 128 and 256 threads. A register cap can raise occupancy while adding
spills. Check eligible warps, local memory traffic and kernel time before
keeping it.

## Reductions and warp divergence

- **Contended atomics.** For a sum into one address, try `cub::BlockReduce`
  and one atomic add per block. If the result must be reproducible, use a
  fixed reduction tree over block partials. Check rounding, residuals and
  stopping decisions after any change in summation order.
- **Warp shuffles.** For a full warp sum, start lanes without input at zero.
  At offsets 16, 8, 4, 2 and 1, have all 32 lanes call
  [`__shfl_down_sync`][warp]. At each step, lanes below the offset add the
  returned value to their sum. Lane 0 ends with the total. Use a full mask
  only when all lanes participate. Every lane named in the mask must execute
  the same shuffle with that mask. Only use values from participating lanes.
  A mask does not pack sparse lanes together.
- **Divergent branches.** If a costly branch leaves many lanes idle, try
  separating interior cells from boundary cells or grouping work by loop
  length. Include the cost of reordering and extra launches. Recheck
  coalescing and the number of active lanes on the costly path.

## Architecture-specific tile copies

If a tiled kernel waits on global loads, try fetching the next tile while
computing on the current one. On compute capability 8.0 and later, aligned
global-to-shared copies can use `cp.async` through `cuda::memcpy_async`.
On 9.0 and later, consider the Tensor Memory Accelerator (TMA) for large
multidimensional tiles. Check [copy size, alignment and synchronization
requirements][copies] for the target. Wait for completion before sharing a
tile and for readers before reusing it. Check whether the second buffer
reduces occupancy enough to cancel the gain. Keep a fallback for other
supported targets.

## Boundary and synchronization checks

Test sizes just below, at and above the relevant vector, warp or tile width.
For changes to indexing or synchronization, run a small case under
[Compute Sanitizer][sanitizer]. Start with `--tool memcheck`, then use
`--tool racecheck` for shared memory hazards or `--tool synccheck` for
invalid barrier use.

[ncu]: https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html
[graphs]: https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/cuda-graphs.html
[streams]: https://docs.nvidia.com/cuda/cuda-programming-guide/02-basics/asynchronous-execution.html
[vectors]: https://developer.nvidia.com/blog/cuda-pro-tip-increase-performance-with-vectorized-memory-access/
[best]: https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html
[warp]: https://developer.nvidia.com/blog/using-cuda-warp-level-primitives/
[copies]: https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/async-copies.html
[sanitizer]: https://docs.nvidia.com/compute-sanitizer/ComputeSanitizer/index.html
