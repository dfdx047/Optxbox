# OptXbox

**English** · [Português (Brasil)](README.pt-BR.md)

Command-line tool and documentation for the **GPU optimization phase** of Android ports of statically
recompiled Xbox 360 games (ReXGlue SDK, Xenia-derived GPU emulation over Vulkan), from the emulated GPU
path to a native renderer.

Porting the code is the easy part. Almost all the time in the **Dragon Ball Z Budokai 3 HD** port
(Dragon Fury, DBZ3-Android) went into optimizing the GPU on phones with tile-based GPUs (Adreno, Mali).
The work was always the same manual loop:

> capture → read the frame timeline → recognize a pattern → write a switch → measure

OptXbox turns that loop into a few commands. Its output is Markdown (to read, or to paste into a
conversation with an AI assistant such as Claude) and JSON (for scripts), and it is deterministic: the
same capture always produces the same report. The report labels are in Portuguese.

Pure Python 3, no dependencies. Runs on the development PC (Linux/fish) and in AI sandboxes.

## Start here

**Follow the [Port Roadmap](docs/en/ROADMAP.md).** It lists the phases of a port in order —
pin the inputs, recompile, base port, diagnostics, correct image on every driver, measure, optimize,
native renderer, release — and, for each phase, what to read, what to do and when it is done.

Short version:

1. Phases 0–2: [Recompilation guide](docs/en/RECOMPILATION.md) and [Porting Guide](docs/en/PORTING_GUIDE.md).
2. Phase 3: [Diagnostics](docs/en/DIAGNOSTICS.md); optionally the [unattended autotest loop](docs/en/AUTOTEST.md).
3. Phase 4: correct image first — [TURNIP.md](docs/en/TURNIP.md) and the driver fixes already proven
   by the XenDroid emulators ([EMULATOR_LESSONS.md](docs/en/EMULATOR_LESSONS.md)).
4. Phases 5–6: [Tool guide](docs/en/TOOL.md), [Pattern Catalog](docs/en/PATTERNS.md), the ranked
   optimizations in [EMULATOR_LESSONS.md §2](docs/en/EMULATOR_LESSONS.md).
5. Phase 7: [Native Renderer method](docs/en/NATIVE_RENDERER.md).
6. Phase 8: [Frame rate](docs/en/FRAME_RATE.md) and the release checklist.

## Documentation

| Document | English | Português (Brasil) |
|---|---|---|
| **Port roadmap: every phase in order, with entry and exit criteria (start here)** | [ROADMAP.md](docs/en/ROADMAP.md) | [ROTEIRO.md](docs/pt-BR/ROTEIRO.md) |
| Lessons from field logs: unregistered code sweep, driver quirks by driverID, layout switching by game mode, stuck rumble, touch aim mode, controller mapper, audio telemetry | [FIELD_LOG_LESSONS.md](docs/en/FIELD_LOG_LESSONS.md) | [LICOES_LOGS_DE_CAMPO.md](docs/pt-BR/LICOES_LOGS_DE_CAMPO.md) |
| Lessons from the XenDroid / XenDroid Plus emulators: Turnip fixes, ranked GPU optimizations, test tooling | [EMULATOR_LESSONS.md](docs/en/EMULATOR_LESSONS.md) | [LICOES_EMULADORES.md](docs/pt-BR/LICOES_EMULADORES.md) |
| Unattended autotest loop (optional): devices on the PC test every commit and publish results to a git branch | [AUTOTEST.md](docs/en/AUTOTEST.md) | [AUTOTESTE.md](docs/pt-BR/AUTOTESTE.md) |
| Merging XenDroid Plus into our SDK: plan, lots in order, ledger per port; the shared patches are in `sdk-patches/` | [SDK_MERGE.md](docs/en/SDK_MERGE.md) | [FUSAO_SDK.md](docs/pt-BR/FUSAO_SDK.md) |
| Porting guide: Xbox 360 → Android, from project setup to the native renderer | [PORTING_GUIDE.md](docs/en/PORTING_GUIDE.md) | [GUIA_DE_PORT.md](docs/pt-BR/GUIA_DE_PORT.md) |
| Decompiling and recompiling the game for Android: XEX analysis, ReXGlue codegen, SDK patches, missing functions, NDK build, APK | [RECOMPILATION.md](docs/en/RECOMPILATION.md) | [RECOMPILACAO.md](docs/pt-BR/RECOMPILACAO.md) |
| Native renderer: step-by-step method, with the Burst Limit steps 1–4 | [NATIVE_RENDERER.md](docs/en/NATIVE_RENDERER.md) | [RENDER_NATIVO.md](docs/pt-BR/RENDER_NATIVO.md) |
| Direct3D-level renderer (Renut, from mgr-nx-deko): the game's Direct3D hooked, no EDRAM or resolves; steps M1–M3 | [D3D_RENDERER.md](docs/en/D3D_RENDERER.md) | [RENDERIZADOR_D3D.md](docs/pt-BR/RENDERIZADOR_D3D.md) |
| Diagnostics: logs, captures, in-game render self-test, Export logs | [DIAGNOSTICS.md](docs/en/DIAGNOSTICS.md) | [DIAGNOSTICO.md](docs/pt-BR/DIAGNOSTICO.md) |
| GPU test the player runs from the launcher: one test per process, crash-proof, zip + analyzer (model for every port) | [GPU_TEST.md](docs/en/GPU_TEST.md) | [TESTE_DE_GPU.md](docs/pt-BR/TESTE_DE_GPU.md) |
| Using OptXbox: test rounds and the optimization loop | [TOOL.md](docs/en/TOOL.md) | [FERRAMENTA.md](docs/pt-BR/FERRAMENTA.md) |
| Pattern catalog: A–D (XDK) and E–F (native renderer) | [PATTERNS.md](docs/en/PATTERNS.md) | [PADROES.md](docs/pt-BR/PADROES.md) |
| Turnip (Mesa) on Android: supported Snapdragons, loading, env variables, limits, what Dragon Burst does | [TURNIP.md](docs/en/TURNIP.md) | [TURNIP.md](docs/pt-BR/TURNIP.md) |
| 120 FPS: native and interpolated (frame generation in the Vulkan presenter), display mode on Android, how to port | [FRAME_RATE.md](docs/en/FRAME_RATE.md) | [TAXA_DE_QUADROS.md](docs/pt-BR/TAXA_DE_QUADROS.md) |
| Dragon Burst summary for Dragon Fury: what Burst Limit taught (self-test, logs, shadow, resolution, 120 FPS, Turnip) and the order for Budokai 3 | [BURST_LIMIT_SUMMARY.md](docs/en/BURST_LIMIT_SUMMARY.md) | [RESUMO_BURST_LIMIT.md](docs/pt-BR/RESUMO_BURST_LIMIT.md) |

