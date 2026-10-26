# Renut on the Dragon Ball ports: what Zandatsu taught us, and the plan

[Português (Brasil)](../pt-BR/RENUT_DBZ.md) · **English**

One document for **Dragon Fury** (Budokai 1 and 3, HD Collection) and **Dragon Burst** (Burst Limit). Paste it (or
point to it) in each port's Claude Code. It gathers what worked and what didn't on Zandatsu (Metal Gear Rising),
2026-10-22 to 10-26, and the plan to bring the native renderer (Renut) and the rest to both games.

Renut technical guide: [D3D_RENDERER.md](D3D_RENDERER.md). Working method: [ROADMAP.md](ROADMAP.md) ("How to
work"). Single SDK: [../../sdk/README.md](../../sdk/README.md).

## 1. Zandatsu results

| Device | GPU / driver | Setup | Result |
|---|---|---|---|
| Retroid Pocket 5 | Adreno 650 / Turnip | Renut 720p, fight | ~59 fps, GPU 9–11 ms (Xenia: 45.9 fps, GPU 17.5 ms) |
| Retroid Pocket 5 | Adreno 650 / Turnip | Renut 1080p | 47 fps default, up to 55.6 with the new options |
| RP5 limited to Snapdragon 480+ | `device-profile.sh limit sd480p` | Renut | 33.7 → 42.4 fps after optimizing |
| AYN Thor | Adreno 740 / Turnip | Renut 1080p + FSR | 60 fps |
| AYN Odin 3 | Adreno 830 | Renut 1440p + FSR | 60 fps |
| RG Cube | Mali-G57 / system driver | Renut (BC via compute) | 36–40 fps (Xenia: 33–35) |
| Galaxy S26 (Xclipse 960) | Samsung driver | Xenia 720p (Renut not offered) | 43–57 fps, GPU ~14 ms |

Renut wins mostly on the GPU (the emulated path spends a lot on EDRAM resolves and copies). On the CPU, `cores=2`
and `-Bsymbolic-functions` paid off; ThinLTO did nothing.

## 2. Lessons (apply to both games)

### Method
- **Claude Code in the terminal** with the devices on adb, working alone: build, install, test, read logs.
- **Devices on the wall charger, adb over Wi-Fi** (`adb tcpip 5555` once over the cable; lasts until reboot). Low
  battery throttles the GPU and invalidates numbers; it looked like "a hang every 13 min" on the RP5.
- **Limits on everything:** time per phase, at most 5 min per option test, 3 failures in a row = drop the approach.
- **One device per Claude Code session.**
- **One branch per night/day**, nothing on main without review; a `docs/NIGHT_*.md` / `DAY_*.md` report with a table.

### Drivers
- **On Adreno, Turnip is required for Renut.** The RP5 system driver is Vulkan 1.1 without `shaderInt64`: the game
  falls back to Xenia and the player thinks the port is slow. The app warns about it prominently.
- **Renut is offered by what the GPU supports**, not by vendor: buffer device address, `shaderInt64`, descriptor
  indexing (8,192 textures), BC textures (or compute decode), D32S8. When it isn't offered, the exact reason goes to
  the log.
- **Mali:** no BC. BC1–7 decode by compute shader (Granite shaders, MIT; idea from
  [bcn_layer](https://github.com/leegao/bcn_layer)) goes **inside Renut**, at texture upload, not as a Vulkan layer
  (layers don't load in a release APK). Cost: memory (4–8×). Arm driver before r52: broken dynamic rendering
  ([EMULATOR_LESSONS.md §1.5](EMULATOR_LESSONS.md)). MaliSX2 only offers Vulkan 1.1 and was dropped.
- **Xclipse (Samsung/AMD):** the Samsung driver is Vulkan 1.4. [RADV Xclipse](https://github.com/JimVulkan/radv-xclipse)
  imports through the same path as Adreno drivers (zip with `meta.json` + `vulkan.radeon.so`), as experimental:
  BC4/5/7 copies may come back converted and the phone may reboot after a hang.
- **Adreno 650 at 1080p:** GPU hangs only on the RP5; Thor and Odin 3 are fine. Check `dmesg`
  (`kgsl: GPU hang detected`) before touching the game.
- **Driver choice is always the player's**, never a silent switch. The driver screen only shows drivers for that GPU.

### Distribution (required before any release)
- Recompiled code and translated shaders come from the game: **never in the clear in the APK or in git**.
- Zandatsu puts the game code and shader cache in a separate `libgame.so`, **encrypted (AES-256-GCM) with key =
  SHA-256 of the decrypted PE image of `default.xex`**. On import the app reads the player's XEX, checks it,
  decrypts into private storage and `dlopen`s it. Wrong XEX = message with the expected title ID.
- `tools/check-clean.py` looks for game pieces in the final APK (with a positive control); only "CLEAN" ships.
- Import straight from the ISO, no extraction.
- Release: APK built on the PC, `gh release create` with pt/en/es notes; back up the signing key (even the debug
  one), or updates won't install over the old version.

### Graphics options
- Only offer what the game **has** and what was **measured** (on MGR, SSAO and depth of field don't exist on 360).
- Turning an effect off never leaves its texture unwritten: hand over a neutral texture or the original image.
- FSR 1 (EASU+RCAS) and CAS live in Renut's final pass.
- Resolutions 540p to 4K; above 720p, mark as experimental whatever crashes within 2 min of fighting.
- **First launch:** the app detects the GPU, compares it with the tested-device table and **suggests** a profile;
  the player accepts or picks manually.

### Weak-device testing without buying devices
- `tools/device-profile.sh` (Hidden Leaf) with the `hlprofile` app (PServerBinder, no su) limits the RP5 to a
  Snapdragon 665/680/480+/695. The GPU stays above the target even at minimum clock: write down the gap.

## 3. Plan per game

### Dragon Fury (Budokai 1 and 3, HD Collection)
- Disc: `yah_launcher` + `yae1_xenon.xex` + `yae3_xenon.xex`, XDK 21119. **One import, both games in the launcher.**
- Hook map: [maps/dbz-budokai-hd/](../../maps/dbz-budokai-hd/) — 27 of 29 functions in both. `DrawVertices` missing
  (maybe only `DrawIndexed` is used); `InsertCallback` probable; `EngineSwapProgress` is MGR-only.
- Order: M1 → M3 of [D3D_RENDERER.md §3](D3D_RENDERER.md) on Budokai 3, then Budokai 1 reuses it.

### Dragon Burst (Burst Limit)
- XDK 6683: the MGR map does not apply. Starting points from `optxbox d3dmap`: Swap `820B64C0`, KickOff `820AE690`,
  draws `820A8538`/`820A8A20`/`820A8E10`, CreateDevice `820AEAF0`, D3D library at `820ADFB0`–`820BF280`
  ([maps/dbz-burst-limit/](../../maps/dbz-burst-limit/)). Build its own hook map before M1.

### Both
- The old native-render steps (`dbz3_*` on the emulated path) left open issues: review them before comparing.
- Bring over from Zandatsu: encrypted `libgame`, ISO import, first-launch suggestion, Turnip warning, per-GPU driver
  screen, FSR/CAS in Renut, `check-clean.py`.

## 4. Required tests

- **Fight mode and campaign/story mode.** The fight menu is not enough: enter the campaign, play a few minutes, go
  through cutscenes and scene/map transitions. The old native render left issues there.
- **Repeatable bench:** CPU vs CPU fight, same characters and stage, 2 min; average and minimum fps, GPU ms.
- **Regression before every commit:** title, menus, load save, campaign (a few minutes + a cutscene), fight, end of
  fight / game over and continue. On Adreno (RP5) and Mali (Cube).
- **Screenshots** before/after at fixed points; a uniform screenshot = invalid test.
- GPU hangs counted from `dmesg`, not from fps.

## 5. Prompt for each port's Claude Code

See the Portuguese version (§5); the user works in pt-BR.
