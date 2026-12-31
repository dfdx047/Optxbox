<p align="center">
  <img src="docs/assets/banner.png" alt="OptXbox — Static Recompilation Toolkit, GPU Optimizer & Unified Patch Catalog" width="100%">
</p>

<h1 align="center">OptXbox</h1>

<p align="center">
  <strong>End-to-end engineering toolkit, GPU optimizer, and unified 497-patch catalog for Xbox 360 static recompilation ports on Android (ReXGlue, Renut, Vulkan, ARM64).</strong>
</p>

<p align="center">
  <a href="https://github.com/dfdx047/Optxbox/releases/latest"><img alt="Latest Release" src="https://img.shields.io/github/v/release/dfdx047/Optxbox?include_prereleases&style=for-the-badge&color=10B981&labelColor=0F172A"></a>
  <a href="https://github.com/dfdx047/Optxbox/releases"><img alt="Total Downloads" src="https://img.shields.io/github/downloads/dfdx047/Optxbox/total?style=for-the-badge&color=059669&labelColor=0F172A"></a>
  <a href="https://github.com/dfdx047/Optxbox/stargazers"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/dfdx047/Optxbox?style=for-the-badge&color=34D399&labelColor=0F172A"></a>
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-1E293B?style=for-the-badge&labelColor=0F172A"></a>
  <img alt="Platform" src="https://img.shields.io/badge/Platform-Android%20ARM64%20%7C%20Vulkan-047857?style=for-the-badge&labelColor=0F172A">
</p>

<p align="center">
  <a href="https://discord.gg/nXSANX9V6k"><img alt="Discord" src="https://img.shields.io/badge/Discord-Join%20Community-5865F2?style=for-the-badge&logo=discord&logoColor=white"></a>
  <a href="https://www.youtube.com/@DFDX47"><img alt="YouTube" src="https://img.shields.io/badge/YouTube-DFDX47-FF0000?style=for-the-badge&logo=youtube&logoColor=white"></a>
  <a href="https://ko-fi.com/dfdx047"><img alt="Ko-fi" src="https://img.shields.io/badge/Ko--fi-Support-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white"></a>
  <a href="https://github.com/dfdx047"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-dfdx047-181717?style=for-the-badge&logo=github&logoColor=white"></a>
</p>

<p align="center">
  <strong>English</strong> | <a href="README.pt-BR.md">Português (Brasil)</a> | <a href="README.es.md">Español</a>
</p>

---

## 1. Overview and Unified Architecture

**OptXbox** is now the single unified repository combining:

1. **The OptXbox CLI & Methodology (`optxbox/`, `docs/`, `sdk/`, `maps/`, `templates/`):** pure-Python 3 (zero external dependencies) tooling for XEX2 inspection, Direct3D hook mapping, `.dfc` frame capture analysis, render-pass/resolve pattern recognition, cvar generation, and ADB multi-device round reporting.
2. **The Complete `Xbox360-Patches` Catalog (`patches/`):** all **497 deduplicated, verified patches** (formerly hosted in the standalone `Xbox360-Patches` repository, plus newly ported generic fixes from Bonfire and DragonBlast) organized across 12 technical categories with symptom, device/GPU, and TSV indexes.

> **Legal Notice:** This repository contains exclusively source code, scripts, text patches, hook maps, and engineering documentation. No copyrighted game binaries, ISOs, XEX executables, or extracted game assets are distributed here.

```mermaid
flowchart LR
    A["Xbox 360 Title (.iso / .xex)"] --> B["Phase 1-2: XEX Inspect & ReXGlue Recomp"]
    B --> C["Phase 3: Android Runtime, Audio, Controls & ARMv8.0/8.2"]
    C --> D["Phase 4: Vulkan / Renut & GPU Quirks (Adreno, Turnip, Mali)"]
    D --> E["Phase 5: OptXbox CLI Capture, Pass Reduction, DRS & ZeroFG"]
    E --> F["Phase 6: Apply Verified Fixes from patches/ (497 Patches)"]
```

### Proven Real-Hardware Gains

- **Dragon Fury (DBZ Budokai 3 HD):** Snapdragon 865 (Adreno 650, stock driver) raised from **~37 FPS to 60 FPS** (~14.5 ms GPU); Unisoc T770 (Mali-G57) raised from **13 FPS to 22–24 FPS** by cutting render pass breaks from **73 to 28 per frame**.
- **Dragon Burst (DBZ Burst Limit):** Snapdragon 865 raised from **12–16 FPS to 41–57 FPS** with effects enabled; generic Renut optimizations (FP16 full-chain, DepthHandOver, triple buffering, native present) validated across Adreno 610, Adreno 830, and Mali-G615.
- **Bonfire & DragonBlast:** ZeroFG v1.3.0 / 4x chained midpoints, Dynamic Resolution Scaling (DRS), ARMv8.0 LSE isolation, Android 14+ W^X read-only `.so` compliance, and FUSE `DT_UNKNOWN` save directory fixes — all cataloged in [`patches/`](patches/README.md).

