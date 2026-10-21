# Turnip (Mesa) on Android: Support Guide

**English** · [Português (Brasil)](../pt-BR/TURNIP.md)

This document collects what a Xenia-derived Android port needs to know to support Mesa Turnip, the
open-source Vulkan driver for Adreno GPUs (freedreno): which Snapdragon chips it supports and with
which builds, how to load it without root, the environment variables that change its behaviour, the
limits that matter for a Xenia backend, how other emulators expose it, and what Dragon Burst does
with all of it. It complements the driver notes in [PORTING_GUIDE.md](PORTING_GUIDE.md) and the
startup log in [DIAGNOSTICS.md](DIAGNOSTICS.md).

## Contents

0. [Policy: optimize for Turnip on Adreno](#0-policy-optimize-for-turnip-on-adreno)
1. [Supported GPUs and the SoC mapping](#1-supported-gpus-and-the-soc-mapping)
2. [Loading Turnip without root](#2-loading-turnip-without-root)
3. [Environment variables and identifiers](#3-environment-variables-and-identifiers)
4. [Limitations relevant to a Xenia-derived Vulkan backend](#4-limitations-relevant-to-a-xenia-derived-vulkan-backend)
5. [Emulators that ship or support Turnip](#5-emulators-that-ship-or-support-turnip)
6. [Recommendations for Dragon Burst (Xenia-based)](#6-recommendations-for-dragon-burst-xenia-based)
7. [What Dragon Burst does (2026-10-16)](#7-what-dragon-burst-does-2026-10-16)

10. [Driver fixes from XenDroid (2026-10-21)](#10-driver-fixes-from-xendroid-2026-10-21)
---

Compiled 2026-10-16. Every fact carries a source link. Items marked **[UNVERIFIED]** could not be confirmed from a primary source during this research. This includes general knowledge and secondhand reports.

**Source caveat:** gitlab.freedesktop.org and raw GitHub source files were blocked by robots/proxy rules for this research. Mesa source was read through the AOSP mirror (`android.googlesource.com/platform/external/mesa3d`, branch `main`). That mirror can lag Mesa `main` by weeks to months. For example, `nobinmerging`, which the Mesa docs list, is missing from its `tu_util.cc`. Re-check against upstream before relying on exact flag lists or limits.

## 0. Policy: optimize for Turnip on Adreno

Decided 2026-10-20, starting with Project SwordMan and for every port after it:

- **Optimizations target Turnip on Adreno.** The earlier ports (Dragon Fury, Dragon Burst) were
  tuned on the Qualcomm system driver. From SwordMan on, every measurement, self-test and
  optimization on Adreno is done on Turnip, and a Turnip problem (wrong image, `VK_ERROR_DEVICE_LOST`,
  boot crash) is a bug to fix in the port until Turnip is 100%.
- **The Qualcomm driver stays available.** It remains an option in the Drivers tab and works as
  before; it is just not what we tune for.
- **No silent driver switch.** The game never falls back to the system driver on its own: the old
  guard did that after one early crash and left the RP5 tests on the Qualcomm driver for a day without
  anyone noticing (a crash 20 s after boot, a runtime race, had marked Turnip as failed for good while
  the launcher still showed it as active).
- **Fallback with the user's consent after 3 failed boots.** The launcher counts boots in a row that
  closed before the first frame with Turnip active (a small file both processes read, reset by the
  game on its first frames and by any driver change). From the 3rd, the error dialog says Turnip
  could not start the game, offers **Use the system driver** (one tap) or another Turnip version, and
  asks for the log (Save log + Discord), because this port is optimized for Turnip.
- **Log the driver in use** in the app log of every session, so a log proves which driver ran.
- Test devices: one Adreno 6xx on Turnip (Retroid Pocket 5, SD865 / Adreno 650) and one Mali (RG Cube,
  Mali-G57). Section 6.1 below is the earlier research recommendation (stock driver by default); for
  our ports the default on Adreno is Turnip.

---

## 1. Supported GPUs and the SoC mapping

### 1.1 What upstream says

- Mesa docs still describe Turnip as "a Vulkan 1.3 driver for Adreno 6xx GPUs", with the chip list in `src/freedreno/common/freedreno_devices.py`. The docs page lags the code. Source: https://docs.mesa3d.org/drivers/freedreno.html
- A6xx is split into sub-generations: `a6xx_gen1_low` (605/608/610/612), `gen1` (615/616/618/619/620/630), `gen2` (640/680), `gen3` (650, FD621), `gen4` (A635 variants such as 7c+ Gen 3 and FD643, plus 660, FD644 ("called A662 in kgsl"), FD663 and 690). 605, 608 and 612 are marked "TODO: Test it, based only on libwrapfake dumps". 690 has `broken_ds_ubwc_quirk`. Source: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/common/freedreno_devices.py
- A7xx in the same file: FD725 (a7xx_gen1, `cmdbuf_start_a725_quirk`), FD730 (gen1), FD735 (gen2, `enable_tp_ubwc_flag_hint`), FD740 (gen2), X1-85, X1-45 and FDA32 (G3x Gen 2). An `a7xx_gen3` template exists. The mirror page was truncated before its users. Source: same URL.
- A730/A740 support landed in Mesa 23.3 (Sept 2023), initially without GMEM. Source: https://www.phoronix.com/news/TURNIP-Vulkan-Adreno-A700
- A7xx GMEM was added in MR 26461 and tested only on A740 at the time. Source: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/26461/commits
- A750 support came through MR 26934 "turnip: A750 support (sysmem)" by Danylo Piliaiev. It disabled EXT_fragment_density_map on A750 and was used to bring up SM8650. Sources: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/26934 and https://lkml.iu.edu/hypermail/linux/kernel/2402.2/00423.html. The exact Mesa release containing it (believed 24.1) is **[UNVERIFIED]**. FOSDEM 2024 said A750 was "under review". Source: https://archive.fosdem.org/2024/events/attachments/fosdem-2024-2033-turnip-update-on-open-source-vulkan-driver-for-adreno-gpus/slides/22737/Update_on_Open_Source_Vulkan_Driver_for_Adreno_gqrqgmC.pdf
- Ray query is enabled for "Adreno 740 and newer" as of Mesa 25.0. Source: https://www.phoronix.com/news/Mesa-TURNIP-VK_KHR_ray_query
- Turnip is built by default for AArch64 since Mesa 25.1 ("stable enough"). Source: https://www.phoronix.com/news/Mesa-25.1-Turnip-ARM64-Default
- Adreno Gen 8 Turnip support was merged for Mesa 26.0 (Jan 2026), targeting Snapdragon X2 Elite and the 8 Elite Gen 5 (A840). VRS is disabled on Gen 8 because "some issues are still being worked through". Sources: https://www.phoronix.com/news/Mesa-26.0-Adreno-Gen-8-Graphics and https://www.phoronix.com/news/Freedreno-Lands-Adreno-Gen-8
- Collabora (Sept 2026) says Turnip targets Adreno 600, 700 and 800 series. A6xx Vulkan 1.3 conformance was run on Android, and Turnip is being integrated into AOSP `external/mesa3d`. Source: https://www.collabora.com/news-and-blog/news-and-events/mesa-on-android-how-we-brought-turnip,-skiavk,-and-cuttlefish-to-ci.html
- **Not upstream, patch-only:** A710/A720/A722 need out-of-tree patches (`a710-720.py`). They are sysmem-only or unstable. Sources: https://github.com/The412Banner/Banners-Turnip and https://github.com/whitebelyash/freedreno_turnip-CI/releases. A710 upstream issue: https://gitlab.freedesktop.org/mesa/mesa/-/issues/10575
- **A8xx phone parts (810/812/825/829/830) on Android:** these depend on the whitebelyash `turnip/gen8` and `tu8_kgsl` patches. A830 has glitchy GMEM ("write page faults", so use `TU_DEBUG=sysmem`). A810 is "very slow", and A812 is untested. Source: https://github.com/whitebelyash/freedreno_turnip-CI/releases
- Upstream status of A830, A825, A829 and A810 is **[UNVERIFIED]**. Phoronix names only A840 and X2-85.
- A613 was added by patch in whitebelyash Mainline v30. Its upstream status is **[UNVERIFIED]**. A732 (7+ Gen 3) and A702 have no confirmed Turnip support: **[UNVERIFIED / assume unsupported]**.

### 1.2 SoC table

Sources for the SoC to GPU columns: https://en.wikipedia.org/wiki/List_of_Qualcomm_Snapdragon_systems_on_chips and https://en.wikipedia.org/wiki/Adreno. `Build.SOC_MODEL` exists from API 31 (Android 12) and usually returns the base part without the `-AB` or `-AC` suffix, e.g. "SM8250" for both the 865 and the 870. That behaviour is **[UNVERIFIED]**: log the raw string and match by prefix.

Column notes:
- **Upstream status:** S = stable/upstream, E = experimental or patch-only, U = unsupported/unknown.
- **Builds people use:** what the community recommends. "Mainline" means plain Mesa main builds, such as K11MCH1, StevenMXZ, Banners A6xx/A7xx standard, or MrPurple Txx.

| SOC_MODEL | Marketing name | Adreno | Turnip gen | Upstream status | Builds people use |
|---|---|---|---|---|---|
| SDM845 | 845 / 850 | 630 | a6xx gen1 | S | Mainline |
| SM8150 | 855/855+/860 | 640 | a6xx gen2 | S | Mainline |
| SM8250 | 865/865+/870 | 650 | a6xx gen3 | S | MrPurple T19, K11MCH1 v24.3.0 R9v2 [1]; NetherSX2 uses modified 24.1.0 R18 a6xx [2] |
| SM8350 | 888 | 660 | a6xx gen4 | S | Mainline |
| SM7325 | 778G/782G | 642L | a6xx gen4 (A635 family) **[UNVERIFIED mapping]** | S | Mainline |
| SM7350 | 780G | 642 | a6xx gen4? **[UNVERIFIED]** | S? | Mainline |
| SM7450 | 7 Gen 1 | 644 | a6xx gen4 (FD644) | S | Mainline |
| SM7250 | 765/765G/768G | 620 | a6xx gen1 | S | Mainline |
| SM7150 / SM7125 | 730G/732G/720G | 618 | a6xx gen1 | S | Mainline |
| SDM710/712, SDM670 | 710/712, 670 | 616, 615 | a6xx gen1 | S | Mainline |
| SM6150 | 675/678 | 612 | gen1_low (untested) | E | Mainline |
| SM6115/SM6125/SM6225/SM4250 | 662/665/680/460 | 610 | gen1_low | S | MrPurple T19 [2] |
| SM6350, SM6375, SM4350, SM4375, SM7225 | 690, 695, 480, 4 Gen 1, 750G | 619L/619 | a6xx gen1 | S | Mainline |
| SM4450 | 4 Gen 2 | 613 | patch-only | E | whitebelyash v30+ |
| SM8450 / SM8475 | 8 Gen 1 / 8+ Gen 1 | 730 | a7xx gen1 | S | Mainline (24.1.0 R17 per users [3]) |
| SM7475 | 7+ Gen 2 | 725 | a7xx gen1 | S | Mainline |
| SM8550 | 8 Gen 2 | 740 | a7xx gen2 | S | Mainline, MrPurple T30, StevenMXZ 26.3.0 R4 [1]; One UI glitch: `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` [4] |
| SM8635 | 8s Gen 3 | 735 | a7xx gen2 | S | Mainline |
| SM8650 | 8 Gen 3 | 750 | a7xx gen3 | S | Mainline, "Balemuni Apex" [1] |
| SM7675 | 7+ Gen 3 | 732 | none confirmed | U **[UNVERIFIED]** | Qualcomm stock |
| SM6450 / SM6475 / SM7435 | 6 Gen 1 / 6 Gen 3 / 7s Gen 2 | 710 | patch-only | E (sysmem/GMEM hacks) | K11MCH1 "Gmem" builds, Banners A710/A720 [2][4] |
| SM7550 | 7 Gen 3 | 720 | patch-only | E | same as A710 |
| SM7750 | 7 Gen 4 | 722 | patch-only | E | whitebelyash v30+ (GMEM disabled) |
| SM6650 / SM7635 | 6 Gen 4 / 7s Gen 3 / 7s Gen 4 | 810 | gen8 patches | E ("very slow") | whitebelyash / StevenMXZ Gen8 |
| SM8735 | 8s Gen 4 | 825 | gen8 patches | E | whitebelyash / StevenMXZ Gen8 |
| SM8845 | 8 Gen 5 | 829 | gen8 patches | E | whitebelyash / StevenMXZ Gen8 |
| SM8750 | 8 Elite | 830 | gen8 patches (`a830v2 descriptor hack`) | E (GMEM glitches, so use sysmem) | StevenMXZ Gen8 V36 [1], whitebelyash Stable v2 |
| SM8850 | 8 Elite Gen 5 | 840 | gen8 (upstream in 26.0 for msm) | E on Android/kgsl | StevenMXZ Gen8 V36 [1], whitebelyash Stable v2 |

Table sources:
- [1] https://www.joeysretrohandhelds.com/?p=9344 (Sept 2026)
- [2] https://github.com/nckstwrt/NetherSX2-Turnip
- [3] https://redlib.hackliberty.org/r/EmulationOnAndroid/comments/1kgwlhg/turnip_2520_r4_is_out (user reports)
- [4] https://github.com/K11MCH1/AdrenoToolsDrivers/releases

---

## 2. Loading Turnip without root

### 2.1 libadrenotools

libadrenotools (bylaws, BSD-2-Clause) is "for apps, not end users". Source: https://github.com/bylaws/libadrenotools

- It supports Android 9+ on arm64 only. Features: custom driver loading, BCn enablement on the stock driver, and file redirection.
- Entry point, from https://raw.githubusercontent.com/bylaws/libadrenotools/master/include/adrenotools/driver.h:
  ```c
  void *adrenotools_open_libvulkan(int dlopenMode, int featureFlags, const char *tmpLibDir,
      const char *hookLibDir, const char *customDriverDir, const char *customDriverName,
      const char *fileRedirectDir, void **userMappingHandle);
  ```
  It returns a `libvulkan` handle. `vkGetInstanceProcAddr` is fetched from that handle.
- Flags are `ADRENOTOOLS_DRIVER_CUSTOM=1<<0`, `ADRENOTOOLS_DRIVER_FILE_REDIRECT=1<<1` and `ADRENOTOOLS_DRIVER_GPU_MAPPING_IMPORT=1<<2`. Source: https://raw.githubusercontent.com/bylaws/libadrenotools/master/include/adrenotools/priv.h
- Hard requirements, from the header comments:
  - The app MUST use `useLegacyPackaging = true` (extracted native libs).
  - `hookLibDir` MUST equal `getApplicationInfo().nativeLibraryDir`. Otherwise the stock driver loads as a silent fallback, or `vkEnumeratePhysicalDevices` returns 0.
  - `customDriverDir` MUST be in app-internal storage (e.g. `/data/user/0/<pkg>/files/...`), not sdcard, or dlopen gets EPERM.
  - `tmpLibDir` is only needed on API < 29 (no memfd).
- Other API: `adrenotools_set_turbo(bool)` forces max clocks, still under thermal limits. `adrenotools_import_user_mem` and related calls are kgsl stock-driver only.
- The hook .so files (built by the library's CMake: main hook, impl, file-redirect and gsl-alloc hooks) must be packaged in the APK. The exact file names are **[UNVERIFIED]**: check the CMake targets.

### 2.2 Driver package format

A driver package is a zip with `meta.json` plus the `.so`. Example from the whitebelyash builder (https://github.com/whitebelyash/freedreno_turnip-CI/blob/main/turnip_builder.sh):

```json
{ "schemaVersion": 1, "name": "Mainline Turnip vX", "description": "...", "author": "...",
  "packageVersion": "1", "vendor": "Mesa", "driverVersion": "Vulkan 1.4.335",
  "minApi": 28, "libraryName": "libvulkan_freedreno.so" }
```

- The app unzips the package into internal storage and passes `libraryName` as `customDriverName`.
- `minApi` should be checked against `Build.VERSION.SDK_INT`.
- Qualcomm blob packages use the same format with a different `libraryName`, e.g. `vulkan.adreno.so`. That name is **[UNVERIFIED]**.

### 2.3 Build flags and kernel backends

- Android adrenotools builds use `-Dplatforms=android -Dfreedreno-kmds=kgsl -Dplatform-sdk-version=…`. Source: the whitebelyash builder above.
- Backend selection in `tu_knl.cc` (https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_knl.cc):
  - **kgsl:** opens `/dev/kgsl-3d0`. This is the stock Android downstream kernel.
  - **msm:** DRM render node with driver name "msm". This is the upstream Linux kernel, e.g. Armada/ROCKNIX on Odin 2 Mini.
  - **virtio_gpu:** DRM native context.
  - A build only contains the backends selected by `TU_HAS_KGSL`, `TU_HAS_MSM` and `TU_HAS_VIRTIO`.
- Collabora confirms the three backends (msm, kgsl, virtio). Source: https://www.collabora.com/news-and-blog/news-and-events/mesa-on-android-how-we-brought-turnip,-skiavk,-and-cuttlefish-to-ci.html
- Implication: an adrenotools zip built kgsl-only will not work on an msm (mainline) kernel, and vice versa.
- Gen8 on Android additionally needs `tu8_kgsl_26.patch`: UBWC gralloc detection, the `disable_gmem` property, A8xx magic registers and A810/825/829/830 configs. Source: https://github.com/The412Banner/Banners-Turnip

### 2.4 Driver build repos

- K11MCH1/AdrenoToolsDrivers: Turnip builds plus extracted Qualcomm blobs (v837 from Quest 3, v840 from Ray-Ban). Source: https://github.com/K11MCH1/AdrenoToolsDrivers/releases
- StevenMXZ/freedreno_turnip-CI: A7xx, A7xx OneUI-glitch and A8xx variants, with patches `8g2_ui_glitch.patch`, `tu8_kgsl_26.patch` and `tu_gen8.patch`. Source: https://github.com/StevenMXZ/freedreno_turnip-CI
- whitebelyash/freedreno_turnip-CI: Mainline (gen8 branch) and Stable (26.2) builds. Source: https://github.com/whitebelyash/freedreno_turnip-CI/releases
- The412Banner/Banners-Turnip: auto-rebuilt on each Mesa commit. Variants are A6xx/A7xx standard, A710/A720/A722 and A8xx. Source: https://github.com/The412Banner/Banners-Turnip
- MrPurple666/purple-turnip: "Txx" releases (T19, T24, T28, T30). The README could not be read. Source: https://github.com/MrPurple666/purple-turnip
- Weab-chan builds: **[UNVERIFIED]**, no primary source found.

---

## 3. Environment variables and identifiers

### 3.1 TU_DEBUG flags

Comma-separated. The flag names are verbatim from `tu_util.cc` in the AOSP mirror: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_util.cc. Mesa docs list `sysmem, gmem, nobin, forcebin, noubwc, nolrz, flushall, syncdraw, rast_order` as hang-isolation flags (https://docs.mesa3d.org/drivers/freedreno.html). The docs give no per-flag descriptions, so the descriptions below are **[UNVERIFIED]**: they are based on flag semantics and Mesa source behaviour as I know it, not quoted.

| Flag | Effect |
|---|---|
| `sysmem` | Force direct (bypass/sysmem) rendering for all render passes. No tiling. |
| `gmem` | Force tiled GMEM rendering where possible. |
| `nobin` | GMEM without the hardware binning pass. |
| `forcebin` | Force a binning pass even when it would be skipped. |
| `noubwc` | Disable UBWC compression on all images. |
| `nolrz` / `nolrzfc` | Disable LRZ (low-res Z early reject) / LRZ fast-clear. |
| `flushall` | Flush and invalidate caches around every draw/blit. Slow, but isolates cache bugs. |
| `syncdraw` | Wait for idle after each draw. Isolates hangs. |
| `rast_order` | Force rasterization-order (ROA) behaviour. |
| `perf` / `perfc` | Log performance warnings / enable perf counters. |
| `noconform` | Expose features even where not conformant. In `tu_device.cc` it gates multiview limits and apiVersion when HW multiview is missing. |
| `startup`, `nir`, `layout`, `bos`, `rd` | Debug output: startup logging, NIR dump, image layout dump, BO dump. `rd` equals `FD_RD_DUMP=enable`. |
| `nomultipos`, `push_consts_per_stage`, `unaligned_store`, `log_skip_gmem_ops`, `dynamic`, `3d_load`, `fdm`, `hiprio`, `noconcurrentresolves`, `noconcurrentunresolves` | Niche or internal (`hiprio` = high-priority queue). |
| `deck_emu` | Not upstream. A patch in K11MCH1 R7+ and gen8 builds that "advertises a Steam Deck so some games enable matching settings". Source: https://github.com/K11MCH1/AdrenoToolsDrivers/releases |

Related variables:
- `TU_DEBUG_FILE` sets TU_DEBUG from a file, with runtime toggles. `TU_AUTOTUNE_ALGO` accepts `bandwidth` (default), `profiled`, `profiled_imm`, `prefer_sysmem` and `prefer_gmem`. The docs recommend `prefer_*` over `TU_DEBUG=sysmem/gmem` for performance tuning. `TU_AUTOTUNE_FLAGS` and `TU_BREADCRUMBS` also exist. Source: https://docs.mesa3d.org/drivers/freedreno.html
- `MESA_VK_ABORT_ON_DEVICE_LOSS=1` is documented in the same page. Other `MESA_VK_*` vars, e.g. `MESA_VK_WSI_PRESENT_MODE` and `MESA_VK_DEVICE_SELECT`, are common Mesa and not Turnip-specific **[UNVERIFIED for Android/kgsl WSI]**.
- `IR3_SHADER_DEBUG` (`nouboopt`, `spillall`, `nopreamble`, `nofp16`) and `FD_RD_DUMP*` (default dump path `/data/local/tmp` on Android). Source: https://docs.mesa3d.org/drivers/freedreno.html

### 3.2 FD_DEV_FEATURES

- This overrides `fd_dev_info` properties at runtime through `fd_dev_info_apply_dbg_options()`. Source: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/common/freedreno_dev_info.c
- Known usage: `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` fixes the Samsung One UI glitch. Source: https://github.com/K11MCH1/AdrenoToolsDrivers/releases
- Exact syntax (separators for multiple props) is **[UNVERIFIED]**. The colon-separated form is believed but not confirmed.

### 3.3 Android env caveat

Env vars must be `setenv()`'d in-process before `adrenotools_open_libvulkan` / `vkCreateInstance`. Turnip reads TU_DEBUG once at init (`tu_env_init_once`). Source: the tu_util.cc link above.

### 3.4 Driver identification

- `VK_DRIVER_ID_MESA_TURNIP = 18` and `VK_DRIVER_ID_QUALCOMM_PROPRIETARY = 8`. Source: https://docs.vulkan.org/refpages/latest/refpages/source/VkDriverId.html
- `driverName = "turnip Mesa driver"`. Source: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_device.cc

---

## 4. Limitations relevant to a Xenia-derived Vulkan backend

### 4.1 maxStorageBufferRange

`MAX_STORAGE_BUFFER_RANGE (1u << 27)` is **128 MiB on all generations**, with the comment "match the latest Qualcomm driver which is also a hw limit on later gens". Source: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_common.h

- There is no a6xx vs a7xx difference in Turnip.
- Xenia's shared memory is 512 MiB, so it must be bound through multiple descriptors/ranges, or through `VK_EXT_descriptor_buffer`/BDA-style addressing.
- Other limits:
  - `maxUniformBufferRange` is 64 KiB.
  - `maxTexelBufferElements` is 128M.
  - `maxImageDimension2D` is 16384.
  - `maxMemoryAllocationSize` is `0xFFFFFFFF`.
- Source for the other limits: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_device.cc

### 4.2 Mutable-format images (RGBA8 + BGRA8 views)

How `tu_image.cc` decides tiling and UBWC (https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_image.cc):
- `format_list_has_swaps()` returns true if there is **no** format list, or if any listed format has a non-WZYX swap. B8G8R8A8 is a swapped format.
- For mutable non-depth/stencil images with swaps (or R8G8/R16 reinterpretation), Turnip **forces LINEAR tiling and disables UBWC**. Without a format list it must assume swaps.
- A TODO notes that tiling would still be possible if all listed formats were swapped-compatible with each other.
- An image created MUTABLE with {R8G8B8A8, B8G8R8A8} should therefore be correct but linear, with no UBWC. This costs bandwidth and performance, especially for render targets.
- `ubwc_all_formats_compatible` ("A750+") lets UBWC and fast-clear survive casts between e.g. R32_UINT and RGBA8. This applies to UBWC-compatible casts, not to the swapped/linear rule above. Source: https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/common/freedreno_dev_info.h

R/B swap bug status:
- **No specific upstream Turnip bug** was found where sampling an R8G8B8A8 view of a mutable image that also lists B8G8R8A8 returns R/B swapped **[UNVERIFIED either way]**.
- Related, verified items:
  - A Turnip bug where a UBWC-compressed SNORM destination corrupted after a UNORM to SNORM copy. Fixed by disabling UBWC for SNORM. Source: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/16534/commits
  - UBWC on SNORM is still gated by `ubwc_unorm_snorm_int_compatible` (a740+). Source: the tu_image.cc and freedreno_dev_info.h links above.
  - In the GameNative wrapper (Mali, not Turnip), `vkCmdBlitImage` between RGBA/BGRA mutable views swaps R/B while copies are fine. Source: https://github.com/GameNative/mesa/pull/6
- If Dragon Burst sees R/B swaps, suspect a blit between differently-swapped views, or the stock Qualcomm driver. Test the cases listed in §6.

### 4.3 UBWC rules

`ubwc_possible()` rejects UBWC for:
- Compressed formats, E5B9G9R9 and S8_UINT.
- 8bpp formats without `has_8bpp_ubwc`.
- SNORM formats before a740.
- 3D images with mips.
- Storage usage, unless `a7xx.supports_ibo_ubwc`.
- Depth/stencil on 690, through `broken_ds_ubwc_quirk`.

Source: tu_image.cc and freedreno_devices.py (links above). `TU_DEBUG=noubwc` is the diagnostic switch.

### 4.4 GMEM vs sysmem and LRZ

- Autotune picks GMEM or sysmem per render pass. Small passes default to sysmem. Source: https://docs.mesa3d.org/drivers/freedreno.html
- A7xx GMEM came after initial A7xx support. A710/720/722 GMEM is broken or disabled in patched builds. A830 GMEM shows page faults. Sources: §1 links and https://github.com/whitebelyash/freedreno_turnip-CI/releases
- LRZ is "Low Resolution Z", set up in the binning pass for early reject. `nolrz` still allocates LRZ when toggled at runtime. Source: https://docs.mesa3d.org/drivers/freedreno.html. Detailed LRZ invalidation rules (docs `lrz.html`) could not be fetched **[UNVERIFIED]**.

### 4.5 Extensions and features

In the mirror's `tu_device.cc` (https://android.googlesource.com/platform/external/mesa3d/+/refs/heads/main/src/freedreno/vulkan/tu_device.cc):
- `KHR_dynamic_rendering`/`dynamicRendering`, `KHR_dynamic_rendering_local_read`, `EXT_shader_stencil_export`, `EXT_robustness2` (with `robustImageAccess2`), `EXT_custom_border_color`, `EXT_depth_clip_enable`, `EXT_provoking_vertex`, `EXT_rasterization_order_attachment_access`, `EXT_extended_dynamic_state3`, `EXT_memory_budget` and `EXT_map_memory_placed` are **unconditionally enabled**.
- `textureCompressionBC = true` (native BCn). `geometryShader`, `tessellationShader`, `dualSrcBlend`, `logicOp`, `depthBounds`, `fillModeNonSolid`, `shaderStorageImage{Read,Write}WithoutFormat`, `vertexPipelineStoresAndAtomics` and clip/cull distance are all true.
- **Missing:** `EXT_fragment_shader_interlock` (so Xenia's FSI/ROV render-target path is unavailable and the host-RT path must be used), `EXT_conservative_rasterization`, `shaderFloat64` and `EXT_external_memory_host`.
- `wideLines` only applies when `line_width_max > 1`. Int64 SSBO atomics are a7xx-only. Conformance version is 1.4 on chip ≥ 7, otherwise 1.2.7.1.
- The stock Qualcomm driver has no BCn by default; adrenotools can enable it. Source: https://github.com/bylaws/libadrenotools

---

## 5. Emulators that ship or support Turnip

| Emulator | How it exposes Turnip | Notes and recommendations |
|---|---|---|
| **Dolphin** | libadrenotools driver picker. https://dolphin-emu.org/blog/6V | "Turnip just works". Fewer Vulkan issues on Adreno 6xx. |
| **PPSSPP** (1.17+) | Developer Tools, then "AdrenoTools Driver Manager", install zip, choose "Default GPU Driver" to revert. Vulkan only, Adreno only. https://www.ppsspp.org/docs/reference/custom-drivers | Try Turnip first. Only use a Qualcomm blob if it is listed for your device. |
| **Skyline / Strato** | Origin of adrenotools. https://www.androidpolice.com/how-game-emulators-learned-to-teach-old-smartphone-gpus-new-tricks/ | Skyline is discontinued. Strato is "in the works". https://github.com/K11MCH1/AdrenoToolsDrivers |
| **Eden** (yuzu lineage) | Settings, then GPU driver manager, with **Fetch** for a recommended driver. Install zip. **Per-game driver** via long-press. https://www.joeysretrohandhelds.com/guides/eden-android-setup-guide/ | v0.0.4-rc1 improved stock Qualcomm drivers for the 8 Elite. https://www.androidauthority.com/eden-update-snapdragon-8-elite-3610737 Gen8 builds show "swizzling glitches" in Eden; a higher render scale helps. https://github.com/whitebelyash/freedreno_turnip-CI/releases Citron, Sudachi and yuzu forks likely inherit the same manager **[UNVERIFIED]**. |
| **Winlator / Mobox / GameNative / GameHub** | Graphics Driver chooser per container, plus an Environment Variables UI with TU_DEBUG checkboxes. Winlator v11 bundles Turnip 26.1.0 with Adreno 8 patches. https://www.androidauthority.com/winlator-v11-stable-release-android-pc-emulator-3657643/ | A710/720: uncheck `sysmem`, check `gmem`. https://github.com/K11MCH1/AdrenoToolsDrivers/releases `WRAPPER_BLIT=1` for A710/720 builds. https://github.com/The412Banner/Banners-Turnip Mobox listed by Igalia (FOSDEM slides). |
| **Vita3K** | Per-game Custom Config, Graphics tab, Custom GPU Driver. https://www.joeysretrohandhelds.com/guides/vita3k-android-setup-guide/ | "Hit and miss depending on the game." |
| **NetherSX2-Turnip** (AetherSX2 fork) | Patched shim (`libvulkad.so`) **auto-selects a Turnip build per GPU**. https://github.com/nckstwrt/NetherSX2-Turnip | SD865: modified 24.1.0 R18 a6xx (the original could reboot the device). A710/720: K11MCH1 v25.3.0 R6 Gmem. A610: MrPurple T19. "A810": T24. 8 Elite / Gen 5: StevenMXZ Gen8. Others: MrPurple T28. |
| **aPS3e** | "Add Custom Driver" in the setup wizard. https://www.joeysretrohandhelds.com/?p=7825 | No per-GPU guidance. |
| **aX360e** (Xenia port, by aenu of aPS3e) | Driver UI **[UNVERIFIED]**. https://www.androidauthority.com/ax360e-xbox-360-emulator-3625517/ | Early beta, Dec 2025. |
| **X360 Mobile** (Xenia Edge + Canary core) | "Custom Vulkan drivers are optional… may improve one title while regressing another". Android 11+. Adreno is the most tested GPU. https://github.com/Ashnar2602/X360-Mobile---OFFICIAL | No Turnip specifics published. |
| **XenDroid** (Xenia Edge fork) | Settings, Vulkan, Custom Vulkan driver (zip). Per-game settings via long-press. https://www.joeysretrohandhelds.com/?p=9025 | |
| **RPCS3 Android / Cemu Android / XeniOS** | No primary source found **[UNVERIFIED]**. | |

---

## 6. Recommendations for Dragon Burst (Xenia-based)

These are engineering judgement built on the facts above, not sourced claims.

### 6.1 Driver selection by `SOC_MODEL` and Adreno

> For our ports, [section 0](#0-policy-optimize-for-turnip-on-adreno) applies: Turnip is the default and the optimization target on Adreno; the system driver stays as an option.

Detect the GPU via `VkPhysicalDeviceProperties.deviceName`, which reads like "Turnip Adreno (TM) 650". Use `SOC_MODEL` only as a hint.

- **a6xx (6xx, SM8150/8250/8350/7325/7450…):** Default to the stock driver. Offer bundled Turnip (a stable Mesa release such as 26.2.x, or K11MCH1/MrPurple-class) as a one-tap option. Turnip is mature here (conformant on Android). On 865/870, prefer a known-good build. The NetherSX2 author reports a reboot with one 24.1 build.
- **a7xx gen1/gen2/gen3 (730/725/740/735/750; SM8450/8475/7475/8550/8635/8650):** Turnip from a recent stable Mesa (≥ 25.x). Keep stock as the fallback.
- **A710/A720/A722 (SM6450/6475/7435/7550/7750):** Stock by default. Turnip only as "experimental" with `TU_DEBUG=sysmem` (or `gmem` for the K11MCH1 Gmem build, per that build's notes).
- **A732 / unknown 7xx:** Stock driver only.
- **A8xx (810/825/829/830/840; SM6650/7635/8735/8845/8750/8850):** Stock by default (Eden improved its stock-driver path for this reason). Offer gen8 Turnip (whitebelyash Stable / StevenMXZ Gen8) as experimental. Auto-apply `TU_DEBUG=sysmem` on A830. Warn that A810 is slow.
- **Mainline Linux (Armada/ROCKNIX msm kernel):** System Mesa is Turnip-msm already. Adrenotools zips (kgsl) will not load there.

### 6.2 Automatic workarounds

1. **Shared memory:** never assume `maxStorageBufferRange` ≥ 512 MiB. It is 128 MiB on Turnip, on all generations. Split bindings at the reported limit.
2. **No FSI:** gate Xenia's ROV/FSI path on `fragmentShaderInterlock`. It is absent on Turnip, so default to the host render-target path.
3. **Mutable RGBA8/BGRA8 images:** always pass `VkImageFormatListCreateInfo`. Without a list, Turnip assumes swaps and goes linear/no-UBWC for every mutable image. Avoid listing BGRA alongside RGBA unless it is really needed. Prefer a shader-side swizzle over a BGRA view, so RTs stay tiled+UBWC. Use `vkCmdCopyImage` rather than `vkCmdBlitImage` between swapped views.
4. **Driver-specific branches:** key on `driverID == 18` (Turnip) vs `8` (Qualcomm proprietary), plus the GPU number parsed from `deviceName`. Do not key on `SOC_MODEL` alone.
5. **User toggles (env before instance creation):**
   - `TU_DEBUG=sysmem`, `noubwc`, `nolrz`, and `flushall`/`syncdraw` for debugging.
   - `TU_AUTOTUNE_ALGO=prefer_sysmem` as the preferred performance-tuning knob.
   - `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` auto-applied on Samsung (One UI) with A740.
   - Expose these per-game, the way Eden and Winlator do.
6. **Packaging:** `useLegacyPackaging=true`. Unpack the driver zip into `filesDir`. Validate `meta.json` (`schemaVersion`, `minApi` vs `SDK_INT`, `libraryName`). Fall back to stock automatically if `vkEnumeratePhysicalDevices` returns 0 or instance creation fails. Persist a "last driver crashed" flag so a bad driver cannot boot-loop the app. Keep the stock driver as an always-available entry.

### 6.3 What to log at startup

Write it to a shareable log:
- `Build.SOC_MANUFACTURER/SOC_MODEL` (API 31+), `Build.HARDWARE`, `Build.BOARD`, `MANUFACTURER/MODEL`, SDK_INT and the One UI version if Samsung.
- The kernel backend guess: whether `/dev/kgsl-3d0` exists.
- Chosen driver package: `meta.json` name, driverVersion, packageVersion and a sha256 of the .so.
- Whether the adrenotools hook loaded, i.e. whether the reported `driverID`/`driverName` match the intended driver.
- `VkPhysicalDeviceProperties`: deviceName, driverVersion, apiVersion, vendorID/deviceID.
- `VkPhysicalDeviceDriverProperties`: driverID, driverName, driverInfo (contains the Mesa version and git hash) and conformanceVersion.
- Key limits: maxStorageBufferRange, maxUniformBufferRange, maxImageDimension2D, maxMemoryAllocationSize, maxBoundDescriptorSets.
- Feature bits Xenia cares about: fragmentShaderInterlock, shaderStencilExport, robustness2/nullDescriptor, BC, dynamicRendering, geometryShader, depthClipEnable, custom border color, float16/int8.
- Memory heaps/budget.
- All `TU_*`, `FD_*`, `IR3_*` and `MESA_*` env vars set.
- On `VK_ERROR_DEVICE_LOST`: the last submitted command-buffer tag. Optionally offer `TU_DEBUG=rd`/`FD_RD_DUMP` (dumps go to `/data/local/tmp`, which may be unwritable for apps; set `FD_RD_DUMP_PATH` to the app dir) **[UNVERIFIED that rd dump works on kgsl; docs say rd capture is MSM-only]**. The MSM-only statement is from https://docs.mesa3d.org/drivers/freedreno.html

---

## 7. What Dragon Burst does (2026-10-16)

What the Dragon Burst app and runtime do today with an alternative driver. Source:
https://github.com/dfdx047/Dragon-Burst

1. **Textures as Xenia creates them (patch 0077).** On Turnip (`driverID == 18`) the 8888 textures
   are created the way Xenia does, without `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT` and the
   {R8G8B8A8, B8G8R8A8} format list. On the Retroid Pocket 5 (Adreno 650, Turnip v26.3.0-R6) that
   combination gave an image with red and blue swapped, and the image was wrong in every self-test
   state. Native renderer step 4 (render into the texture) is therefore off on Turnip
   ([NATIVE_RENDERER.md](NATIVE_RENDERER.md)).
2. **Per-Snapdragon table.** `app/src/main/java/com/dfdx047/dragonburst/drivers/TurnipSupport.java`
   maps `Build.SOC_MODEL` → Adreno → Turnip generation → `STABLE` / `EXPERIMENTAL` / `UNSUPPORTED`,
   with the community builds for each, following the table in [section 1.2](#12-soc-table). The
   launcher shows it in the **Drivers** tab.
3. **Automatic environment with an alternative driver.**
   - `TU_DEBUG=sysmem` on the A830 (SM8750) and on the A710/A720/A722 (SM6450, SM6475, SM7435,
     SM7550, SM7750).
   - `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` on Samsung devices with the A740.
   - The single 512 MB storage buffer and BC decompression are manual options only: Turnip reports
     128 MB on every generation ([section 4.1](#41-maxstoragebufferrange)), and the colour problem
     on the RP5 was the one fixed in item 1, not these.
4. **Boot-loop guard.** If the game dies within 30 s of starting with an alternative driver, the next
   start uses the system driver, and the Drivers tab says so until the user picks a driver again.
5. **Startup log line.** At each start logcat gets one line (tag `dbz3`):
   ```
   GPU: SoC <SOC_MODEL> Adreno <n> (<gen>) Turnip <level> [TU_DEBUG=…] kgsl=<true|false> driver=<file.so|sistema>
   ```
   It says which chip was detected, the table's level, the automatic `TU_DEBUG`, whether
   `/dev/kgsl-3d0` exists and which driver was loaded. See [DIAGNOSTICS.md](DIAGNOSTICS.md#24-startup-and-hang-diagnostics).
6. **Pipeline cache per driver (patch 0076).** The driver's pipeline cache is one file per driver,
   `vulkan_driver_pipelines_<driverID>_<version>.bin`, so the system driver and each Turnip build
   keep separate caches.

## 8. Turnip bisect mode (2026-10-17)

Turnip 25.3 (R11) and 26.3 (R6) both show the same bug on the RP5 (Adreno 650): olive background,
fighters drawn with normal-like colors; with "resolve without memory" off, game textures come out
striped (wrong tiling). It does not depend on the Dragon Burst optimizations. The launcher's Drivers
tab has a **Turnip bisect** switch: each game start with an alternative driver applies one step of
`TurnipSupport.BISECT` (0 baseline, 1 no dynamic rendering / stencil export, 2–4 ir3 nopreamble /
nouboopt / nofp16, 5 sysmem, 6 noubwc + nolrz, 7 BC decompression, 8 single 512 MB storage buffer,
9 no robustBufferAccess / VK_EXT_robustness2, 10 flushall + syncdraw, 11 depth float32). The step is
written to `logs/turnip_bisect.txt` and to the top of `autoteste.txt`, so each self-test zip says
which step it ran. The step whose image is right names the failing part.

## 9. Turnip on the Adreno 650 across the ports (2026-10-21)

**Found (SwordMan sweeps, 2026-10-21):** the wrong image comes from **"resolve without memory"**
(`dbz3_direct_resolve_skip_memory`). Driver options (sysmem, noubwc/nolrz, flushall, single 512 MB
buffer, ir3 options) change nothing; turning off all resolve→texture shortcuts draws; and the second
sweep narrowed it down: shortcuts on **with the guest memory also written** draw right, with or
without imageStore; skip-memory on gives garbage. So the direct texture write is right, but on Turnip
something still reads those destinations through guest memory. SwordMan 0115: on Turnip
(`driverID == MESA_TURNIP`) the memory is always written (`swordman_skip_memory_turnip` overrides).
This is very likely also the Dragon Burst RP5 bug (it wrote "without resolve without memory the
textures are striped", i.e. the opposite test was not tried with the memory written).

The same RP5 (SD865 / Adreno 650) with Turnip, in three ports:

| Port | SDK | Image on Turnip | Notes |
|---|---|---|---|
| Dragon Fury (Budokai 3) | ReXGlue v0.10.0 (`f5337cd`) + 0001–0048 | **Right** since 2026-10-14 | Wrong textures and stripes on 10-13; after the direct render targets ("new path") the user saw it working with no Turnip options |
| Dragon Burst (Burst Limit) | iExplosiveRage fork (`465f9ef`) + 0000–0098 | Wrong in every self-test state | Olive background, fighters in normal-buffer colors; without "resolve without memory" the textures come out striped. Not the version (Mesa 25.3 and 26.3), not 0077 |
| Project SwordMan (MGR) | same fork + 0000–0112 | Wrong (whole screen repeated sideways, interlaced lines), then `VK_ERROR_DEVICE_LOST` in the self-test | Mesa 27.0 R1 (`driverID` MesaTurnip, `maxStorageBufferRange` 128 MB) |

So the defect follows the **SDK fork**, not the game. Between `f5337cd` and `465f9ef` the fork has 15
graphics commits (texture replacement, field-of-view projection/interpolator scaling, render below
720p, scene roll/HUD hiding); those are the suspects if no driver option fixes it.

Tool for the next round: **automatic Turnip sweep** (SwordMan, Drivers tab). The game starts by itself
once per step, runs ~35 s, saves `logs/turnip_sweep_NN.jpg` with the FPS in `logs/turnip_sweep.txt`,
returns to the launcher and starts the next step; a crash is recorded and the sweep continues; the logs
zip is exported at the end. Steps: 0–11 as in section 8 (driver side), plus 12 no render-into-texture,
13 no resolve→texture shortcuts, 14 no direct render targets, 15 plain Xenia (no port optimizations),
16 every driver option at once (sysmem, noubwc, nolrz, flushall/syncdraw, single 512 MB buffer). The
step whose photo is right names the failing part: a driver step means a Turnip workaround, a game step
means a port bug, none means the fork commits above.

Starting a new port Turnip-first (what is known so far):
1. Log the driver of every session in the app log and refuse to trust a test zip without it.
2. Never switch to the system driver by itself (section 0).
3. Check the image on Turnip on an Adreno 6xx before any optimization; keep the sweep in the launcher.
4. `maxStorageBufferRange` is 128 MB on Turnip: the 512 MB guest memory is split into bindings.
5. 8888 textures without `MUTABLE_FORMAT` on Turnip (Dragon Burst 0077); render-into-texture off there.

## 10. Driver fixes from XenDroid (2026-10-21)

[XenDroid](https://github.com/rfandango/XenDroid) is the most mature Xbox 360 emulator on Android
(Xenia Edge with an ARM64 JIT). Its Vulkan instance code and `GAME_COMPAT.md` record fixes for the
exact symptoms the ports show on Turnip. Unverified on our ports until the autotest says so
(SwordMan round 10).

| Fix | Where in XenDroid | Symptom it addresses |
|---|---|---|
| `TU_DEBUG=push_consts_per_stage`, applied automatically when `/sys/class/kgsl/kgsl-3d0/gpu_model` says Adreno 6xx | `vulkan_instance.cc` | Turnip's shared-constant push delivery is broken on a6xx (the "a650 4-squares" race, proven with WFI): shaders read wrong constants or zeros. SwordMan on the RP5: black, flat green or flat grey frames, mosaic textures, invisible logos, blue/green menu. |
| `depth_float24_convert_in_pixel_shader = true` | `GAME_COMPAT.md`, device notes | The float24/float32 host-depth transfer path faults the GPU on kgsl (`VK_ERROR_DEVICE_LOST`, "gpu fault threshold exceeded"). Listed for the Retroid Pocket 5 / Adreno 650 and the Adreno 830. |
| `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` on One UI (Samsung) and HyperOS/MIUI (Xiaomi), detected by the `ro.build.version.oneui` / `ro.mi.os.*` / `ro.miui.*` properties | `vulkan_instance.cc` | Those framebuffer stacks need the hint for Turnip to sample rendered images correctly. |
| `vulkan_dynamic_constant_buffers = false` on the Qualcomm proprietary driver | `vulkan_command_processor.cc` | The blob (a650/a740/a830) reads zeros through dynamic-offset uniform descriptors. Turnip handles them. |
| `turnip_debug = "sysmem"` was the default until 2026-07 | `vulkan_instance.cc` | Masks GMEM artifacts and some hangs, at a large cost; they moved the fixes into the command stream and dropped it. Use it as a diagnostic only. |
| `vulkan_mid_frame_submission_draws` | `GAME_COMPAT.md` | Submitting every N draws avoids GPU idle bubbles on kgsl for heavy frames (1300 on an Adreno 830). Performance, not correctness. |

Notes:

- XenDroid officially targets Adreno 740 and newer, but its a6xx fixes come from a Retroid Pocket 5
  (`docs/gw-gpu-bottleneck-investigation.md`).
- The memory split: Turnip reports `maxStorageBufferRange` = 128 MB, so the guest memory uses the
  4-binding path. XenDroid exposes `vulkan_clamp_storage_buffer_range` to force that path on other
  drivers for debugging. Dragon Fury's single 512 MB buffer (patch 0025) is the opposite override.
- In the SwordMan app, the a6xx `TU_DEBUG` and the UBWC hint go in
  `TurnipSupport.applyAutoEnv`. A `TU_DEBUG` given in `cvars.txt` replaces them.
