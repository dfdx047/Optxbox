# Porting Guide: Xbox 360 Recompiled Games to Android

**English** · [Português (Brasil)](../pt-BR/GUIA_DE_PORT.md)

This guide describes how to port a statically recompiled Xbox 360 game (ReXGlue SDK, with the
Xenia-derived Vulkan GPU backend) to Android, from an empty project to a native renderer. It is
based on two ports built with this method, **Dragon Fury** (Dragon Ball Z Budokai 3 HD, "DBZ3")
and **Dragon Burst** (Dragon Ball Z: Burst Limit, "BL"), and on the study of three other Android
ports. Every number in it comes from logs recorded on real devices; anything not yet tested on a
device is marked as such.

## Contents

1. [Summary](#1-summary)
2. [Reference ports](#2-reference-ports)
3. [Why GPU emulation is expensive on phones](#3-why-gpu-emulation-is-expensive-on-phones)
4. [Choosing a render path](#4-choosing-a-render-path)
5. [Phase 0: project setup](#5-phase-0-project-setup)
6. [Phase 1: base port](#6-phase-1-base-port)
7. [Phase 2: first image](#7-phase-2-first-image)
8. [Phase 3: debugging wrong or black images](#8-phase-3-debugging-wrong-or-black-images)
9. [Phase 4: measuring](#9-phase-4-measuring)
10. [Phase 5: optimizing the emulated path](#10-phase-5-optimizing-the-emulated-path)
11. [Phase 6: native renderer](#11-phase-6-native-renderer)
12. [Device classes](#12-device-classes)
13. [Fixed rule for every port](#13-fixed-rule-for-every-port)
14. [Checklist for a new port](#14-checklist-for-a-new-port)
15. [References](#15-references)

Related documents: [NATIVE_RENDERER.md](NATIVE_RENDERER.md) (native renderer method, step by
step), [DIAGNOSTICS.md](DIAGNOSTICS.md) (logs and diagnostics every port must have),
[TOOL.md](TOOL.md) (using OptXbox), [PATTERNS.md](PATTERNS.md) (catalog of known GPU patterns).

---

## 1. Summary

1. The CPU is not the problem. PowerPC code recompiled to ARM64 runs well even on mid-range SoCs.
2. The GPU is the problem. Emulating the Xbox 360 GPU (Xenos) at the register and EDRAM level, as
   Xenia does, costs much more GPU time than the game itself needs, and older Android drivers
   (Qualcomm on Adreno 6xx, Mali) penalize exactly what that emulation does.
3. On tile-based GPUs (Adreno, Mali) the dominant cost turned out to be the **number of render
   passes**, not shader arithmetic: each pass end writes and reloads the 1280x720 color and depth.
4. The emulated path can be pushed far with targeted patches (DBZ3: 60 fps on a Snapdragon 865),
   but not far enough for Mali-class GPUs (DBZ3: 22–24 fps on a Mali-G57).
5. The ports that run on weak hardware **do not emulate the GPU**: they intercept the game above
   it (XDK D3D library functions, or engine functions) and draw with their own Vulkan renderer.
   The XDK D3D library is the same in every Xbox 360 game (only version and addresses change), so
   the D3D level is the reusable investment.
6. Measure before optimizing: frame captures, GPU time per draw and per pass, disassembled game
   shaders. Without them there is no way to know what to optimize.

---

## 2. Reference ports

| | Unleashed Android | Skate3-Mobile | RB2-Android | Dragon Fury (DBZ3) | Dragon Burst (BL) |
|---|---|---|---|---|---|
| Base | UnleashedRecomp (XenonRecomp) | ReXGlue (own fork) | ReXGlue SDK v0.10 | ReXGlue SDK v0.10 | BL Recompiled, ReXGlue fork based on v0.10 |
| Render | Native, D3D level | Native, engine + D3D level | Emulated (Xenia) + 37 patches | Emulated (Xenia) + patches 0001–0048 | Emulated + patches 0000–0072, native pass replacement steps 1–4 |
| Shaders | Game ucode → HLSL offline (XenosRecomp) → embedded SPIR-V | Hand-written HLSL (4.1k lines), SPIR-V offline | Xenia runtime translation | Xenia runtime translation, specialized (0035) | Xenia runtime translation, specialized |
| Resolves | Texture points to the surface (no copy) | None (own render targets) | Fused resolve in compute | Direct write into the texture image (0038) | Direct write, deduplication, render into texture (step 4) |
| Minimum target | Adreno 7xx with Turnip; Mali Valhall with Vulkan 1.3 | SD695 / Adreno 619, Mali-G57 | Adreno 7xx/8xx with Turnip | Adreno 650 (system driver), Mali-G57 | Adreno 650 (system driver), Mali-G57 |
| Game-specific render code | ~8.5k lines (`gpu/video.cpp`) | ~35k lines + 4.1k HLSL | none (all in the SDK) | none (all in SDK patches) | none (all in SDK patches) |

### 2.1 Unleashed Recompiled Android (SansNope)

- **Drawing:** `UnleashedRecomp/gpu/video.cpp` replaces 42 functions of the game's D3D library with
  `GUEST_FUNCTION_HOOK(sub_XXXXXXXX, Function)`: `CreateDevice`, `CreateTexture`,
  `LockTextureRect`/`UnlockTextureRect`, `CreateVertexBuffer`/`Lock`/`Unlock`, `CreateIndexBuffer`,
  `CreateSurface`, `SetRenderTarget`, `SetDepthStencilSurface`, `Clear`, `SetViewport`,
  `SetScissorRect`, `SetTexture`, `SetStreamSource`, `SetIndices`, `SetVertexDeclaration`,
  `CreateVertexShader`/`SetVertexShader`, `CreatePixelShader`/`SetPixelShader`, `DrawPrimitive`,
  `DrawIndexedPrimitive`, `DrawPrimitiveUP`, `StretchRect` (the resolve), `Present`,
  `GetBackBuffer`, `D3DXFillTexture`, and others. The game never writes PM4 commands: each D3D call
  becomes a command in a queue (`g_renderQueue`) consumed by a render thread that talks to
  Vulkan/D3D12 through the "plume" RHI.
- **Shaders:** each Xenos ucode shader is converted to HLSL on the PC at build time
  (`tools/XenosRecomp`), compiled with DXC to SPIR-V and DXIL, compressed with zstd and embedded in
  the executable. At run time shaders are looked up by hash; nothing is translated. The XenosRecomp
  README warns that other games will need adjustments (shader container, dynamic register indexing).
- **Resolves (`StretchRect`):** no copy. The destination texture refers to the source surface
  (`texture->sourceSurface = surface`); a real resolve happens only with MSAA.
- **Textures:** created on the host in `CreateTexture`; data arrives in `UnlockTextureRect` or
  straight from the game's DDS files. Without BC support on the GPU (Adreno with Turnip, Mali),
  transcoding on the CPU.
- **Android:** RGBA swapchain (the Android WSI does not expose BGRA), swapchain recreated when the
  `ANativeWindow` changes, `ANativeWindow_setFrameRate` above 60 Hz, no MSAA by default, 50%
  resolution by default. Turnip drivers per Adreno generation (`TU_DEBUG=sysmem,nobin` on the
  8 Elite: ~12 ms of GPU against ~26 ms on the Qualcomm driver). Mali: Valhall with Vulkan 1.3 only.
- **Lesson:** the cleanest and most reusable method. The 42 functions exist in every Xbox 360 game
  (same XDK library); the address and some version details change.

### 2.2 Skate3-Mobile (Buku313, renderer by mchughalex)

- **Drawing:** hooks at three levels (`src/skate3_native_render.cpp`, `skate3_native_scene*.cpp`,
  ~35k lines): game **engine** functions (RenderMesh, scene draw list, texture registration,
  matrices and bone palettes), reading the game's structs by hand-found offsets; **D3D** functions
  (`SetPending_AluConstants`, `SetPending_RenderStates`, `SetIndices`, `SetStreamSource`,
  `DrawIndexedVertices`, `DrawVertices`, `Set*Shader`, `SetViewport`, `Swap`); and **logic**
  functions ("LivingWorld" manager, spin-waits) to save CPU.
- The hook overrides the recompiled function:
  `extern "C" REX_FUNC(sub_XXXXXXXX) { ...; __imp__sub_XXXXXXXX(ctx, base); ... }`.
- **Hand-written shaders** (`src/native/shaders/*.hlsl`), several transcribed from the game's ucode
  and compared pixel by pixel with a ucode interpreter; SPIR-V generated offline (DXC, Vulkan 1.1).
  Material constants read from the game's constant banks every frame.
- **Textures:** untile and endian swap on the CPU from the fetch constants, on worker threads, with
  an LRU cache and a RAM budget. DXT1/3/5 decompressed on the CPU to RGBA8 (or RGB565) where the GPU
  has no BC (Mali). Top mips dropped on devices with less than 4 GB.
- **Emulated path:** still present, but with `native_render_suppress_emulated_draws` the command
  processor ignores draws and resolves; it remains only for lightmaps, render-to-texture menus and
  videos.
- **Android:** thread placement by cluster (CP, render and audio on fast cores; XMA, files and
  loading on slow cores), ThinLTO, at most 4 descriptor sets (Adreno 619/650), asynchronous
  pipeline compilation, "Performance" preset for Mali (512x288, no shadows/SSAO/HDR, half draw
  distance).
- **Reverse engineering tools:** function entry trace (`skate3_guest_trace.cpp`), capture of all
  draws with constant banks and memory snapshots (`skate3_native_diagnostics.cpp`), ucode
  disassembler, native/emulated toggle (F5).
- **Lesson:** reaches the weakest hardware, but it is reverse engineering of one game's engine;
  nothing beyond the infrastructure is reusable for another game.

### 2.3 RB2-Android (moddedrounds, from the THP8 port)

- **Emulated path only** (Xenia), with 37 patches to ReXGlue SDK v0.10. Runs at ~60 fps on a
  Snapdragon 8 Gen 2 (Adreno 740, Turnip) with ~12 ms of GPU; the Qualcomm driver shows artifacts.
- Most effective patches (see `patches/rexglue-sdk-android/` in that repository):
  - **0002** the presenter recompiled the final pipeline every frame (84% of the UI thread);
  - **0009** the shader/pipeline storage was never read on Android (`fopen("a+")` starts at the end
    of the file in the Android libc);
  - **0003/0007/0010/0020** uploads and texture loads moved before the pass (fewer broken passes);
  - **0018** `gpu_implicit_texture_lod` and `gpu_static_texture_signs` (the problem DBZ3 patch 0035
    solves with specialization constants instead of translation variants);
  - **0021/0022** fused resolve (a compute shader reads the render target and writes guest memory);
  - **0013/0028/0032** volatile pages (compare against a copy instead of protecting memory:
    `mprotect` reached 36% of the CP thread);
  - **0026/0029** command processor CPU costs (texture map, splice, scratch);
  - **0012** `vkWaitForFences(0)` becomes an endless wait on Turnip/kgsl: completion queries;
  - **0033** guest vblank synchronized with the display vsync (Choreographer);
  - **0035** 5.1 audio folded to stereo.
- Game hooks: resolution only (1280x720 render targets scaled) and the game's vsync replaced by a
  sleep. Thread affinity and ADPF (`APerformanceHint`) in the app.
- **Lesson:** the most that the emulated path gives. Enough on Adreno 7xx/8xx with Turnip, not
  enough for Adreno 6xx with the Qualcomm driver or for Mali.

### 2.4 Dragon Fury (DBZ3): measured results

- Retroid Pocket 5 (Snapdragon 865, Adreno 650), system driver, fight at 1280x720:
  - at first ~39–44 ms of GPU per frame (drawing, transfers, resolves, textures);
  - after patches 0028–0046 on the emulated path: **59.9 fps**, GPU ~14.5 ms (drawing ~7.4 ms in
    ~22 passes, resolve ~6.5 ms).
- Anbernic RG Cube (Unisoc T770, Mali-G57), system driver: from 12–14 fps (GPU 70–83 ms) to
  **22–24 fps** in a fight (GPU 42–44 ms: drawing ~22.7, resolve 12–14, transfer ~2.1).
- Turnip on the Adreno 650: correct geometry only with guest memory in a single 512 MB storage
  buffer (out of specification); textures always wrong. Abandoned.
- Burst Limit, 2026-10-16 22:22, RP5 with Turnip v26.3.0-R6: the same symptom (game textures wrong,
  geometry right) in every self-test state. What runs only on 6xx Turnip: guest memory split into 4
  storage buffers (128 MB) and native BC textures. Dragon Burst now applies, with an alternative
  driver, the single 512 MB buffer and, on Adreno 6xx, BC decompression on its own. The driver's
  pipeline cache is now one file per driver.
- The game's frame: ~400 draws and ~30 shaders; bloom chain 1280 → 320x184 → 160x96 → 80x48;
  fighter silhouettes at 512x512; 15–21 resolves per frame. The whole game uses ~33 shaders.
- The most expensive draws are full-screen passes (depth-dependent blur, FXAA), because every
  texture read translated by Xenia carries per-pixel branches (texture sign, gamma, signed
  sampling) and explicit gradients. Patch 0035 specializes this (1329 → 450 instructions in the
  blur shader).
- On tile-based GPUs the dominant cost was the **number of passes**: each pass end stores and
  reloads 1280x720 color and depth (~0.5 ms on the G57).

### 2.5 Dragon Burst (BL): measured results

Built on the Dragon Fury infrastructure: the 49 Dragon Fury patches were redone on the BL SDK,
then BL-specific patches 0049–0072 were added.

| Configuration (RP5, fight, effects on) | fps | GPU ms | drawing | transfer | resolve | textures |
|---|---:|---:|---|---|---:|---:|
| Dragon Fury optimizations off | 12–16 | 60–80 | 32–49 ms / 25–31 passes | 5–9 ms | 12–15 ms | 8–12 ms |
| Dragon Fury optimizations on | 41–57 | 17–23 | 7–11 ms / 21–28 passes | 0 | 8.5–10.5 ms | 0.5 ms |

- The Dragon Fury optimizations carried over to a second game (RP5 25 → 48 fps in a fight in the
  first round of tests).
- On the RG Cube (Mali-G57) with the optimizations: 13–17 fps with effects, 17–19 without. The
  native renderer steps then took it to 21.7 fps (step 2) and a 43.6 ms / 22.4 fps reference in
  the self-test of 2026-10-16 (see [NATIVE_RENDERER.md](NATIVE_RENDERER.md#8-self-test-results-2026-10-16)).

---

## 3. Why GPU emulation is expensive on phones

Xenia emulates Xenos at the hardware level. On a PC there is GPU to spare; on a phone each of these
costs:

1. **EDRAM and resolves.** Xenos draws into 10 MB of EDRAM and copies ("resolves") to main memory.
   Xenia keeps render targets in host images and, on each resolve, dumps the render target to a
   buffer, converts it to the Xbox tiled layout in guest memory, and the texture cache then does
   the reverse (untile) so the game can read it. That is 2 to 3 compute passes per resolve at
   1280x720, 15–21 times per frame.
2. **Ownership transfers.** When two render targets share the same EDRAM range (games reuse
   addresses), Xenia copies the contents from one to the other.
3. **Broken passes.** On tile-based GPUs (Adreno, Mali) each pass end writes the tile to memory and
   the next pass loads it again. Uploads, barriers and copies in the middle of the frame break
   passes. In 1280x720 with RGBA8 + D24S8 that is ~7.4 MB in each direction.
4. **Generic translated shaders.** Each shader is translated without knowing the texture formats,
   the render target format or which constants will be used: every texture read carries a
   per-component `switch`, two samples, piecewise gamma and explicit gradients; guest memory is
   read through storage buffers with endian swaps per vertex; the Xenos rule 0 × ∞ = 0 costs 3–4
   instructions per multiplication.
5. **Drivers.** The Qualcomm driver for Adreno 6xx (Vulkan 1.1) compiles large shaders poorly, has
   no `scalarBlockLayout` (ReXGlue had constants outside std140) and has bugs with the Xenia path.
   Turnip fixes this on 7xx/8xx but not on the 650 in DBZ3. Mali has no BC textures and lacks
   features Xenia requires (see [section 12](#12-device-classes)).

A native renderer removes 1, 2 and 3 (render targets belong to the host; resolves become "this
texture is that image") and 4 (shaders translated for one concrete case or written by hand), and
asks much less of the driver.

---

## 4. Choosing a render path

```
Does the game run on ReXGlue/Xenia on a PC?
 └─ yes → measure on the weakest target device (Phase 4)
           ├─ GPU per frame ≤ 70% of the budget (≤ 11 ms at 60 fps) with the existing patches
           │    → stay on the emulated path; apply Phase 5
           └─ above that, or Mali / Adreno 6xx with the system driver as targets
                → replace passes natively (NATIVE_RENDERER.md), then a D3D-level renderer
                   ├─ covers everything → done
                   └─ parts of the game use GPU tricks the D3D level does not see
                      (memexport, direct EDRAM reads, hand-written PM4)
                        → those cases stay on the emulated path, or engine hooks (Skate 3 style)
```

Rule of thumb: **if the targets include Mali or Adreno 6xx without Turnip, plan the native
renderer early.** DBZ3 needed patches 0028–0046 to reach 60 fps on the Snapdragon 865 on the
emulated path, and the Mali-G57 stayed at 22–24 fps; Skate 3, with a native renderer, runs on an
SD695.

---

## 5. Phase 0: project setup

The goal of this phase is a reproducible build: the same commits and the same patches always give
the same APK. The layout below is the one used by Dragon Burst and Dragon Fury.

### 5.1 Repository layout

| Path | Contents |
|---|---|
| `tools/versions.env` | Pinned commits of the upstream recompilation project and of its SDK, plus the SHA-1 of the expected `default.xex` |
| `tools/setup-external.sh` | Clones the upstream project at the pinned commit with the submodules used |
| `patches/NNNN-*.patch` | SDK patches, applied in order to `external/<game>/thirdparty/rexglue-sdk` |
| `patches/game/NNNN-*.patch` | Game patches, applied to `external/<game>` |
| `tools/apply-patches.sh` | Applies both sets; can be run again (applied patches are marked) |
| `tools/codegen.sh` | Runs the ReXGlue codegen on the user's `.iso` or `default.xex`; writes `generated/` |
| `app/` | Android app: launcher, game activity, JNI, native build (`libmain.so`) |

The generated code and the game files never go into git.

### 5.2 Build steps

1. Install the toolchain. Dragon Burst uses Android Studio or the command-line SDK with
   **NDK 28.2.13676358**, JDK 17, clang 20+, cmake 3.25+, ninja, and the Linux development packages
   the SDK codegen tool needs (x11-xcb and wayland-client, through pkg-config).
2. Fetch the upstream project and apply the patches:

   ```bash
   bash tools/setup-external.sh
   bash tools/apply-patches.sh
   ```

3. Generate the recompiled code from your own copy of the game:

   ```bash
   bash tools/codegen.sh ~/Games/Game.iso
   ```

4. Build and install:

   ```bash
   ./gradlew assembleRelease
   bash tools/install.sh
   ```

   `-Pdf.uiOnly=true` builds only the launcher (fast, without the game).

### 5.3 Rules for patches

- **Never edit a published patch.** `apply-patches.sh` marks a patch as applied, so a new version of
  an already applied patch is silently skipped on machines that applied the old one. A fix always
  goes into a new patch (in Dragon Burst, the first fix to 0066 was lost this way and had to be
  shipped as 0067).
- To move to a new upstream version: change the commits in `tools/versions.env`, run
  `setup-external.sh` and `apply-patches.sh` on a clean clone, redo the patches that no longer apply
  (cherry-pick the patch commits onto the new upstream in a working SDK repository and export them
  again with `git diff --full-index -M c~1 c`, one file per commit), run `codegen.sh` again, build
  and run a test round.
- Keep the log prefix (`dbz3: `) and the `dbz3_*` cvar names when reusing the patches in another
  game: they are the contract read by OptXbox. Dragon Burst kept them on purpose.

### 5.4 Runtime configuration without rebuilding

- `cvars.txt` in the app folder (`name = value`, `#` comments) becomes `REX_NAME` variables: runtime
  options can be tested without a new build. `env:NAME = value` sets driver variables
  (for example `env:TU_DEBUG = sysmem`).
- Alternative Vulkan driver (Turnip): the `.so` placed in the app's driver folder is loaded with
  libadrenotools; removing it returns to the system driver. Supported Snapdragons, builds, env
  variables and limits: [TURNIP.md](TURNIP.md).

---

## 6. Phase 1: base port

Checklist of things that broke in at least one of the ports and have a known fix:

- **Compilation:** `-march=armv8.2-a` everywhere (game and SDK): inline LSE atomics instead of
  `__aarch64_cas*` calls. `-ffp-contract=off` in recompiled code (clang fuses `a*b+c` and changes
  results relative to PowerPC). ThinLTO in Release (Skate 3). Avoid extensions such as CRC without
  confirming the SoC (SIGILL on older devices).
- **Android libc:** `fopen("a+")` starts reading at the **end** of the file. Seek to 0 before reading
  shader/pipeline caches, or everything is recompiled at every start.
- **Swapchain:** the Android WSI exposes only RGBA formats; Xenia and Unleashed assumed BGRA.
  Recreate the swapchain when the `ANativeWindow` changes (coming back from the background otherwise
  gives a black screen with audio). `ANativeWindow_setFrameRate` for 90/120 Hz displays.
- **Window size:** the game window must be full screen on Android. In DBZ3 the game created it with
  `fullscreen=false` (for the PC launcher), giving a 1920x918 surface on a 1920x1080 screen (0048).
- **Presenter:** store the swapchain format (otherwise the final pipeline is recompiled every frame).
- **Shader constants in std140:** without `scalarBlockLayout` (Qualcomm driver, Vulkan 1.1), any
  constant struct outside std140 gives wrong colors or signs, or crashes the driver compiler
  (DBZ3 patch 0026).
- **Storage buffers:** a `maxStorageBufferRange` of 128 MB splits guest memory into 4 buffers and
  adds a `switch` to every access; on Adreno 8xx it is a single buffer.
- **Fence waits:** Turnip/kgsl can turn `vkWaitForFences(0)` into an endless wait and return
  `VK_TIMEOUT` on an infinite wait: retry instead of reusing buffers.
- **Required features:** Mali-G57 lacks `vertexPipelineStoresAndAtomics` and `fillModeNonSolid`;
  the emulated path does not even start until they are made optional (DBZ3 patches 0036/0037).
- **Guest synchronization:** the POSIX runtime must reproduce NT event semantics exactly. In
  Dragon Burst, `PulseEvent` lost the signal when the thread was between releasing the mutex and
  waiting (0054), and an auto-reset event used in both directions of a main thread ↔ worker
  handshake let the main thread steal its own signal (0057). Both hung the game at start with a
  black screen. Each fix came with a stress test of the exact pattern.
- **Threads:** CP, render and the game's main thread on fast cores, XMA and file threads on slow
  cores; ADPF (`APerformanceHint`) with the frame duration; no spin-waits occupying a core.
- **Audio:** 5.1 folded to stereo (in DBZ3 the voices are in the center channel); audio clock
  isolated from Android output stalls.
- **Lifecycle:** pause the guest threads in the background; 16 KB pages (Android 15+).
- **Launcher:** game import with version check, drivers (adrenotools), touch controls, logs that can
  be exported without adb, frame capture from the in-game menu.

---

## 7. Phase 2: first image

1. Add the instrumentation before the first device test. The minimum set is listed in
   [DIAGNOSTICS.md](DIAGNOSTICS.md#1-required-diagnostics): perf line every 5 s, pass ends by cause,
   two-frame capture, GPU time per draw, Export logs. Without it, the first test produces no usable
   data.
2. Run the game on the weakest target device first. Dragon Burst and Dragon Fury use a Retroid
   Pocket 5 (Snapdragon 865 / Adreno 650) and an Anbernic RG Cube (Unisoc T770 / Mali-G57).
3. Play a fixed scene (a menu and the heaviest scene, for example one fight), take one capture in
   each, and export the logs.
4. Summarize the round with `optxbox report` (see [TOOL.md](TOOL.md#4-a-test-round)) and write the
   result in the port's status document, with the zip timestamp, device and configuration.
5. If the screen is black or wrong, go to Phase 3 before measuring anything. Performance numbers
   from a wrong image are not comparable.

In Dragon Burst, round 1 already showed the shape of the work ahead: the game started on both
devices, the menus were correct, and every fight was black.

| Zip | Device | GPU optimizations | Fight fps | Fight GPU ms | Pass ends/f | Menu fps |
|---|---|---|---:|---:|---:|---:|
| 19:46 | RP5 | off | 25 | 39.0 | 44 | 54 |
| 19:53 | RP5 | on | 48 | 18.5 | 31 | 58 |
| 20:07 | RG Cube | on | 14 | 70.0 | 24 | 44 |

---

## 8. Phase 3: debugging wrong or black images

Fix the image before optimizing. A native renderer built on top of a wrong image only hides the
bug. The method below is the one that found the Dragon Burst black fight in eleven test rounds.

### 8.1 No frames at all (the game hangs)

1. Check whether the game presents anything: the runtime diagnostics print `dbz3: gpu-diag` every
   2 s and `dbz3: VdSwap #n` per swap (Dragon Burst 0055).
2. At 10 s and 20 s, list the guest threads stuck in a wait, with the object and how many signals
   it received (0056). A thread waiting forever on an event that was signaled points to a
   synchronization bug in the runtime, not to the GPU.
3. Reproduce the exact pattern in a stress test on the PC, fix it, and confirm the old code fails
   and the new one passes (0054, 0057).

### 8.2 Frames are produced but the image is black or wrong

Work through these steps in order. Each one rules out a class of causes with evidence.

1. **Describe the symptom precisely.** Which screens are wrong (in BL: 2D menus correct, fights
   black), on which devices (the Mali was also black, so it was not an Adreno driver bug), and
   whether it comes and goes.
2. **A/B the port's own optimizations.** Turn all of them off (launcher or `cvars.txt`) and check the
   log confirms they are off. In BL the fight was black with everything off, so the optimizations
   were not the cause. Caution: a later round with them on was also black and briefly pointed at
   them; it was the same bug, which depended on what the game did in that session. An A/B result
   is only conclusive when the bug reproduces every time.
3. **Read back what the GPU actually drew.** In Vulkan, resolves stay in GPU memory and never reach
   guest memory, so a plain capture shows 1280x720 textures as zeros even when the GPU draws them.
   Capture with resolve readback (record 8, Dragon Burst 0058) and extract one PNG per resolve:

   ```bash
   python3 tools/dfc_textures.py capture.dfc --out out --resolves
   ```

   Each PNG comes with the percentage of non-black pixels. The first resolve that goes black is the
   pass where the image is lost. In BL the scene was correct up to the target 0DE59000 and the bloom
   composition after it was black.
4. **Rule out presentation.** Log the fetch constant of the frontbuffer at each swap (0060). In BL it
   was identical in menus and fights, so the presenter was not the problem.
5. **Rule out stale textures.** Record texture loads and invalidations (record 9, 0061) and check
   that the texture read by the failing pass is invalidated by the resolve and reloaded before use:

   ```bash
   python3 tools/dfc_textures.py capture.dfc --out out --eventos --addr 0DE59000
   ```

6. **Rule out skipped draws.** Record where each draw returns in `IssueDraw` (record 10, 0062): drawn,
   skipped by an override, hidden HUD, placeholder pipeline from asynchronous compilation, no
   vertices. Also test `async_shader_compilation = false`. In BL all 254 draws of the frame were
   drawn.
7. **Compare a good frame with a bad frame.** Find a moment where the same pass works (in BL the
   fight intro cutscene) and diff all registers, constants and fetch constants of the failing draw.
   In BL the only difference was word 4 of fetch constant 0 (LOD bias −1 in the fight, 0 in the
   cutscene), present in every failing draw.
8. **Confirm the correlation with a diagnostic switch.** A cvar that removes the suspect input
   (`dbz3_ignore_fetch_lod_bias`, 0063) should make the image appear.
9. **Compare the translator with the reference translator.** Read the SPIR-V translator code path for
   that input against the DXBC translator (used by D3D12 on the PC). In BL the SPIR-V translator
   read `exp_adjust` from bits 13:18 of fetch word 4, which belong to the LOD bias; the DXBC
   translator reads word 3. With LOD bias −1 the exponent became −16 and every sample was scaled by
   2^−16, which is black. Patch 0064 fixed it and the diagnostic switch went back to off.

Two further lessons from this case:

- Check which backend the upstream author actually used. The BL "Linux version" is the Windows
  D3D12 build under vkd3d-proton/Wine, so the SDK's Vulkan backend had never been used by the
  author, and all fork changes to shared code had been validated with D3D12 only.
- A bug can stay hidden in one game and appear in the next. Budokai 3 never sets an LOD bias, so the
  `exp_adjust` bug never showed in DBZ3; Burst Limit sets it in part of the fight, hence "black,
  then it appears".

---

## 9. Phase 4: measuring

The tools below exist in Dragon Fury and Dragon Burst and must be present in every new port. Formats
and how to read each one are in [DIAGNOSTICS.md](DIAGNOSTICS.md).

1. **Statistics per 5 s window** (`dbz3: perf ...`): fps, GPU ms per frame and per category
   (drawing, transfer, resolve, textures, swap), resolves per frame and by size, passes per frame,
   and the worst frame of the window.
2. **Pass ends by cause** (`dbz3: fins de passe N/f | ...`): upload, image barrier by destination,
   render target change. This was the diagnostic that made the difference in DBZ3.
3. **Frame capture** (two frames, `logs/capture/*.dfc`): registers, draws, resolves, shaders (ucode),
   memory read by the draws, and in Dragon Burst also resolve readback, texture events and draw
   outcomes. `optxbox timeline` prints the pass map.
4. **GPU time per draw** during a capture (DBZ3 0034): each draw in its own pass with timestamps;
   summary per pixel shader in the log and detail in `<capture>.dfc.timing.txt`. Values are
   inflated (each draw pays a pass) but comparable with each other.
5. **Ucode disassembler and translator on the PC:** build `shader.cpp`, `translator*.cpp`,
   `spirv_translator*.cpp`, `spirv_builder.cpp` and glslang's `SPIRV/` into an executable that reads
   the shaders dumped from a capture and writes the SPIR-V the device receives. Validate with
   `spirv-val` and simulate the driver with
   `spirv-opt --set-spec-const-default-value ... --freeze-spec-const -O`. Count instructions,
   samples and branches before and after each change without waiting for a device build.
6. **In-game render self-test** (Dragon Burst): freezes a fight and turns each optimization off one
   at a time, comparing screenshots and correlating with the perf lines. See
   [DIAGNOSTICS.md](DIAGNOSTICS.md#6-in-game-render-self-test).

What to look for in a capture:

- how many draws and shaders per frame, and which are full screen;
- the resolve chain (which render target goes to which texture, what size, how many times, who reads
  it);
- which shaders dominate the time and why (texture reads, ALU, control flow).

Always measure with the same scene on the same device, with the detailed log off.

---

## 10. Phase 5: optimizing the emulated path

Order by gain measured in DBZ3 (Dragon Fury patches; RB2 patch numbers in parentheses). All of them
carried over to Burst Limit.

1. **Direct render targets** (0028/0029, `dbz3_rt_direct`): each render target configuration keeps
   its own image; there are no transfers between configurations (the game restores color and depth
   itself). The largest single gain of the port.
2. **Resolve directly into the texture image** (0020/0021/0038, `dbz3_direct_resolve_texture`,
   `dbz3_direct_resolve_skip_memory`; RB2 0021/0022): an imageStore compute writes the texture; guest
   memory is skipped when nothing reads it from the CPU.
3. **Specialized shaders** (0035, `dbz3_spec_texture_signs`, `dbz3_tex_implicit_lod`; RB2 0018):
   texture signs as specialization constants and implicit LOD. Drawing 14 → 9 ms on the 865.
4. **D3D `Clear()` drawn directly at 1x** (0041/0042, `dbz3_clear_to_1x`): pattern A. Transfer
   8.7 → 0.8 ms on the Mali.
5. **Uploads before the pass** (`dbz3_hoist_uploads`; RB2 0003) **together with early transition of
   resolved textures** (0043/0044, `dbz3_resolve_early_transition`): on the Mali, pass ends fell from
   73 to ~33 per frame and drawing from 52 to 29 ms. Each one alone showed no gain: they broke the
   same passes.
6. **Useless restores with direct render targets** (0045/0046, `dbz3_skip_depth_restore`,
   `dbz3_rt_elide_restores`): patterns B and C.
7. Pipelines and shaders stored and read back (the `a+` fix), asynchronous compilation.
8. Internal resolution below 100% on weak GPUs, FSR1 or bilinear in the presenter.
9. **Frameskip** (`dbz3_frameskip = 1`): the game runs at 60 and draws 1 frame in 2. Only smooth if
   the GPU draws a frame in under 33 ms.

The XDK patterns behind items 4 and 6 (A–D) are described in [PATTERNS.md](PATTERNS.md). They are
detected by `optxbox analyze`. Pattern A was confirmed in a second game with different embedded
shaders: Burst Limit uses another XDK version, with the same `Clear()` structure (Dragon Burst
0059).

Validate every switch visually. In DBZ3, `dbz3_skip_msaa_prepass` (0040) gave a black screen, and a
restore detected only by shader hash erased the special attacks (fixed by checking vertices, 0046).
In Burst Limit on the Mali, the self-test showed that one part of the direct render targets made a
fighter disappear (see [NATIVE_RENDERER.md](NATIVE_RENDERER.md#9-lessons-learned)).

Measured limit of this path in DBZ3: Snapdragon 865 with the system driver ~14.5 ms per frame
(60 fps); Mali-G57 ~42–44 ms.

---

## 11. Phase 6: native renderer

The native renderer is built in two stages.

### 11.1 Stage 1: replace passes one at a time

Replace whole parts of the game's frame (a final copy, a full-screen quad, a resolve chain) with code
written for the device GPU, one switch per step, while the rest of the frame stays on the emulated
path. This is what Dragon Burst did in steps 1–4. The method, in order, is in
[NATIVE_RENDERER.md](NATIVE_RENDERER.md).

### 11.2 Stage 2: D3D-level renderer (the reusable method)

This is the definitive target, planned for Budokai 3 and described here so the next game can start
from it. It has not been completed in any of the two ports yet.

1. **Find the D3D functions in the executable.** Every Xbox 360 game statically links the XDK D3D
   library. The functions to find are the ~42 that Unleashed replaces (section 2.1); Skate 3 found
   the same ones in another XDK version. Ways to find them:
   - compare with an already mapped game: D3D functions have the same structure across games with
     the same XDK version (PM4 packet writes with the same opcodes, offsets into the device struct);
   - static map of the generated code: `optxbox d3dmap --generated <generated/>` (a copy of DBZ3's
     `tools/d3d_map.py`) follows constants in registers up to the stores and records PM4 type-3
     headers (DRAW_INDX, SET_CONSTANT, EVENT_WRITE, ...), type-0 register writes, kernel imports
     (VdSwap, VdInitializeRingBuffer, ...) and the call graph, and suggests the library range and
     names;
   - trace on the device: DBZ3's `tools/d3d_trace_gen.py` generates one hook per candidate (calls
     per frame and arguments); with ~400 draws per frame, the function called ~400 times per frame
     that writes DRAW_INDX is `DrawIndexedVertices`;
   - strings and asserts from the debug D3D library, when the game has them.

   The result is an `address → D3D function` table per game. It is the only executable-specific part.
2. **Structure (as in Unleashed).** Each replaced D3D function reads the guest arguments and queues a
   command; a render thread consumes the queue and talks to Vulkan; the emulated path is off for
   those calls (the game no longer generates PM4 for them).
3. **Resources.**
   - Textures: created on the host in `CreateTexture`; data copied at `Unlock` (untile and endian
     swap on the CPU, once, cached). Native BC when the GPU has it; otherwise decompress on the CPU
     (RGBA8, or RGB565 for opaque DXT1) or transcode to ETC2/ASTC. Drop top mips on low-RAM devices.
   - Vertex and index buffers: created on the host; at `Unlock`, copy and swap endian (or decode
     Xenos formats to host formats). Native vertex fetch, not storage buffer reads.
   - Render targets and resolves: host surfaces at their real size. `StretchRect`/resolve means the
     destination texture becomes the render target image (no copy); copy only if the game draws into
     the render target again while the texture is still read, or with MSAA.
   - Constants: the device constant banks (VS 256 float4, PS 224 float4) in one uniform buffer per
     draw; the dirty ranges the D3D library already keeps tell what changed.
4. **Shaders**, in order of preference:
   1. offline translation (XenosRecomp in Unleashed): extract all shaders (from the game files or
      from captures), convert to HLSL/GLSL on the PC, compile to SPIR-V and embed. The shader
      container reader must be adapted to the game. Games use few shaders (DBZ3: ~33), so the
      heaviest can be reviewed by hand;
   2. runtime translation with the Xenia translator, but specialized: texture formats, render target
      and 0 × ∞ rules known per pipeline (specialization constants or variants), implicit LOD, native
      vertex fetch.

   The most expensive shaders (full-screen post-processing) can be replaced by hand-written versions
   identified by the ucode hash.
5. **What stays on the emulated path:** only what the D3D level does not cover (direct PM4 writes by
   the game, memexport, EDRAM reads without a resolve). Detect them in the capture: PM4 that did not
   come from a replaced D3D function is one of these cases.
6. **Driver baseline:** Vulkan 1.1 without special extensions (Mali, Adreno 6xx with the Qualcomm
   driver; Turnip optional). Dynamic rendering and synchronization2 where available (Mali-G57 has
   Vulkan 1.3); classic render passes on the Snapdragon 865 Qualcomm driver (Vulkan 1.1).

---

## 12. Device classes

### 12.1 Adreno 6xx with the Qualcomm system driver (for example Snapdragon 865 / Adreno 650)

- Vulkan 1.1, no `scalarBlockLayout` (strict std140), at most 4 descriptor sets, compiles large
  shaders poorly, **no dynamic rendering**.
- Turnip did not work on the 650 for DBZ3 (wrong textures). Since 2026-10-20 that is a bug to fix:
  on Adreno the optimizations target Turnip, with this driver kept as an option ([TURNIP.md, section 0](TURNIP.md#0-policy-optimize-for-turnip-on-adreno)).
- The dominant cost was the resolves and the pass breaks they force (~8 ms of "resolve" in ~20
  resolves per frame). With `dbz3_resolve_debug = 1` (resolves doing no work at all) the resolve
  category stayed at ~9 ms: the cost is the pass break, not the compute.
- DBZ3: ~37 fps → 60 fps.

### 12.2 Adreno 7xx/8xx

- Recent Turnip usually works (RB2-Android: ~12 ms of GPU on the 8 Gen 2 with the emulated path
  only; Unleashed: `TU_DEBUG=sysmem,nobin` on the 8 Elite). Measure with both drivers.
- Drivers used by the reference ports: K11MCH1 v26.0.0-rc08 on 6xx/7xx (RB2), StevenMXZ Gen8 on
  8xx. The Qualcomm system driver as fallback. Per-Snapdragon table and automatic settings:
  [TURNIP.md](TURNIP.md#7-what-dragon-burst-does-2026-10-16).

### 12.3 Mali Valhall (for example Mali-G57)

- System driver (r40p0 on the RG Cube), Vulkan 1.3: dynamic rendering, synchronization2, extended
  dynamic state 1/2, scalarBlockLayout, descriptor indexing, timeline semaphores, float16.
- **Missing:** `vertexPipelineStoresAndAtomics` (required by Xenia), `textureCompressionBC` (DXT
  textures must be decompressed on the CPU or transcoded), `dualSrcBlend`, `logicOp`,
  `fillModeNonSolid`, `depthBounds`, `shaderClipDistance`.
- Has D24S8, 4x MSAA, `VK_EXT_multisampled_render_to_single_sampled`, `index_type_uint8`,
  `primitive_topology_list_restart`, 16x anisotropy. Limits: 64 KB uniform buffer, 256 MB storage
  buffer, 7 descriptor sets, 256 B push constants.
- Translated shaders weigh much more, and **each pass end with the screen touched costs ~0.5 ms**
  (load and store of 1280x720 color and depth). This is where cutting passes pays the most.
- Textures did not weigh in DBZ3 (small DXT textures are decompressed once to RGBA8); ASTC or a BC
  transcoder would not change GPU time there.
- DBZ3: 13 → 22–24 fps.

### 12.4 Mali Bifrost

Does not meet the requirements.

### 12.5 Default options by class

No MSAA, 4x anisotropic, resolution by device class, FSR1 or bilinear in the presenter. Mali and
Adreno 6xx: internal resolution 50–60%, no extra shadows/AO/HDR, reduced draw distance (Skate 3:
512x288 is enough for the G57).

---

## 13. Fixed rule for every port

Every port with a native renderer must ship, in the launcher:

1. **Graphics options by GPU weight**, in the style of Skate3-Mobile. Each option corresponds to a
   pass or effect measured in the capture (OptXbox time per draw), and the interface shows the
   approximate cost (light / medium / heavy) instead of technical names. Presets by device class
   (Mali and Adreno 6xx = "Performance", Adreno 7xx+ = "Quality") only turn those options on or
   off. Examples: internal resolution, shadows, post-processing (bloom, DOF, motion blur, filter),
   auras and particles, draw distance, anisotropic filtering.
2. **120 FPS mode** (or the display maximum), even if the original game does not have it: unlock the
   game's frame limit (vblank / swap interval) and fix everything that depends on a fixed time per
   frame (physics, animations, timers, per-tick logic). Without the timing fix the game runs fast,
   so the mode is enabled only once the logic is validated.
   Ship it as two options, shown only on 110 Hz+ screens ([FRAME_RATE.md](FRAME_RATE.md), Dragon
   Burst patch 0092): **120 (native)**, the game itself at 120 (experimental until the timing is
   validated with a stopwatch), and **120 (interpolated)**, the game at 60 with a frame generated
   between each two by the Vulkan presenter (game-agnostic: motion search on the guest output, HUD
   kept from unchanged pixels, scene cuts and occlusions fall back; about 1-3 ms of GPU and one
   display frame of latency). The Android activity must request the display mode that matches the
   output rate (by mode id plus `Surface.setFrameRate`), never a fixed 60 Hz, and report the real
   rate to the runtime; the perf line shows `game_fps` and `presented_fps` side by side.
3. **Widescreen / ultrawide** when viable. It requires changing the camera and the HUD in the game
   engine, so it is per game and only when the cost is worth it. Scaling it to many games would need
   a tool that finds the projection matrix and the HUD layouts automatically (not written yet).
4. **Resolution below native** for weak GPUs (Mali-G57 class): `draw_resolution_percent` (Dragon
   Burst patch 0089, Vulkan, same design as the D3D12 one in the BL fork). The render targets keep
   their 1x size and the game is drawn into their top-left `percent`: viewport and scissor scaled
   (scissor outwards), the resolve rectangle scaled in `GetResolveInfo` (destination in the same
   corner), textures made from resolved data created and loaded from that corner at the smaller size,
   the frontbuffer at that size (the presenter stretches it, FSR 1 works), `ps_param_gen` returned in
   guest pixels, occlusion samples normalized. Offer it as resolutions, not percentages: 480p = 67%,
   540p = 75%, 720p (native), then the integer scales 2x (1440p) and 3x (2160p). There is no 1080p
   (1.5x): above 100% the 1x render targets overflow and Xenia only scales by whole numbers, so say
   so in the UI instead of faking it.
   Native-renderer steps below 1x (Dragon Burst 0091, [NATIVE_RENDERER.md 7.12](NATIVE_RENDERER.md#712-the-native-steps-below-1x-0091)):
   every size comes from the real texture and resolve extents (the texture key keeps the guest size;
   the host size is `DownscaleCeil(size, percent)`), never from 1280x720 constants. Steps that copy
   the render target texel for texel (resolve → texture shortcut, render into texture) are exact at
   any percent. Steps that redo the game's sampling (final image, linear depth, contour, glow) are
   exact only where the host sizes are exact (75% of 1280x720 and 640x360; not 67%), and their
   guest-texel offsets become percent/100 host texels (bilinear weights instead of whole texels).
   Gate each step on that, keep the rest off, and log once at startup which are on and off
   (`dbz3: render nativo: a 75% ficam ligados ...; desligados ...`). At 2x/3x the steps that write
   resolved textures stay off for now; the size-independent ones (skipping dead/duplicate resolves,
   null draws, discarding loads, effect toggles) stay on everywhere. Prefer percents that give exact
   sizes (540p = 75%; 60% = 768x432) over 480p = 67%.
5. **Presets with recommended processors**: 4-5 presets that change only the options above
   (resolution, game effects, 30/60 FPS, present filter/FSR, anisotropic) and keep the native
   renderer on; each preset card lists the processors it is meant for, and the launcher picks the
   recommended one from the SoC (Snapdragon: `SOC_MODEL` -> Adreno table; MediaTek/Unisoc/Exynos/
   Tensor: `SOC_MODEL`). A setting changed by hand shows "Custom". Set the tiers from measurements:
   Dragon Burst uses RP5 (SD865) ~60 FPS at 720p with every effect (13.5-20 ms GPU) and RG Cube
   (Mali-G57 MC4) 22-24 FPS at 720p with effects to place Minimum (480p, no effects, 30 FPS),
   Light (540p, no effects, 30 FPS, FSR 1), Balanced (720p, DOF + glow, 60), High (720p, all
   effects, 60) and Ultra (1440p).

6. **Diagnostics built in, with the render self-test as the main test.** Every app whose code we
   change ships the diagnostics of [DIAGNOSTICS.md](DIAGNOSTICS.md#1-required-diagnostics): the
   runtime log lines, the two-frame capture, the self-test and the **Export logs** zip. The self-test
   is the default test after every build: one run freezes a fight, flips each switch on its own
   (reference / off / on), measures image change and FPS for each, and exports one zip with the log,
   the screenshots and `autoteste.txt`. It replaces the old routine of a normal play session plus
   separate log collection. The normal log and the capture stay, because they are what finds a
   problem (performance over a whole session, the frame map, cost per draw); the self-test is what
   proves a change is safe. Developer-only options (switches per native step, capture, bisects) may
   be hidden from the normal interface behind a developer toggle, but their code and cvars stay.

7. **Optimize for Turnip on Adreno.** Measurements and optimizations on Adreno are done on Turnip;
   the Qualcomm driver stays as an option. The game never switches driver by itself: after 3 boots in
   a row without frames on Turnip, the launcher suggests the system driver (one tap) and asks for the
   log. The app log names the driver of every session
   ([TURNIP.md, section 0](TURNIP.md#0-policy-optimize-for-turnip-on-adreno)).

Each new option enters with a switch in the launcher (for A/B with OptXbox) and with the default
value chosen from measurements on the weakest target devices (RP5 and RG Cube). Dragon Burst already
has these five presets by SoC, 480p-4K resolutions and a 30/60/120 FPS choice in its Performance
tab.

---

## 14. Checklist for a new port

1. Recompile the game (ReXGlue codegen) and confirm it runs on the PC.
2. Set up the project (Phase 0): pinned versions, patches, codegen, build.
3. Bring in the Android shell (launcher, drivers, logs, capture, self-test) and complete Phase 1.
4. First run on the weakest target device: a 5-minute log and two captures (menu and heaviest
   scene).
5. If the image is wrong, Phase 3 until it is correct on every target device.
6. Frame map (`optxbox timeline`), time per draw, disassembled shaders, D3D map (`optxbox d3dmap`).
7. Enable the generic Phase 5 patches (items 1–6) and look for patterns A–D with `optxbox analyze`.
8. Read the pass ends by cause, attack the largest, repeat.
9. Run the render self-test on each device; no optimization may change the image.
10. If still not enough: native pass replacement ([NATIVE_RENDERER.md](NATIVE_RENDERER.md)), then a
    D3D-level renderer, with the emulated path as fallback.
11. Tune by device class (section 12); always measure with the same scene on the same device.
12. Graphics options by GPU weight, 120 FPS mode and (if viable) widescreen: section 13, mandatory.

---

## 15. References

- Unleashed Recompiled Android: https://github.com/SansNope/UnleashedRecomp-Android
  (`UnleashedRecomp/gpu/video.cpp`, `tools/XenosRecomp`, `docs/GRAPHICS_DRIVERS.md`, `CHANGELOG.md`).
- Skate3-Mobile: https://github.com/Buku313/Skate3-Mobile
  (`src/skate3_native_*.cpp`, `src/native/shaders/`, `src/skate3_android_defaults.cpp`).
- RB2-Android: https://github.com/moddedrounds/RB2-Android
  (`patches/rexglue-sdk-android/`, `PROGRESS.md`, `ANDROID.md`).
- DBZ Burst Limit Recompiled: https://github.com/iExplosiveRage/DBZ-Burst-Limit-Recompiled
- Dragon Burst: https://github.com/dfdx047/Dragon-Burst (`docs/ESTADO.md`: full history with
  numbers; `patches/0000–0072`; `tools/dfc_textures.py`).
- Dragon Fury (DBZ3-Android): `docs/ESTADO.md` (history with numbers), `docs/PLANO_RENDER_NATIVO.md`,
  `docs/D3D_MAP.md`, `patches/0001–0048`, `tools/dfc_parse.py`, `tools/d3d_map.py`.