---

## 2. Complete Repository Map

| Path | Role |
|---|---|
| [`optxbox/`](optxbox/) | Python 3 CLI package (`python3 -m optxbox` / `optxbox`): capture parser, pattern analyzer, log comparator, XEX2 reader, D3D hook mapper, and ADB round reporter |
| [`patches/`](patches/README.md) | Unified **497-patch** Xbox 360 / ReXGlue / Renut / ShiftGlue / Turnip catalog (migrated from `Xbox360-Patches` + latest generic ports) |
| [`patches/INDICE.tsv`](patches/INDICE.tsv) | Master tab-separated index of all 497 patches (`id`, `title`, `category`, `symptom`, `devices`, `games`, `origin`, `status`) |
| [`patches/POR-SINTOMA.md`](patches/POR-SINTOMA.md) | Fast lookup index organized by visible bug or performance symptom |
| [`patches/POR-APARELHO.md`](patches/POR-APARELHO.md) | Hardware-verified index organized by device, GPU, and Vulkan driver |
| [`patches/CLAUDE.md`](patches/CLAUDE.md) | Mandatory workflow rules for searching existing patches before authoring new fixes |
| [`sdk/`](sdk/README.md) | Reproducible ReXGlue SDK bootstrap ([`setup.sh`](sdk/setup.sh), [`versions.env`](sdk/versions.env), sequential base series [`sdk/patches/`](sdk/patches/)) |
| [`sdk-patches/`](sdk-patches/README.md) | Shared XenDroid Plus SDK backports ([`sdk-patches/xendroid-plus/`](sdk-patches/xendroid-plus/)) |
| [`docs/en/`](docs/en/) | Full English technical manuals ([`ROADMAP.md`](docs/en/ROADMAP.md), [`PORTING_GUIDE.md`](docs/en/PORTING_GUIDE.md), [`RECOMPILATION.md`](docs/en/RECOMPILATION.md), [`D3D_RENDERER.md`](docs/en/D3D_RENDERER.md), etc.) |
| [`docs/pt-BR/`](docs/pt-BR/) | Full Brazilian Portuguese technical manuals ([`ROTEIRO.md`](docs/pt-BR/ROTEIRO.md), [`GUIA_DE_PORT.md`](docs/pt-BR/GUIA_DE_PORT.md), [`RECOMPILACAO.md`](docs/pt-BR/RECOMPILACAO.md), [`RENDERIZADOR_D3D.md`](docs/pt-BR/RENDERIZADOR_D3D.md), etc.) |
| [`maps/`](maps/README.md) | Direct3D / Renut hook maps and static D3D function inventories ([`dbz-budokai-hd/`](maps/dbz-budokai-hd/), [`dbz-burst-limit/`](maps/dbz-burst-limit/)) |
| [`templates/`](templates/port/CLAUDE.md) | Reusable port workspace instructions template ([`templates/port/CLAUDE.md`](templates/port/CLAUDE.md)) |
| [`tests/`](tests/) | Deterministic unit test suite covering `.dfc` parsing, pattern detection, perf log comparison, D3D mapping, and zip bundling |
| [`CHANGELOG.md`](CHANGELOG.md) | Release and milestone history |

---

## 3. End-to-End Engineering Manual: Porting an Xbox 360 Game to Android

Follow the master phase sequence in [`docs/en/ROADMAP.md`](docs/en/ROADMAP.md) (Portuguese: [`docs/pt-BR/ROTEIRO.md`](docs/pt-BR/ROTEIRO.md)). Every step below links directly to the real tools, guides, and patches in this repository.

### Phase 1 — Preparation and Extraction

1. **Install OptXbox (zero external dependencies, Python 3.8+):**
   ```bash
   git clone https://github.com/dfdx047/Optxbox.git
   cd Optxbox
   python3 -m optxbox --help
   # Optional editable install for global `optxbox` CLI:
   pip install -e .
   ```
2. **Validate the legally dumped `.iso` / `default.xex`:**
   Inspect Title ID, Media ID, XDK build version, entry point, imports, and decrypted PE sections directly using [`optxbox/xex.py`](optxbox/xex.py):
   ```bash
   python3 -m optxbox xex info /path/to/default.xex
   # Extract decrypted PE image locally for static analysis (never commit it):
   python3 -m optxbox xex image /path/to/default.xex -o work/default.pe
   ```
