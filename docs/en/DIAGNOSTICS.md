# Diagnostics: Logs Every Port Must Have

**English** · [Português (Brasil)](../pt-BR/DIAGNOSTICO.md)

This document lists the logs, captures and in-game tests that an Android port of a recompiled
Xbox 360 game must provide, and explains how to read each one. They are the measurement behind every
decision in [PORTING_GUIDE.md](PORTING_GUIDE.md) and [NATIVE_RENDERER.md](NATIVE_RENDERER.md), and
the input that OptXbox reads ([TOOL.md](TOOL.md)). The reference implementation is Dragon Burst
(SDK patches and launcher), built on the Dragon Fury instrumentation.

## Contents

1. [Required diagnostics](#1-required-diagnostics)
2. [Runtime log lines](#2-runtime-log-lines)
3. [Native renderer log lines](#3-native-renderer-log-lines)
4. [Frame capture (.dfc)](#4-frame-capture-dfc)
5. [App-side log files](#5-app-side-log-files)
6. [In-game render self-test](#6-in-game-render-self-test)
7. [Export logs](#7-export-logs)
8. [What to send when reporting a problem](#8-what-to-send-when-reporting-a-problem)

---

## 1. Required diagnostics

| Diagnostic | What it answers | Reference |
|---|---|---|
| `perf` line every 5 s | fps, GPU ms per frame and per category, resolves, passes, draws | DBZ3 patches 0016/0017/0018/0022 |
| `fins de passe` line | what breaks the render passes | DBZ3 0033/0043 |
| Two-frame capture `.dfc` | the whole frame: registers, draws, resolves, shaders, memory | DBZ3 0027 |
| Resolve readback, texture events, draw outcomes in the capture | what the GPU actually drew, texture lifetime, which draws ran | Dragon Burst 0058, 0061, 0062 |
| GPU time per draw (`.dfc.timing.txt`) | which shaders and passes cost the most | DBZ3 0034 |
| `rt_direct:` line | how many resolves and restores the direct render targets remove | DBZ3 0032 |
| Native renderer lines | whether each native step is active, and why not | Dragon Burst 0065–0072 |
| Startup and wait diagnostics | whether the game is hung and on what | Dragon Burst 0055/0056 |
| `gpu_stats.log` | GPU clock, load and temperature from the kernel | launcher (`GpuStatsSampler`) |
| `controles.log` | touch layout switches and fight/menu detection | launcher (`HelperEngine`) |
| In-game render self-test | which optimization changes the image, and what each is worth | launcher (`RenderSelfTest`) |
| **Export logs** button | everything above in one zip in `Download/`, without adb | launcher (`LogExporter`) |

The performance lines are written only with **Performance diagnostics** on (launcher, Debug tab;
cvar `dbz3_perf_logging`), which also starts `gpu_stats.log` and `controles.log`. Run performance
tests with **Detailed log** off: in DBZ3 a debug-level log wrote 222,000 lines in ~6 minutes.

All runtime lines start with the prefix `dbz3: ` (kept in Dragon Burst on purpose). They are in
Portuguese; the text in this document gives the meaning of each one.

---

## 2. Runtime log lines

### 2.1 Performance line (every 5 s)

```
dbz3: perf fps=… frames=… window=…s max_frame_ms=… backend=vulkan cfg=scale:…x… msaa:… cp_wait=…ms/f
    gpu_ms avg=… max=… >16.7=N >20=N
    | outros=…ms desenho=…ms/Np transfer=…ms/Np resolve=…ms/Np texturas=…ms/Np swap=…ms/Np draws=N
    | pior: … | resolves=R/f (X Mpx, atalho=…, sem_memoria=…) WxH:n … | cargas=…
```

| Field | Meaning |
|---|---|
| `fps`, `frames`, `window` | frames presented in the window and its length |
| `max_frame_ms` | worst frame of the window |
| `cp_wait` | time the command processor waited per frame (if the GPU is well under budget and fps is still low, the problem is not the GPU) |
| `gpu_ms avg/max` | GPU time per frame from Vulkan timestamps; `>16.7` and `>20` count frames above those limits |
| `desenho` | render passes with draws, including the cost of loading and storing tiles in each pass |
| `resolve` | EDRAM → memory/texture copies **and** the pass break and GPU drain each one forces |
| `transfer` | copies between render target configurations that share EDRAM (ownership) |
| `texturas` | texture upload/untile, including textures read back after a resolve |
| `swap` | presentation (presenter, scaling, FSR) |
| `outros` | the rest (loose barriers, compute outside passes) |
| `/Np` | number of passes of that category per frame |
| `pior:` | categories of the worst frame of the window |
| `resolves=R/f` | resolves per frame, megapixels, how many used the direct-to-texture shortcut (`atalho`) and how many skipped guest memory (`sem_memoria`), then counts by size |
| `cargas` | texture loads per frame |

How to read it, in order:

1. **gpu_ms** against the budget (16.7 ms for 60 fps, 33.3 ms for 30).
2. **Categories:** high `desenho` → heavy shaders or many pass ends in the middle of scenes; high
   `resolve` → each screen copy closes the pass (on a tile-based GPU that is the cost, not the copy);
   high `transfer` → copies between configurations that share EDRAM, or a 4x `Clear()` that must go
   to 1x; high `texturas` → texture loads or decompression in the middle of the game.
3. **Pass ends** (next line).

### 2.2 Pass ends by cause

```
dbz3: fins de passe N/f | <cause>:<line> X/f | …
```

The number of render pass ends per frame and their causes: `barreira de imagem (amostrar)` (image
barrier to sample a texture), `barreira de imagem (render target)`, `mudanca_de_render_target`,
`barreira de buffer (upload)`, or a source line. Image barriers name their destination (sample, load,
copy, general, render target, since DBZ3 0043). This was the diagnostic that made the most difference
in DBZ3: on tile-based GPUs, passes per frame tracked fps more closely than any other metric.

### 2.3 Other performance lines

| Line | Meaning |
|---|---|
| `dbz3: perfil por draw: N draws, X ms (custo fixo por passe Y ms) \| PS <hash> Xms/Nd \| …` | GPU time per pixel shader during a capture (each draw in its own pass, so inflated) |
| `dbz3: rt_direct: N resolves eliminados, M restauros ignorados (600 frames)` | resolves removed and restore draws skipped by the direct render targets |
| `dbz3: tiron <ms> ms (vulkan cp_wait <ms> ms) \| …` | a hitch (frame above 34 ms) with the time spent in shaders, pipelines, placeholder pipelines, render target transfers, textures and GPU wait; `tiron congelado` for frames hidden by asynchronous compilation |
| `dbz3: sinais de textura como spec constants: …, LOD implicito: …` | whether the specialized shaders (0035) are active |
| `dbz3: atalho resolve->textura nao aplicado (motivo N) dest=…` | why a resolve did not use the direct-to-texture shortcut (for example 6: texture does not exist yet, normal on the first frame) |
| `dbz3: swap fb=… fetch: base=… fmt=… …` | each new variant of the frontbuffer fetch constant at swap (Dragon Burst 0060) |
| `dbz3: LOD bias dos fetch constants ignorado (diagnostico)` | the LOD bias diagnostic switch (0063) is on |

### 2.4 Startup and hang diagnostics

| Line | Meaning |
|---|---|
| `dbz3: gpu-diag t=…s frames=… irq_vblank=… irq_cp=… cp_counter=… ring_rptr=… ring_wptr=… vblank_hz=…` | every 2 s: presented frames, interrupts by source, ring buffer pointers |
| `dbz3: GPU: SoC … Adreno … (…) Turnip <level> [TU_DEBUG=…] kgsl=… driver=…` | once at startup (launcher, logcat): detected Snapdragon and Adreno, Turnip support level, automatic `TU_DEBUG`, whether `/dev/kgsl-3d0` exists, loaded driver (`sistema` = system driver); see [TURNIP.md](TURNIP.md#7-what-dragon-burst-does-2026-10-16) |
| `dbz3: VdSwap #n` | each guest swap |
| `dbz3: esperas longas (>= Ns): …` and `dbz3: espera <s>s <kind> "<thread>" …` | at 10 s and 20 s, guest threads stuck in a wait, with the object and how many signals it received |

If frames stop and a thread waits forever on an object that was signaled, the bug is in the runtime's
synchronization, not in the GPU (Dragon Burst 0054/0057).

---

## 3. Native renderer log lines

Every native step logs when it activates, logs counters periodically, and says why it cannot run.
All lines are rate-limited.

| Line | Step | Meaning |
|---|---|---|
| `render nativo: imagem final direta (N copias, M resolves saltados)` | 1 | final copies and frontbuffer resolves skipped |
| `render nativo: profundidade linear -> <address>` | 2 | destination learned |
| `render nativo: profundidade linear por compute (N frames, A=… B=…)` | 2 | active, with the constants read |
| `render nativo: profundidade linear ainda nao (N)` | 2 | not ready: 1 no single depth source, 2 no destination texture, 3 texture without STORAGE, 4 compute pipeline not ready |
| `render nativo: profundidade linear falhou (N), volta ao caminho normal` | 2 | fallback to the normal path |
| `render nativo: N draws nulos, M resolves repetidos e K sem leitor saltados (D destinos sem leitor agora)` | 3 | counters of null draws, duplicate and dead resolves |
| `resolves: <address> (N KB) sem leitor ha N escritas, deixa de ser resolvido` | 3 | a destination read only by skipped draws stops being resolved |
| `resolves: <address> voltou a ser lido, volta a ser resolvido` | 3 | a real reader came back; resolving resumes |
| `passe sem carregar a cor (WxH em WxH; N ate agora)` | 3 | passes opened with DONT_CARE color load |
| `render nativo: passes desenhados direto na textura: N (D desistencias, S assinaturas)` | 4 | passes drawn into their texture |
| `render nativo: desenho direto na textura <address> abandonado (<reason>); assinatura <sig> banida` | 4 | gave up and banned the signature (reasons: another resolve, another target before the resolve, texture read in the same pass, draw outside the area, end of frame) |
| `render nativo: o render target ainda era preciso depois do passe <sig> (<reason>); fica banido` | 4 | a later pass needed the render target contents |
| `passo 4: N assinaturas (R prontas, B banidas), F feitos, D desistencias; aprender falhou: …; inicio falhou: …` | 4 | every 3000 frames: why learning or starting failed (different resolve, other target; no prediction, banned, still learning, area, textures, not renderable) |
| `passo 4: resolve de outro alvo (base … / … pitch … vs passe … …)` | 4 | the resolve came from a different render target than the pass |
| `render nativo: pipeline BGRA ainda a compilar, passe … pelo caminho normal (N vezes)` | 4 (0073) | the R/B-swapped pass waited for the B8G8R8A8 pipeline; it goes through the render target without a ban |
| `rt_direct transferencia saltada/mantida: C0@0 pitch16 1x -> D0@0 pitch16 1x` | direct RTs (0073: each pair once) | which transfers between images direct mode drops; if one is needed, `dbz3_rt_direct_drop_transfers = false` changes the image in the self-test |

If a step is on in the launcher and none of its lines appear in the log, it never activated. That is
how the self-test of 2026-10-16 14:06 showed that step 4 had not started on the RG Cube.

---

## 4. Frame capture (.dfc)

### 4.1 Taking a capture

In-game menu (Back + Start, or the pause button) → **System** → **Capture 2 frames**. The next two
frames are written to `logs/capture/<date>-<time>.dfc` and go into Export logs. Take it in the scene
being studied, with the same settings as the perf measurement.

### 4.2 Format

Little-endian binary: `b"DFC1"`, then records `<u32 type><u32 size><body>`.

| Type | Name | Body |
|---|---|---|
| 1 | regs | `u32 n`, n × (`u32 index`, `u32 value`): GPU registers written since the previous record |
| 2 | draw | `u32 prim, u32 index_count, u32 ib_32bit, u32 ib_endian, u32 ib_base, u32 ib_size, u64 vs_hash, u64 ps_hash, u32 draw_index` |
| 3 | copy | resolve, with the current register state (`RB_COPY_*`, scissor); the previous draw with `RB_MODECONTROL = 6` is the resolve rectangle |
| 4 | swap | `u32 frontbuffer, u32 width, u32 height, u32 frame_index` (since 0060 preceded by the swap registers) |
| 5 | shader | `u32 type (0 VS, 1 PS), u64 hash, u32 n_dwords`, Xenos ucode dwords |
| 6 | memory | `u32 physical address, u32 n`, n bytes of guest memory read by the following draws (vertices, indices, textures) |
| 7 | text | UTF-8 comment (for example `dbz3 capture frames=2 resolve_readback=1`) |
| 8 | resolve readback | `u32 physical address, u32 len`, bytes the previous copy wrote, read back from the GPU (first captured frame only, up to 160 MB) |
| 9 | texture event | `u32 kind (1 load, 2 invalidation), u32 base, u32 w, u32 h, u32 format, u32 flags` (flags: bit 0 base, 1 mips, 2 replacement, 3 scaled; invalidation: bit 4 by the GPU) |
| 10 | draw outcome | `u32 draw_index, u32 line of the return in IssueDraw, u32 result` |

Hashes are Xenia's (`ucode_data_hash`), the same ones the runtime switches use.

Optional: `<capture>.dfc.timing.txt`, one line per captured draw,
`draw ms above_minimum vs ps prim indices rt_pitch rt_base msaa`, measured with each draw in its own
pass.

### 4.3 Analysis tools

| Command | Output |
|---|---|
| `python3 -m optxbox timeline capture.dfc [--frame N] [--draws]` | pass map: passes per render target configuration, resolves (source, size, destination, readers), swap |
| `python3 -m optxbox analyze capture.dfc --device mali` | patterns A–D and what to try ([PATTERNS.md](PATTERNS.md)) |
| `python3 -m optxbox shaders capture.dfc --dump dir/` | ucode of each shader, disassembled if `xdisasm` exists |
| `python3 tools/dfc_parse.py capture.dfc [--draws] [--regs] [--dump-shaders] [--dump-mem]` | pass map and raw dumps (Dragon Fury / Dragon Burst tool) |
| `python3 tools/dfc_textures.py capture.dfc --out dir --resolves` | one PNG per resolve of the first frame (record 8), with the percentage of non-black pixels |
| `python3 tools/dfc_textures.py capture.dfc --out dir --eventos [--addr 0DE59000]` | timeline of resolves, texture loads and invalidations, and the draws that read them (records 9 and 10) |
| `python3 tools/dfc_textures.py capture.dfc --out dir [--draws 200-260] [--addr X]` | the textures read by the draws, decoded from captured memory (8_8_8_8, DXT1, DXT2_3, DXT4_5) |

`dfc_textures.py` needs OptXbox (a sibling folder `../optxbox`, `~/Optxbox`, or `OPTXBOX=/path`).
Without resolve readback, resolves that use the "fast mode" shortcut never reach guest memory and come
out as zeros.

---

## 5. App-side log files

All in the app's `logs/` folder.

| File | Written by | Content |
|---|---|---|
| `<app>_last.log` (`dragonburst_last.log`) | runtime | the session log; all `dbz3:` lines, plus the self-test `autoteste:` lines |
| `gpu_stats.log` | `GpuStatsSampler` | every 5 s: `HH:mm:ss clk_mhz min= avg= max= trocas= busy% avg= max= temp=…C`, sampled 4 times per second from KGSL (Adreno) or devfreq (others); a header line names the files read, or says they are not accessible |
| `controles.log` | `HelperEngine` | `troca -> luta/menus (bandeira=…)` and `troca -> mapa / fora do mapa` on layout switches; every ~0.5 s, when it changes, `battle=… free_camera=… lado=… layout=…` |
| `lutadores.bin` | `HelperEngine` | raw fighter blocks for reverse engineering of the side detection |
| `autoteste.txt`, `autoteste_NN.jpg` | `RenderSelfTest` | self-test report and one screenshot per state |
| `capture/*.dfc`, `capture/*.dfc.timing.txt` | runtime | frame captures |

`gpu_stats.log` explains stutter: compare it with `max_frame_ms` and `gpu_ms` of the same window. In
DBZ3, the GPU load did not drop with lighter options because the governor lowered the clock to keep
it high; a clock dropping at the same time as a long frame points to the governor, not to extra work.

---

## 6. In-game render self-test

The self-test answers two questions without a PC: which optimization changes the image, and how much
each one is worth on this device.

### 6.1 How to run it

1. Start an offline fight (the test refuses to start outside a fight).
2. Open the in-game menu → **System** → **Render self-test**.
3. Do not touch the device until the status line at the bottom says the test finished.
4. The logs zip is exported to `Download/` automatically; its name is shown on screen.

### 6.2 How it works

1. **Freeze.** It stores the current value of every switch it will touch and sets
   `freeze_game = true` (the fight image stays the same). Since 0073 the reference is **the current
   configuration** (it used to turn every listed optimization on, which hid config differences between
   devices); switches the build does not know are left out. The config used is on the report's 4th
   line.
2. **Reference.** After 3.5 s it takes two screenshots 0.6 s apart. Their difference is the
   **noise** (animated elements that move even when frozen).
3. **One switch flipped at a time.** For each optimization: flip only that one (`sem X` if it was on,
   `com X` if it was off), wait 3.5 s, take
   a screenshot, compare with the reference, wait 4.5 s. Each state lasts ~8 s so at least one 5 s
   perf window falls inside it. A final state turns **everything** off.
4. **Compare.** Screenshots are taken with `PixelCopy` from the game surface, scaled to 320x180
   (enough to see a missing effect, insensitive to aliasing). A pixel counts as changed if any
   channel differs by more than 24. The test also computes the PSNR.
5. **Verdict** for each state:

   | Changed pixels | Verdict |
   |---|---|
   | ≤ 2 × noise + 0.05% | `igual` (same) |
   | < 2.0% | `PEQUENA diferenca` (small difference) |
   | ≥ 2.0% | `DIFERENTE` (different) |

6. **Restore and export.** It restores every switch to the stored value, writes `logs/autoteste.txt`
   and calls Export logs.

A `DIFERENTE` with one switch **off** means that switch, when on, changes the image: it is the
probable cause of a visual bug.

### 6.3 Switches covered (Dragon Burst)

| State label | Cvar |
|---|---|
| imagem final direta (passo 1) | `dbz3_bl_native_present` |
| profundidade linear por compute (passo 2) | `dbz3_bl_native_linear_depth` |
| resolves repetidos/sem leitor (passo 3) | `dbz3_resolve_dedupe` |
| draws nulos (passo 3) | `dbz3_skip_null_draws` |
| preparacao do motion blur (passo 3) | `dbz3_bl_native_post_lite` |
| passe sem carregar a cor (passo 3) | `dbz3_discard_full_overwrite` |
| passes direto na textura (passo 4) | `dbz3_render_into_texture` |
| copia por desenho no atalho resolve -> textura (0095, off by default: the state is "com ...") | `dbz3_direct_resolve_draw` |
| resolves servidos pela textura do passo 4 (0096, off by default) | `dbz3_rit_serve_resolves` |
| escritas sem leitor neutras (passo 3) (0097, off by default) | `dbz3_resolve_dedupe_unread_neutral` |
| RT diretos: restauros ignorados | `dbz3_rt_elide_restores` |
| RT diretos: restauro da profundidade | `dbz3_skip_depth_restore` |
| RT diretos: Clear 4x direto em 1x | `dbz3_clear_to_1x` |
| RT diretos: transferencias saltadas (0073) | `dbz3_rt_direct_drop_transfers` |
| RT diretos: limpa as imagens irmas (0073) | `dbz3_rt_direct_clear_siblings` |
| transferencias profundidade->profundidade (0075) | `dbz3_rt_keep_dd` |
| transferencias cor->profundidade (0075) | `dbz3_rt_keep_cd` |
| transferencias profundidade->cor (0075) | `dbz3_rt_keep_dc` |
| transferencias cor->cor (0075) | `dbz3_rt_keep_cc` |
| uploads antes do passe | `dbz3_hoist_uploads` |
| resolve: leitura logo no fim | `dbz3_resolve_early_transition` |
| render targets diretos (DF) | `dbz3_rt_direct` |
| resolve sem memoria (DF) | `dbz3_direct_resolve_skip_memory` |

Every switch in the list must have the `HotReload` lifecycle, so it changes live. Dragon Burst 0072
made the direct render target parts live for this reason.

### 6.4 Reading the result

- `autoteste.txt`: one line per state, `<label> <changed>% pixels, PSNR <dB> -> <verdict>`, after the
  reference noise line.
- `autoteste_NN.jpg`: 640x360 screenshot of each state, in order (00 and 01 are the reference).
- **Performance correlation:** each state writes `autoteste: inicio '<label>'` to the session log.
  The perf lines between two of those markers give the GPU ms with that switch off; the difference
  from the reference is what that switch is worth. This is how the values in
  [NATIVE_RENDERER.md, section 8](NATIVE_RENDERER.md#8-self-test-results-2026-10-16) were obtained.

---

## 7. Export logs

Available in three places: the launcher (Debug tab, Logs), the in-game menu (System → Export logs),
and automatically at the end of the self-test. It writes `<App>-logs-YYYYMMDD-HHMMSS.zip`
(`DragonBurst-logs-…zip`) to `Download/` through MediaStore, visible over adb or MTP.

| Entry | Content |
|---|---|
| `aparelho.txt` | app version, manufacturer and model, Android version and API level, SoC and whether it is an Adreno, hardware/board, active Vulkan driver, installed drivers, game file check, mods (enabled or not), active texture pack, graphics-related `getprop` properties |
| `logcat.txt` | the app's logcat (`threadtime` format); the game runs in the same process, so it includes the runtime `dbz3` lines |
| `logs/*` | every file of the `logs/` folder (section 5) |
| `logs/capture/*.dfc` | **only the most recent** capture (it can be tens of MB) |
| `logs/capture/*.timing.txt` | every per-draw timing file (they are small) |
| `<game>.toml` (`burstlimit.toml`) | the runtime configuration written by the launcher |
| `cvars.txt` | manual overrides (can be empty) |
| `cache/*.log` | logs from the app's cache folder |

`optxbox report` reads this zip directly ([TOOL.md](TOOL.md#4-a-test-round)). It does not read
`autoteste.txt`; open that file from the zip.

---

## 8. What to send when reporting a problem

1. Turn **Performance diagnostics** on. Leave **Detailed log** off for performance reports; turn it
   on only for crashes or errors.
2. Reproduce the problem in a fixed scene, on one device.
3. If the image is wrong: take a capture during the problem, then run the render self-test in the
   same fight.
4. Export logs.
5. Send:
   - the `optxbox report` text (or the zip itself when asked, usually for a visual problem or a crash);
   - one sentence on what you saw on screen (froze, flickered, went black, wrong colors, controls);
   - the device, the time of the problem and the scene;
   - any setting you changed from the defaults.

For GPU and driver problems on devices we do not own, the player-run GPU test produces a
better report than this list: see [GPU_TEST.md](GPU_TEST.md).
