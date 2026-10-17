# 120 FPS: native and interpolated

How the two 120 FPS modes of Dragon Burst work, and how to bring them to another port (Dragon Fury
next). This is item 2 of the fixed rule in [PORTING_GUIDE.md §13](PORTING_GUIDE.md#13-fixed-rule-for-every-port).

Dragon Burst patch: `0092-frame-interpolation` (SDK, Vulkan presenter) plus the app shell
(`GameActivity`, `DisplayRates`, `GameConfig`, launcher and in-game menu).

## Contents

1. [The two modes](#1-the-two-modes)
2. [Native 120: what drives the frame rate](#2-native-120-what-drives-the-frame-rate)
3. [The display mode on Android](#3-the-display-mode-on-android)
4. [Interpolated 120: frame generation in the presenter](#4-interpolated-120-frame-generation-in-the-presenter)
5. [Logs, perf line and self-test](#5-logs-perf-line-and-self-test)
6. [Validation](#6-validation)
7. [Porting to another game](#7-porting-to-another-game)

---

## 1. The two modes

| Launcher option | Game | Screen | Cost | Latency |
|---|---|---|---|---|
| 30 FPS | 30 (`frame_rate = "30"`) | 60 Hz | 1x | - |
| 60 FPS | 60 (`frame_rate = "60"`) | 60 Hz | 2x | - |
| 120 (native) | 120 (`frame_rate = "120"`) | 120 Hz | 4x the frames of 30 FPS, each under 8.3 ms of GPU | - |
| 120 (interpolated) | 60 (`frame_rate = "60"`, `dbz3_frame_interpolation = true`) | 120 Hz | 60 FPS plus about 1-3 ms per generated frame | +1 display frame (8.3 ms) |

Both 120 options are shown only when the display has a mode of 110 Hz or more at its current
resolution (`DisplayRates.supports120`). The Retroid Pocket 5 (1080p 60 Hz AMOLED) and the RG Cube
only show 30/60, with the note "120 FPS needs a 120 Hz screen; this one goes up to 60 Hz". The
AYN Odin 3 has a 120 Hz screen and is the test device for both modes.

Presets keep 30/60 and leave a chosen 120 mode alone (`withPreset` keeps the frame rate unless the
preset is a 30 FPS one).

## 2. Native 120: what drives the frame rate

The chain in the SDK and the game:

1. The game code (Burst Limit Recompiled, `src/burstlimit_patches.cpp`) maps `frame_rate` to two
   things: the guest **frame interval** at `0x826DE600` (vblanks per game tick: 2 = 30 FPS, 1 = any
   other rate, forced through the `BurstLimit60FpsForceCap` mid-asm hooks), and the **guest vblank
   rate** through `rex::graphics::SetGuestVblankRate` (60, 120, 144, or 1000 for "unlocked").
2. The SDK's `GPU VSync` thread (`src/graphics/graphics_system.cpp`) raises the vblank interrupt at
   that rate (sleeping to about 1 ms, then yielding, so 120/144 Hz stay evenly spaced).
3. With interval 1 the game waits for the next vblank, so the vblank rate is the frame rate:
   `frame_rate = "120"` gives 120 distinct guest frames per second.

**Does the game keep its speed at 120?** Burst Limit Recompiled on PC was built for it: the option
offers 120, 144 and unlocked, and its author documents that "with 1 [the game] waits for the next
vblank, and its simulation follows the time that really passed, so the vblank rate sets the frame
rate". The fixes it ships for rates above 30 confirm the logic is time-based and list what was not:

- pause / quit-match / Training "Reset Standing Position" gates on a tick counter that is always 0
  with interval 1 (`BurstLimit60FpsSkipTickGate`);
- the play time, which counted presented frames (`BurstLimitPlayTime`, now real seconds);
- the story cutscenes, whose motion clocks were rounded to whole 30 FPS frames
  (`BurstLimitDramaSmoothMotion`).

**Verdict for Burst Limit:** native 120 works at normal game speed by design (time-based simulation,
same code path as the PC's 120/144), so it is offered, marked **experimental**, because:

- it was not validated on our side: we do not have the game binary here to read the tick code, and
  cutscenes and online were not tested at 120 (online needs both players to simulate the same
  match);
- the GPU must finish every frame in 8.3 ms. The RP5 (Adreno 650) measures 13.5-20 ms per frame at
  720p, so native 120 is for Snapdragon 8 Gen 2 or newer.

Interpolation is the recommended 120 path. To check native 120 on a 120 Hz device: the perf line
must show `game_fps` near 120 and `presented_fps` near 120, and the round timer must count down one
second per real second (stopwatch over 20 timer seconds; a 2x error shows at once).

For a game whose logic advances a fixed step per frame (most 360 games written for 30 or 60), native
120 runs the game 2-4x fast until each fixed step is found and scaled. That is per game; until it is
done, ship only the interpolated mode.

## 3. The display mode on Android

`GameActivity` used to force a 60 Hz mode always (`requestSixtyHz`), so a 120 FPS game was shown at
60 Hz. It now follows the chosen output rate (`requestDisplayRate(hz)`):

- 60 Hz for 30/60 FPS, 120 Hz for both 120 modes (`FrameMode.outputHz`);
- the mode is requested **by id** (`preferredDisplayModeId`, same resolution; `DisplayRates.pickMode`
  takes the exact rate, or for 120 the highest mode between 110 and 125 Hz), and the SDL surface is
  marked with `Surface.setFrameRate(hz, FRAME_RATE_COMPATIBILITY_FIXED_SOURCE)`. The reason is the one
  of the old code: `preferredRefreshRate` alone is a hint that several vendors ignore, and a 60 FPS
  game on a 120 Hz FIFO with a clock that drifts by 1 ms shows frames for 1 or 3 vblanks (8/25 ms
  judder);
- no 120 Hz mode: it logs `Ecra: sem modo de 120 Hz nesta tela (maximo 60 Hz): fica o de 60 Hz` and
  stays at 60;
- the in-game menu changes the mode live (`InGameActions.setDisplayRate`);
- the real display rate goes to the runtime: `NativeGameState.setDisplayHz` (JNI) ->
  `rex::perf::SetDisplayRefreshRate`, at startup, three seconds after each surface change, and on
  every `DisplayManager` change. The presenter generates frames only when this rate allows it.

## 4. Interpolated 120: frame generation in the presenter

### 4.1 Where and when

- **In the Vulkan presenter, on the guest output** (the frontbuffer the game swapped), before the
  present effects (bilinear, CAS, FSR 1). Reasons: it is game-agnostic (no game data); it runs at the
  game's resolution (921,600 pixels at 720p against 2,073,600 at the 1080p output); the generated
  frame then goes through exactly the same effects as the real ones (sharpening, letterbox); and the
  HUD test (unchanged pixel) is exact before any rescale. The cost: the present effects run twice
  per game frame (one more FSR 1 pass per game frame when FSR is on).
- **When:** a new guest frame (a serial per mailbox image tells it from a repaint), with
  `dbz3_frame_interpolation` on, a **FIFO** swapchain, and a display at least 1.8x the game's rate
  (`GetGuestVblankRate`, 60 -> 108 Hz). Generic: a 30 FPS game on a 60 Hz screen also qualifies.
- **Pacing:** `PaintAndPresentImpl` takes the guest output once, then presents the generated frame
  and, right after, the real one. FIFO shows them on consecutive vblanks, so no timer is needed. The
  real frame reaches the screen one display frame later than without generation (8.3 ms at 120 Hz):
  this is the latency the UI note mentions. MAILBOX is not used: the second present would replace the
  first unless the presenting thread slept about 8 ms between them, and with MAILBOX that thread is
  the guest output thread.
- **Present effects order:** compute passes (generation) -> present effects -> swapchain -> UI
  overlays (ImGui is drawn on both frames).

### 4.2 Algorithm

Source: `src/ui/shaders/dbz3_frame_interp.comp` (four compute passes, precompiled SPIR-V headers in
`src/ui/shaders/vulkan_spirv/dbz3_frame_interp_p*_cs.h`). k = round(width / 1280) keeps the motion
search at a 720p budget at 2x/3x resolution.

1. **Pyramid** of the new frame: Q = 1/4k and S = 1/16k of the size, in (Y, U, V) (chroma separates
   colours with the same luma, such as Goku's yellow against the white sky), stored rgba8. The
   previous frame's pyramid is kept (ping-pong).
2. **Coarse motion on S** (80x45 at 720p): symmetric block matching, `prev(c - v/2)` against
   `cur(c + v/2)` with a 3x3 window, v in +-3 texels (+-48 px) plus half a texel of refinement, a
   small penalty on |v|. Symmetric matching gives vectors at t = 0.5 directly, with no forward
   splatting and no holes.
3. **Refinement per 8x8 block on Q** (160x90 blocks): candidates = the S vector of the block and its
   4 neighbours plus zero; then +-1 and +-0.5 Q texel around the best; 4x4 window. Blocks whose best
   error stays high count as "not found".
4. **Per pixel** (full resolution):
   - **HUD and still areas:** a pixel equal in both frames (max channel difference <= 1.5/255) is
     copied from the new frame. Fixed HUD elements stay sharp and never move.
   - **Scene cut:** more than half of the blocks not found -> the generated frame is the new frame.
   - otherwise the best of {vector interpolated between blocks, vector of the block, the 4 neighbour
     block vectors at quality 2, zero}, scored by the colour error between its two samples **plus a
     coherence penalty**: the block where each sample lands must move with that vector. Without the
     penalty, next to a flat object both samples can land on the object with a low error and the
     object "paints" the background it just left (the first model run showed blocks of Krillin's
     trousers on the sky).
   - **Occlusion:** when the two samples still disagree, the side whose landing block moves with the
     vector is used (the new frame where background is being uncovered, the previous one where it is
     being covered); if both or neither are coherent, a plain blend of the two frames.
5. The same pass copies the new frame into the history used next time.

Quality (`dbz3_frame_interpolation_quality`): 0 = plain blend only (cheapest, ghosting on motion),
1 = 3 candidates per pixel, 2 = 7 candidates (better edges). The app writes 2 on GPUs whose
recommended preset is High or Ultra (Adreno 730+, Dimensity 8100+, Exynos with Xclipse), 1 elsewhere.

### 4.3 Cost

Texture operations per generated 720p frame (all bilinear on rgba8 except the vector fetches):

| Pass | Work | Taps |
|---|---|---|
| 1 pyramid | 57,600 Q texels x 4 | 0.23 M |
| 2 coarse | 3,600 S texels x 57 candidates x 18 | 3.7 M |
| 3 refinement | 14,400 blocks x 22 candidates x 32 | 10.1 M |
| 4 per pixel, quality 1 | 921,600 px x 12 | 11.1 M |
| 4 per pixel, quality 2 | 921,600 px x 32 | 29.5 M |

Plus two 720p rgba8 writes (history and generated frame, 7.4 MB). Estimate: quality 1 about 2-3 ms
and quality 2 about 4 ms on an Adreno 650 (RP5 class, which has no 120 Hz screen anyway); on an
Adreno 830 (Odin 3) quality 2 about 1-1.5 ms. These are estimates from the operation counts; the
perf line measures the real value with GPU timestamps (`interp=... gpu:X.XXms`).

### 4.4 Cvars

| Cvar | Default | |
|---|---|---|
| `dbz3_frame_interpolation` | false | On/off, hot reload. |
| `dbz3_frame_interpolation_quality` | 1 | 0 blend, 1 motion, 2 motion + neighbours; hot reload. |
| `dbz3_frame_interpolation_display_hz` | 0 | Display rate override (0 = from the platform); for PC or tests. |

## 5. Logs, perf line and self-test

On every state change:

```
dbz3: interpolacao de frames: ativa (tela 120 Hz, jogo 60 FPS -> 120, FIFO_RELAXED, 1280x720, qualidade 2)
dbz3: interpolacao de frames: a espera: tela de 60 Hz, precisa de 108 Hz para 60 FPS
dbz3: interpolacao de frames: a espera: modo de apresentacao MAILBOX sem vsync (precisa de FIFO)
dbz3: interpolacao de frames: imagens 1280x720 (k=1, luma 320x180 e 80x45, blocos 160x90)
```

The perf line (every 5 s with `dbz3_perf_logging`) now shows what reaches the screen next to what
the game renders, and the generation of the window:

```
dbz3: perf fps=60.0 ... game_fps=60.0 presented_fps=120.0 interp=gerados:300 sem_gerar:0 gpu:1.21ms recurso:2.3% cortes:0 gpu_ms=...
```

`gerados` = generated frames presented, `sem_gerar` = new frames shown without one (first frame, size
change), `gpu` = GPU time per generated frame, `recurso` = share of the changed pixels that used the
occlusion fallback, `cortes` = scene cuts.

Interpolation does not change the game's image (the self-test photographs the game output), so it
is not a self-test switch. `autoteste.txt` gets one line with how frames reach the screen:

```
Apresentacao: FIFO_RELAXED, tela 120 Hz, jogo 60 FPS, interpolacao de frames: ativa (...) | frame_rate=60 dbz3_frame_interpolation=true
```

## 6. Validation

`tools/frame_interp_ref.py` (Dragon Burst) is a numpy model with the same maths and thresholds as the
shaders. Real consecutive frame pairs are not available offline: `.dfc` captures read back the
resolves of their first frame only. So pairs are built from one real frame: the final image, the
same before the HUD and the linear depth (all from `dfc_textures.py --resolves`) separate background,
characters and HUD; the background (with the holes filled) and each character move with different
vectors and the HUD stays still. That gives real textures, real occlusions and an exact reference
at t = 0.5.

PSNR against the reference, only over the pixels that change (three captures, "fast" = background 24
px and characters 36-38 px per frame in opposite directions):

| Scene | Quality 2 | Quality 1 | Plain blend | Repeat frame |
|---|---|---|---|---|
| Sky, motion blur, normal | 34.1 dB | 33.1 | 28.3 | 24.1 |
| Sky, motion blur, fast | 28.2 | 26.9 | 23.8 | 20.0 |
| Textured landscape, normal | 33.9 | 32.1 | 25.5 | 22.8 |
| Textured landscape, fast | 28.1 | 26.6 | 21.9 | 19.6 |
| Smooth sky, small characters, normal | 39.3 | 38.3 | 34.1 | 29.5 |
| Smooth sky, small characters, fast | 28.6 | 28.6 | 29.3 | 26.4 |

The scene cut test (two different captures as a pair) gives the new frame exactly. Known weak spots:
semi-transparent motion-blur trails at large relative motion tear at the edges, and motions above
about 54 px per frame fall back to blending.

## 7. Porting to another game

1. Apply the SDK patch (`0092-frame-interpolation`): it is game-agnostic. The cvars and logs keep the
   `dbz3_` prefix (OptXbox contract).
2. App shell: replace any forced 60 Hz with `requestDisplayRate(hz)`, call
   `NativeGameState.setDisplayHz` at start and on display changes, add the JNI pair
   (`nativeSetDisplayHz`, `nativePresentInfo`), and copy `DisplayRates.kt` and the `FrameMode` part of
   `GameConfig.kt`. Show the 120 options only on 110 Hz+ screens.
3. Interpolated 120 needs nothing from the game but a steady 60 FPS. Check that the swapchain is FIFO
   (`VulkanPresenter: Created ... presentation mode 2 or 3` in the log) and that the HUD stays sharp.
4. Native 120 needs the game: find how it limits its frame rate (vblank interval, swap interval, its
   own timer), raise the guest vblank rate (`SetGuestVblankRate`), and then find every fixed per-frame
   step (timers, physics, animation clocks, input repeat, play time). Until that is validated with a
   stopwatch, do not ship it.
5. Add the self-test line and check the perf line on a 120 Hz device.