## Why: the results

**Dragon Fury (Budokai 3 HD):**

- **Snapdragon 865 (Adreno 650), system driver:** from ~37 fps in a fight to **60 fps** (GPU ~14.5 ms
  per frame).
- **Unisoc T770 (Mali-G57), system driver:** from **13 to 22–24 fps** in a fight.

Most of it came from **cutting render pass breaks**, not from shaders: on a tile-based GPU each pass
end stores and reloads the screen color and depth (~0.5 ms each time on the Mali-G57 at 1280x720), and
the emulation of the Xenos EDRAM produces dozens of them per frame. On the Mali, pass ends fell from 73
to 28 per frame. The patterns that caused them (XDK `Clear()` at 4x MSAA, depth and color restores,
resolves without a reader) come from the XDK D3D library, which is what the tool looks for.

**Dragon Burst (Burst Limit):** the same optimizations carried over (Snapdragon 865: 12–16 → 41–57 fps
in a fight with effects on), and the first native renderer steps took the Mali-G57 to a 43.6 ms /
22.4 fps reference in the render self-test of 2026-10-16.

## Quick use: one test round in one command

After playing and tapping **Export logs** on each device (with the devices connected over USB):

```
cd ~/Optxbox && python3 -m optxbox report --adb
```

The command pulls the most recent zip from each device into `optxbox-logs/<serial>/`, summarizes each
device in a few dozen lines, and compares with the previous round stored in the same folder. That text
is what you paste into the conversation; the full zips are needed only when the summary is not enough to
explain a problem.

With zips already on the PC: `python3 -m optxbox report zip1.zip zip2.zip` (and `--previous old.zip` to
compare with a chosen round). For Dragon Burst add `--adb-pattern "DragonBurst-logs-*.zip"`.

## Installation

```fish
git clone https://github.com/dfdx047/Optxbox.git optxbox
cd optxbox
python3 -m optxbox --help          # without installing
pip install -e .                   # optional: installs the `optxbox` command
```

