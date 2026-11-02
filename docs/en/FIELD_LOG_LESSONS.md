# Lessons from field logs (Zandatsu, November 2026)

**English** · [Português (Brasil)](../pt-BR/LICOES_LOGS_DE_CAMPO.md)

What 61 log bundles from players' phones taught us, written so the other ports can reuse it. Each section
says what was measured and what is still inferred.

## 1. Crash in a late boss: code the codegen never saw

**Symptom:** `UNREGISTERED indirect call target=0x824410D8` in one boss fight, on every GPU and driver.

**Cause:** short thunks whose only references are `lis`/`addi` pairs that build a table in code. `fptr_scan` only
finds pointers stored in data, so the codegen never registered them. The crash waits until the game takes that path,
which can be many hours in.

**Technique:** do not wait for reports. Sweep the image: for every hole between recompiled functions in `.text` that
decodes as code, register it in the overrides file. In Metal Gear Rising this found 335 functions, including the two
that crashed. The upstream project fixed the same two addresses separately, which confirms the diagnosis.

**Limit:** the sweep proves the targets are registered, not that the boss runs. Reaching the boss needs a save from
that point.

## 2. Qualcomm stock driver: fewer than 8 descriptor sets

**Symptom:** SIGSEGV inside `vkCreatePipelineLayout` (fault `0x100000019`) on Adreno 7xx Gen 3 and 8xx with the stock
driver.

**Cause:** the driver reports `maxBoundDescriptorSets = 7`, and the renderer made an exception for Adreno because
Turnip reports 4 and works with 8. The exception must look at `driverID`, not the vendor.

**Rule:** decide driver quirks by `VkPhysicalDeviceDriverProperties::driverID`. The vendor ID says nothing about which
driver is loaded on Adreno.

## 3. Picture cut to a rectangle on newer Mali

**Symptom:** on Mali-G710/G720 class GPUs the final picture is clipped in screen pixels from the origin: 1024x720 at
720p, 768x768 at 540p, about 1534x1077 at 1080p. The HUD overlays are fine and the scale is correct. The width equals
the shadow target size at that resolution.

**Status: inferred.** The fix re-emits the viewport and scissor inside each render pass, because the pass only opens at
the first draw and the state was recorded before it. No affected device was available: this needs a test by a
player. The Mali-G57 does not reproduce it.

## 4. Automatic layout switching: use the game's mode, not its flags

**Symptom:** on-screen controls changed between menu and combat by themselves: a median of 11 s between switches, up
to 179 in one session.

**Cause:** the state flag (`0x01000111`) flips off during normal play, 357 times in the logs. Hysteresis on a noisy
signal only delays the noise.

**Technique:**

1. Log the raw state every time it changes, and collect it from players.
2. Replay the logs through the old and new state machine offline before touching a device.
3. Walk the game by hand or by script and write down each mode. In MGR: 0 title, 1 in game, 3 pause, others are menus,
   8 and 9 are short transitions.
4. Use a single coarse signal, with a stability time per class (in game 1 s, menu 0.5 s, title 3 s) and a minimum dwell of
   2 s. Unknown modes hold the current layout. A manual choice holds until the game changes class.

**Result on the Cube:** 23 switches: one entering the game and two for each of the 11 pause cycles, and none in 4 Codec cycles.

## 5. Rumble that never stops

**Symptom:** "it keeps vibrating with nothing happening".

**Cause, measured with `dumpsys vibrator_manager`:** the game leaves its ramps at a low nonzero value (0.35, 0.15). A 360
motor barely turns at that level, but a phone or handheld motor is felt all the time. SDL resends the last value every 2 s
with a 5 s duration, so it never ends. Android's vibrator history shows it directly: the same amplitude replaced every
2.0 s.

**Fix:** each new value buzzes for at most 1 s, and a repeated value does not arm it again. Do this in both the SDK
(`SetDeviceVibration`, which covers every pad) and the Android handler.

**Test tip:** a test rule such as `vibration = false` hides this class of bug. Run one pass with it on.

## 6. Touch Blade Mode (or any held-trigger aim mode)

Holding a trigger, moving with the left thumb and aiming with the right is hard on glass. What worked:

- The trigger becomes a toggle (tap in, tap out), keeping "hold" as an option.
- While it is on, the right half of the screen is a swipe zone. The stick follows the swipe direction, and the origin
  trails the finger at a fixed radius, so changing direction changes the angle at once without returning to the
  starting point.
- Buttons that make no sense in the mode are hidden; the quick attack buttons stay.
- Any layout change or menu releases the toggle, or the trigger stays stuck.

## 7. External controller mapper without touching SDL

