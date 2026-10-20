# Decompiling and Recompiling an Xbox 360 Game for Android

**English** · [Português (Brasil)](../pt-BR/RECOMPILACAO.md)

This is the part that comes before any optimization: how an Xbox 360 game becomes an Android APK
with ReXGlue static recompilation. It is written from Project SwordMan (Metal Gear Rising:
Revengeance, 2026-10), which uses the same SDK and patch series as Dragon Burst (Burst Limit) and
Dragon Fury (Budokai 3). The project layout, phases and rules of the rest of the port are in
[PORTING_GUIDE.md](PORTING_GUIDE.md); this document is the pipeline itself, step by step, with the
mistakes that cost time.

## Contents

1. [What "decompile" and "recompile" mean here](#1-what-decompile-and-recompile-mean-here)
2. [Pin the inputs](#2-pin-the-inputs)
3. [The SDK and its patch series](#3-the-sdk-and-its-patch-series)
4. [Manifest and overrides](#4-manifest-and-overrides)
5. [Codegen on the PC](#5-codegen-on-the-pc)
6. [The missing-function loop](#6-the-missing-function-loop)
7. [Building the Android libraries](#7-building-the-android-libraries)
8. [The APK and the game files on the device](#8-the-apk-and-the-game-files-on-the-device)
9. [One command: build.sh](#9-one-command-buildsh)
10. [First boot and crash triage](#10-first-boot-and-crash-triage)
11. [Checklist](#11-checklist)

---

## 1. What "decompile" and "recompile" mean here

No source code is recovered. The game's executable (`default.xex`, PowerPC) is **analysed** and
**translated**:

- **Analysis (the "decompile" part):** `rexglue codegen` decrypts and decompresses the XEX, finds
  the functions (entry point, call graph, exception tables, function pointers stored in data),
  rebuilds switch jump tables and decodes every PowerPC instruction.
- **Translation (the "recompile" part):** each guest function becomes a C++ function that works on
  a guest CPU context (registers, guest memory with big-endian access). The output is plain C++ in
  `generated/default/` (hundreds of `.cpp` files plus `sources.cmake`).
- **Runtime:** the C++ is compiled for arm64 with the NDK and linked with the ReXGlue runtime:
  the Xbox kernel (HLE of `xboxkrnl`/`xam` exports), memory, threads, audio, input, and the
  **emulated Xenos GPU** (the Xenia-derived Vulkan backend, `librexgpu-xenos.so`).

So the CPU side runs natively (no JIT, no interpreter) and the GPU side is still emulated. That is
why the GPU is where all optimization work goes ([PORTING_GUIDE.md, section 3](PORTING_GUIDE.md#3-why-gpu-emulation-is-expensive-on-phones)).

## 2. Pin the inputs

Everything downstream depends on the exact executable, so pin it first:

- Use a Redump dump of the disc and extract it with `extract-xiso -x <iso> -d assets`. The
  result is `assets/default.xex` + `assets/media/` (the data the game reads at runtime).
- Store the **SHA-1 of `default.xex`**, the Title ID, the Media ID and the version in
  `tools/versions.env`. `codegen.sh` refuses any other XEX: every address in the overrides and the
  hooks is only valid for that one executable.
- Pin the SDK repository and commit in the same file.

SwordMan: `XEX_SHA1=2dffd4d4…`, Title ID `4B4E080A`, version 0.0.0.4, disc
"Metal Gear Rising - Revengeance (USA, Europe)".

## 3. The SDK and its patch series

- `tools/setup-sdk.sh` clones the SDK fork into `external/rexglue-sdk` at the pinned commit, with
  only the submodules the build needs (no moltenvk, tracy or catch2), then applies the patches.
- `patches/NNNN-*.patch` are applied in order by `tools/apply-sdk-patches.sh` with `patch -p1`.
  Applied names are recorded in `external/rexglue-sdk/.swordman-patches`; already-applied patches
  are skipped, so the script can run on every build.
- **Numbering:** the shared series (0000-0098: Dragon Fury + Dragon Burst, rebased on this SDK)
  comes first; each game starts its own range (MGR: 0100+). A game patch that turns out to be
  generic is later moved into the shared series.
- **Never edit a published patch.** The stamp file would skip the new version and the trees on
  other PCs would silently differ. A correction always goes into a new patch (SwordMan 0108 fixes
  0107).
- **Making a patch:** keep a scratch clone of the SDK at the base commit with the current series
  applied and committed (`git commit -m base`). Edit there, then
  `git diff > patches/NNNN-name.patch` and commit the scratch tree again for the next one. The
  Android `CMakeLists.txt` refuses to build if any patch in `patches/` is not in the stamp file.

## 4. Manifest and overrides

- `<game>_manifest.toml` (created once by `rexglue init`) names the XEX, the output directory and
  the include files.
- `<game>_overrides.toml` holds what the analysis cannot find on its own:
  - `[functions]`: function start addresses that are only reached through pointers
    (`0x82542BA0 = {}`). Keep this table last: the collection script appends to it.
  - `[[switch_tables]]`: jump tables the analysis cannot bound.
  - `[[midasm_hook]]`: calls into project C++ in the middle of a guest function (pause points,
    frame counters, game-specific fixes).

## 5. Codegen on the PC

`tools/codegen.sh`:

1. Builds `rexglue` from the **same patched SDK** for the PC, in `external/build-host`
   (`-march=x86-64-v2`: the SDK uses SSSE3/SSE4 in its byte swaps). The first build is slow,
   afterwards it is incremental. Depending on `REXGLUE_OUTPUT_DIR` the binary lands in
   `external/build-host` or in `external/rexglue-sdk/out/<platform>`; search both.
2. Checks the XEX SHA-1.
3. Runs `rexglue codegen <manifest> --scan_data_function_pointers` (SwordMan patch 0101).
   The scan reads the data sections for values that point at plausible function starts and adds
   them; the list is written to `fptr_scan.txt`. Without it, MGR crashed on one unregistered
   function after another. CLI cvars are `--name` / `--no-name`.
4. `--force` writes the output even when validation reports problems (needed while the override
   list is still incomplete).

The output (`generated/default/`) is not committed: it is large and derived from the disc.

## 6. The missing-function loop

A function that is only called through a pointer the analysis did not find ends as an
"UNREGISTERED indirect call: target=0x…" trap at runtime. The loop is:

1. Play until it traps. The runtime (SwordMan 0101) appends each target to
   `<appdir>/logs/unregistered.txt`. With `env:DBZ3_COLLECT_UNREGISTERED = 1` in `cvars.txt` it
   logs and continues instead of aborting, so one session collects many (the game may get unstable
   after the first).
2. `bash tools/collect-unregistered.sh` (pulls the logs by adb, or reads exported zips) appends new
   addresses to `[functions]`.
3. Codegen again, build, test.

Clear `unregistered.txt` between sessions or it accumulates old entries.

## 7. Building the Android libraries

`app/src/main/cpp/CMakeLists.txt` builds, all for `arm64-v8a`:

| Library | Contents |
|---|---|
| `libmain.so` | the recompiled game (`generated/default`), the project's `src/`, the Android glue (JNI, hooks, watchdog) |
| `librexruntime.so` | ReXGlue runtime: kernel HLE, memory, audio, input, UI |
| `librexgpu-xenos.so` | the emulated Xenos GPU (Vulkan) |
| `libSDL3.so` | window, events, audio, game controllers |

Requirements and lessons:

- NDK **28.2.13676358**, the system CMake (`cmake.dir=/usr` in `local.properties`), clang 20+.
- **Symbol visibility:** `librexgpu-xenos` is built with `CXX_VISIBILITY_PRESET hidden`. A function
  the app calls from JNI (for example the GPU-time counters of the self-test) must be marked
  `extern "C" __attribute__((visibility("default")))`, or the link of `libmain.so` fails with
  "undefined symbol" (SwordMan 0108).
- Function pointers the app sets for the SDK (`rex_vdswap_hook`, the pause/frame hook) live in the
  runtime and are assigned by a static initializer in the app.
- **Gradle skipping the native build:** after a patch, Gradle could consider the CMake tasks up to
  date and package a stale `.so`. SwordMan forces them
  (`tasks.configureEach { if (name.startsWith("buildCMake") || …) outputs.upToDateWhen { false } }`).

## 8. The APK and the game files on the device

- The launcher activity is plain Android/Compose; `GameActivity` extends `SDLActivity`, sets the
  environment before the native library starts (`REX_APP_DIR`, the driver directory for
  libadrenotools, shader-compilation mode, per-device workarounds) and loads `libmain.so`.
- The game files are **not** in the APK. They go to `/sdcard/Android/data/<package>/files/game`
  (`default.xex` + `media/`, ~8 GB for MGR): imported from the ISO in the launcher, or pushed with
  `tools/push-game.sh` (open the app once first so Android creates the folder).
- `cvars.txt` in the same folder overrides cvars without rebuilding (`name = value`,
  `env:NAME = value` for environment variables).

## 9. One command: build.sh

`bash tools/build.sh [all|cube|rp5|odin|none]`:

1. `git pull --ff-only`.
2. Applies new SDK patches.
3. Runs codegen **only when needed**: a stamp (`generated/.codegen-stamp`) is the SHA-1 of the
   manifest, the overrides, all patches and the XEX. Codegen is the slow step; skipping it makes a
   normal rebuild take minutes instead of much longer.
4. `./gradlew :app:assembleDebug`.
5. `tools/install.sh <target>`: installs on every connected device (`all`) or the ones matching a
   model, device name or serial.

Always install on **all** test devices (one Adreno with Turnip, one Mali) and test on both.

## 10. First boot and crash triage

- **No frames:** see [PORTING_GUIDE.md 8.1](PORTING_GUIDE.md#81-no-frames-at-all-the-game-hangs).
- **Native crash:** take the tombstone or the `backtrace` from logcat and run
  `llvm-addr2line -Cfe <unstripped libmain.so|librexgpu-xenos.so> <pc>` with the libraries from
  `app/build/intermediates/cxx/.../obj/arm64-v8a`. In MGR this found `vkCmdEndQuery` on Mali
  (occlusion queries had to be disabled outside Adreno). Two earlier theories based on shader
  hashes were wrong; check the backtrace before guessing.
- **Crashes the app must survive:** read `ApplicationExitInfo` in the launcher and record the session
  state (`STARTING`/`RUNNING`/`ENDED`), so the launcher can tell a crash, a failed boot and a failed
  driver apart, and offer "Save log" plus the community link.
- **Races in the runtime:** a Scudo "double free" on thread names came from `XThread` reading
  `thread_name_` without the lock (SwordMan 0104). Mobile allocators catch what the PC tolerates.

## 11. Checklist

- [ ] Redump disc extracted, XEX SHA-1 + Title ID pinned in `versions.env`.
- [ ] SDK fork and commit pinned; shared patch series applied; game range started (0100+).
- [ ] Manifest + overrides; codegen with the data function-pointer scan.
- [ ] Unregistered-call collection enabled and the loop run until the game plays through its menus.
- [ ] `libmain.so` builds; JNI-facing SDK symbols exported; native CMake tasks never skipped.
- [ ] Game import from the ISO in the launcher; `cvars.txt` support.
- [ ] `build.sh` with the codegen stamp and install on all test devices.
- [ ] On Adreno, optimize for Turnip; system driver kept as an option, suggested after 3 failed Turnip boots ([TURNIP.md, section 0](TURNIP.md#0-policy-optimize-for-turnip-on-adreno)).
- [ ] Diagnostics, self-test and Export logs from day one ([DIAGNOSTICS.md](DIAGNOSTICS.md)).
