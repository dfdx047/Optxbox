# Merging XenDroid Plus into our SDK

**English** · [Português (Brasil)](../pt-BR/FUSAO_SDK.md)

Decision of 2026-10-21: bring every GPU fix and optimization of [XenDroid Plus](https://github.com/phforner0/Xendroid-Plus)
that applies to static recompilation into our ReXGlue SDK fork, so every port starts with a GPU
backend at least as good as the best Xbox 360 emulator on Android, plus native CPU code and the
per-game work only a port can do (see [EMULATOR_LESSONS.md](EMULATOR_LESSONS.md)).

This document is the plan and the ledger. The patches themselves live in
[`sdk-patches/xendroid-plus/`](../../sdk-patches/xendroid-plus/) of this repository, so every port
applies the same series.

## Contents

1. [How the series works](#1-how-the-series-works)
2. [Order of the lots](#2-order-of-the-lots)
3. [Ledger](#3-ledger)
4. [Validation](#4-validation)

---

## 1. How the series works

- **Reference tree:** Project SwordMan's SDK (base patches 0000–0119). The XenDroid Plus series
  starts at **0120** with the same numbers in every port, so a fix can be found by number anywhere.
- **Porting a patch to another port** (Dragon Burst, Dragon Fury): copy the file to its `patches/`
  and run its `apply-sdk-patches.sh`. If it does not apply (the trees differ around SwordMan's
  0100–0119), refresh it against that port's tree and keep the same number with a suffix
  (`0121b-...`), and note it in the ledger.
- **Every behaviour change has a switch** (cvar or env), with XenDroid Plus's default unless our
  devices measured otherwise. Correctness fixes that upstream made unconditional stay unconditional.
- **Each commit message cites** the XenDroid Plus / xenia-edge commit it comes from.
- Shader bytecode: our SDK ships precompiled SPIR-V headers (`src/graphics/shaders/vulkan_spirv/*.h`).
  Shader changes are compiled with `glslangValidator` built from `thirdparty/glslang` of the SDK.

## 2. Order of the lots

The order follows the [roadmap](ROADMAP.md): correct image first, then speed, then tooling.

| Lot | Contents | Why this order |
|---|---|---|
| 0 | Turnip essentials: `push_consts_per_stage` on a6xx, UBWC hint, bit zero test (ir3 `fmadz`), barrier masks, `sType`, pipeline cache key | the RP5 had no image on Turnip |
| 1 | Correctness: signed/integer resolves, depth clamp without depth, preserve GPU writes, stacked-texture resolves, empty fetch swizzle, kills, physical address masks, tiled resolve offsets, A8 resolves, in-pass store barrier, atomic shader publish, render-area clamp, `VK_EXT_device_fault`, texture layout series | wrong colours / black / device lost |
| 2 | GPU performance: coalesced untiling + loads into the image, transfer skipping + 4x-as-1x, 7e3 as R11G11B10, MSAA 4x as 2x, shader math, submission splitting, turbo re-assert, no GS on Adreno | the GPU is the bottleneck on both test devices |
| 3 | CPU: index buffer per submission, descriptor reuse, lookup memo, viewport cache, ring pointer, page watch, fence polling, wait re-check; timer queue, yield sleep; XMA, NEON audio, audio lock | GPU command thread ~26 %, audio |
| 4 | Tooling: runtime switches through `setprop` with log markers, frame dump | faster A/B (no relaunch per variant) |

## 3. Ledger

| Patch | Lot | Contents | Source | SwordMan | Dragon Burst | Dragon Fury |
|---|---|---|---|---|---|---|
| 0120 | 0 | bit zero test, scratch barrier masks, `sType` of unused color slots, pipeline cache by driver env | XP `spirv_multiply_zero_test_on_bits`, 1554ba335, 41ffbbf0f | applied, build ok (round 11) | to port | to port |
| app | 0 | `TU_DEBUG=push_consts_per_stage` on Adreno 6xx; UBWC hint on One UI / HyperOS | XenDroid `vulkan_instance.cc` | applied (`TurnipSupport.applyAutoEnv`) | to port | to port |
| 0121 | 1 | `vulkan_depth_clamp_without_depth` (default off) | XP 74d488123 (part) | pushed (round 12) | to port | to port |
| 0122 | 1 | write-after-write barriers on resolve-destination textures (our `Dbz3Begin*Write` dropped them) | XP b48e87ad1 (equivalent) | pushed | to port | to port |
| 0123 | 1 | invalid fetch constants keep constant 0/1 swizzle components (null "ones" views) | XP 4bc9274d0 | pushed | to port | to port |
| 0124 | 1 | kill instructions write 1.0/0.0 | XP 92254bc5a | pushed | to port | to port |
| 0125 | 1 | scalar ALU swizzle when the vector op uses source 3 | XP 1b8a3f9c7 | pushed | to port | to port |
| 0126 | 1 | vertex fetch / index / memexport addresses masked to physical | XP 6aa536428 | pushed | to port | to port |
| 0127 | 1 | tiled resolve destination offsets below 32 bpp | XP 1c4c3a6e7 | pushed | to port | to port |
| 0128 | 1 | shader translations published only when complete | XP 01d57d4ed | pushed | to port | to port |
| 0129 | 1 | guest scissor clamped to the framebuffer render area (device lost on Adreno) | XP render-area fix (equivalent) | pushed | to port | to port |
| 0130 | 1 | `VK_EXT_device_fault`: fault info logged on device loss | XP 4613b2cf7 | pushed | to port | to port |
| 0131–0137 | 1 | texture layout series (mip page selection, array/volume mips, 96 bpp pitch, tiled 3D bounds, packed mip tails, slice strides) | XP 7c554153d…8073cdf4a | pushed | to port | to port |
| — | 1 | skipped: signed/integer resolves and A8 resolves (need resolve shader bytecode → lot 2), `texture_integer_num_format` (entangled), `shared_memory_preserve_gpu_writes` (needs host-mapped shared memory); stacked-texture resolves already safe in our tree | | | | |
| 0138 | 3 | guest DMA index buffer bound once per submission (`vulkan_bind_index_buffer_once`, on) | XP 916cfbe96 | pushed (round 12) | to port | to port |
| 0139 | 3 | texture descriptor sets reused by content hash, also within the frame (`vulkan_cache_texture_descriptors`, `vulkan_texture_descriptor_set_frame_reuse`, on) | XenDroid + XP e445ee4d9 | pushed | to port | to port |
| 0140 | 3 | redundant fetch / bool-loop constant writes skipped (`vulkan_skip_redundant_fetch_constant_writes`, on — first switch to turn off if a texture goes stale) | XenDroid | pushed | to port | to port |
| 0141 | 3 | sampler parameters and handles cached across draws (`vulkan_cache_sampler_parameters`, on) | XenDroid | pushed | to port | to port |
| 0142 | 3 | texture lookups memoized (`texture_lookup_memo`, on) | XP 877396275 | pushed | to port | to port |
| 0143 | 3 | ring read pointer published every RB_BLKSZ dwords (`gpu_read_ptr_writeback_per_block`, on; off during frozen-frame replay) | XP f8d56eec9 | pushed | to port | to port |
| 0144 | 3 | already-watched 64-page blocks skipped (`memory_watch_skip_watched_blocks`, on) | XP 04373481e (part) | pushed | to port | to port |
| 0145 | 3 | fence polling bounded to the awaited submission (`vulkan_bounded_fence_collection`, off) | XP f3fce5cfc | pushed | to port | to port |
| 0146 | 3 | WAIT_REG_MEM re-check backoff (`wait_reg_mem_backoff`, off; true + 200 µs per game) | XP 73f71a138, 8bcb5d248 | pushed | to port | to port |
| 0147 | 3 | timer queue blocks instead of spinning (Android); disruptorplus `wait_for` argument fix | XP eabef2178 | pushed | to port | to port |
| 0148 | 3 | sleep through long `NtYieldExecution` spins (`guest_yield_sleep_us`, 0) | XP ff489e77a | pushed | to port | to port |
| 0149 | 3 | XMA decoder visits only enabled contexts (`xma_worker_enabled_contexts_only`, on) | XP 163ea5d73 | pushed | to port | to port |
| 0150 | 3 | NEON XMA frame conversion and 5.1→stereo (`audio_neon_conversion`, on; bit-exact with our scalar path) | XP 5321f93c5 | pushed | to port | to port |
| 0151 | 3 | audio pump off the global lock | XP f2ce7eff3 | pushed | to port | to port |

## 4. Validation

Each lot is pushed to the port and goes through the autotest loop ([AUTOTEST.md](AUTOTEST.md)) on the
Adreno (Turnip and Qualcomm driver) and the Mali: build ok, same image as before (or a fixed one),
GPU ms per frame, crash rate. A lot that breaks the image on any device is bisected by its switches
before the next one goes in.
