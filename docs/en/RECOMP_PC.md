# Recompiling PC (Windows x86) games for Android

Summary. Details (method, tools, GPU, Win32, DRM, bottlenecks, references, per-port status) live in the knowledge base
**`~/AndroidStudioProjects/PCPorts`** (local git repo, Brazilian Portuguese): start at its `README.md`.

- **Recompiler**: pcrecomp (https://github.com/sp00nznet/pcrecomp, MIT) pinned at `35548b8` plus the 14 patches from
  `codepdbh/nfsu2-recompiled`, the set that lifted NFSU2 (27,742 functions, 0 failures).
- **Win32 runtime**: our own, 4 GB guest memory, synthetic IAT, serialized guest threads; same code on Linux (M0) and Android (M1).
- **GPU**: D3D9 → 32→64-bit COM bridge → dxvk-native (1.9.2b with codepdbh's Android recipe; 2.7.1 builds on Linux) → Vulkan.
  gl4es does **not** fit an SM3 D3D9 game (no MRT, no depth reads); fallback is an own D3D9→GLES 3 backend using MojoShader.
- **Distribution**: game code only inside an encrypted `libgame` keyed from the player's executable; DRM identified only.
- **First port**: Metal Gear Rising: Revengeance PC → `PCPorts/ports/mgr-pc/`.

## MGR PC milestones (go/no-go)

| Milestone | Date | Result | Proof |
|---|---|---|---|
| M0 — Linux to title screen (DXVK) | 2026-11-19 15:41 | **GO**: logo + "PRESS ANY KEY", 120 s without a crash, ~24 fps at -O0 (PC, headless) | `PCPorts/ports/mgr-pc/DIARIO.md` |
| M1 — Android Odin 2 Mini to title | 2026-11-19 16:05 | **GO** with Turnip v27 (sd480p profile, title 17–20 fps at -O1); Qualcomm driver corrupts the image | `PCPorts/ports/mgr-pc/DIARIO.md` |
| M2 — playable | 2026-11-19 17:14 | **GO**: menus, save (persists), combat, game over → restart, USM cutscene with subtitles, Wwise banks load; by pad and by touch | `PCPorts/ports/mgr-pc/DIARIO.md` |
| M3 — performance on the 480+ profile | 2026-11-19 18:30 | **partial**: prologue fight at game defaults 10.5 → 15.4 fps (machine-lock and wait wake-ups); 360 comparison on the same device blocked (no internal storage) | `PCPorts/gargalos/README.md` |

Open owner decision: the Steam check (the game quits without `SteamAPI_Init`), see `PCPorts/drm-legal/README.md`.