Requires Python 3.8 or later. External and optional: the ucode disassembler `xdisasm` (built from the
SDK's `shader.cpp` + `translator_disasm.cpp`; usage `xdisasm s <file.bin>`) for the `shaders` command.

## Workflow in steps

1. **Baseline:** play the fixed scene for a few minutes and export the log.
   `optxbox perf dragonfury_last.log --min-draws 200`
2. **Capture:** "Capture 2 frames" in the app, in the same scene.
   `optxbox timeline capture.dfc --frame 0`
3. **Analyze:** `optxbox analyze capture.dfc --device mali` → "O que tentar" (what to try) table.
4. **Switch:** `optxbox analyze capture.dfc --json -o a.json && optxbox cvars --from-analysis a.json`
   → copy one line into the app's `cvars.txt` (or write the switch in the runtime if the pattern is new).
5. **Measure:** `optxbox compare base.log after.log --min-draws 200`, and check the image.
6. Repeat from step 2.

Details in [TOOL.md](docs/en/TOOL.md).

## Commands

| Command | What it does |
|---|---|
| `optxbox report [zips…] [--adb]` | short summary of Export logs zips (one per device), compared with the previous round |
| `optxbox timeline <capture.dfc> [--frame N] [--draws]` | timeline per frame: passes per render target configuration, resolves (source, size, destination, readers), swap |
| `optxbox analyze <capture.dfc> [--device mali\|adreno6xx\|generic] [--json]` | patterns A–D, EDRAM aliasing, resolves by size, full-screen passes, shaders by draws, post-processing candidates, ordered "what to try" list |
| `optxbox perf <log> [--min-draws N] [--max-draws N] [--device NAME]` | avg/p50/p95 of fps, GPU ms and each category, pass ends and causes, resolves by size |
| `optxbox compare <logA> <logB> [filters]` | difference B − A of the same metrics, marked better/worse |
| `optxbox cvars (--from-analysis a.json \| <capture.dfc>) [--include-optional] [--min-ms X]` | `cvars.txt` block with comments; effects that change the image come out commented |
| `optxbox shaders <capture.dfc> --dump DIR [--disasm xdisasm]` | extracts each shader's ucode (`vs_<hash>.bin` / `ps_<hash>.bin`) and disassembles it if `xdisasm` exists |
| `optxbox d3dmap --generated <generated/> [--sdk SDK] [--anchor sub_X]` | static map of the XDK D3D functions in ReXGlue generated code (included copy of DBZ3-Android's `tools/d3d_map.py`) |
| `optxbox profile` | prints the default profile (DBZ3) as JSON, to adapt to another game with `--profile` |

Common options: `--json`, `-o/--out FILE`, `--profile profile.json`; `timeline` and `analyze` read
`<capture>.timing.txt` automatically if it exists (`--timing` for another path).

### Examples (real DBZ3 data, output trimmed)

`optxbox timeline 20261014-002630.dfc --frame 0` (Mali-G57, fight):

```text
P1   p640 4x C@0 D@1328          2 draws  vs=1 ps=1 tex=0  scissor 0,0-8192,8192  ms 10.78  @draw 0 [A]
P2   p1280 1x C@0 D@1328       136 draws  vs=9 ps=5 tex=38  scissor 0,0-1280,720  ms 132.46  @draw 2
 R   depth  1280x720  -> 1EC2F000 8_8_8_8  de p1280 1x C@0 D@1328  leitores: 162,163 [D*]
 R   color0 1280x720  -> 1F35F000 8_8_8_8  de p1280 1x C@0 D@1328  leitores: 161 [D*]
P3   p560 1x C@0 D@1328         20 draws  vs=3 ps=2 tex=0  scissor 0,0-512,512  ms 2.54  @draw 140
 R   color0  512x512  -> 1E2D3000 8_8_8_8  de p560 1x C@0 D@1328  leitores: 164
P4   p1280 1x C@0 D@1328         1 draws  vs=1 ps=1 tex=1  scissor 0,0-1280,720  ms 1.25  @draw 161 [C]
P5   p1280 1x C@1328 D@1328      2 draws  vs=1 ps=1 tex=1  scissor 0,0-1280,720  ms 0.49  @draw 162 [B]
P6   p1280 1x C@0 D@1328        47 draws  vs=7 ps=4 tex=22  scissor 0,0-1280,720  ms 25.08  @draw 164
...
P26  p1280 1x C@0 D@1328         1 draws  vs=1 ps=1 tex=1  scissor 0,0-1280,720  ms 5.35  @draw 396 [fx:fxaa]
 R   color0 1280x720  -> 1F6F8000 8_8_8_8  de p1280 1x C@0 D@1328  leitores: swap
 S   swap frontbuffer=1F6F8000 1280x720
```

`optxbox analyze 20261014-002630.dfc --device mali`:

```text
| draws | resolves | passes (min) | trocas de RT | configs de RT | draws de ecra inteiro |
| 377.0 | 21.0     | 26.0         | 19.0         | 12.0          | 27.0                  |

| # | achado                                              | ms/f est. | passes/f poupados | ms/f captura | interruptores |
| 1 | Trocas entre configuracoes de RT que partilham EDRAM | 5.16 | 0.00 | -     | dbz3_rt_direct = true |
| 2 | Restauro da profundidade desenhado como cor (B)      | 2.53 | 6.00 | 2.87  | dbz3_skip_depth_restore = true |
| 3 | Resolves lidos so por restauros (B/C)                | 2.03 | 5.00 | 5.24  | dbz3_rt_elide_restores = true |
| 4 | Custo base dos resolves                              | 1.37 | 0.00 | 16.63 | dbz3_direct_resolve_texture = 1, ... |
| 5 | Clear() do XDK como retangulo 4x MSAA (A)            | 1.25 | 3.00 | 11.25 | dbz3_clear_to_1x = true |
| 6 | Copia da cor + restauro identidade (C)               | 1.00 | 2.00 | 1.78  | dbz3_rt_elide_restores = true, dbz3_rt_restore_identity_only = true |
...
Cadeia de resolves a descer de tamanho (provavel brilho): 320x184 -> 160x96 -> 80x48
```

`optxbox perf dragonfury_last.log --min-draws 200` (Mali-G57, fight windows only):

```text
GPU: Mali-G57 (Vulkan 1.3.225) | janelas de 5 s com gpu_ms: 13 de 40 | filtro: min_draws=200.0
| fps                 | 23.25 | p50 22.9 | p95 25.6 |
| gpu ms/frame        | 42.29 | p50 42.6 | p95 46.0 |
| fins de passe/frame | 22.35 |
| desenho  | 22.19 ms | 20.7 passes/f |
| resolve  | 12.79 ms |
| transfer |  2.24 ms |  5.0 passes/f |
Causas de fim de passe: barreira de imagem (amostrar) 12.4, mudanca_de_render_target 4.7,
barreira de imagem (render target) 3.2, command_processor.cpp:6103 1.8, ...
```

`optxbox cvars --from-analysis a.json` (excerpt):

```text
# [B_depth_restore_as_color] Restauro da profundidade desenhado como cor (color base = depth base): 4.00 ocorr./frame, ~6.00 fins de passe/f poupados, ~2.53 ms/f estimados; tempo por draw 2.87 ms/f
#   salta o restauro da profundidade desenhado como cor (color base = depth base) (0045)
dbz3_skip_depth_restore = true
...
# [fx_bloom] Efeito de ecra conhecido: bloom: ...
#   desliga o brilho (perde qualidade; so para GPUs fracos)
# dbz3_fx_bloom = false
```

### Reading the estimates

"ms/f est." = pass ends saved × the cost of one pass end on the device (`--device`), scaled by the target
area. It is a heuristic to **order** findings, not a prediction: it underestimates 4x → 1x transfers
(pattern A gave ~8 ms/f of real gain on the Mali) and findings do not add up. "ms/f captura" adds the
time per draw of the capture, where each draw runs in its own pass (inflated). The measure that counts
is always `compare` before/after.

## Instrumentation contract

OptXbox does not talk to the device: it reads what the port's runtime writes. The port must implement
the perf and pass-end log lines every 5 s, the two-frame `.dfc` capture, optionally the per-draw timing
file, and an Export logs zip. The reference implementation is the set of patches from DBZ3-Android and
Dragon Burst to ReXGlue SDK v0.10 (0016/0017/0018/0022 `perf` line, 0027 capture, 0033/0043 pass ends by
cause, 0034 time per draw, 0032 `rt_direct`; Dragon Burst 0058/0061/0062 for capture records 8–10).

The full formats (capture records 1–10, every log line, the Export logs zip) are in
[DIAGNOSTICS.md](docs/en/DIAGNOSTICS.md). The default log prefix is `dbz3: ` (`--prefix` for another).
The GPU name comes from the SDK line `Vulkan device '<name>': API …`.

## Known limitations

- The capture sees registers, draws, resolves and memory, **not** uploads, barriers or the extra passes
  the runtime creates. The capture pass model is the minimum; the real pass ends come from `perf`.
- Vertices are read only in draws with ≤ 6 vertices and 32-bit float formats (enough for full-screen
  rectangles). MRT (`RB_COLOR1..3`) is not considered.
- The patterns and switch names were validated in DBZ3 and carried over to Burst Limit. The XDK
  `Clear()` hashes differ between XDK versions (Burst Limit uses another pair); the default profile
  lists only the DBZ3 pair, and without a matching hash the detection uses the shape of the draw.
- The native renderer patterns E and F are documented but not yet detected by `analyze`.

## Roadmap

- Generate the native renderer hooks and switches automatically from the `d3dmap` map and the patterns
  found.
- Automatic detection of the native renderer patterns E and F.
- HTML report with a navigable timeline.
- Pattern library growing per game; next targets: **Dragon Ball Raging Blast** and the Xbox 360
  **Naruto** games.
- Pass-end costs measured for more GPUs (Adreno 7xx/8xx, Mali G610/G710).

## License

MIT, © 2026 dfdx047.
