# GPU Test: the Player-Run Diagnostic Every Port Ships

**English** · [Português (Brasil)](../pt-BR/TESTE_DE_GPU.md)

A port meets GPUs and drivers we do not own: the issues come from Mali-G615, Mali-G710/G720/G925,
PowerVR BXM, Adreno 7xx on the Qualcomm driver and Xclipse, often with a log that ends in a crash
or says nothing. The GPU test turns each such player into a tester. It takes about 3 minutes, runs
from the launcher, survives driver crashes, and writes one zip that a script turns into a table per
GPU.

The reference implementation is Zandatsu v1.2.1 (branch `hotfix/1.2.1`, 04/11/2026). Copy it; this
document says what to keep and what each port changes.

## Contents

1. [What the player sees](#1-what-the-player-sees)
2. [Design rules](#2-design-rules)
3. [Architecture](#3-architecture)
4. [The tests](#4-the-tests)
5. [The zip and summary.json](#5-the-zip-and-summaryjson)
6. [Reading the results: diag-analyze.py](#6-reading-the-results-diag-analyzepy)
7. [Porting it to another game](#7-porting-it-to-another-game)
8. [Validation](#8-validation)
9. [Reference results](#9-reference-results)

---

## 1. What the player sees

- **Where:** launcher, System ▸ Diagnostics ▸ Run GPU test. Available on every GPU.
- **Startup prompt** for the families with known problems (list in `GpuFamily.kt`):
  "We detected <GPU>. Help improve the game on your device: run the GPU test (about 3 min)."
  Buttons: Run now / Later / Don't show again. It stops after one complete run.
- **Before starting:** a screen that lists what goes in the file (and that nothing from outside the
  app folder does).
- **While running:** one row per test, with waiting / running / passed / failed / crashed / timed out.
  The game opens and closes by itself a few times.
- **At the end:** pass/fail per test, the file name and size, the list of entries in the zip, and
  three buttons:
  - **Share the file:** Android share sheet (FileProvider, `external-files-path diag/`).
  - **Open issue on GitHub:** `…/issues/new?title=…&body=…` prefilled with the GPU, device, driver,
    Vulkan summary and a result table, plus the instruction to attach the zip (GitHub URLs cannot
    carry files).
  - **Send on Discord:** opens the project's Discord invite.
- Texts in pt, en and es.

## 2. Design rules

1. **One test per process.** A driver that crashes takes only that process. The runner (launcher
   process) notices the death and records `crashed at <test>/<step>`, then runs the next test.
2. **Progress on disk before each risky step.** Each native test writes `<test>.progress` (line 1:
   current step) and `fsync`s it; a signal handler adds `signal=N`. If the process dies, the last
   step names the place.
3. **The game's own shaders, in the game's own process.** Synthetic pipelines miss the shader that
   kills the Mali-G615 compiler. The game process gets a compile-only mode (a cvar) that builds the
   game's pipelines and exits, and the compile guard's slots say which pipeline was in flight.
4. **Automatic checks, never "look at this image".** Every image test reads pixels back and compares
   against the expected rectangle or the CPU reference. The PNGs go in the zip only as evidence.
5. **Nothing personal.** Only files the test wrote, the game's own logs of those runs and the device
   facts Android gives any app. No saves, no photos, no accounts, nothing outside the app folder.
6. **Runs without a save and without input.** Performance uses a scene the game reaches alone (the
   title menu in MGR:R).
7. **Fails soft.** Game not imported: game tests are `skip`. Native renderer crashes in the perf
   test: repeat on the emulated renderer and record `fallbackFrom`.

## 3. Architecture

```
Launcher process                      :diag process (one per test)         :game process
DiagRunner (coroutine) ───start────▶ DiagService ─▶ libzdiag.so run(test)
  waits for <test>.json               writes <test>.progress / .json, exits
  or process death ─────────────────▶ "crash", step from .progress
  ───────────────start GameActivity (extras diag, diag_cvars, diag_log)──────▶ game, compile mode
  waits for <test>.json or death ───────────────────────────────────────────▶ crash: compile guard slot
  ───────────────start GameActivity (perf) ─────────────────────────────────▶ title menu 75 s, killed
  parses the 10 s perf lines of its log
summary.json + zip
```

| Piece | Zandatsu file |
|---|---|
| Native micro-tests (C++, own Vulkan loader, own SPIR-V) | `app/src/main/cpp/diag/` (`libzdiag.so`, ~400 KB) |
| JNI entry: `tests()`, `run(test, outDir, nativeLibDir, driverDir, driverName, options)` | `app/src/main/cpp/diag/jni.cpp`, `diag/DiagNative.kt` |
| Service in `android:process=":diag"` (loads the active custom driver like the game does) | `diag/DiagService.kt` |
| Runner: order, timeouts, crash detection, device facts, summary, zip | `diag/DiagRunner.kt` |
| GPU family and known-problem list | `diag/GpuFamily.kt` |
| UI: Settings section, full-screen test, startup prompt | `ui/screens/DiagnosticsScreen.kt` |
| Game side: diag extras (cvars, own log, no crash bookkeeping) | `game/GameActivity.java` (`applyDiagMode`) |
| Game side: compile-only mode | `patches/renut/0037-gpu-test-compile-mode.patch` |
| Desktop runner of the same tests (Linux/Android shell) | `tools/zdiag-cli/` |
| Analyzer | `tools/diag-analyze.py` |

Game launches in diagnostic mode must not touch the crash bookkeeping (session state, "driver
failed to boot" counters, the last-session log), or the next normal launch shows a false crash
dialog.

Adb hooks (for us, not players):
`am start -n <pkg>/.LauncherActivity -a <pkg>.DIAG [--es diag_options force_crash=<test>/<step>] [--ez prompt true]`.

## 4. The tests

| Id | Process | What it does | Field problem it catches |
|---|---|---|---|
| `info` | :diag | All of Vulkan: instance/device properties, features (1.1–1.3 and extensions), extensions, limits, every format's properties (BC, ASTC, ETC2 included), driverID, driver name/info, decoded driver version, memory heaps, queues | Driver identity by `driverID`, not by name; missing BC |
| `pipelines_serial` | :diag | 96 graphics pipelines of varied state, one at a time | Baseline compile cost |
| `pipelines_parallel` | :diag | The same on 4 threads, two rounds (with and without pipeline cache) | PowerVR race in `vulkan.mtk.so` (crash at Native start) |
| `game_shaders_serial` | :game | The game's real pipelines, known-bad first (from the compile guard list), 1 thread, 40 s cap | Mali-G615 `cmpbe_v2_compile_multiple_shaders` crash |
| `game_shaders_parallel` | :game | The same on 4 threads | Same, plus driver races |
| `viewport_scissor` | :diag | 17 variants: viewport/scissor set inside the pass, before begin, in another command buffer, dynamic rendering, render area equal to scissor, small viewports, odd rectangles; pixel readback | Cut screen and minimap over the whole screen on 3-digit Mali |
| `clear_loadop` | :diag | `vkCmdClearAttachments`, `vkCmdClearColorImage`, loadOp CLEAR/LOAD, render area clears, depth clears; readback | Black or stale areas |
| `bc_decode` | :diag | BC1–BC5 decoded by a compute shader vs. the CPU reference, plus native BC sampling where supported | Wrong colors on GPUs without BC (the port decodes BC itself) |
| `timestamps` | :diag | A compute load timed by GPU timestamps vs. CPU wall time | GPU ms in the perf logs can be trusted or not |
| `cpu_cores` | app | Per core, with the thread pinned to it: effective clock (dependent add chain), memory latency, a byte-swapping read stream; the wake-up round trip between every pair of cores (condvar ping-pong); how late a 1 ms sleep returns | A slow or capped core, expensive cross-cluster wake-ups, an imprecise sleep |
| `perf` | :game | 60 s of the title menu on the native renderer, with the CPU profile on; on crash or no title in 2 min, on the emulated renderer. Under 29.5 fps it repeats 45 s three times: main thread unpinned (`swordman_renut_cores = 0`), on the big cores with no fixed core (`= 1`), without ADPF | fps, frame ms, GPU ms, thread ms; what changes between variants points at the cause |

`cpu_cores` runs in the app process (foreground during the test): `:diag` sits in the background cpuset,
which on the RP5 only has cores 0–3.

**CPU profile** (`profiler.cpp`, in libzdiag loaded by the game with the `diag_profile` extra): a thread that
writes, every 1 s and per thread, `/proc/self/task/<tid>/{stat,schedstat,status}` (running time, runqueue
time, slices, voluntary and forced context switches, page faults, core, mask); every 100 ms each core's
clock and cap; and 200 Hz stacks of the 8 busiest guest threads plus the `Main XThread`s, through `SIGPROF`
with `rt_tgsigqueueinfo` (the handler keeps pc, lr and the frame-pointer chain inside the thread's own stack
bounds, read from `[anon:stack_and_tls:<tid>]`). Stacks are split by the thread state at the time (R =
running or runnable, S/D = blocked) and aggregated from 10 s after the title.

Options for the native tests (`options` string): `force_crash=<test>/<step>` (raises SIGSEGV at that
step, to prove the runner continues), `inject_bug=1` (makes the checks fail), `bc_tol`, `threads`,
`png_scale`, `fsync`.

Timeouts: 2 min per native test, 2.5 min per game test, 2 min to reach the title. A complete run
takes 2 min 10 s on an Adreno 650/830 and 3 min 10 s on a Mali-G57.

## 5. The zip and summary.json

`zandatsu-diag_<family>_<yyyymmdd-HHMM>.zip`, in `<app files>/diag/` (the last 3 are kept):

| Entry | Content |
|---|---|
| `summary.json` | schema 1, below |
| `aparelho.txt` | the same device report as Export logs (graphics `getprop`, game file check, options) |
| `tests/<id>.json` | each test's full result: `{id, status, durationMs, message, crashedAt?, steps[{name,status,ms,info}], details}` |
| `logs/<test>.log` | the game's own log of each game run (last 2 MB) |
| `logs/renut_bad_pipelines.txt` | the compile guard's list, if any |
| `logs/prof_<variant>/` | the CPU profile of each perf run: `threads.csv`, `cpufreq.csv`, `stacks.txt` (module+offset addresses and each module's build-id), `process_*.txt`, `sched_<tid>_*.txt` |
| `logs/app.log` | the app log lines since the test started (ADPF, launcher) |
| `images/*.png` | the read-back images |

`summary.json` (schema 1):

```json
{
  "schema": 1, "createdAt": "2026-11-04T21:05:00Z",
  "app": {"versionName": "1.2.1", "versionCode": 4},
  "device": {"manufacturer", "model", "device", "soc", "socManufacturer", "android", "api"},
  "gpu": {"name": "Mali-G57", "family": "mali-g57", "knownProblem": false},
  "settings": {"renderer", "resolution", "aspect", "preset", "frameRate", "config"},
  "driver": {"active": "system|turnip|radv|panvk|other", "name"},
  "cpu": {"cores", "coreList": [{"id","maxKHz","minKHz","online"}], "clusters": [{"cores","maxKHz"}],
          "adpf": {"supported", "preferredRateNs"}, "abi"},
  "memory": {"totalMB", "availMB", "lowMemory"},
  "thermal": {"status", "headroom", "batteryTempC"},
  "vulkan": {"apiVersion", "deviceName", "vendorID", "deviceID", "driverID", "driverName", "driverInfo",
             "driverVersion", "driverVersionDecoded", "textureCompressionBC", "textureCompressionASTC_LDR",
             "textureCompressionETC2", "extensionsCount"},
  "tests": [{"id", "status": "pass|fail|crash|timeout|skip", "durationMs", "message", "crashedAt?"}],
  "perf": {"renderer", "scene", "status", "seconds", "fpsAvg", "fpsMinWindow", "frameMsAvg", "frameMsMax",
           "gpuMsAvg", "mainThreadMsAvg", "renderThreadMsAvg", "fallbackFrom?"}
}
```

Keep the field names: the analyzer reads zips from every port.

## 6. Reading the results: diag-analyze.py

```
python3 tools/diag-analyze.py a.zip b.zip folder/ [--json] [--csv out.csv]
```

It deduplicates identical reports, prints one row per report (GPU, device, SoC, Android, driver,
app, ✔/✘/💥 per test, perf fps / GPU ms / main ms) and then a block per GPU family with pass, fail
and crash counts per test and the steps where crashes happened. A broken zip is reported and
skipped. Test fixtures: `tools/diag-fixtures/make_fixtures.py`.

```
python3 tools/diag-profile.py a.zip [--symbols dir] [--threads 10] [--stacks 12]
```

The CPU profile: per variant, the thread table (running / runqueue / sleeping in %, switches per second,
cores), the clocks, and the stacks of the main, render and busiest threads, symbolized with the NDK's
`llvm-symbolizer` against unstripped `.so` files with the same build-id (the build's and
`out/release-*/symbols/`; keep the ones of every published release). Plus the `cpu_cores` wake-up matrix and
sleep lateness.

## 7. Porting it to another game

Keep as is: `libzdiag` (no game code in it), `DiagService`, the runner's process and crash logic,
the zip layout, the schema, the analyzer, the UI and its strings.

Change per port:

| What | Zandatsu | Each port |
|---|---|---|
| Known-problem families | `GpuFamily.kt` (G615, G710/G720/G925, G57 MC2 by SoC, PowerVR, Adreno 7xx on the system driver, Xclipse) | the families in that port's issues |
| Game compile mode | Renut `0037` (`swordman_diag_compile`, `swordman_diag_out`, `swordman_diag_compile_seconds`) | the same three cvars on that port's pipeline cache; on Xenia-only ports, compile the shader cache's pipelines |
| Crash slot | compile guard `cache/renut_compiling.bin` (16 × 96 bytes) | the port's own guard, or none (then only the log's last line) |
| Perf scene and its "ready" marker | title menu, `Title_Alpha` in the log | a scene the game reaches with no save and no input |
| Perf log lines parsed | `[renut] 10.0 s: … fps … GPU … ms`, `game thread, …`, Xenia `dbz3: perf fps=…` | the port's own periodic lines |
| Package names, file prefix, issue URL, Discord link | `com.dfdx047.zandatsu`, `zandatsu-diag_` | the port's |

Then add to the port's release notes: "run the GPU test and send the file if your device has a
problem".

## 8. Validation

Before shipping, on at least one Adreno and one Mali:

1. A full run: every test passes, the zip opens, `diag-analyze.py` reads it.
2. **Forced crash:** `--es diag_options force_crash=viewport_scissor/minimap/area_full`. Expected:
   `viewport_scissor` = crash, "closed at viewport_scissor/minimap/area_full", and every later test
   runs.
3. The release APK (not only debug): the native library is packed, the game part decrypts, the
   custom driver loads in `:diag`.
4. Share sheet, GitHub URL (title and body filled) and the prompt (`--ez prompt true` shows it on any GPU).
5. Afterwards, a normal game launch shows no crash dialog.

## 9. Reference results

Zandatsu 1.2.1, 04/11/2026:

| Device | GPU / driver | Tests | Game shaders 1 / 4 threads | Perf (title menu, native) | Run |
|---|---|---|---|---|---|
| Retroid Pocket 5 | Adreno 650, Turnip (PurpleVK 25.1) | 10/10 | 776 in 7.0 s / 4.3 s | 30 fps, GPU 13.5 ms | 2 min 11 s |
| AYN Odin 3 | Adreno 830, Qualcomm 512.891.7 (release APK) | 10/10 | 971 in 12.2 s / 5.0 s | 30 fps, GPU 11.3 ms | 2 min 11 s |
| RG Cube | Mali-G57, r40p0 | 10/10 | 653 of 889 in 40 s (cap) / 889 in 19.8 s | 30 fps, GPU 24.6 ms | 3 min 11 s |
| RG Cube, forced crash | same | 9/10, `viewport_scissor` closed at `minimap/area_full`, the next 4 ran | — | — | 3 min 11 s |

The title menu is paced at 30 fps in MGR:R. On the Snapdragons the game thread works 13–15 ms and waits; on a POCO X7 Pro (Mali-G720) it works 30 ms and reaches only 33.6 fps, with the GPU at 11 ms. Read GPU ms and game thread ms together.