3. **Pin the workspace structure and SDK base:**
   Use [`templates/port/CLAUDE.md`](templates/port/CLAUDE.md) as the project handbook and keep game binaries strictly outside Git. See [`docs/en/PORTING_GUIDE.md`](docs/en/PORTING_GUIDE.md) and [`docs/en/RECOMPILATION.md`](docs/en/RECOMPILATION.md).

---

### Phase 2 — Static Recompilation and First Boot

1. **Bootstrap the patched ReXGlue SDK:**
   Run [`sdk/setup.sh`](sdk/setup.sh) to clone the pinned commit in [`sdk/versions.env`](sdk/versions.env) and apply the clean base series [`sdk/patches/`](sdk/patches/):
   ```bash
   bash sdk/setup.sh /path/to/your-port/external/rexglue-sdk
   ```
2. **Configure ReXGlue TOML and discover missing functions:**
   - Generate the initial PPC-to-C++ codegen and track indirect branches (`bctr`), vtables, jump tables, and data function pointers.
   - Check [`patches/categorias/codegen/`](patches/categorias/codegen/) for ReXGlue codegen and XenosRecomp patches (e.g., [`X360-0178`](patches/categorias/codegen/X360-0178-codegen-options-from-mgr-nx-deko/LEIAME.md) and [`X360-0497`](patches/categorias/codegen/X360-0497-dragonblast-xenosrecomp-semantic-interpolators/LEIAME.md)).
3. **Kernel, XAM, VFS, and initial boot crashes:**
   - Consult [`docs/en/RECOMPILATION.md`](docs/en/RECOMPILATION.md) and [`docs/en/FIELD_LOG_LESSONS.md`](docs/en/FIELD_LOG_LESSONS.md) for unregistered code sweeps and early crash triage.
   - Apply POSIX exception logging without spin hangs ([`X360-0493`](patches/categorias/diagnostico/X360-0493-dragonblast-exception-handler-no-spin-log-pc/LEIAME.md)) and browse [`patches/categorias/xam-stfs-rede/`](patches/categorias/xam-stfs-rede/) for XAM/STFS/DLC and VFS fixes.

---

### Phase 3 — Android Layer, Controls, Audio, Saves, and ARMv8.0/v8.2

1. **Dual-ABI ARMv8.2 + ARMv8.0 Compatibility (Zero `SIGILL` on older Snapdragon/Cortex-A53/A73):**
   - Never let ARMv8.2 static libraries with LSE atomics leak into the ARMv8.0 `.so`. Apply [`X360-0468`](patches/categorias/cpu-armv8.0/X360-0468-sdk-respect-output-dir/LEIAME.md) (`REXGLUE_OUTPUT_DIR` isolation) and check [`patches/categorias/cpu-armv8.0/`](patches/categorias/cpu-armv8.0/) (including SIMDe AltiVec shift fix [`X360-0482`](patches/categorias/cpu-armv8.0/X360-0482-bonfire-ppc-fix-simde-vsl-vsr-bit-shift-intrinsics/LEIAME.md)).
2. **Android 14+ W^X Compliance & Lifecycle:**
   - On Android 14/15 (`targetSdk 35`), `System.load()` rejects writable shared libraries. Apply read-only (`0444`) staging and Turnip fallback detection via [`X360-0474`](patches/categorias/android-base/X360-0474-android-wx-readonly-so-turnip-fallback-soc-detect/LEIAME.md).
   - Prevent background hangs and exit `pthread_gettid_np` aborts using [`X360-0485`](patches/categorias/android-base/X360-0485-bonfire-android-exit-pthread-gettid-abort-apc-deadlock/LEIAME.md) and [`patches/categorias/android-base/`](patches/categorias/android-base/).
3. **Android FUSE Saves (`DT_UNKNOWN`):**
   - On Android FUSE/sdcardfs, `readdir()` returns `d_type == DT_UNKNOWN`, causing save enumeration to return 0 saves. Apply [`X360-0467`](patches/categorias/xam-stfs-rede/X360-0467-posix-listfiles-dt-unknown/LEIAME.md).
4. **Audio (AAudio / SDL / XMA) & Input:**
   - Fix XMA spam, audio thread pacing, and underruns via [`X360-0488`](patches/categorias/audio/X360-0488-bonfire-audio-pace-callbacks-thread-nice/LEIAME.md), [`X360-0494`](patches/categorias/audio/X360-0494-dragonblast-logging-antispam-tag-xma-quiet/LEIAME.md), and [`patches/categorias/audio/`](patches/categorias/audio/).
   - Fix Android L2/R2 analog triggers, virtual touch player-1 binding, and stuck rumble via [`X360-0496`](patches/categorias/entrada/X360-0496-dragonblast-android-l2-r2-triggers/LEIAME.md) and [`patches/categorias/entrada/`](patches/categorias/entrada/).

