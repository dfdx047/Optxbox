# Lessons from XenDroid and XenDroid Plus

**English** · [Português (Brasil)](../pt-BR/LICOES_EMULADORES.md)

[XenDroid](https://github.com/rfandango/XenDroid) (Xenia Edge with an ARM64 JIT, last update
2026-08-20) and its actively maintained fork [XenDroid Plus](https://github.com/phforner0/Xendroid-Plus)
(682 commits by 2026-10-20) are the most mature Xbox 360 emulators on Android. Their GPU backend
is the same Xenia Vulkan code our ReXGlue ports use, so most of their GPU fixes and optimizations
apply to us directly. Only the CPU JIT work does not (our CPU code is already native C++).

Read on 2026-10-21. Paths: **XP** = `emulator-core/src/main/cpp/xenia/src/xenia` in XenDroid Plus;
**SDK** = `src/` of our ReXGlue SDK fork. Measurements are theirs, almost all on a POCO F7
(Adreno 825, Turnip); only the Geometry Wars study is from a Retroid Pocket 5 (Adreno 650); nothing
was measured on Mali. Treat every gain as "to be measured on our devices".

## Contents

1. [Correctness and stability on Adreno / Turnip](#1-correctness-and-stability-on-adreno--turnip)
2. [Performance, ranked for a GPU-bound Adreno 650 / Mali-G57](#2-performance-ranked-for-a-gpu-bound-adreno-650--mali-g57)
3. [Process and tooling](#3-process-and-tooling)
4. [External references](#4-external-references)
5. [Status in the ports](#5-status-in-the-ports)

---

## 1. Correctness and stability on Adreno / Turnip

### 1.1 Driver environment (set before the driver loads)

| Setting | Where | Fixes |
|---|---|---|
| `TU_DEBUG=push_consts_per_stage` when `/sys/class/kgsl/kgsl-3d0/gpu_model` is Adreno 6xx | XenDroid `ui/vulkan/vulkan_instance.cc` | Shared-constant push race on a6xx ("a650 4-squares", WFI-proven): shaders read wrong constants or zeros. |
| `TU_DEBUG=sysmem` (default in both forks until 2026-07) | same | Masks GMEM artifacts and GPU hangs (EPROTO = "Protocol error" in kgsl). Costly; use to diagnose. |
| `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` on One UI / HyperOS / MIUI (`ro.build.version.oneui`, `ro.mi.os.*`, `ro.miui.*`) | same | Those framebuffer stacks need the hint for Turnip to sample rendered images. |
| Other `TU_DEBUG` flags for one run each: `noubwc` (corrupted textures/RTs), `nolrz`, `nomultipos` (stretched polygons), `flushall,syncdraw` (find the hanging draw) | XP app `settings/TurnipFlags.kt` | Diagnostics. |

### 1.2 Backend fixes

| Fix | Source | Our tree |
|---|---|---|
| Zero test of `0 * x` on the operand bits (`UMin(bits) == 0`) instead of `min(|a|,|b|) == 0`: Mesa folds the float form into `fmulz`/`fmadz`, which ir3 does not compile → shader aborts, draw lost | XP `spirv_shader_translator_alu.cc`, cvar `spirv_multiply_zero_test_on_bits` | SwordMan 0120 (`swordman_mul_zero_on_bits`, auto on Turnip) |
| Scratch buffer stage/access masks stored swapped (invalid barrier) | xenia-edge 915532b8 / XP 1554ba335 | SwordMan 0120 |
| `sType` missing on unused dynamic-rendering color slots | XP 41ffbbf0f | SwordMan 0120 |
| Driver pipeline cache keyed by driver identity **and** ir3 flags (stale binaries after changing `TU_DEBUG`) | XP `vulkan_pipeline_cache.cc` | SwordMan 0120 (file suffix = hash of `TU_DEBUG`, `IR3_*`, `FD_DEV_FEATURES`) |
| `depth_float24_convert_in_pixel_shader=true`: the float24/32 depth transfer faults kgsl (RP5 / Adreno 650 and Adreno 830) | XP/XenDroid `GAME_COMPAT.md` | cvar exists; testing |
| `vulkan_depth_unorm24=false` (float32 depth path, the one the Qualcomm driver always takes) | GAME_COMPAT.md (Fable II) | `vulkan_disable_depth_unorm24` exists |
| Dynamic-offset uniform buffers read zeros on the **Qualcomm** driver; Turnip is fine | `vulkan_command_processor.cc` | we do not use them — keep it that way |
| A draw rectangle outside the render area → `DEVICE_LOST` on Adreno | XP `vulkan_render_target_cache.cc` ~2763 | to check in our direct-resolve paths |
| `VK_EXT_device_fault` logging on `DEVICE_LOST` (fault addresses); kgsl fault headers readable with `adb shell dmesg` | XP `ui/vulkan/vulkan_device.cc` | to add |
| Storage-image texture loads only on Adreno 750+ (older Adreno loses compression with STORAGE usage) | XP `vulkan_texture_cache.cc` 121–136 | matches our `dbz3_rit_textures_turnip=false` |

### 1.3 Emulation bugs that look like driver bugs

| Symptom | Cause / fix | Source |
|---|---|---|
| Flat blue menu, black or white lit surfaces | Signed/integer resolves packed as unsigned fractions: `accurate_resolve_number_formats`, `resolve_copy_dest_number_packing`, `texture_integer_num_format` | XP 74d488123 |
| Green/purple colour grading | No-depth draws clipped outside [0,1]: `vulkan_depth_clamp_without_depth` | XP `vulkan_pipeline_cache.cc` 80–90 |
| Something "drawn blue" after CPU writes | CPU write over a GPU-written page re-uploads stale RAM: `shared_memory_preserve_gpu_writes` | XP c7b0c49a1 |
| Washed out, almost grey | Resolve into a stacked/3D texture through a 2D view fills only layer 0 | XP f908b9751 |
| Invisible video (Bink/CRI) | An invalid fetch constant must keep the constant 0/1 components of its swizzle (our `TextureCache::RequestTextures` resets them) | XP 4bc9274d0 |
| Pixel kill results | Kills must return 1.0/0.0 | xenia-edge, XP 92254bc5a |

Also upstream xenia-edge fixes our tree lacks: masking fetch/index/memexport addresses to physical
(6aa536428), tiled resolve offsets below 32 bpp (1c4c3a6e7), A8 resolve selects alpha (231e2265f),
the texture-layout series (7c554153d, 069a20779, 953ae78a2, e50a8b28a, 4c1ac973f, c94c2792b,
8073cdf4a), barrier after in-pass store (b48e87ad1), atomic shader-translation publish (01d57d4ed).

### 1.4 Other emulators (Dolphin, Eden, PPSSPP), read 2026-10-21

None has a Turnip workaround for texture corruption, 8-bit textures or storage buffers; their Adreno
entries are almost all for the **Qualcomm** driver (Dolphin classifies Turnip as Mesa/Freedreno, so
its Qualcomm bug list never applies to Turnip). Useful items:

- Eden does not use timeline semaphores on Turnip (fence pool + wait thread) — our tree already
  uses fences only.
- PPSSPP: subpass self-dependency (framebuffer feedback) is broken on all Adreno, Turnip included.
- Leads from our own code for mosaic textures on Turnip a6xx: the generic texture path creates
  images with `MUTABLE_FORMAT` + a 2-format list (signed/unsigned pairs); on a6xx that decides UBWC
  compression. Test `TU_DEBUG=noubwc`; if it fixes the image, drop the mutable flag/format list on
  Turnip or use one image per signedness (Dragon Burst 0077 already did this for 8888 RGBA/BGRA).
- 8-bit linear uploads (CRI video, `k_8`) go buffer → `vkCmdCopyBufferToImage` with arbitrary
  offsets; if they stay wrong, pad pitch/offsets to 64 bytes.

### 1.5 ARMSX2 (PCSX2 for ARM64), read 2026-10-23

ARMSX2 keeps a database of driver bugs (`GSGPUDriverProfile.cpp`, 35 rules by driver, version, model
and SoC) and ships its own Vulkan drivers as AdrenoTools packages. What applies to a Xenia-based
Vulkan backend:

- **Mali (Arm driver), Vulkan:** dynamic rendering broken before r52, extended dynamic state before
  r44p1, primitive restart, push descriptors and feedback-loop layouts broken; G57 and MediaTek
  return black on rasterization-order reads. The RG Cube runs r40p0. SwordMan 0173
  (`vulkan_driver_quirks`, on) turns dynamic rendering off on Mali before r52.
- **Turnip:** below Mesa 26.2, D32S8 with discard hangs the GPU. Xenos D24FS8 becomes D32S8 and MGR
  shaders kill pixels: check the Mesa version of the Turnip in use when chasing DEVICE_LOST.
- **Saving the pipeline cache while other threads create pipelines** crashed on Adreno and Xclipse.
  SwordMan 0174: creation takes a shared lock, `vkGetPipelineCacheData` an exclusive one.
- **ADPF** (Android Performance Hint): the busiest game threads get a session with the frame
  target and the measured frame time is reported, so the governor stops lowering clocks mid-fight
  (SwordMan `AdpfHint.kt`).
- **Drivers:** `bmdhacks/malisx2` (Mesa Vulkan for Mali Valhall/Bifrost on kbase: G52, G57, G68,
  G77, G78, G615, G715) and `bmdhacks/armsx2-turnip`. Both are AdrenoTools zips; SwordMan's
  download page lists them (MaliSX2 only on non-Adreno devices).
- Not taken yet: reading the target in the tile (`VK_EXT_rasterization_order_attachment_access`) —
  it needs Xenia's EDRAM path rewritten; PGO (CPU) while the GPU is the bottleneck.

## 2. Performance, ranked for a GPU-bound Adreno 650 / Mali-G57

| # | Optimization | Their gain | Our tree |
|---|---|---|---|
| 1 | Texture untiling: coalesced loads (`vulkan_texture_load_coalesced`) + loads straight into the image (`vulkan_texture_load_to_image`) | untile −42 %; together +16 % fps hot | missing (measure the to-image part on Mali: STORAGE may disable AFBC) |
| 2 | GPU clock: re-call `adrenotools_set_turbo` after every resume and every 5 s | after one focus loss, 48 → 101 ms/frame until restart | we never call it |
| 3 | Skip/cut EDRAM transfers when the first draw overwrites them (`skip_overwritten_transfers`); 4x depth and simple 4x draws into the 1x surface (`vulkan_depth_4x_as_1x`, `vulkan_samples_as_pixels_simple_ps`) | −1 to −2 ms; Crysis 3 −15 % GPU; Gears 3 passes 143 → 66 | partial (`dbz3_clear_to_1x`) |
| 4 | 7e3 render targets as `B10G11R11_UFLOAT` (`render_target_7e3_as_r11g11b10`) | −3.5 % GPU, resolves −2.7 ms | missing (RGBA16F) |
| 5 | MSAA 4x as logical 2x (quality option) | −15 % GPU | missing — big lever for Mali |
| 6 | Lighter shader math: `spirv_texture_exp_adjust_specialization`, relaxed "0×x=0" in VS (and PS per title) | −0.2 to −0.7 ms; PS main pass −5 to −7 % | missing |
| 7 | Hardware alpha-to-coverage (`host_alpha_to_coverage`) | main pass −7.5 % | missing (only if the game uses A2C) |
| 8 | Merge predicated tiling bands (`merge_tiling_bands`) | −1.1 ms | missing (only if `SET_BIN_SELECT` is used) |
| 9 | Format-specialized direct resolves, 4 px/thread for MSAA sources | −0.4 to −0.8 ms | partial |
| 10 | Mid-frame submission every 1300 draws; after a GPU drain, every 100 draws × 16 | NFS 12.5 → 18.9 fps | missing |
| 11 | Avoid geometry shaders on Adreno (they serialize binning) | — | GS used when available |
| 12 | GPU command thread: bind the index buffer once per submission, descriptor-set reuse, texture lookup memo, bounded fence polling (`vkGetFenceStatus` blocks on kgsl) | descriptor writes 3530 → 951 /frame | missing |
| 13 | Runtime: timer queue without busy-spin (~19 % of a core), `guest_yield_sleep_us=50` | guest threads 460 → 270 % | missing |
| 14 | Audio: walk only enabled XMA contexts, NEON `ConvertFrame`/downmix, adaptive queue | 0.18 → 0.15 core; fewer gaps | missing |

Already in our tree: no-alpha-test shader variant (our `kEarlyHint` is stronger), texture signs as
specialization constants (`dbz3_spec_texture_signs`), implicit LOD (`dbz3_tex_implicit_lod`), lean
resolve shaders, FIFO present, hoisted uploads, early resolve transition, resolve straight to texture.

Not useful for us: `noearlypreamble` and VRS (Adreno 7xx+), CPU JIT work, command-thread ADPF.
Thermal: declare the app as a game, keep sustained-performance mode off; a device profile that pins
CPU minimum clocks while the GPU is the bottleneck is only heat. Frame generation: LSFG-VK v2 is
CC BY-NC-ND (unusable); the v1-based Android fork (FrankBarretta) is MIT.

## 3. Process and tooling

What can replace or speed up our test loop ([AUTOTEST.md](AUTOTEST.md)):

1. **Runtime A/B with `setprop`**: the command thread polls `debug.<app>.*` properties every 30
   frames and overrides cvars, logging a marker line; arms run `0 1 0 1 0 1` **in one game session**
   and a script cuts each arm from the log (XP `PollDebugPropertyOverrides`, `tools/forza_segstats.py`).
   No relaunch per variant, and alternation cancels thermal drift.
2. **Log-driven state machine on the device** instead of recorded inputs: advance title → menu →
   in game → "scene parked" by grepping the log (XP `tools/fh_auto.sh`).
3. **Validity guards**: wait until the GPU is below a temperature; second run only (pipelines
   compiled); the log must show the switch applied; pin the driver; flag runs with a suspect power
   state. XP "methodology traps" (`docs/gw-gpu-bottleneck-investigation.md §10`).
4. **Stable metrics**: presented fps from `dumpsys SurfaceFlinger --latency`; per-thread
   instructions with `simpleperf stat` (repeat within ~1 % where CPU time varied 1.6×).
5. **Crash A/B**: N launches per arm, crash rate and guest PC (XP `tools/crash_ab.ps1`).
6. **Build identity** in every result: base commit + hash of the dirty diff (XP `tools/build-identity.sh`).
7. **Offline shader statistics**: translate the game's shaders on the PC and compile them with
   upstream Turnip on freedreno `drm-shim` (no GPU) to count instructions/registers per variant
   (XP `tools/ir3_offline/`), plus `spirv-val` on the corpus. A static count is not GPU time.
8. **Frame dump**: compare the GPU copy of every texture/vertex buffer of a frame with guest memory
   and write both when they differ (XP `PollFrameDump`) — finds stale-texture bugs.
9. **Instrumented Turnip** with a KGSL counter sampler (`adb shell "echo 1 > /sys/class/kgsl/kgsl-3d0/perfcounter"`
   works without root); `.rd` captures decoded with `cffdump`; a findings ledger with
   Established / Refuted / Invalid runs.
10. **Per-title quirk table** `{title_id, cvar, value, note}` applied below the user config
    (XP `xenia/game_quirks.cc`) — a model for per-game profiles.
11. **Driver manager**: GitHub release sources (default K11MCH1/AdrenoToolsDrivers), packages by
    SHA-256, suggestion by Adreno family, driver identity recorded per run (XP `app/.../driver/`).
12. **Upstream sweeps**: filter candidate commits by area and `git apply --check`, verdict per commit
    (Port / Maybe / Have / N/A), ordered lots, one PR each (XP `docs/varredura-upstream-2026-10-15.md`).

## 4. External references

- Turnip builds: K11MCH1/AdrenoToolsDrivers, whitebelyash/AdrenoToolsDrivers, StevenMXZ,
  MrPurple666/purple-turnip; Mesa tools: `drm-shim`, `cffdump`, `crashdec`, `replay.c`.
- Emulators: xenia-edge (has207), xenia-canary + game-patches, XeniOS, aX360e, X360 Mobile.
- Upscaling / frame generation: SGSR 1 (BSD-3), Lanczos-2, lsfg-vk-android (MIT, v1 based).

## 5. Status in the ports

| Item | SwordMan | Dragon Fury | Dragon Burst |
|---|---|---|---|
| `push_consts_per_stage` on a6xx | automatic (2026-10-21) | to port | to port |
| UBWC hint on One UI / HyperOS | automatic | to port | to port |
| One 512 MB guest-memory buffer on Turnip a6xx | testing (round 11) | manual switch (flag 1) | to check |
| Patch 0120 (bit zero test, barrier masks, sType, cache key) | applied | to port | to port |
| `depth_float24_convert_in_pixel_shader` | testing | — | — |