Translate at the Android layer: a device with a saved mapping sends its events to the virtual pad and they are consumed
before SDL sees them. A device without a mapping is untouched, so the default path carries no risk.

**Automatic mapping:** start from what the device reports (`hasKeys`, motion ranges), then apply the SDL GameControllerDB
Android line if vendor and product match (GUID bytes 4-5 and 8-9, little-endian). Button indices in those lines are
`SDL_GamepadButton` values. Axis indices follow the order of SDL's `RangeComparator`, so reproduce that sort.

**Testing with nobody there:** the adb shell is in the `input` group, so `sendevent` on the real `/dev/input/eventN`
drives the physical pad path. Send axes as a ramp (several values): SDL takes an axis's first value as its zero point, so a single
`sendevent` to a fixed value moves nothing, and that looks like a game bug. A real stick sends dozens of values per second and does not
hit this.

## 8. Audio: what the logs can and cannot prove

Voice leak telemetry (allocated and released XMA contexts) showed that the wave tail fix works: voices return to the floor
even after two hours. It cannot show a silent voice, or a sound event that failed. So keep two things logged even with
tracing off: failed sound events and banks (rate limited), and the driver's xrun count
(`AAudioStream_getXRunCount`). Crackling with 0 underruns at the game's stream can only be diagnosed with the second one.

Calculated path latency in Zandatsu is about 170-240 ms from submit to speaker: queue 43 ms, SDL mix buffer 40 ms, AudioTrack
82-148 ms. It does not explain reports of audio arriving before the picture.

**Queue measurement (Cube, fight, 2 runs per value):** `audio_maxqframes` 8 → 4 cuts the queue from 42.7 to 21.3 ms. Underruns were
34/30 at 8, 38/34 at 6 and 27/29 at 4, all in seconds with no sound: 0 underruns in about 1,170 seconds with sound. Playback had no
measured gaps in that window. Quality by ear was not evaluated.

## 9. A pinned thread passes on its core: everything it creates is born pinned

**Symptom:** the main thread is pinned to the fastest core for performance. In the game's profile it shows up sleeping 97% of the
time, and workers fight over one core while the others are free.

**Cause:** on Linux a new thread inherits its creator's affinity mask. Pinning the main thread early means everything it creates
later is born on that same core. In Metal Gear Rising on the Retroid Pocket 5: 4 Havok workers and 2 game threads on CPU 4, next to
the main thread. One of them spent 51% of its time in that core's queue against 36% running.

**How to find it, without root:**

- `/proc/<pid>/task/*/status` (`Cpus_allowed_list`) lists who is pinned. Any thread you did not pin on purpose is a suspect.
- `/proc/<pid>/task/*/schedstat` gives on-CPU and run-queue time. Take two reads a few seconds apart.
- `simpleperf record --trace-offcpu` on a debuggable APK shows where each thread sleeps. The stack walks up through recompiled code.

**Fix:** a loop that scans `/proc/self/task` every second and frees whoever has exactly the inherited mask. It also catches driver
threads and `std::thread`, which do not go through the SDK. Threads pinned on purpose are left alone.

**Result, fight at 480p with limited clocks:** RP5 from 33.5 to 35.1 fps; Cube from 35.8 to 36.4 fps. Differences of this size are close
to the noise between runs. Restricting the children to little cores made the Cube worse (30.7 fps): do not do that.

**Limit:** the gain is small because no thread is saturated. High queue time on these threads also includes very frequent switches
(4 to 7 thousand per second), so read `schedstat` together with the switch count, not alone.

## 10. GPU hang that kgsl recovers: dump the ring from inside the game

Asking for the command ring through a file, to be served on the next frame, fails when the game itself closes on seeing the hang. The
tool also read `dmesg -w`, which replays old hangs when it opens. What works:

- The watchdog that reads kgsl's `faultcount` dumps the ring before closing the game.
- The PC tool follows `faultcount`, not `dmesg`, and copies the snapshot right away.

The Mesa tables (`adreno_pm4.xml`, `a6xx.xml`) are not in the repository: download them and point `MESA_XML` at the folder.

**Measured workaround (RP5, SD480+ profile, Turnip):** a buffer marker at the start of the pipeline on every draw eliminated the hang: 0
in 6 runs of 5 minutes, against 9 in 14 without it. The cost in fights was 36.5 to 35.4 fps and 13.9 to 17.0 ms of GPU time. The marker
flushes caches and changes the GPU's pacing, so this works around the hang without explaining its cause. The two mapped hangs landed in
different places (one in the 256x256 particle pass), which argues against a single guilty shader.

**Policy:** do not enable it for everyone if the cost hurts the frame target. Enable it only after the first hang on that driver and tell
the player, using the same watchdog that already detects the hang.
