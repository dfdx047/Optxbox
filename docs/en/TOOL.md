# Using OptXbox

**English** · [Português (Brasil)](../pt-BR/FERRAMENTA.md)

This guide explains how to use OptXbox in a port: what the port must provide, how a test round works
from the device to the summary, and how to run the optimization loop with the analysis commands.
OptXbox is a Python 3 command-line tool without dependencies; it reads the logs and frame captures
that the port's runtime writes and turns them into short, deterministic reports.

## Contents

1. [What it is](#1-what-it-is)
2. [Installation](#2-installation)
3. [What the port must provide](#3-what-the-port-must-provide)
4. [A test round](#4-a-test-round)
5. [Reading the summary](#5-reading-the-summary)
6. [The optimization loop](#6-the-optimization-loop)
7. [Command reference](#7-command-reference)
8. [Order of work in a new port](#8-order-of-work-in-a-new-port)
9. [Limitations](#9-limitations)

---

## 1. What it is

OptXbox does in seconds what was done by hand in more than 50 log rounds in DBZ3: it reads the logs
and frame captures, finds the known patterns that cost GPU time, and says what to turn on, ordered by
expected gain.

In DBZ3 (Budokai 3 HD) the result was Snapdragon 865 from ~37 to 60 fps and Mali-G57 from 13 to
22–24 fps, almost all of it by cutting **pass ends** on tile-based GPUs (each pass end stores and
reloads the whole 1280x720 color and depth).

The tool **does not replace the logs**: the logs are the measurement. It turns a logs zip into a
short summary, so there is no need to attach zips or read everything by hand. Output is Markdown
(to read, or to paste into a conversation with an AI assistant) or JSON (for scripts), and the same
input always produces the same report. The report labels are in Portuguese.

---

## 2. Installation

On the PC, once:

```
cd ~ && git clone https://github.com/dfdx047/Optxbox.git
```

Update later:

```
cd ~/Optxbox && git pull
```

Run with `python3 -m optxbox …` from inside the folder (no install needed), or install the `optxbox`
command with `pip install -e .`. Requires Python 3.8 or later. Optional external tool: the ucode
disassembler `xdisasm` (built from the SDK's `shader.cpp` + `translator_disasm.cpp`; usage
`xdisasm s <file.bin>`) for the `shaders` command.

---

## 3. What the port must provide

OptXbox does not talk to the game: it reads what the runtime writes. The reference implementation is
the set of patches to ReXGlue SDK v0.10 from Dragon Fury and Dragon Burst, plus their launchers. A new
port based on the same SDK reuses those patches almost unchanged.

| What | Why | Reference |
|---|---|---|
| `perf` line every 5 s (fps, GPU ms per category, passes, resolves, draws) | performance per device | DBZ3 patches 0016/0017/0018/0022 |
| `fins de passe N/f` line with the cause of each pass end | what breaks the passes | DBZ3 0033/0043 |
| Two-frame `.dfc` capture (registers, draws, resolves, shaders, memory) | see the frame and the patterns | DBZ3 0027 (in-game "Capture 2 frames") |
| GPU time per draw in the capture (`.dfc.timing.txt`) | which shaders weigh | DBZ3 0034 |
| `rt_direct:` line (resolves removed, restores skipped) | confirm the removal | DBZ3 0032 |
| **Export logs** button → zip in `Download/` | take everything to the PC | `data/LogExporter.kt` |

Formats of all of these, and the extra diagnostics the native renderer needs, are in
[DIAGNOSTICS.md](DIAGNOSTICS.md).

Zip layout (the `report` command looks for these names):

```
<App>-logs-YYYYMMDD-HHMMSS.zip
├── aparelho.txt              model, Android, SoC, active driver
├── cvars.txt                 manual overrides (can be empty)
├── logcat.txt                app logcat (threadtime format)
└── logs/
    ├── <app>_last.log        session log
    └── capture/*.dfc (+ .dfc.timing.txt)
```

Runtime lines use the prefix `dbz3: `. In a new port either keep the prefix or pass
`--prefix "<new>: "` to the commands. The zip name on the device is set with `--adb-pattern`; the
default is `DragonFury-logs-*.zip`, so for Dragon Burst use
`--adb-pattern "DragonBurst-logs-*.zip"`.

---

## 4. A test round

### 4.1 On the device

1. Install the new build.
2. Play the reference scene (DBZ3: a 30–40 s fight; in a new port, the heaviest scene and a menu)
   with **Performance diagnostics** on.
3. If it is the first round of the game, or something changed a lot: in the in-game menu,
   **Capture 2 frames** during the heavy scene.
4. **Export logs**.

### 4.2 On the PC (devices connected over USB)

```
cd ~/Optxbox && python3 -m optxbox report --adb
```

The command:

- pulls the most recent zip from each connected device over adb into `optxbox-logs/<serial>/`;
- summarizes each device in a few dozen lines;
- compares with the previous round stored in the same folder (✓ improved, ✗ worse).

For Dragon Burst:

```
python3 -m optxbox report --adb --adb-pattern "DragonBurst-logs-*.zip"
```

### 4.3 For the assistant

Paste the `report` text into the conversation, with one sentence about what was seen on screen
(froze, flickered, went black, controls…). Send the full zips only when asked, usually when the
summary does not explain a visual problem or a crash.

### 4.4 Variations

| Need | Command |
|---|---|
| Zips already on the PC | `python3 -m optxbox report zip1.zip zip2.zip` |
| Compare with a chosen round | `python3 -m optxbox report new.zip --previous old.zip` |
| One device only | `python3 -m optxbox report --adb --serial 611e0fa0` |
| Faster, without analyzing captures | `--no-capture` |
| Port with another prefix or zip name | `--prefix "rb2: " --adb-pattern "RB2-logs-*.zip"` |

---

## 5. Reading the summary

Per device the summary shows:

- device, SoC, GPU and Vulkan version, driver, `cvars.txt` in use;
- **fights** and **menus** separately (windows with ≥ 200 draws per frame count as the heavy scene;
  `--fight-draws N` changes it): fps (mean and p5), GPU ms per frame (mean and p95), draws, resolves
  and pass ends per frame;
- GPU time per category: drawing, transfer, resolve, textures, swap;
- the causes of the pass ends (upload, image barrier by destination, render target change);
- resolve and restore removal (`rt_direct`);
- unique errors and warnings of the log (grouped, with counts), rare runtime lines and E/F errors
  from logcat;
- if the zip has a capture: draws, resolves, passes and render target switches per frame, and the
  patterns found with the switch for each.

How to read the categories:

| Category | What it is | What usually fixes it |
|---|---|---|
| `desenho` | render passes with draws, including tile load/store in each pass | fewer passes (patterns A, B, C, uploads before the pass), specialized shaders |
| `resolve` | EDRAM → memory/texture copies **and** the pass break and GPU drain each forces | remove resolves (C, D); resolve directly to the texture |
| `transfer` | copies between render target configurations that share EDRAM | direct render targets; 1x clear (A) |
| `texturas` | texture upload/untile, including those read back after a resolve | resolve directly to the texture |
| `swap` | presentation (presenter, scaling, FSR) | cheaper presenter effect |
| `outros` | the rest (loose barriers, compute outside passes) | — |

---

## 6. The optimization loop

```
capture → read the timeline → recognize a pattern → write/enable a switch → measure
 (app)     optxbox timeline    optxbox analyze       optxbox cvars           optxbox perf / compare
```

### 6.1 Before starting

- The port runs and has the base port fixes ([PORTING_GUIDE.md, Phase 1](PORTING_GUIDE.md#6-phase-1-base-port):
  std140, `fopen("a+")`, RGBA swapchain, threads, pipeline cache read back). Without them the numbers
  mean nothing.
- The image is correct ([PORTING_GUIDE.md, Phase 3](PORTING_GUIDE.md#8-phase-3-debugging-wrong-or-black-images)).
- The runtime implements the instrumentation (section 3).
- A fixed scene to measure (DBZ3: the same fight with the same fighters) and always the same device.
  Menus and fights have different costs: filter with `--min-draws` / `--max-draws`.

### 6.2 Step 1: baseline

```
optxbox perf logs/base.log --min-draws 200 -o perf/base.md
```

Read, in order:

1. **gpu ms/frame** against the budget (16.7 ms for 60 fps, 33.3 ms for 30). If the GPU is well
   below budget and fps is not, the problem is not the GPU (CPU, vsync, CP wait: `cp_wait`).
2. **Categories** (table in section 5). The `/Np` suffix is the number of passes of that category
   per frame.
3. **Pass ends per frame** and their **causes**.

### 6.3 Step 2: capture and read the frame

In the app, **Capture 2 frames** in the chosen scene (with time per draw on, if possible).

```
optxbox timeline capture/20261014-002630.dfc --frame 0 -o perf/timeline.md
optxbox timeline capture/20261014-002630.dfc --frame 0 --draws
```

Look for: how many render target configurations and switches between them; the resolve chain (which
target goes to which texture, what size, who reads it); passes with 1 or 2 draws (almost always
copies, clears or restores); expensive full-screen passes.

### 6.4 Step 3: analyze

```
optxbox analyze capture/X.dfc --device mali -o perf/analysis.md
optxbox analyze capture/X.dfc --device mali --json -o perf/analysis.json
```

The "O que tentar" (what to try) table orders the findings by estimated ms. Markdown is enough to
paste into a conversation; JSON is for scripts and for `cvars`.

### 6.5 Step 4: enable a switch

```
optxbox cvars --from-analysis perf/analysis.json -o perf/cvars-suggested.txt
```

Copy **one** line at a time into the app's `cvars.txt` (`name = value`, `#` comments). If the pattern
is new, the switch does not exist yet: write it in the runtime (SDK patch) following
[PATTERNS.md](PATTERNS.md), with a diagnostic log line that says how many times it fired.

### 6.6 Step 5: measure

```
optxbox compare logs/base.log logs/with-switch.log --min-draws 200
```

Look at gpu ms, fps p5 (the low tail), the category the finding should move, and the pass ends by
cause. **Validate visually** (and with the render self-test, see
[DIAGNOSTICS.md](DIAGNOSTICS.md#6-in-game-render-self-test)): in DBZ3, `dbz3_skip_msaa_prepass`
(0040) gave a black screen and a restore detected only by hash erased the special attacks.

If a switch shows no gain, check whether another cause breaks the same pass before discarding it. In
DBZ3, `dbz3_hoist_uploads` and the early transition of resolved textures each showed no gain alone;
only together did they take the Mali from 73 to ~33 pass ends per frame and drawing from 52 to 29 ms.

Repeat from step 2 until the largest cause of pass ends is no longer avoidable. After that, continue
with the native renderer ([NATIVE_RENDERER.md](NATIVE_RENDERER.md)).

---

## 7. Command reference

| Command | What it does |
|---|---|
| `optxbox report [zips…] [--adb] [--previous zip]` | short summary of Export logs zips (one per device), compared with the previous round |
| `optxbox timeline <capture.dfc> [--frame N] [--draws]` | timeline per frame: passes per render target configuration, resolves (source, size, destination, readers), swap |
| `optxbox analyze <capture.dfc> [--device mali\|adreno6xx\|generic] [--json]` | patterns A–D, EDRAM aliasing, resolves by size, full-screen passes, shaders by draws, post-processing candidates, ordered "what to try" list |
| `optxbox perf <log> [--min-draws N] [--max-draws N] [--device NAME]` | avg/p50/p95 of fps, GPU ms and each category, pass ends and causes, resolves by size |
| `optxbox compare <logA> <logB> [filters]` | difference B − A of the same metrics, marked better/worse |
| `optxbox cvars (--from-analysis a.json \| <capture.dfc>) [--include-optional] [--min-ms X]` | commented `cvars.txt` block; switches that change the image come out commented |
| `optxbox shaders <capture.dfc> --dump DIR [--disasm xdisasm]` | extracts each shader's ucode (`vs_<hash>.bin` / `ps_<hash>.bin`) and disassembles it if `xdisasm` exists |
| `optxbox d3dmap --generated <generated/> [--sdk SDK] [--anchor sub_X]` | static map of the XDK D3D functions in ReXGlue generated code (included copy of DBZ3's `tools/d3d_map.py`) |
| `optxbox profile` | prints the default profile (DBZ3) as JSON, to adapt to another game with `--profile` |

Common options: `--json`, `-o/--out FILE`, `--profile profile.json`. `timeline` and `analyze` read
`<capture>.timing.txt` automatically if it exists (`--timing` for another path).

### 7.1 Game profiles

The switch names and the known shader hashes come from a JSON profile. The default is DBZ3's. For
another game:

```
optxbox profile > mygame.json
# edit names and hashes
optxbox analyze capture.dfc --profile mygame.json
```

The default profile lists only the DBZ3 `Clear()` shaders; Burst Limit uses another pair
(VS `0A6D1DD7767FDF27`, PS `2E372EA28CC404B7`, see [PATTERNS.md](PATTERNS.md#a-xdk-clear-as-a-half-width-4x-msaa-rectangle-a_clear_msaa)).
Without a matching hash the detection falls back to the shape of the draw.

### 7.2 Reading the estimates

"ms/f est." = pass ends saved × the cost of one pass end on the device (`--device`), scaled by the
target area. It is a heuristic to **order** findings, not a prediction: it underestimates 4x → 1x
transfers (pattern A gave ~8 ms/f of real gain on the Mali against ~1 ms/f estimated) and findings
do not add up. "ms/f captura" adds the time per draw from the capture, where each draw runs in its own
pass (inflated). The measure that counts is always `compare` before/after.

---

## 8. Order of work in a new port

1. Base port working ([PORTING_GUIDE.md](PORTING_GUIDE.md), Phases 0–3) with the instrumentation of
   section 3.
2. **Round 1:** heavy scene and menu, with a capture, on the test devices (Dragon Fury and Dragon
   Burst: Retroid Pocket 5 / Snapdragon 865 and RG Cube / Mali-G57). `report --adb`, paste into the
   conversation.
3. Turn on at once the fixes for the patterns found (they are patches and cvars already written).
4. **Following rounds:** without a capture, only `report --adb` to confirm; capture again when
   something appears that the known patterns do not explain.
5. Whatever is new in that game becomes a new pattern in the tool (profile + detection + document).

---

## 9. Limitations

- The capture does not see uploads, barriers or the extra passes the runtime creates: the real pass
  ends come from the `fins de passe` line of the log. The pass model of the capture is the minimum.
- Estimated ms are for ordering; real numbers are usually larger (pattern A estimated ~1 ms and gave
  ~8 ms on the Mali).
- Vertices are read only in small draws (≤ 6 vertices, 32-bit float formats), enough for full-screen
  rectangles. MRT (`RB_COLOR1..3`) is not considered.
- The patterns and switch names were validated in DBZ3 and carried over to Burst Limit. The native
  renderer patterns E and F are documented but not yet detected by `analyze`.
- `report` does not read the self-test report (`autoteste.txt`); open it from the zip.
