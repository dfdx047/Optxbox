# Dragon Burst Summary for Dragon Fury

**English** · [Português (Brasil)](../pt-BR/RESUMO_BURST_LIMIT.md)

Handoff from the Burst Limit port (Dragon Burst) to the Budokai 3 port (Dragon Fury). It is the input
for the final optimization of the Dragon Fury update: what was done in Dragon Burst, what Dragon Fury
already has, what is worth carrying over and in which order. Every number comes from Dragon Burst's
`docs/ESTADO.md` and the OptXbox documents cited; patch numbers are Dragon Burst's
(`patches/00NN-*.patch`) unless marked "DF".

## Contents

1. [Context](#1-context)
2. [Recommended order for Budokai 3 today](#2-recommended-order-for-budokai-3-today)
3. [Render self-test (RenderSelfTest)](#3-render-self-test-renderselftest)
4. [Detailed logs](#4-detailed-logs)
5. [Shadow](#5-shadow)
6. [Resolution](#6-resolution)
7. [120 FPS](#7-120-fps)
8. [Turnip](#8-turnip)
9. [Lessons](#9-lessons)
10. [Short checklist for today's update](#10-short-checklist-for-todays-update)

---

## 1. Context

**What Dragon Burst is.** The Android port of
[DBZ Burst Limit Recompiled](https://github.com/iExplosiveRage/DBZ-Burst-Limit-Recompiled)
(iExplosiveRage, v5.2 `bb60bc1`, SDK on the `burstlimit` fork, based on ReXGlue v0.10), built on the
Dragon Fury infrastructure. Patches `0000`–`0048` are the 49 Dragon Fury patches redone on the BL
SDK; `0049` onwards are Dragon Burst's. The BL SDK's Vulkan backend had never been used by its author
(the "Linux version" is the D3D12 build under vkd3d-proton), so translator bugs showed up that Budokai
3 never hit (for example `0064`, `exp_adjust` read from the wrong word).

**Devices.**

| Device | SoC / GPU | Driver | Note |
|---|---|---|---|
| Retroid Pocket 5 (RP5) | Snapdragon 865 / Adreno 650 | Qualcomm (Vulkan 1.1, no dynamic rendering) and Turnip | 60 FPS target |
| Anbernic RG Cube | Unisoc T770 / Mali-G57 MC4 | system (r40p0, Vulkan 1.3) | 30 FPS target |
| Odin 3 | Snapdragon 8 Gen 3 / 8 Elite class | — | "Ultra" preset (1440p), **not measured** |

**Current results.**

- **RP5: 59.9 FPS at 720p with every effect on**, ~13.5–14.5 ms GPU (self-test 17/10 05:21, build
  with `0088`, every state "igual"). Everything off: 32 FPS / 31 ms. Heavy scenes reach 18–20 ms GPU.
- **RG Cube: 20–24 FPS at 540p before `0091`** (17/10 07:12, GPU ~42–50 ms), i.e. no gain over the
  22–24 FPS at 720p. `0091` was written to fix that; its expected gain (GPU ~25–29 ms, a stable
  30 FPS in "Light") **has not been measured on the device yet**.

**Where the code and docs are.**

- Dragon Burst: https://github.com/dfdx047/Dragon-Burst (`docs/ESTADO.md`, `patches/`, `app/`).
- OptXbox: https://github.com/dfdx047/Optxbox. Documents (`docs/en/` and `docs/pt-BR/`):
  - [DIAGNOSTICS.md](DIAGNOSTICS.md) — logs, capture, self-test, Export logs;
  - [NATIVE_RENDERER.md](NATIVE_RENDERER.md) — method, §7.x the BL steps, §8 self-tests, §9 lessons,
    §12 making the next game faster;
  - [PORTING_GUIDE.md](PORTING_GUIDE.md) — §10 Phase 5 (emulated path), §12 device classes, §13
    fixed rule for every port;
  - [TURNIP.md](TURNIP.md); [PATTERNS.md](PATTERNS.md) (patterns A–F).

**What Dragon Fury already has** (clone at `/home/claude/dbz3-android`, v0.3.0, DF patches
`0000`–`0048`): `dbz3_rt_direct`, `dbz3_direct_resolve_texture`/`_skip_memory`, `dbz3_clear_to_1x`,
`dbz3_hoist_uploads`, `dbz3_resolve_early_transition`, `dbz3_rt_elide_restores`,
`dbz3_skip_depth_restore`, `dbz3_spec_texture_signs`, `dbz3_frameskip`, `dbz3_frame_cap` (30/60),
`dbz3_resolution_scale` (1x–3x), the perf line, pass ends, `.dfc` capture + timing,
`GpuStatsSampler`, `controles.log`, `LogExporter`, `nativeSetCvars`.
**It does not have:** `RenderSelfTest` (nor `nativeGetCvar`, nor `freeze_game`),
`draw_resolution_percent`, `dbz3_resolve_dedupe`, `dbz3_skip_null_draws`,
`dbz3_discard_full_overwrite`, `dbz3_render_into_texture`, `dbz3_rt_keep_*`,
`dbz3_rt_direct_drop_transfers`, `TurnipSupport`, diagnostics `0055`–`0062`, or 120 FPS.
`GameActivity.requestSixtyHz` exists there too.

The Dragon Burst patches were written against the BL SDK: in Dragon Fury they need adjustments where
BL changed the SDK (as happened the other way round with `0000`–`0048`).

---

## 2. Recommended order for Budokai 3 today

The lesson of [NATIVE_RENDERER.md §12](NATIVE_RENDERER.md#12-making-the-process-faster-for-the-next-game):
patches `0073`–`0090` were 18 rounds of build → device → zip → fix for the native steps of **one**
game, tied to its shader hashes and working only at 1x. What paid back most per hour were the
**generic** steps that remove emulation waste: written once, they serve any game at any resolution.
Budokai 3 already runs at 59.9 FPS on the RP5 on the emulated path alone (GPU ~14.5 ms) and at 22–24
FPS on the RG Cube (GPU 42–44 ms); it may **not need** a native renderer. Order:

**Step 1. Generic waste removal, as a default bundle.** What each switch does:

| Switch (cvar) | Patch | What it does | In DF |
|---|---|---|---|
| `dbz3_resolve_dedupe` | 0068, 0069 | **dedupe**: a resolve with no draws since the previous one, same parameters, to a destination that already holds that image, is skipped. **No reader**: a destination read **only by skipped draws** for 120 writes stops being resolved; a drawn draw reading it again re-enables it (that frame uses the old content). Writes with no reader at all do not count (0069: on the RP5, 100F9000 had no reader for 2 s between rounds and was read again). | no |
| `dbz3_skip_null_draws` | 0068 | null draws: no color, no depth/stencil, no memexport, outside occlusion queries (24 points per frame in BL). | no |
| `dbz3_discard_full_overwrite` | 0070 | a pass that starts with an opaque quad covering the scissor does not load color (`loadOp` DONT_CARE, area = scissor). Saves bandwidth on tile-based GPUs. | no |
| `dbz3_clear_to_1x` | DF 0041/0042 (BL: 0059) | the XDK's 4x `Clear()` drawn directly at 1x (pattern A). Mali: transfer 8.7 → 0.8 ms in DBZ3. | yes |
| `dbz3_rt_direct` | DF 0028/0029 | each render target configuration keeps its own image, no transfers. The largest single gain of the port. | yes |
| `dbz3_rt_direct_drop_transfers`, `dbz3_rt_direct_clear_siblings` | 0073 | the two parts of direct mode that had no switch: dropping transfers between images and clearing sibling images. | no |
| `dbz3_rt_keep_dd/cd/dc/cc` | 0075, 0076 | keep **one kind** of transfer (depth/color → depth/color) with direct mode on. In BL only `dc` (depth → color) is needed: the game reads depth as color through the EDRAM, and it shows only in scenes with a distant background (the blur depends on it). `dbz3_rt_keep_dc` on by default (0076). Cost: ~3 ms on the RP5, ~8 ms on Mali. 0078/0079 split by pair (`dbz3_rt_dc_base0_to_pitch13/16`, `dbz3_rt_dc_other`): only D@0 → C pitch 16 changes the image in BL. | no |
| `dbz3_skip_depth_restore` | DF 0045/0046 | skips the depth-as-color restore (PS ADCA…) that direct mode makes useless (patterns B/C). | yes |
| `dbz3_rt_elide_restores` | DF 0032 | skips full-screen restore draws that re-read a resolve of this frame into the same RT. In BL it is **Adreno only** (on Mali one part of direct mode made a fighter disappear). | yes |
| `dbz3_hoist_uploads` + `dbz3_resolve_early_transition` | DF 0033/0043/0044 | uploads before the pass + early transition of the resolved texture. **Together**: on DBZ3's Mali, pass ends 73 → ~33/frame, drawing 52 → 29 ms; each alone gave nothing. | yes |
| `dbz3_direct_resolve_skip_memory` | DF 0020/0021/0038 | the resolve writes the texture by imageStore and skips guest memory when the CPU does not read it. | yes |
| `dbz3_render_into_texture` (step 4) | 0071–0074, 0078, 0079 | a pass that ends in an 8888 color resolve to a texture draws straight into it. Learns by itself from the signature of the quad that opens the pass (3 identical frames); gives up and bans the signature on another resolve, another target, the texture read in the pass, or the RT needed later. Reproduces the resolve's R/B swap (B8G8R8A8 view, 0073), accepts textures without STORAGE (0074), runs with render passes on the Qualcomm driver without dynamic rendering (0078). Off on Turnip (0077). Mali: ~4–5 ms; RP5: 22–25 → 18 ms GPU. | no |

For the self-test to work every switch in the list must be `HotReload` (`0072` did that for the
direct mode parts).

**Step 2. Measure.** One fight with "Performance diagnostics" on, a 2-frame capture, the self-test,
Export logs, on each device. Read `gpu_ms` and the categories of the perf line, and the per-draw time
in `.dfc.timing.txt` (`python3 -m optxbox timeline capture.dfc --draws`).

**Step 3. Native renderer only if a pass is still at the top of the timing.** Only passes still at
the top of the per-draw timing after step 1 are candidates for a game-specific step. If one is
written, write it against a **shape** the SDK detects (like step 4), not against the game's hashes,
with scaled sample positions from the start (`X = a·(i + 0.5) + f·k`, see §6).

---

## 3. Render self-test (RenderSelfTest)

Answers without a PC: **which optimization changes the image** and **how much each is worth** on
this device. Details: [DIAGNOSTICS.md §6](DIAGNOSTICS.md#6-in-game-render-self-test).

### 3.1 How it works

1. **Frozen fight.** Stores the current value of each switch it will touch and sets
   `freeze_game = true`.
2. **Reference = the current configuration** (since `0073`; before, it turned everything on, which
   hid config differences between Mali and Adreno). Switches the build does not know (`getCvar`
   empty) are left out. The config used is on the report's 4th line; below 720p it also writes
   `Resolucao interna: draw_resolution_percent=NN` (0091); with the Turnip bisect, the
   `turnip_bisect.txt` line.
3. **Noise line.** After 3.5 s, two screenshots 0.6 s apart; their difference is the noise
   (what moves even when frozen).
4. **One switch at a time**: `sem X` if it was on, `com X` if it was off. Wait 3.5 s, screenshot,
   compare, wait 4.5 s (~8 s per state, so a 5 s perf window fits inside). Last, "TUDO desligado"
   (everything off).
5. **Comparison.** `PixelCopy` of the game surface scaled to 320x180; a pixel changed if any channel
   differs by more than 24; PSNR as well. Verdict: `igual` if ≤ 2 × noise + 0.05%;
   `PEQUENA diferenca` if < 2%; `DIFERENTE` if ≥ 2%.
6. **End.** Restores every switch, writes `logs/autoteste.txt`, one 640x360 screenshot per state
   (`autoteste_NN.jpg`, 00 and 01 are the reference), and **exports the zip to `Download/` by
   itself** (the name is shown on screen).

Each state writes `autoteste: inicio '<label>'` to the session log: the perf lines between two markers
give that state's GPU ms.

### 3.2 Files and switches in Dragon Burst

- `app/src/main/java/com/dfdx047/dragonburst/game/RenderSelfTest.kt` (281 lines; the `opts` list with
  label → cvar → on/off values).
- Started from `GameOverlay.kt` (`RenderSelfTest(activity, surface) { ... }.start()`), button in
  `InGameMenu.kt` (fight only); `GameActivity.java` exposes the `SurfaceView`.
- `NativeGameState.kt`: `setCvars(Map)`, `getCvar(name)`, `logLine(line)` (JNI).
- `LogExporter.export(activity)` at the end.
- Cvars used: the table in §2, plus `dbz3_bl_native_*` (steps 1, 2, 3b, BL-specific), `freeze_game`
  and `draw_resolution_percent` (read only).

### 3.3 What Dragon Fury needs to port it

1. **`HotReload` cvars** for each switch in the list (check which DF patches already use
   `kHotReload`; the others do not change live).
2. **`nativeGetCvar`** in the JNI (DF has only `nativeSetCvars`) and a `logLine` to the session log.
3. **A way to freeze the fight.** `freeze_game` is Burst Limit's; Budokai 3 has none. Without
   freezing the noise rises and the verdict loses value (on Turnip, 17/10, "the freeze did not hold
   the image: Goku moved between screenshots"). To be decided there.
4. **Screen readback**: `PixelCopy` of the game's `SurfaceView`.
5. Automatic **export** (`LogExporter` already exists in DF).
6. The switch list with DF's switches (no `dbz3_bl_native_*`) plus whatever enters today.

**Rule** ([PORTING_GUIDE.md §13](PORTING_GUIDE.md#13-fixed-rule-for-every-port), item 6): the
self-test is **the default test after every build**; the normal log and the capture stay, because
they are what **finds** a problem (whole session, frame map, cost per draw); the self-test is what
**proves** a change is safe. Developer options (per-step switches, capture, bisect) may be hidden
behind a developer mode, but their code and cvars stay.

---

## 4. Detailed logs

Reference: [DIAGNOSTICS.md](DIAGNOSTICS.md). Every line starts with `dbz3: `. Performance tests always
with **Detailed log off** (in DBZ3 the debug level wrote 222,000 lines in ~6 min).

| Diagnostic | What it answers | Source | In DF |
|---|---|---|---|
| `perf` line every 5 s | fps, GPU ms per frame and per category, resolves, passes, draws | DF 0016/0017/0018/0022 | yes |
| `fins de passe` | what breaks the render passes | DF 0033/0043 | yes |
| 2-frame `.dfc` capture | registers, draws, resolves, shaders, memory | DF 0027 | yes |
| Resolve readback, texture events, draw outcomes in the capture | what the GPU actually drew, texture lifetime, which draws ran | 0058, 0061, 0062 | no |
| Per-draw time (`.dfc.timing.txt`) | which shaders and passes cost most | DF 0034 | yes |
| `rt_direct:` line | resolves and restores removed by direct mode | DF 0032 | yes |
| Native renderer / step 4 / transfer lines | whether each step is active and why not | 0065–0079 | no |
| Startup and hang (`gpu-diag`, `VdSwap`, `esperas longas`) | whether the game hung and on what | 0055/0056 | no |
| `gpu_stats.log` | GPU clock, load and temperature from the kernel | `GpuStatsSampler` | yes |
| `controles.log` | layout switches and fight/menu detection | `HelperEngine` | yes |
| Self-test | which optimization changes the image and its worth | `RenderSelfTest` | no |
| **Export logs** | everything in one zip in `Download/`, no adb | `LogExporter` | yes |

**Key formats.**

```
dbz3: perf fps=… frames=… window=…s max_frame_ms=… backend=vulkan cfg=scale:…x… msaa:… cp_wait=…ms/f
    gpu_ms avg=… max=… >16.7=N >20=N
    | outros=…ms desenho=…ms/Np transfer=…ms/Np resolve=…ms/Np texturas=…ms/Np swap=…ms/Np draws=N
    | pior: … | resolves=R/f (X Mpx, atalho=…, sem_memoria=…) WxH:n … | cargas=…
dbz3: fins de passe N/f | <cause>:<line> X/f | …
dbz3: rt_direct: N resolves eliminados, M restauros ignorados (600 frames)
dbz3: perfil por draw: N draws, X ms (custo fixo por passe Y ms) | PS <hash> Xms/Nd | …
dbz3: gpu-diag t=…s frames=… irq_vblank=… irq_cp=… cp_counter=… ring_rptr=… ring_wptr=… vblank_hz=…
dbz3: esperas longas (>= Ns): …
dbz3: GPU: SoC … Adreno … (…) Turnip <level> [TU_DEBUG=…] kgsl=… driver=…
dbz3: render nativo: N draws nulos, M resolves repetidos e K sem leitor saltados (D destinos sem leitor agora)
dbz3: resolves: <address> (N KB) sem leitor ha 120 escritas, deixa de ser resolvido
dbz3: passe sem carregar a cor (WxH em WxH; N ate agora)
dbz3: passo 4: N assinaturas (R prontas, B banidas), F feitos, D desistencias; aprender falhou: …; inicio falhou: …
dbz3: rt_direct transferencia saltada/mantida: C0@0 pitch16 1x -> D0@0 pitch16 1x
```

Reading the perf line: `gpu_ms` against the budget (16.7 ms for 60, 33.3 for 30, **8.3 for 120**);
high `desenho` → heavy shaders or pass ends inside scenes; high `resolve` → each copy closes the pass
(on tile-based GPUs that is the cost); high `transfer` → copies between configurations or a 4x
`Clear()`; high `texturas` → loads in the middle of the game; high `cp_wait` with GPU headroom → the
GPU is not the bottleneck. If a step is on and none of its lines appear, it never activated.

Tools: `optxbox timeline`, `optxbox analyze --device mali`, `optxbox report` (reads the zip);
`tools/dfc_textures.py --resolves` (one PNG per resolve) and `--eventos --addr X` (timeline) need
records 8–10 (`0058`, `0061`, `0062`).

---

## 5. Shadow

### 5.1 What was measured in Burst Limit ([NATIVE_RENDERER.md §7.11](NATIVE_RENDERER.md#711-the-shadow-map-pass-measured-left-alone))

- **Map:** two **complementary, not redundant** clears (1x pitch 1040, strip x 960..1024 = 64x1024;
  4x pitch 520, 480x512 at 4x = 960x1024; together 1024x1024: the XDK's split), 27–29 draws of the
  two fighters (30–34k indices, 8% of the frame's) into a 1024x1024 8888 target with depth at D@832,
  and one resolve to 0ECB9000, sampled by 14 stage draws per frame.
- **Cost on the RP5** (per-draw timing of 5 captures): draws **0.47–0.78 ms/frame, 3–7% of draw
  time**, each close to the per-draw floor (vertex/overhead bound, not fill bound); clears 0.1 ms;
  resolve ≤ ~0.5 ms.
- **Options weighed and dropped:** shadow at 512x512 would save ≤ 0.4–0.5 ms with softer shadows
  (only clears and resolve scale): not worth an option. Dropping the 4x clear: not redundant. Step 4
  on the pass: would save the copy (≤ 0.5 ms), but the pass opens with **two clear rects**, not one
  opaque quad, so step 4 does not learn it.
- **Decision:** nothing shipped; no "shadow" option in the launcher. Heavy-scene time (18–20 ms) is
  elsewhere (scene passes, resolves).
- **Mali:** the capture shows 15–16 ms in the shadow draws (10–13%), but Mali per-draw timing in
  capture mode is inflated (one tile flush per timed draw). Use an A/B of the perf line on the RG Cube.

### 5.2 How to measure the same in Budokai 3

1. A 2-frame capture in a fight; `python3 -m optxbox timeline capture.dfc --draws`.
2. **Find the pass:** look for the shadow/silhouette render target (square size, its own pitch,
   before the scene). Dragon Fury's ESTADO already shows a candidate: per fighter, a **512x512 pass
   (pitch 560, 21 draws)** "fighter silhouette for the outline/aura" → 1E2D3000, with 512x512
   resolves in the counts. Check whether B3 also has a real shadow map.
3. **Sum the time:** that pass's draws in `.dfc.timing.txt` (`draw ms above_minimum ...`), on frame
   1 (frame 0 has the readbacks and is inflated). Divide by the frame's draw time. If
   `above_minimum` is small for all of them, the pass is vertex bound and a lower resolution will not
   help.
4. **Clears:** if there are several, check whether they are complementary (as in BL) before cutting.
5. **Readers:** who reads the pass's resolve (in the timeline); if only skipped draws do,
   `dbz3_resolve_dedupe` already removes it.
6. **Step 4:** check whether the pass opens with an opaque quad (step 4 learns it) or with clears
   (it does not).

### 5.3 When to expose "shadow resolution" as an option

Only if the pass is fill bound (time well above the per-draw floor) **and** takes a large share of
the frame. The likely target is Mali: there the capture timing is inflated, so the decision comes
from an **A/B of the perf line** on the RG Cube (same scene, with and without the smaller shadow).
There is no ready cvar to lower the shadow resolution; it would be new work, and on BL's RP5 it was
not worth it.

---

## 6. Resolution

### 6.1 `draw_resolution_percent` on Vulkan (0089)

The BL fork had rendering below 1x only on D3D12. `0089` brings it to Vulkan with the same design:
the render targets keep their 1x size and the game is drawn into their **top-left corner**. Viewport
and scissor scaled (scissor outwards); `GetResolveInfo` with the percent (resolve rectangle and
destination in the same corner); textures made from resolved data (2D, 1 level, outside the mip
tail) created and loaded from that corner at the smaller size
(`IsDownscaledResolveSupportedForFormat`); the frontbuffer at the smaller size (the presenter
stretches it, FSR 1 included); `ps_param_gen` of the SPIR-V translator in guest pixels; occlusion
samples normalized; the "no color load" area in host pixels. Fixed at startup. Logs:
`Rendering below 1x: 67% (858x483 of 1280x720)` and `dbz3: resolucao interna 858x483 (escala 1x1, 67%)`.

**Resolutions offered:** 480p (67%, 858x483), 540p (75%, 960x540), 720p (native), 2K/1440p (2x),
4K/2160p (3x). **No 1080p:** it would be 1.5x; above 100% the 1x render targets overflow the EDRAM
and Xenia only scales by whole numbers. Combining 2x with 75% (= 1920x1080) touches the scaled
resolve buffer, never tested on Vulkan. The launcher says so instead of faking it.
DF today: only `dbz3_resolution_scale` 1–3.

### 6.2 The RG Cube lesson and 0091

With `0089` alone, at 540p the Cube stayed at **20–24 FPS, no gain**: drawing 17–23 ms, resolve
12–14 ms, textures 8–9 ms (11–13 loads/frame), against drawing 27–37, resolve 7–10 and textures ~0 at
720p with the native renderer. The saved pixels were eaten by the steps `0089` turned off outside
1x — **including the resolve → texture shortcut and its skip-memory mode**, which in Dragon Fury are
the largest gain after `rt_direct`. So: **in DF, `0089` without `0091` will probably be slower.**

`0091-native-steps-below-1x`:

- **Resolve → texture shortcut, skip-memory mode and step 4 — exact at any percent** (texel-for-texel
  copies from the corner of the RT). The bug was **guest vs host size**: they looked the texture up
  by the resolve rectangle (960x544, host) and compared the destination pitch (1280, guest); the
  texture is keyed by the guest size (1280x720) and is `scaled_resolve` (960x540). `ResolveInfo` now
  also carries the guest rectangle (`dbz3_guest_width/height`), textures are found with it, written
  sizes are the host ones (`Dbz3TextureWidth/Height`), and step 4's framebuffer is the texture's host
  extent (it was 544 rows for a 540-row image).
- **Steps that redo the game's math** (step 1, 2, contour, composite): exact only where the host
  sizes are exact. **75%** (960x540, 480x270): all. **67%** (857.6 → 858, 482.4 → 483): the game
  itself drops a row per full-screen pass from row 402 on; only the copies stay on.
- **Downsample and blur:** the VS offsets land at `f·k` host texels (75%: 0.75 / 1.5 / 2.25 / 3 /
  3.75); a `SCALED` variant with a hand-written bilinear.
- **Per-percent gate:** `Dbz3NativeStepsAtPercent(p)` — 75%: all; 67%: only the shortcut and step 4;
  60%: all but downsample and blur; 50%: all but the contour. Startup line:
  `dbz3: render nativo: a 75% ficam ligados ...; desligados ...`.
- **Counter bug:** the "1280x720f6" loads were not 720p textures; the line printed the guest size.
  `0091` prints the host size (`960x540f6`).
- Validated off the device (`tools/ref_below1x.py`): 100% and 75% with 0 different pixels; 67%
  different in every math step.

**For Budokai 3:** its frame sizes (1280x720, 320x184, 160x96, 80x48, 512x512) are all exact at 75%
(960x540, 240x138, 120x72, 60x36, 384x384). Prefer 540p (75%) or 60% (768x432) over 480p (67%).

### 6.3 Presets with recommended processors (Dragon Burst)

| Preset | Resolution | Game effects | FPS | Present | Aniso | Recommended for |
|---|---|---|---|---|---|---|
| Minimum | 480p | none | 30 | bilinear | game | Helio G99, Snapdragon 4xx/6xx (Adreno 610–616), Unisoc T6xx (Mali-G52) |
| Light | 540p | none | 30 | FSR 1 | game | Mali-G57 MC4 (Unisoc T770, RG Cube), SD 720G/750G/695/845, Dimensity 700–1080 |
| Balanced | 720p | depth of field + glow | 60 | bilinear | 4x | SD 855/865/870/888 (RP5), 778G, 7 Gen 1/7+ Gen 2, Dimensity 1100/1200, Tensor |
| High | 720p | all | 60 | FSR 1 | 16x | SD 8 Gen 1/8+ Gen 1/8 Gen 2 (Odin 2/Mini/Portal), 8s Gen 3, 7+ Gen 3, Dimensity 8100–9400, Exynos 2200/2400 |
| Ultra | 1440p | depth of field + motion blur | 60 | bilinear | 16x | SD 8 Gen 3/8 Elite (Odin 3) |

The recommendation comes from the Adreno (`TurnipSupport`'s `SOC_MODEL` → Adreno table) or from
`SOC_MODEL` (MediaTek MTxxxx, Unisoc Txxx/UMS, Exynos S5E, Tensor). "Custom" when something is changed
by hand. The native renderer stays on in all of them. Ultra was not measured. Minimum may move to
540p or 60% if the test confirms 480p is slower than 540p.

---

## 7. 120 FPS

**Fixed rule** ([PORTING_GUIDE.md §13](PORTING_GUIDE.md#13-fixed-rule-for-every-port), item 2): a
120 FPS mode (or the display maximum), even if the original game lacks it: unlock the game's frame
limit (vblank / swap interval) **and fix everything that depends on a fixed time per frame** (physics,
animations, timers, per-tick logic). Without that the game runs fast; the mode is enabled only once
the logic is validated.

**Status in Dragon Burst:**

- The launcher offers 30 / 60 / 120 (native) / 120 (interpolated); the two 120 options appear only on
  110 Hz+ screens (patch 0092, [FRAME_RATE.md](FRAME_RATE.md)).
- **Android side:** until 0092, `GameActivity.requestSixtyHz` **always forced 60 Hz**
  (`preferredRefreshRate = 60`, the 60 Hz mode by id, `Surface.setFrameRate(60,
  FRAME_RATE_COMPATIBILITY_FIXED_SOURCE)`), whatever `frame_rate` was, so 120 never reached the
  screen. Now `requestDisplayRate(hz)` follows the output rate with the same method. Dragon Fury has
  the same 60 Hz code (its ESTADO: "120 Hz presenting the same frame", and the 8/25 ms judder on a
  120 Hz screen that led to requesting 60 Hz) and needs the same change.
- Budget: a real 120 FPS needs ≤ 8.3 ms GPU per frame; the RP5 is at ~13.5–14.5 ms in BL and
  ~14.5 ms in DBZ3. Hence interpolation as an option.

In Dragon Fury: `dbz3_frame_cap` takes only 30/60 and `dbz3_frameskip` provides 30. Budokai 3's
frame limit and what depends on a fixed frame time are still to be found.

### 120 FPS — Dragon Burst implementation details

Full write-up: [FRAME_RATE.md](FRAME_RATE.md). In short:

- **Native 120** (`frame_rate = "120"`): the game's frame interval goes to 1 and the guest vblank to
  120 Hz, so the game renders 120 distinct frames. Burst Limit's simulation follows real time (the PC
  build offers 120/144/unlocked with fixes for the pause gate, play time and cutscene clocks), so the
  speed stays normal by design; it is marked experimental (not checked on our side for cutscenes and
  online, and it needs ≤ 8.3 ms of GPU per frame).
- **Interpolated 120** (`frame_rate = "60"` + `dbz3_frame_interpolation`): SDK patch 0092 generates a
  frame halfway between each two game frames in the Vulkan presenter, on the guest output before
  FSR: symmetric block motion search (1/16 then 1/4 resolution, luma + chroma), per-pixel choice
  among block vectors with a coherence check, unchanged pixels kept (HUD), scene cuts and occlusions
  fall back. Both frames are queued to a FIFO swapchain, which spaces them by one vblank; one display
  frame (8.3 ms) of latency. Estimated 1-1.5 ms on the Odin 3, 2-4 ms on an Adreno 650.
- Perf line: `game_fps=` and `presented_fps=`, plus `interp=gerados:N sem_gerar:N gpu:X.XXms
  recurso:X% cortes:N`. Self-test: an `Apresentacao:` line with the present mode, display Hz and
  interpolation state.
- For Dragon Fury: the SDK part and the app shell (`requestDisplayRate`, `DisplayRates`,
  `FrameMode`, the two JNI calls) carry over as they are; interpolated 120 needs only a steady 60;
  native 120 needs Budokai 3's fixed per-frame steps found first.

---

## 8. Turnip

- **A650 (RP5):** with Turnip (v26.3.0-R6, v25.3.0-R11) BL shows the same symptom Dragon Fury saw:
  olive background, fighters with normal-like colors, and with "resolve without memory" off, striped
  textures. Geometry right; independent of the optimizations (even "everything off"). `0077` creates
  textures as Xenia does on Turnip and turns step 4 off there, but it was not the cause.
- **Bisect** (Drivers tab): each start with an alternative driver applies one step of
  `TurnipSupport.BISECT` — 12 steps: 0 baseline, 1 no dynamic rendering/stencil export, 2–4 ir3
  nopreamble/nouboopt/nofp16, 5 sysmem, 6 noubwc+nolrz, 7 BC decompression, 8 single 512 MB buffer,
  9 no robustBufferAccess/robustness2, 10 flushall+syncdraw, 11 depth float32. Written to
  `logs/turnip_bisect.txt` and to the top of `autoteste.txt`.
- **`drivers/TurnipSupport.java`:** `SOC_MODEL` → Adreno → generation → stable/experimental/
  unsupported, in the Drivers tab; automatic `TU_DEBUG=sysmem` on A830 and A710/720/722;
  `FD_DEV_FEATURES` on Samsung A740; a guard against a driver that kills the game within 30 s (the
  next start uses the system driver); a `GPU: ...` logcat line; pipeline cache per driver (`0076`).
- Details: [TURNIP.md §7–8](TURNIP.md).

---

## 9. Lessons

Condensed from [NATIVE_RENDERER.md §7.9, §9](NATIVE_RENDERER.md#9-lessons-learned).

1. **Never edit a published patch.** `apply-patches.sh` marks it applied; the fix to `0066` was lost
   and had to ship as `0067`.
2. **Detect dynamic rendering before relying on it.** The Adreno 650 driver is Vulkan 1.1; step 4
   needed render passes (`0078`).
3. **"No reader" is not "dead".** Only reads by skipped draws count (`0069`).
4. **The self-test catches what one device hides.** The missing fighter on Mali did not appear on the
   RP5; each direct-mode part became a live switch (`0072`).
5. **Confirm the capture's assumptions in the new game** (e.g. nothing draws between the depth
   resolve and the quad).
6. **Learn, then act.** Steps observe the normal path, store the destination and only then replace
   it, with a fallback on any mismatch.
7. **A resolve is not just a copy (BGRA / R/B swap).** `RB_COPY_DEST_INFO` can swap R/B, endianness
   or apply an exponent; step 4 sat idle for a day because of `copy_dest_swap = 1` (`0073`).
8. **Skipped-quad rule:** before skipping a quad, check in the frame map whether a later draw
   **loads** its render target (`tools/rt_after_quad.py`); if one does, the compute must also write
   the RT, or the pass is not skipped.
9. **Stale marks:** `0086` cleared step 4's "RT without the image" mark on a skipped quad and the
   final image became the blurred glow only; `0087` undid it.
10. **Barriers:** a compute reading a texture written by step 4, a copy or another compute needs a
    barrier for color-attachment/copy/compute writes (`0088`; without it, a yellow image).
11. **When two optimizations break the image the same way, suspect what they share** (both read the
    same texture without a barrier). And measure a pass's share before optimizing it (shadow 3–7%).
12. **Below 1x the size comes from the texture**, not from the resolve or constants: 1280x720 (key),
    960x540 (image), 960x544 (resolve rectangle).
13. **Direct-mode transfers:** test **each kind** in the self-test; the game may read depth as color
    through the EDRAM, and it only shows in scenes with a distant background.

---

## 10. Short checklist for today's update

- [ ] Bring the generic ones into DF: `0068` (dedupe + null draws; without `post_lite`, which is BL's),
  `0069`, `0070`, `0071`–`0074` + `0078`/`0079` (step 4), `0073`/`0075`/`0076` (direct mode parts,
  `keep_*`), `0072` (`HotReload` switches), `0077` (step 4 off on Turnip).
- [ ] Self-test in DF: `RenderSelfTest` + `nativeGetCvar` + fight freeze + automatic export.
- [ ] Run the self-test on the RP5 and RG Cube: all `igual`; if a `sem transferencias ...`/`com ...`
  line changes, set the default `keep_*` per kind.
- [ ] Diagnostics: at least `0058` (resolve readback) and the step 4/dedupe lines.
- [ ] Measure (perf + capture + timing): find the top pass; only then think about a native step.
- [ ] 512x512 shadow/silhouette: sum its draw time; on Mali, A/B with the perf line.
- [ ] Resolution: `0089` **together with** `0091`; offer 540p (75%) and do not rely on 480p (67%);
  check the `Rendering below 1x` lines and `cargas` near 0 at 540p.
- [ ] Presets by SoC (table in §6.3) adjusted to B3 measurements.
- [ ] 120 FPS: display mode follows the FPS (do not force 60 Hz); real 120 only with the timing logic
  fixed; interpolation as an option ([FRAME_RATE.md](FRAME_RATE.md) §7).
- [ ] Developer options behind a developer mode, if needed.
- [ ] Final logs export from each device kept with the date.
