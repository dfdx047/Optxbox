# Unattended autotest loop (optional)

**English** · [Português (Brasil)](../pt-BR/AUTOTESTE.md)

An optional way to test while nobody is at the desk: the PC with the devices on USB builds every
new commit, plays each device to gameplay, runs the in-game render self-test for each variant of a
plan, and publishes slim results to a git branch that whoever is fixing (a person or an AI session)
reads remotely. Then they push a fix and the loop starts again. Built for Project SwordMan on
2026-10-21; it ran all day (rounds 2–11).

It is **not** required: a normal test round (Export logs + `optxbox report`) is still the base
method ([TOOL.md](TOOL.md)).

## Contents

1. [Pieces](#1-pieces)
2. [Setting it up](#2-setting-it-up)
3. [The plan file](#3-the-plan-file)
4. [What gets published](#4-what-gets-published)
5. [Pitfalls we hit](#5-pitfalls-we-hit)
6. [Next improvements (from XenDroid Plus)](#6-next-improvements-from-xendroid-plus)

---

## 1. Pieces

| Piece | Role |
|---|---|
| `AutoPilot` (app) | records the gamepad path to gameplay once per device (`autoplay.seq`) and replays it (waits ×1.5, 3 extra A presses at the end, photos of logos/menu) |
| Command broadcast `com.dfdx047.swordman.CMD` | `adb shell am broadcast` to start the replay + self-test (`auto --ei settle N`) |
| `tools/autotest.sh` | per device in parallel: write `cvars.txt` (always `vibration = false`), optionally swap the Vulkan driver, launch, wait for the self-test zip or a crash (logs + logcat) or a hang (15 min, screenshot) |
| `tools/autoloop.sh` | polls `main`, builds, writes `status.txt`, runs the plan, slims the results, pushes an orphan commit to branch `autotest-results` (last 6 runs) |

## 2. Setting it up

1. Record the path once per device: `bash tools/autotest.sh record rp5` (and `cube`).
2. Make sure `git push` works from the PC.
3. `bash tools/autoloop.sh` and leave it. Ctrl+C stops it. `RESULTS_REMOTE=<url>` sends results to
   another (e.g. private) repository.

The loop runs from a temporary copy of itself (a `git pull` would otherwise rewrite the running
script), takes a `flock` so only one instance runs, retries the push 3 times, and keeps the devices
awake (`svc power stayon usb`).

## 3. The plan file

`tools/autotest-plan.txt`, one variant per line:

```
settle 60                                  # seconds of gameplay before the self-test
base                                       # no changes
rp5/512:env:REX_DBZ3_VK_MAX_STORAGE_BUFFER_RANGE_MB=512    # only on the device labelled rp5
cube/draw:dbz3_direct_resolve_draw=true    # cvar = value
rp5/qc:@driver=system                      # Vulkan driver of the device for this variant
rp5/r8:@driver=K11MCH1/AdrenoToolsDrivers/Turnip_v26.0.0_R8.zip   # owner/repo/text in a release asset
```

- `env:NAME=value` is an environment variable (read before the driver loads).
- `@driver=` downloads the first `.zip` of that repository's releases whose name or tag contains the
  text (cached in `~/.cache/swordman-drivers`), pushes the `.so`, and restores the app's driver at
  the end of the variant. The log says why when nothing is found.
- **Never use `#` inside a line**: the loop treats it as a comment (it cut `repo#26` to `repo`).

## 4. What gets published

`runs/<date-time>/`: `commit.txt`, `status.txt` (build ok / tests finished), `build.log` (tail if
the build failed), `autotest.log`, and `results/<device>-<variant>/` with the text logs, the first
self-test photos and gzip-compressed big logs. Files over 40 MB are dropped (GitHub refuses files
over 100 MB; the full zip stays in `~/Downloads`).

## 5. Pitfalls we hit

- **A 227 MB zip** made every push fail for a morning: slim before publishing.
- **`set -e` + `pipefail`**: a false `[ ] &&` at the end of a group, or a `grep -v` with no output
  in a command substitution, killed the script silently. Use `if`, and `|| true` in substitutions.
- **Two loops at once** fought over the devices: the `flock`.
- **The self-test landed on a white transition screen** at 30 s of gameplay, so every "0.00%
  image difference" was meaningless. Look at the photo before trusting numbers; use 60 s.
- **Temporary folders never deleted** filled `/tmp` (RAM on CachyOS) after about ten rounds and the
  results started arriving with empty files. `autotest.sh` now deletes its work folder, removes old
  round folders (> 90 min) and keeps only the last 6 zips in `~/Downloads`; it prints the free space.
- **The driver must be logged per session** (`[driver]` line in the app log) — rounds where the
  download failed ran on the system driver while looking like Turnip variants.

## 6. Next improvements (from XenDroid Plus)

See [EMULATOR_LESSONS.md §3](EMULATOR_LESSONS.md#3-process-and-tooling). In order of value:

1. **Runtime switches through `setprop`** polled by the GPU thread, with a log marker, and arms
   alternated inside one session — removes the relaunch per variant (our biggest cost, ~6 min).
2. **Log-driven navigation** (title → menu → in game → scene stable) instead of the recorded path.
3. **Validity guards** in every result: build identity, driver identity, device temperature,
   warm pipeline cache, switch confirmed in the log, scene check (photo not uniform).
4. **Crash rate** per variant (N launches) instead of one observation.
