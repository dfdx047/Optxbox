# Port Roadmap: Xbox 360 → Android, in order

**English** · [Português (Brasil)](../pt-BR/ROTEIRO.md)

This is the entry point. A port goes through the phases below **in this order**; each phase says
what to read, what to do, and what has to be true before moving on. The other documents are the
detail for one phase each. Written from Dragon Fury (Budokai 3), Dragon Burst (Burst Limit) and
Project SwordMan (Metal Gear Rising), plus what the XenDroid and XenDroid Plus emulators already
solved (2026-10-21).

## Contents

- [How to work](#how-to-work-2026-10-24)
- [Phase 0. Pin the inputs and set up the project](#phase-0-pin-the-inputs-and-set-up-the-project)
- [Phase 1. Recompile (decompile + translate)](#phase-1-recompile-decompile--translate)
- [Phase 2. Base port: boots, plays, does not crash](#phase-2-base-port-boots-plays-does-not-crash)
- [Phase 3. Diagnostics from day one](#phase-3-diagnostics-from-day-one)
- [Phase 4. Correct image on every driver](#phase-4-correct-image-on-every-driver)
- [Phase 5. Measure](#phase-5-measure)
- [Phase 6. Optimize the emulated path](#phase-6-optimize-the-emulated-path)
- [Phase 7. Native renderer](#phase-7-native-renderer)
- [Phase 8. Frame rate, presentation and release](#phase-8-frame-rate-presentation-and-release)
- [Rules for every phase](#rules-for-every-phase)
- [Findings ledger and dead ends](#findings-ledger-and-dead-ends)
- [Document map](#document-map)

---

## How to work (2026-10-24)

**Claude Code in the terminal (Android Studio), on the PC with the devices on adb, is the standard method.** It
builds, installs, plays, reads the logs and fixes on its own, in minutes; nobody exports zips. Project SwordMan
went from "Renut does not compile" to 59 FPS in combat on the RP5 in one night this way.

1. Start every port from [`templates/port/CLAUDE.md`](../../templates/port/CLAUDE.md): devices, build, how to
   measure and validate, driver and license rules. Claude Code reads it on its own in every session.
2. SDK: the single SDK of [`sdk/`](../../sdk/README.md) (one patch series for every port).
3. Give milestones, not steps ("do M2 on the RP5"); ask for a table before/after and a validation per change.
4. A chat session without the devices is only for what needs no device: studying other projects, planning a big
   milestone, writing Optxbox. The [unattended loop](AUTOTEST.md) is optional, for when nobody is at the PC.

## Phase 0. Pin the inputs and set up the project

**Read:** [RECOMPILATION.md §2–4](RECOMPILATION.md), [PORTING_GUIDE.md §5](PORTING_GUIDE.md#5-phase-0-project-setup).

**Do:**

1. Redump disc → `extract-xiso`; pin the XEX SHA-1, Title ID, Media ID and version in
   `tools/versions.env`.
2. Pin the SDK fork and commit; apply the shared patch series (0000–0098), start the game's own
   range (MGR: 0100+).
3. Copy the app skeleton of the most recent port (today: SwordMan) — launcher, driver manager,
   crash reports, Export logs, self-test, autotest tools — instead of starting from the SDK sample.
   Rename the package and the log tag.

**Done when:** `tools/setup-sdk.sh` and `tools/build.sh none` run on a clean PC.

## Phase 1. Recompile (decompile + translate)

**Read:** [RECOMPILATION.md §5–9](RECOMPILATION.md).

**Do:** codegen with the data function-pointer scan; run the missing-function loop
(`unregistered.txt` → overrides → codegen) until the game reaches gameplay; build the four
libraries; make `build.sh` skip codegen when only GPU patches changed.

**Done when:** the game reaches its menus with no "UNREGISTERED indirect call" traps.

## Phase 2. Base port: boots, plays, does not crash

**Read:** [RECOMPILATION.md §10](RECOMPILATION.md#10-first-boot-and-crash-triage),
[PORTING_GUIDE.md §6](PORTING_GUIDE.md#6-phase-1-base-port).

**Do:** native crashes by backtrace + `llvm-addr2line` (never guess from shader hashes); runtime races
(Scudo catches what the PC tolerates); audio, input, saves; the launcher reads
`ApplicationExitInfo` and tells crash / failed boot / failed driver apart.

**Done when:** 30 minutes of play on both test devices (one Adreno, one Mali) with no crash.

## Phase 3. Diagnostics from day one

**Read:** [DIAGNOSTICS.md](DIAGNOSTICS.md), [AUTOTEST.md](AUTOTEST.md).

**Do:** perf line every 5 s, pass ends by cause, GPU stats (clock, busy %, temperature), per-thread
CPU sampler, the driver of every session in the app log, Export logs, the in-game render self-test
(freeze replay of one frame + effects phase + switches), frame capture (`.dfc`).
Optional but recommended: the unattended autotest loop ([AUTOTEST.md](AUTOTEST.md)).

**Done when:** one button (or one command) produces a zip that answers "what does the GPU spend its
time on, and is the image correct" without anyone describing the screen.

## Phase 4. Correct image on every driver

**Read:** [TURNIP.md §0 and §10](TURNIP.md), [EMULATOR_LESSONS.md §1](EMULATOR_LESSONS.md),
[PORTING_GUIDE.md §8](PORTING_GUIDE.md#8-phase-3-debugging-wrong-or-black-images).

Fix correctness **before** optimizing: an optimization measured on a broken image is worthless
(SwordMan lost a day of self-test numbers to a white transition screen and a black Turnip frame).

**Do, in this order:**

1. **Driver defaults that other emulators already proved** (apply at once, then verify):
   - Adreno 6xx + Turnip: `TU_DEBUG=push_consts_per_stage` (shared-constant race → black, flat
     green/grey frames, mosaic textures).
   - Turnip on Adreno 6xx: guest memory in **one 512 MB storage buffer**
     (`REX_DBZ3_VK_MAX_STORAGE_BUFFER_RANGE_MB=512`). Without it SwordMan on the RP5 was black;
     with it the first Turnip gameplay appeared (Dragon Fury found the same in 2026-10).
   - kgsl GPU faults (`VK_ERROR_DEVICE_LOST`, "submit failed: Protocol error"):
     `depth_float24_convert_in_pixel_shader=true`; diagnose with `TU_DEBUG=sysmem`.
   - One UI / HyperOS: `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1`.
   - Shader translator: zero test of multiplications on bits on Turnip (ir3 cannot compile
     `fmadz`); key the driver pipeline cache by `TU_DEBUG`/`IR3_*`/`FD_DEV_FEATURES`.
2. **Compare drivers:** the same scene on the Qualcomm driver and on Turnip. If Qualcomm is right
   and Turnip is not, the bug is in a Turnip-only path (formats, extensions, storage-buffer split,
   dynamic rendering) — switch those off one at a time with the autotest.
3. **Compare with the Mali** (the other tile-based GPU) for bugs common to tilers.
4. Generic emulation bugs that look like driver bugs (flat blue/green menus, transparent videos,
   washed-out images): see [EMULATOR_LESSONS.md §1.3](EMULATOR_LESSONS.md).

**Done when:** logos, videos, menus and gameplay are correct on Turnip, the Qualcomm driver and the
Mali, and 10 consecutive autotest runs have no `DEVICE_LOST`.

## Phase 5. Measure

**Read:** [TOOL.md](TOOL.md), [DIAGNOSTICS.md §6](DIAGNOSTICS.md#6-in-game-render-self-test),
[EMULATOR_LESSONS.md §3](EMULATOR_LESSONS.md).

**Do:** a fixed scene (the autotest path), the self-test reference GPU ms, the effects phase
(cost of each pixel shader), drawn-frame times. Guard every number: warm pipeline cache (second
run), the switch confirmed in the log, the device cooled, the driver pinned, the scene actually
gameplay (look at the photo).

**Done when:** you know the GPU ms per frame on each device and the five most expensive passes or
shaders.

## Phase 6. Optimize the emulated path

**Read:** [PATTERNS.md](PATTERNS.md), [TOOL.md §6](TOOL.md#6-the-optimization-loop),
[EMULATOR_LESSONS.md §2](EMULATOR_LESSONS.md).

**Do, cheapest first:**

1. Switches already in the SDK series (resolve dedupe, skip null draws, render into texture,
   direct resolves, hoisted uploads, clears to 1x, direct render targets) — check each with the
   self-test, keep the ones whose image difference is zero.
2. XDK patterns A–D from PATTERNS.md (pass breaks: clears at 4x, depth/color restores, resolves
   without a reader).
3. Ported upstream/emulator optimizations, ranked in EMULATOR_LESSONS.md §2 (texture untiling,
   transfer skipping, 4x-as-1x, R11G11B10 for 7e3, relaxed shader math, submission splitting).
4. Per-game cuts: skip effects that cost GPU time and do not change the image (SwordMan: the glow
   blur pixel shaders).
5. Resolution (internal % and output), MSAA, frame rate mode per device class.

**Done when:** the target is reached (example: RP5 720p 60 fps, Mali-G57 ≥ 30 drawn fps) or the
remaining cost is in passes that need the native renderer.

## Phase 7. Native renderer

**Read:** [NATIVE_RENDERER.md](NATIVE_RENDERER.md), [PATTERNS.md E–F](PATTERNS.md).

Replace the most expensive passes with native Vulkan, one step at a time, each validated by the
self-test against the emulated pass.

**Or the whole renderer at the Direct3D level** ([D3D_RENDERER.md](D3D_RENDERER.md)): the game's Direct3D
functions hooked and drawn by a host renderer (Renut, from mgr-nx-deko), with no EDRAM and no resolves. Choose
it when the emulated path has a fixed cost the optimizations cannot remove (MGR, 2026-10-23).

## Phase 8. Frame rate, presentation and release

**Read:** [FRAME_RATE.md](FRAME_RATE.md), [PORTING_GUIDE.md §12–14](PORTING_GUIDE.md).

FIFO presentation, display mode, 30 fps mode as frameskip with drawn-frame times in the overlay,
optional 120 / interpolation, device classes, the release checklist.

---

## Rules for every phase

1. **Turnip first on Adreno; the system driver stays an option** ([TURNIP.md §0](TURNIP.md)): no
   silent fallback; after 3 failed Turnip boots, suggest the system driver with Save log + Discord.
2. **Every change behind a switch** (cvar or env), readable at runtime when possible, with a log
   line when it changes. Diagnostics cost nothing when off.
3. **No gain is claimed without device data**, and no fix lands without a reproduction. Keep three
   states apart: compiled, works on device, benefit measured.
4. **Two devices, every round:** one Adreno (Turnip) and one Mali. Install on both.
5. **Never edit a published SDK patch**; corrections go in a new one.
6. **Read the zip before guessing**: backtrace for crashes, the photo for image claims, the driver
   line for driver claims.

## Findings ledger and dead ends

Keep one per port (`docs/FINDINGS.md` in the port repo) with three lists, so nobody re-tests what is
settled:

- **Established** (with the run that proves it).
- **Refuted — do not revisit without a new fact.**
- **Invalid runs — must not be counted** (wrong scene, cold cache, driver not the one intended).

Cross-port entries already known:

| Status | Finding | Source |
|---|---|---|
| Established | Turnip on Adreno 650 needs guest memory in one 512 MB buffer | DBZ3 2026-10-13; SwordMan round 9 |
| Established | `fp16` relaxed precision in pixel shaders breaks MGR (white Raiden / scene) | SwordMan 0114/0116 |
| Established | "Resolve without memory" gives garbage on Turnip in MGR (memory write forced there) | SwordMan 0115 |
| Established | Mali-G57 MGR is GPU-bound, not CPU-bound (no thread near 100%) | SwordMan CpuSampler |
| Refuted | Swapping Turnip versions alone fixes the RP5 image (27 R1, 26 R8 normal/Sysmem, Purple T26) | SwordMan rounds 7–8 |
| Refuted | Sparse shared memory is involved (no driver uses it) | SwordMan round 8 |
| Invalid | Self-test numbers on a white transition frame (all "0.00% image") | SwordMan rounds 5–6 |

## Document map

| Phase | English | Português |
|---|---|---|
| 0–1 | [RECOMPILATION.md](RECOMPILATION.md), [PORTING_GUIDE.md](PORTING_GUIDE.md) | [RECOMPILACAO.md](../pt-BR/RECOMPILACAO.md), [GUIA_DE_PORT.md](../pt-BR/GUIA_DE_PORT.md) |
| 3 | [DIAGNOSTICS.md](DIAGNOSTICS.md), [AUTOTEST.md](AUTOTEST.md) | [DIAGNOSTICO.md](../pt-BR/DIAGNOSTICO.md), [AUTOTESTE.md](../pt-BR/AUTOTESTE.md) |
| 4 | [TURNIP.md](TURNIP.md), [EMULATOR_LESSONS.md](EMULATOR_LESSONS.md) | [TURNIP.md](../pt-BR/TURNIP.md), [LICOES_EMULADORES.md](../pt-BR/LICOES_EMULADORES.md) |
| 5–6 | [TOOL.md](TOOL.md), [PATTERNS.md](PATTERNS.md), [EMULATOR_LESSONS.md](EMULATOR_LESSONS.md) | [FERRAMENTA.md](../pt-BR/FERRAMENTA.md), [PADROES.md](../pt-BR/PADROES.md), [LICOES_EMULADORES.md](../pt-BR/LICOES_EMULADORES.md) |
| 7 | [NATIVE_RENDERER.md](NATIVE_RENDERER.md) | [RENDER_NATIVO.md](../pt-BR/RENDER_NATIVO.md) |
| 7 (Direct3D level) | [D3D_RENDERER.md](D3D_RENDERER.md) | [RENDERIZADOR_D3D.md](../pt-BR/RENDERIZADOR_D3D.md) |
| 8 | [FRAME_RATE.md](FRAME_RATE.md) | [TAXA_DE_QUADROS.md](../pt-BR/TAXA_DE_QUADROS.md) |
| History | [BURST_LIMIT_SUMMARY.md](BURST_LIMIT_SUMMARY.md) | [RESUMO_BURST_LIMIT.md](../pt-BR/RESUMO_BURST_LIMIT.md) |
| SDK | [SDK_MERGE.md](SDK_MERGE.md) (XenDroid Plus series, `sdk-patches/`) | [FUSAO_SDK.md](../pt-BR/FUSAO_SDK.md) |