---

### Phase 4 — Vulkan / Renut Rendering and GPU Compatibility

1. **Choose or transition the rendering path:**
   - **Emulated Xenos over Vulkan (ReXGlue):** fastest path to first image; optimize render passes using OptXbox.
   - **Direct3D-level Native Renderer (Renut / Plume):** hooks Xbox 360 D3D calls directly to eliminate EDRAM/resolve overhead. Follow [`docs/en/D3D_RENDERER.md`](docs/en/D3D_RENDERER.md), [`docs/en/NATIVE_RENDERER.md`](docs/en/NATIVE_RENDERER.md), and generate static hook maps with:
     ```bash
     python3 -m optxbox d3dmap /path/to/generated_dir -o d3d_map.md
     python3 -m optxbox hookmap /path/to/pe_or_map ...
     ```
2. **Adreno (Qualcomm Stock + Mesa Turnip):**
   - Follow [`docs/en/TURNIP.md`](docs/en/TURNIP.md) and [`docs/en/EMULATOR_LESSONS.md`](docs/en/EMULATOR_LESSONS.md).
   - Consult [`patches/categorias/adreno-turnip/`](patches/categorias/adreno-turnip/) for Adreno 6xx/7xx/8xx Turnip fixes, custom Vulkan loader SONAME isolation, and Qualcomm descriptor set limits.
3. **ARM Mali (Stock + PanVK):**
   - Always isolate driver-specific workarounds cleanly (driver quirks by `driverID`), never breaking generic paths.
   - Key Mali fixes in [`patches/categorias/mali/`](patches/categorias/mali/): 4 merged descriptor sets for `maxBoundDescriptorSets < 5` ([`X360-0469`](patches/categorias/mali/X360-0469-mali-four-descriptor-sets/LEIAME.md)), avoiding geometry shaders / separate depth-stencil ([`X360-0481`](patches/categorias/mali/X360-0481-bonfire-mali-avoid-geometry-shaders-no-separate-ds/LEIAME.md)), finite shader constants (NaN sky fix), scissor passes, and `noafbc` / depth format handling.
4. **Crash-Proof GPU Diagnostics:**
   - Integrate the launcher GPU self-test model documented in [`docs/en/GPU_TEST.md`](docs/en/GPU_TEST.md) and [`docs/en/DIAGNOSTICS.md`](docs/en/DIAGNOSTICS.md).

---

### Phase 5 — Deep Performance Optimization

OptXbox automates the measurement-driven optimization loop (`capture -> timeline -> pattern -> cvar/patch -> compare`):

```bash
# 1. Pull latest exported log zips from all USB-connected Android devices and compare with previous round
python3 -m optxbox report --adb

# 2. Summarize frame times, GPU ms, draws, and render pass ends from a log
python3 -m optxbox perf game_last.log --min-draws 200

# 3. Inspect a captured .dfc frame timeline (render passes, resolves, swap)
python3 -m optxbox timeline capture.dfc --frame 0

# 4. Detect XDK D3D bottleneck patterns (A-D, effects) ranked by impact for target GPU
python3 -m optxbox analyze capture.dfc --device mali --json -o analysis.json

# 5. Generate ready-to-paste cvars.txt switches from the analysis
python3 -m optxbox cvars --from-analysis analysis.json

# 6. Measure before vs. after objectively
python3 -m optxbox compare before.log after.log --min-draws 200
```

Key deep optimization levers documented in [`docs/en/PATTERNS.md`](docs/en/PATTERNS.md), [`docs/en/FRAME_RATE.md`](docs/en/FRAME_RATE.md), and [`patches/categorias/performance/`](patches/categorias/performance/):

