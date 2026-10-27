# Renut on the Dragon Ball ports: what Zandatsu taught us, and the plan

[Português (Brasil)](../pt-BR/RENUT_DBZ.md) · **English**

One document for **Dragon Burst** (Burst Limit) and **Dragon Fury** (Budokai 1 and 3, HD Collection). It gathers
what worked and what didn't on Zandatsu (Metal Gear Rising), 2026-10-22 to 10-27, and the plan to bring the native
renderer (Renut) and the rest to both games. **Order: Burst Limit first, then Budokai 3 with Budokai 1.** For now,
**everything for Adreno**; Mali later. The Portuguese version is the reference and holds the ready-to-paste prompts.

## 1. Zandatsu results

| Device | GPU / driver | Setup | Result |
|---|---|---|---|
| Retroid Pocket 5 | Adreno 650 / Turnip MrPurple T19 | Renut 720p, fight | ~59–60 fps, GPU 8–11 ms (Xenia: 45.9 fps, GPU 17.5 ms) |
| Retroid Pocket 5 | Adreno 650 / Turnip | Renut 1080p | 47 fps default, up to 55.6 with the new options |
| RP5 limited to Snapdragon 480+ | `device-profile.sh limit sd480p` | Renut | 33.7 → 42.4 fps after optimizing |
| AYN Thor | Adreno 740 / Turnip | Renut 1080p + FSR | 60 fps |
| AYN Odin 3 | Adreno 830 / Turnip Gen8 V38 **or Qualcomm driver** | Renut 720p | 59.3 fps; GPU 5.3 ms (Turnip), 4.8 ms (Qualcomm) |
| Honor Magic 7 Pro | Adreno 830 / Turnip Gen8 V38 | Renut 1080p, 120 interpolated | game 60, screen 117 fps, GPU 11.6 ms |
| RG Cube | Mali-G57 / system driver | Renut (BC via compute) | 36–40 fps (Xenia: 33–35) |
| Galaxy S26 (Xclipse 960) | Samsung driver | Xenia 720p (Renut not offered) | 43–57 fps, GPU ~14 ms |

## 2. Lessons

### Method
- Claude Code in the terminal, devices on adb, working alone; devices on the wall charger, adb over Wi-Fi.
- Limits on everything (time per phase, 5 min per option test, 3 failures = drop the approach); one device per
  session; one branch per night/day.
- **Report as an Artifact** (private claude.ai page) after every long session: summary table, screenshots next to
  each item, before/after, drivers, pending items, commits; the same as `.md` in `docs/`; 5 lines + link in the
  terminal.
- **Proof is the log, not the agent's ears or eyes.**

### Drivers
- Renut is offered by what the **active driver** supports (BDA, `shaderInt64`, descriptor indexing, BC or compute
  decode, D32S8); the exact reason is logged when it isn't.
- **Driver warnings by what is missing, not by "it's Adreno".** Adreno 650 system driver lacks `shaderInt64` (falls
  back to Xenia); Adreno 830 Qualcomm driver runs Renut, even lighter than Turnip.
- Tested: Adreno 650 = Turnip MrPurple T19 (rare hangs; Qualcomm v615.77 faults in ~36 s); 740 = Turnip; 830 =
  Turnip Gen8 V38 or system driver; Adreno 710 system driver = SIGBUS opening Renut (fall back to Xenia).
- **Losing the GPU must not close the game:** handle `VK_ERROR_DEVICE_LOST`/faults.
- Mali: BC decode by compute inside Renut; Arm driver before r52 has broken dynamic rendering. Xclipse: RADV Xclipse
  importable as experimental. Driver choice is always the player's.

### Audio (applies directly to the Dragon Ball ports)
- **SDK XMA bug:** the decoder stopped 512 samples (one frame) before the end of every sound, so voices never
  finished and kept their XMA context; in fights the contexts ran out and new sounds (enemies, quick combos) didn't
  play. Fixed in the SDK. **If hit or character sounds are missing, this is it.**
- The output stream is reopened by itself if it stops; `audio_trace` cvar for diagnosis.

### Distribution
- Game code and translated shaders never in the clear: encrypted `libgame.so` keyed by SHA-256 of the decrypted PE
  image of `default.xex`; `check-clean.py`; ISO import; bump `versionName`/`versionCode`; back up the signing key.

### Interface and options
- First launch: detect the GPU, **suggest** a profile from the tested-device table; text consistent with the driver
  table.
- Profiles with a target device; FSR 1/CAS in Renut's final pass.
- FPS 30/60 in both renderers; **interpolation** (`dbz3_frame_interpolation`, SDK 0092) ported to Renut's final
  pass (renut/0025): **30 → 60 for games that run at 30, 60 → 120 on 120 Hz screens**, up to 1080p.
- Labeled FPS meter (SDK 0185). Aspect option always visible; widescreen (hor+) only on Renut. Sensor landscape,
  never portrait.

### Touch controls
- Mapping from the game's own controls screen; every tap held at least 80 ms; automatic menu ↔ fight switch from
  game state in memory; a second, original visual style as an extra option.

### Weak-device testing
- `tools/device-profile.sh` + `hlprofile` (PServerBinder). Odin 2 Mini (8 Gen 2) needs its own `sd480p` profile:
  X3 off, two A715 as the A76s (calibrated with Geekbench 7), A710 off, A510 as the A55s, Adreno 740 at minimum.

### Pending on Zandatsu
- Plume render passes LOAD/STORE color and depth every pass; CLEAR/DONT_CARE where possible (branch `perf/tiler`).

## 3. Plan per game
- **Burst Limit first:** XDK 6683, own hook map (starting points in [maps/dbz-burst-limit/](../../maps/dbz-burst-limit/)),
  merge with the PC version (what makes sense on Android), in-game menu review.
- **Then Budokai 3 + Budokai 1:** one HD Collection import, both games in the launcher; hook map in
  [maps/dbz-budokai-hd/](../../maps/dbz-budokai-hd/) (27/29).

## 4. Required tests
Fight **and** campaign/story mode; CPU vs CPU bench; regression before every commit; sensor landscape; all drivers
for the GPU (10 min each, hangs from `dmesg`); screenshots at fixed points.