- **CPU Busy-Wait & Threading:** eliminate polling spinlocks, double VBlank pacing, and bad core affinity ([`X360-0475`](patches/categorias/performance/X360-0475-renut-glue-vblank-pacing-cores-handshake-kgsl-turbo/LEIAME.md), [`X360-0487`](patches/categorias/performance/X360-0487-bonfire-thread-cores-big-cluster-pipeline-nice/LEIAME.md)).
- **GPU Bandwidth & Shaders:** FP16 full-chain (`RelaxedPrecision`), `LOAD_OP_CLEAR` on opaque fullscreen passes, DepthHandOver, dead-resolve skipping, triple buffering ([`X360-0472`](patches/categorias/performance/X360-0472-renut-generic-perf-native-present-handover-triple-buffer/LEIAME.md), [`X360-0473`](patches/categorias/performance/X360-0473-renut-ps-fp16-discard-load-and-triple-buffer/LEIAME.md)).
- **Stutter Elimination & Caching:** persistent driver-keyed pipeline cache, async shader translation ring, and texture preallocation ([`X360-0483`](patches/categorias/vulkan/X360-0483-bonfire-vulkan-preallocate-texture-eliminate-stutters/LEIAME.md), [`X360-0492`](patches/categorias/performance/X360-0492-bonfire-async-shader-translation-ring-wait-object-lock/LEIAME.md)).
- **Dynamic Resolution (DRS), Upscaling & Frame Generation:** DRS percentage scaling ([`X360-0491`](patches/categorias/performance/X360-0491-bonfire-drs-dynamic-draw-resolution-percent/LEIAME.md)), Qualcomm SGSR 1.0 ([`X360-0476`](patches/categorias/vulkan/X360-0476-renut-present-sgsr-and-min-tex-1024/LEIAME.md)), ZeroFG v1.3.0 with Adreno 8xx preemption guard ([`X360-0471`](patches/categorias/frame-gen/X360-0471-zerofg-v130-and-turnip-a8xx-guard/LEIAME.md)), and ZeroFG 4x chained midpoints ([`X360-0490`](patches/categorias/frame-gen/X360-0490-bonfire-zerofg-4x-chained-midpoints/LEIAME.md)).

---

### Phase 6 — Applying and Contributing to the Patch Catalog

Before writing any workaround from scratch, search the unified **497-patch** catalog in [`patches/`](patches/README.md):

1. **Search by symptom:** [`patches/POR-SINTOMA.md`](patches/POR-SINTOMA.md)
2. **Search by device / GPU / driver:** [`patches/POR-APARELHO.md`](patches/POR-APARELHO.md)
3. **Instant CLI grep over the TSV index:**
   ```bash
   grep -iE "mali|turnip|zerofg|pipeline|xma|armv8" patches/INDICE.tsv
   ```
4. **Always dry-run with `git apply --check` before applying:**
   ```bash
   cd /path/to/rexglue-sdk
   git apply --check /path/to/Optxbox/patches/categorias/<category>/X360-NNNN-<slug>/X360-NNNN-<slug>.patch
   git apply /path/to/Optxbox/patches/categorias/<category>/X360-NNNN-<slug>/X360-NNNN-<slug>.patch
   ```
5. **Contributing new patches:** Follow the strict factual-evidence rules in [`patches/CLAUDE.md`](patches/CLAUDE.md) (check for duplicates first, never fabricate hardware test results, include `LEIAME.md`, update `INDICE.tsv`, `POR-SINTOMA.md`, `POR-APARELHO.md`, and `patches/README.md`).

---

## 4. OptXbox CLI Command Reference

All commands run via `python3 -m optxbox <command>` (or `optxbox <command>` after `pip install -e .`). Full guide in [`docs/en/TOOL.md`](docs/en/TOOL.md).

| Command | Purpose |
|---|---|
| `timeline` | Print per-frame timeline of render passes, EDRAM resolves, and swap events from a `.dfc` capture |
| `analyze` | Detect XDK D3D bottleneck patterns (A–D, effects) and rank recommended switches by device |
| `perf` | Summarize FPS, frame/GPU ms, draws, and render-pass counts from exported runtime logs |
| `compare` | Compute objective before/after deltas between two runtime logs |
| `cvars` | Generate a ready-to-paste `cvars.txt` block from an `analyze --json` report |
| `shaders` | Extract shader microcode from `.dfc` captures (and disassemble via external `xdisasm` if present) |
| `hookmap` | Generate Direct3D hook maps for the Renut native renderer path |
| `xex` | Inspect Xbox 360 `XEX2` headers (Title ID, Media ID, XDK version) and extract decrypted PE image |
| `d3dmap` | Statically map XDK Direct3D functions across ReXGlue-generated C++ listings |
| `report` | Pull latest log zips via ADB (`--adb`) or local files and generate concise round-over-round reports |
| `profile` | Print default game analysis profile JSON for cloning and customizing |

### Running the Test Suite

```bash
python3 -m unittest discover -s tests -t . -v
```

---

## 5. License

Released under the [MIT License](LICENSE). Individual patches in [`patches/`](patches/README.md) preserve their original upstream attributions and open-source licenses (ReXGlue, Xenia, XenDroid, Renut/Plume, Mesa Turnip, FidelityFX FSR, lsfg-vk).
