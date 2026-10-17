# Native Renderer: Step-by-Step Method

**English** · [Português (Brasil)](../pt-BR/RENDER_NATIVO.md)

This document describes how to go from the emulated GPU path (Xenia-derived, with EDRAM emulation)
to a definitive native renderer, replacing the game's frame one part at a time. Every step has its
own switch, its own logs and its own test, so the port always has a working fallback. The worked
example is Dragon Burst (Dragon Ball Z: Burst Limit), steps 1–4.

## Contents

1. [Two levels of work](#1-two-levels-of-work)
2. [Prerequisites](#2-prerequisites)
3. [Step A: capture](#3-step-a-capture)
4. [Step B: frame map](#4-step-b-frame-map)
5. [Step C: cost per pass](#5-step-c-cost-per-pass)
6. [Step D: the replacement procedure](#6-step-d-the-replacement-procedure)
7. [Worked example: Burst Limit steps 1–4](#7-worked-example-burst-limit-steps-14)
8. [Self-test results (2026-10-16)](#8-self-test-results-2026-10-16)
9. [Lessons learned](#9-lessons-learned)
10. [What remains before the renderer is definitive](#10-what-remains-before-the-renderer-is-definitive)
11. [Checklist for a new game](#11-checklist-for-a-new-game)
12. [Making the process faster for the next game](#12-making-the-process-faster-for-the-next-game)

---

## 1. Two levels of work

OptXbox is **not** a native renderer. It is a capture and analysis tool: it shows, frame by frame,
what the game asks of the Xbox 360 GPU (draws, resolves, textures, shaders) and how much each part
costs on an Android device. That information is used at two levels:

1. **Optimizing the emulation** (the `dbz3_*` switches in [PATTERNS.md](PATTERNS.md), patterns A–D):
   the game still draws everything as on the Xbox; Xenia just does less useless work.
2. **Native renderer**: replacing whole parts of the game's frame, one at a time, with code written
   for the device GPU (a compute shader, one pass instead of several, the final image presented
   directly). Each replacement is its own switch, which can be turned off for comparison. At the end
   of this stage only the scene draws remain on the emulated path; post-processing and copies between
   buffers are native. The final stage replaces the D3D level itself
   ([section 10](#10-what-remains-before-the-renderer-is-definitive)).

The native renderer is what lets a game run on weak GPUs (Mali), but it does not come in one piece:
each step needs a capture, a frame map and a test on the devices.

---

## 2. Prerequisites

Do not start a native step until all of these hold:

1. **The image is correct on Vulkan.** In Burst Limit the black fight was a SPIR-V translator bug:
   `exp_adjust` was read from fetch constant word 4 (the LOD bias) instead of word 3 (patch 0064).
   A native renderer on top of a wrong image only hides the problem. The method to reach a correct
   image is in [PORTING_GUIDE.md](PORTING_GUIDE.md#8-phase-3-debugging-wrong-or-black-images).
2. **The emulation optimizations are on and validated** (direct resolve to texture, direct render
   targets, `Clear()` 4x → 1x). The native steps reuse their parts (the imageStore resolve compute,
   the per-configuration render target images).
3. **The capture records the three extra record types** described in step A.
4. **The device test set is fixed**: the weakest target devices (Dragon Burst: Retroid Pocket 5 /
   Adreno 650 and RG Cube / Mali-G57) and one fixed scene.

---

## 3. Step A: capture

Take a two-frame `.dfc` capture in the heaviest scene (in-game menu → System → Capture 2 frames). For
native work the capture must contain, in addition to registers, draws, resolves, shaders and memory
(records 1–7):

| Record | Name | Content | Patch (Dragon Burst) | Tool |
|---|---|---|---|---|
| 8 | resolve readback | the bytes each resolve of the first captured frame wrote, read back from the GPU (up to 160 MB per capture; the resolve shortcuts are off in that frame so everything goes through memory) | 0058 | `dfc_textures.py --resolves` |
| 9 | texture event | each texture load and invalidation: kind (1 load, 2 invalidation), base, width, height, format, flags | 0061 | `dfc_textures.py --eventos [--addr X]` |
| 10 | draw outcome | the line where each draw returned in `IssueDraw` and the result (drawn, skipped, placeholder pipeline) | 0062 | `dfc_textures.py --eventos` |

Record 8 is what makes offline work possible: in Vulkan, resolves never reach guest memory, so
without readback the textures in the capture are zeros. With it, every intermediate image of the
frame can be saved as PNG:

```bash
python3 tools/dfc_textures.py capture.dfc --out resolves --resolves
```

Each PNG comes with the percentage of non-black pixels (depth and 32_FLOAT targets in grayscale).
These images are also the reference to validate a native replacement offline. The full record
format is in [DIAGNOSTICS.md](DIAGNOSTICS.md#4-frame-capture-dfc).

---

## 4. Step B: frame map

Turn the capture into a table of passes in frame order. For each pass note: render target (pitch,
MSAA, EDRAM base), shaders (VS and PS hashes), what it reads (textures by address) and where it
resolves to.

```bash
python3 -m optxbox timeline capture.dfc --frame 0
python3 -m optxbox timeline capture.dfc --frame 0 --draws
python3 tools/dfc_textures.py capture.dfc --out resolves --resolves
```

Burst Limit fight frame (RP5, 332 draws, identical on the Mali):

| Draws | What it is | Target / resolve |
|---|---|---|
| 0–23 | 24 colorless points (mask 0, 16x16 scissor) | p1280 1x |
| 24–53 | shadow / silhouette (1x Clear + 4x Clear p520), resolve 0ECB9000 1024x1024 | p1040 1x |
| 54 | XDK `Clear()` (VS 0A6D1DD7…, PS 2E372EA2…, 4x p640), pattern A | 4x → 1x |
| 55–128 | scene, first pass (fighters with a second skinned stream) | p1280 1x |
| 129–136 | color resolve 0E589000 + depth resolve 0E921000; depth 24_8 → linear depth 32_FLOAT (0F451000) | |
| 137–211 | Clear + scene, second pass (same draws) | p1280 1x |
| 212–218 | distortion + aura (sprites using the linear depth), resolve 0DE59000 | |
| 220–245 | post-processing: bloom (640x360), motion blur, DOF, soft filter (skipped by default) | several |
| 246–304 | HUD (depth always passes), resolve 0E1F1000 | |
| 306–307 | 4x Clear (color@0 + depth@0) and copy of 0E1F1000 to the target | |
| 308–331 | 24 more colorless points, resolve to the frontbuffer 0C000000 | |

---

## 5. Step C: cost per pass

Take a capture with GPU time per draw on the weakest device and add up the time per pass. Each draw
runs in its own pass during that capture, so values are inflated, but they are comparable with each
other.

Burst Limit, fight with effects off, Mali-G57:

| Phase | Draws | % of time |
|---|---:|---:|
| post-processing (bloom/composition, even with the effects "off") | 25 | 31% |
| linear depth (scene copy, A55B…, D987… 24_8 → 32_FLOAT) | 8 | 22% |
| final (4x Clear + copy of 0E1F1000 + resolve to the frontbuffer) | 27 | 14% |
| shadow/silhouette (p1040) | 30 | 10% |
| scene second pass + auras | 87 | 8% |
| HUD | 65 | 7% |
| scene first pass | 75 | 6% |

**The order of the steps comes from this table**: first what costs most and is easiest to replace
without changing the image. For Burst Limit the priorities were: (1) present 0E1F1000 directly,
(2) linear depth computed directly from the depth buffer, (3) the post-processing chain reduced when
effects are off, (4) the scene first pass only when an effect reads it.

---

## 6. Step D: the replacement procedure

Apply these seven sub-steps to every native step, in this order.

1. **Recognize the pass safely.** In `IssueDraw`, check everything that defines the pass: PS and VS
   hashes, primitive and index count, render target format and pitch, MSAA, blend, color mask,
   format and size of the texture read, and the constants that change the result. If any condition
   fails, the normal path runs. Never skip a draw that was not fully recognized.
2. **Do the same work natively.** Read the registers needed (shader constants, fetch constants) at the
   draw and do the work at the right point of the frame, usually at the next resolve, which is where
   the pass result starts to exist in memory.
3. **Skip the draw and the resolve only when the replacement is guaranteed** (destination textures
   exist, pipeline compiled). Otherwise let the normal path run and **learn**: the first frame
   teaches the destination address; the following ones use it.
4. **Mark the destination memory as resolved** (`MarkRangeAsResolved`) **before** writing the
   textures. The texture cache then invalidates old copies, and the native write marks the texture as
   loaded (`Dbz3EndStorageWrite`). In the opposite order the texture reloads garbage from memory.
5. **Switch.** A cvar `dbz3_<game>_native_<step>` with `HotReload` lifecycle (so the self-test can
   toggle it live), plus a launcher option. On by default only after testing on both devices.
6. **Logs.** One line when the step activates, one line every N frames with counters, and the reason
   when it cannot run (for example `profundidade linear ainda nao (2)`), all rate-limited. See
   [DIAGNOSTICS.md](DIAGNOSTICS.md#3-native-renderer-log-lines).
7. **Test.** Same image (capture before/after and the resolve PNGs, plus the render self-test), FPS
   and GPU ms on both devices, and the switch turned off must return exactly to the previous
   behavior.

---

## 7. Worked example: Burst Limit steps 1–4

| Step | Patch | Switch (cvar) | Launcher option |
|---|---|---|---|
| 1. Final copy presented directly | 0065 | `dbz3_bl_native_present` | Native renderer: direct final image |
| 2. Linear depth by compute | 0066, 0067 | `dbz3_bl_native_linear_depth` | Native renderer: linear depth by compute |
| 3. Lean post-processing | 0068, 0069, 0070 | `dbz3_resolve_dedupe`, `dbz3_skip_null_draws`, `dbz3_bl_native_post_lite`, `dbz3_discard_full_overwrite` | Native renderer: lean post-processing (one option for the four) |
| 4. Render into texture | 0071, 0072 | `dbz3_render_into_texture` | Native renderer: passes straight into the texture |
| 3b. Contour mask by compute (first effect) | 0080 | `dbz3_bl_native_contour` | (with lean post-processing) |

### 7.1 Step 1: final copy presented directly (0065)

The end of each fight frame copies the finished image (0E1F1000) to the render target with a quad
`tex * c5` (VS 4666C5A9092B03DD, PS EC9B52789DD888F2) and resolves it to the frontbuffer. With
`c5 = (1,1,1,1)` this is an identity copy.

- **Recognition** (`IssueDraw`): PS EC9B…, VS 4666…, quad list of 4, pitch 1280, 1x, opaque blend,
  mask F, 8888 texture of 1280x720, full scissor, `c5` white. The texture fetch constant is stored
  and the draw is skipped.
- **Native work:** in `IssueCopy`, the following resolve to the frontbuffer is skipped (no clear,
  color, destination = last frontbuffer). In `IssueSwap`, fetch constant 0 is replaced by the stored
  one before `RequestSwapTexture` (the presenter reads the finished image texture directly) and
  restored afterwards.
- **Fallback:** with any other color in `c5` (fades between rounds) the normal path runs.
- **Logs:** `dbz3: render nativo: imagem final direta (N copias, M resolves saltados)` every 3000
  presented frames.
- **Result** (logs of 2026-10-15): Mali 18–20 FPS / GPU 50–54 ms with effects off; RP5 47–54 FPS with
  effects on. In the self-test of 2026-10-16 the step was worth 1.4 ms on the RG Cube.

### 7.2 Step 2: linear depth by compute (0066, fixed in 0067)

After the depth resolve (0E921000) the game draws a full-screen quad (VS 36FB87D3…, PS D9872B5A…)
that reads the resolved depth (k_24_8) and writes `A / (A - d·B)` (A = c255.x = 10000,
B = c255.y = 9999: view-space depth) into a 32_FLOAT render target, resolved to the k_32_FLOAT
texture 0F451000 (read by the bright pass, motion blur and DOF).

- **Recognition:** PS D987…, VS 36FB…, 32_FLOAT render target, 24_8 texture of 1280x720. A and B are
  read from `SHADER_CONSTANT_256_X + 255*4` (pixel shader constants start at index 256).
- **Readiness check:** destination learned, k_32_FLOAT textures with STORAGE usage, depth in a single
  render target (`GetSingleOwner`). Only then is the draw skipped.
- **Learning:** on the first frame the normal resolve teaches the destination address.
- **Native work:** at the next resolve (color 32_FLOAT → 0F451000, no clear, no exponent bias):
  `MarkRangeAsResolved`, barrier on the depth render target for compute reads, then a compute
  (imageStore variant 6) reads the depth **directly from the render target** and writes the formula
  into each destination texture.
- **Fallback:** if something does not match (destination, depth in another render target) the
  normal path runs and the step learns again.
- **Pieces that were needed besides the compute:** `VK_IMAGE_USAGE_STORAGE_BIT` also on k_32_FLOAT
  textures (the criterion only had 8888 and 24_8), and `Dbz3FindResolveTexture` accepting
  k_32_FLOAT (R32_SFLOAT, 32 bpb load). Without the second piece the step never became ready and the
  log showed the destination "learned" every frame (16,000 lines in the logs of 2026-10-16); 0067
  fixed it and added the reason line `profundidade linear ainda nao (N)`.
- **Precondition to verify in a new game:** the depth is intact in the render target because there
  are no draws between its resolve and the quad (see the frame map). Confirm this in the capture
  before reading from the render target instead of the texture.
- **Logs:** `profundidade linear -> <address>` when learned; `profundidade linear por compute
  (N frames, A=… B=…)` every 3000 frames; `profundidade linear falhou (N), volta ao caminho normal`
  on fallback; `profundidade linear ainda nao (N)` with the reason (1 no single depth source, 2 no
  destination texture, 3 texture without STORAGE, 4 compute pipeline not ready).
- **Result** (logs of 2026-10-16 07:08/07:11): RG Cube 19.6 → 21.7 FPS, GPU 50 → 45 ms; RP5 ~50 FPS,
  GPU 16–19 ms with effects. In the self-test the step was worth 4.5 ms on the RG Cube.

### 7.3 Step 3: lean post-processing (0068, 0069, 0070)

With effects off, the draw overrides skip the blurs but their resolves still run: 12 resolves in
the post-processing (capture of 2026-10-16 07:07, RG Cube). Step 3 removes work that changes nothing.

- **Null draws** (`dbz3_skip_null_draws`): draws that write nothing (no color, no depth/stencil, no
  memexport) outside occlusion queries are skipped: the 24 points per frame (PS 2E37…, mask 0, no
  depth).
- **Duplicate resolves** (`dbz3_resolve_dedupe`): a resolve with no draws since the previous one and
  the same parameters, to a destination that already holds that image, is skipped (0FF19000 after the
  DOF is off).
- **Dead resolves** (`dbz3_resolve_dedupe`): a destination whose writes are read only by skipped draws
  for 120 consecutive writes stops being resolved (10009000 twice, 0F0B9000, 0DE59000 twice, and the
  depth 0E921000, which only the step 2 quad read). A drawn draw that reads it again re-enables it
  (that frame uses the old content). See the lesson on "no reader" in [section 9](#9-lessons-learned).
- **Motion blur preparation** (`dbz3_bl_native_post_lite`): with motion blur off, its preparation
  pass (PS 29D1F5CC913EBB07) and its resolve are skipped.
- **No color load on full overwrite** (`dbz3_discard_full_overwrite`, 0070): a pass that starts with
  an opaque quad covering the scissor does not load the color (`loadOp` DONT_CARE, render area =
  scissor). This applies to every post-processing pass and saves bandwidth on tile-based GPUs.
- **Logs:** `render nativo: N draws nulos, M resolves repetidos e K sem leitor saltados (D destinos
  sem leitor agora)` every 3000 frames; `resolves: <address> (N KB) sem leitor ha 120 escritas,
  deixa de ser resolvido`; `resolves: <address> voltou a ser lido, volta a ser resolvido`;
  `passe sem carregar a cor (WxH em WxH; N ate agora)`.
- **Result:** ~1.5 ms on the RG Cube in the self-test of 2026-10-16.

### 7.4 Step 4: render into texture (0071, diagnostics in 0072)

The Burst Limit post-processing is a chain of "full-screen quad → resolve to a texture → the next
quad reads that texture". Each resolve costs a pass end and a 3.7 MB copy (on the Mali ~0.8 ms each,
~17 per frame). Step 4 makes the pass draw directly into the destination texture.

- **Recognition:** a pass that opens with an opaque quad covering the scissor gets a signature
  (shaders, target, scissor, and what the quad samples).
- **Learning:** while the pass runs normally, the resolve that ends it tells which texture it goes to.
  After **3 frames with the same result** for a signature, the next pass with that signature draws
  directly into that texture (8888 textures can be color attachments) and the resolve is skipped.
- **Native work:** the texture view is used as the pass color attachment
  (COLOR_ATTACHMENT_OPTIMAL); at the end, the memory is marked as resolved and the texture as loaded
  and ready for reading.
- **Fallback and bans:** the step gives up and **bans the signature** if another resolve comes, the
  pass targets something else before the resolve, the texture is sampled inside the pass itself, a
  draw falls outside the area, or the frame ends. It also bans the signature if a later normal pass
  needs the render target contents that went to the texture instead.
- **Requirement:** dynamic rendering. The RP5 system driver is Vulkan 1.1 without it, so step 4 does
  not run there.
- **Logs:** `render nativo: passes desenhados direto na textura: N (D desistencias, S assinaturas)`;
  `desenho direto na textura <address> abandonado (<reason>); assinatura <sig> banida`;
  `o render target ainda era preciso depois do passe <sig> (<reason>); fica banido`. Since 0072:
  `passo 4: N assinaturas (R prontas, B banidas), F feitos, D desistencias; aprender falhou: ...;
  inicio falhou: ...` every 3000 frames, and `passo 4: resolve de outro alvo (...)` when the resolve
  comes from another render target.
- **Status:** in the self-test of 2026-10-16 14:06 on the RG Cube the step did not start (no log line).
  0072 makes the matching also accept the resolve's original EDRAM base and logs why the step does
  not start.
- **20:04, RG Cube (with 0072):** `aprender falhou: resolve diferente 6055` — **no** resolve qualified.
  The `.dfc` capture showed why: every 8888 resolve in Burst Limit's post chain has
  `copy_dest_swap = 1` (the resolve swaps red and blue while copying), and step 4 required `swap = 0`.
- **Fix (0073):** the swap is now part of the prediction. When the resolve swaps R/B, the pass draws
  into a **B8G8R8A8 view of the same image** (the texture is now created with `MUTABLE_FORMAT` and a
  format list R8G8B8A8 + B8G8R8A8; the view has only `COLOR_ATTACHMENT`, via
  `VkImageViewUsageCreateInfo`, because B8G8R8A8 does not have to support STORAGE). The shader writes
  the color as it would into the render target and the image ends up with R and B swapped, exactly as
  the resolve would leave it. With dynamic rendering the attachment format is part of the pipeline, so
  there is a new bit in the pass key (`dbz3_color_0_bgra`) and a draw inside a BGRA pass uses the same
  pipeline with color 0 as B8G8R8A8. If that pipeline is still compiling, the pass falls back to the
  render target without banning the signature (log `pipeline BGRA ainda a compilar`).
- **20:30, RG Cube (with 0073):** learning now works — `18 assinaturas (18 prontas)` — but
  `nao renderizavel 15402`: the post textures have no STORAGE (8888 has the signed R8G8B8A8_SNORM
  view, so its resolve takes the buffer path) and only STORAGE textures got `COLOR_ATTACHMENT`.
  **0074:** any 2D 8888 texture without mips can be a color target (the image is already
  `MUTABLE_FORMAT`; the format list becomes {UNORM, SNORM, B8G8R8A8}; only if SNORM can also be a
  color target, because sampled views inherit the image usage). Dedicated R8G8B8A8 and B8G8R8A8
  color-target views; the log separates "not renderable" from "view failed".
- **21:12, RG Cube (with 0074): step 4 works.** 18 signatures, 14 ready, 13551 passes drawn straight
  into the texture, 4 banned by the fallbacks, same image in the self-test. Mali went to ~24 FPS /
  40 ms GPU with everything on; step 4 is worth ~4–5 ms.
- **Rule for other games:** before drawing straight into a texture, check the resolves'
  `RB_COPY_DEST_INFO` in the capture (endian, `swap`, `exp_bias`, format). Each of them changes the
  bytes in memory and has to be reproduced by the direct draw.

---

### 7.5 Step 4 without dynamic rendering (0078)

The RP5 system driver (Vulkan 1.1) has no dynamic rendering. 0078 runs step 4 with render passes too:
for a color-0-only pass, a `VkRenderPass` from the pass key (with the `dbz3_color_0_bgra` bit when the
resolve swaps R/B, giving a B8G8R8A8 attachment) and a `VkFramebuffer` with the texture view at the
predicted size. The framebuffer is destroyed once the submission that used it completes (the view can
die with the texture). The draw's pipeline is the same one with that key, so it is compatible with the
render pass. If no render pass is possible, the pass falls back to the render target without a ban.

**17/10 00:42 (RP5, Qualcomm driver, 0078):** step 4 works with render passes too — 106,572 passes
drawn straight into the texture, same image. RP5 with effects: ~53 FPS / 18 ms GPU (was 22–25 ms).
Of the three depth → color pairs only **D@0 → C pitch 16** changes the image; 0079 turns the other
two off by default.

### 7.6 Step 3b, first effect: contour mask by compute (0080)

**Choice.** Cost per post pass on the RP5 (system driver), frame 1 of the captures of 16/10 07:32,
07:48 and 08:00 (frame 0 has the resolve readbacks and is inflated), both post chains of the frame
added up (the game runs the chain twice per frame, once per fighter):

| PS | Pass | Draw ms/frame | Resolve ms/frame |
|---|---|---:|---:|
| ABBFE80C449D5F12 | contour mask (1280x720 → 0F0B9000) | **0.89–0.93** | 1.16–1.19 |
| 404B492AE8FFB3C1 | ID outline blended into the scene (last draw of the scene pass) | 0.75–0.76 | (the scene pass resolve) |
| 97906B6915CE1A5E ×2 | blur 640x360 | 0.84 | 0.60 |
| F59256F3F90DE9FF | composite (scene + blur → 0E1F1000, 0F7E9000) | 0.46–0.48 | 1.26–1.97 (3 resolves) |
| B0133EF80147AD50 | downsample to 640x360 | 0.33–0.34 | 0.29–0.30 |

The contour draw is the most expensive post draw (0.45 ms each, for 8 texture fetches and ~20 ALU
instructions: the cost is in the translated shader, not in the work) and its output is discrete
(constant colours or 0), so it can be reproduced bit for bit.

**What the pass does** (VS 7358C5B40024B42B, PS ABBFE80C449D5F12, disassembled with the SDK's
`translator_disasm`): the VS gives the pixel and its 4 neighbours (offsets c255.xy = (−1, 1) texel,
c4 = 1280x720). For each neighbour the PS reads the object ID from tf0 (0E589000, the scene's first
pass, 8888, channel read as `.z`, point filter, edge clamp): `ID = floor(channel * c255.x)` with
c255.x = 3.984375 = 255/64 (IDs 0..3); and the linear depth from tf1 (0F451000, step 2, 32_FLOAT,
point filter, **clamp to border with black border**: outside the image the depth is 0). If the 4 IDs
are not all equal the pixel is an edge and gets the colour of the ID of the neighbour closest to the
camera (`c0`/`c1`/`c2` for the IDs `c254.xyz` = 1/2/3, 0 for ID 0); otherwise 0. Ties are resolved
as in the shader: `near = (Dr > Dl) ? IDl : IDr; if (min(Dl,Dr) > Du) near = IDu;
if (min(Dl,Dr,Du) > Dd) near = IDd`. Opaque, mask F, 8888 1x render target, resolved to 0F0B9000
with R/B swap (read by the downsample B0133E).

**Validation off the device** (`tools/ref_contour.py` in Dragon Burst, numpy with the same math as
the GLSL): the inputs are the resolve readbacks of the captures (record 8: the ID texture and the
24_8 depth, converted to linear depth with A/(A − d·B) because 32_FLOAT resolves are not read back),
the output is compared with the resolve the game made. **17 draws in 11 captures** (6 RP5 system
driver, 1 RP5 Turnip, 4 RG Cube Mali), including frames with IDs 1 and 2 on screen and a blue `c1`:
**max error 0, mean error 0, 0 pixels different** out of 921,600 in every draw. Control: without
the depth comparison 2,936 pixels differ; with edge clamp instead of the black border for the depth,
13 differ — the reference does catch those mistakes.

**Native work** (`dbz3_native_contour` in `render_target_cache.cpp`): at the resolve that closes the
pass, a compute (8x8) reads the 4 neighbour IDs and only reads the depth on edges (~0.5% of the
pixels), writes the 8888 words (with the R/B swap of the resolve) into the scratch buffer and copies
them into each destination texture (`Dbz3CopyToResolveTexture`, which marks it as loaded). The
buffer path is used because the post 8888 textures have no STORAGE (signed view). Before writing:
`MarkRangeAsResolved`, and both source textures go to compute read (new usage
`kDbz3ComputeSampled`).

- **Recognition** (`Dbz3RecognizeContour` in `command_processor.cpp`, any mismatch = normal path):
  PS and VS hashes; quad list of 4, not indexed; render target pitch 1280, 1x, 8888, no exponent
  bias; opaque blend, mask F, no alpha test / alpha to mask, no stencil, depth off or "always"
  without writes; full scissor, no window offset; viewport 640/640/−360/360 enabled, XY not
  pre-transformed; VS c0–c4 bit for bit and c255.xy = (−1, 1); the 4 vertices read from memory
  (vf95, stride 4: positions ±0.5 and UV in pixels 0.5..1280.5 × 0.5..720.5, one per corner); PS
  c0–c2, c254 and c255.x finite, **c254.w = 0** (the "any neighbour with another ID" form of the edge
  in the compute depends on it), scale > 0; tf0 8888 2D tiled 1280x720, point, edge clamp
  (edge/halfway), no mips, no exponent, read channel unsigned and fraction; tf1 32_FLOAT 2D tiled
  1280x720, point, clamp to border, black border, `.x` from component 0, no mips, no exponent.
- **Readiness** (draw skipped only then): destination learned and its 8888 texture(s) present, both
  source textures present and **up to date** (nothing to load from memory: in the default setup step
  2 writes 0F451000 and the direct resolve writes 0E589000), sampled views created, pipeline ready.
  Otherwise `contorno ainda nao (N)`: 0 path/scale, 1 destination not learned (first frame),
  2 destination texture missing, 3 ID texture missing/out of date, 4 depth texture missing/out of
  date (step 2 off), 5 view, 6 pipeline; 11–19 the quad differs (1 indexed, 2 target, 3 blend/
  mask/depth, 4 scissor/viewport, 5 VS constants, 6 vertices, 7 PS constants, 8 tf0, 9 tf1).
- **Learning:** while the draw runs normally, the next resolve teaches destination, endian and swap
  (`contorno -> 0F0B9000 (endian 2, troca R/B 1)`). This hook runs **before step 4**, which would
  otherwise take that resolve (the learning pass is drawn straight into the texture).
- **Step 3 and step 4:** the textures the compute reads count as read for `dbz3_resolve_dedupe`
  (0F451000 has no other reader and must keep being resolved); the destination is removed from the
  dedupe "holders". With the draw skipped there is no pass for step 4, which therefore needs no
  dynamic rendering or render pass here: the compute runs outside passes on any driver.
- **Fallback:** a resolve that does not match, a missing texture or a draw between the skipped quad
  and the resolve (`falhou (7)`) → the normal path runs and the destination is learned again.
  During a capture's readback frame the normal path runs (the capture keeps the original pass).
- **Logs:** `render nativo: contorno por compute ativo (0F0B9000 <- IDs 0E589000 canal 0,
  profundidade 0F451000; N textura(s), troca R/B 1)` once; `contorno por compute: P passes, F falhas,
  ainda nao a/b/c/d/e/f/g (frame N)` every 3000 frames; `contorno falhou (N), volta ao caminho
  normal` and `contorno ainda nao (N)` rate-limited (1 in 600).
- **Switch:** `dbz3_bl_native_contour` (HotReload, on by default), in the self-test as "contorno por
  compute (passo 3b)", and in the launcher together with "lean post-processing".
- **To check on the device:** the activation line and the counter (≈2 passes per frame, 0 failures);
  same image in the self-test with the option on/off (outline and its blur around the fighters,
  especially in special moves where `c1` is coloured); GPU ms with and without it (expected gain:
  most of the 0.9 ms of the two draws plus their passes, minus the compute and the 3.7 MB copy).

### 7.7 Step 3b, the glow chain: shared module and downsample (0083)

**Frame map of the chain** (all captures, both chains of the frame; `D` = draw reads, `R` = resolve
writes):

```
R 0F0B9000 (contour, 0080) -> D B0133E downsample -> R 0FF19000 (640x360)
  -> D 97906B (VS 66B048, vertical blur)   -> R 10009000
  -> D 97906B (VS 4212920, horizontal blur) -> R 100F9000
  -> D F59256 composite (+ scene 0DE59000) -> R 0E1F1000 (+ R 0F7E9000 in the first chain)
```

0F0B9000, 0FF19000, 10009000 and 100F9000 each have exactly one reader (the next pass of the same
chain); in frames with depth of field the same 640x360 addresses are rewritten (resolved again)
before the DOF passes read them. So the chain could be fused, but the intermediate textures are
still written: each pass is replaced on its own, and if the chain stops half way (a pass not
recognized, a destination not learned) the next pass on the normal path reads up-to-date textures.
The extra cost of keeping them is one 0.9 MB buffer-to-image copy per 640x360 pass.

**Shared module** (`dbz3_native_post` in `render_target_cache.cpp`, `Dbz3RecognizePost` and the
`kDbz3PostSpecs` table in `command_processor.cpp`), the same scheme as the contour (0080) with what
the device taught us there built in: one GLSL source with one pipeline per kind (`#define KIND`),
push constants with the per-kind PS constants, two sampled images (`descriptor_set_layout_sampled_image_x2_`),
a buffer written by the compute and copied into the destination texture(s); destinations learned
per instance key (kind, VS, source textures), **up to 4 destinations per instance** (the composite
resolves the same render target twice); the parameters are stored before any "not yet" (the 0082
bug); the learning resolve is accepted by `color_edram_info.base_tiles` **or**
`color_original_base` (the 0081 bug). Every resolve of the pass's render target until the next draw
is served by the compute (a non-matching resolve after the first one ends the pass); a draw that is
done ends both the skipped pass and the learning (except the learning quad itself).

**Downsample** (VS 82BB812C66526343, PS B0133EF80147AD50, target 640x360): the VS gives the UV
(1..1281, 1..721)/(1280, 720) and the 3 neighbours +1 texel; tf0 = 0F0B9000 (8888 1280x720, **bilinear**,
edge clamp). The UV falls exactly between 2x2 texels, so every fetch is the exact average of 4
texels (weights 0.5, proven on the data: with the sample a texel off, 905–1247 pixels differ). The PS:
`oC0 = box(0,0) * c0 + max(box(0,0), box(1,0), box(0,1), box(1,1)) * c1`, `box(dx,dy)` = mean of
texels (2x+dx..2x+dx+1, 2y+dy..2y+dy+1) (c0 = c1 = 1). The compute reads the 3x3 texels with
`texelFetch`, averages as the filter does (`(a+b)/2`, `(c+d)/2`, then their mean) and keeps the PS's
operation order with `precise` (the translator emits mul and add with NoContraction).

**Things the data showed** (worth knowing for any 8-bit post pass):

- **Fetch swizzle and resolve swap cancel out.** All post textures are fetched with swizzle BGRA
  (0o3012) and resolved with R/B swap, so per-channel math needs no permutation. A reference that only
  swaps the output looks right while the contour is black/alpha-only and breaks on coloured frames
  (c1 blue): the compute applies the fetch swizzle (flags bit 0/1) and the resolve swap (bit 2).
- **The unorm-to-float conversion differs per GPU.** Adreno (Qualcomm and Turnip) returns
  `t * (1/255)` in fp32, Mali `t / 255`; with the wrong one the blur shows 1–5 pixels at ±1. On the
  device the compute uses `texelFetch`, i.e. the same conversion as the original draw.
- **The render target rounds half up** (`floor(v*255 + 0.5)` in fp32), checked on hundreds of exact
  .5 ties per draw.
- **The texture unit's own filter precision** cannot be reproduced exactly by ALU math: when a
  bilinear average lands exactly on .5 of a level (odd texel values in coloured contours), the TMU
  sometimes returns slightly less and the output rounds down. That is the only residue.

**Validation off the device** (`tools/ref_glow.py` in Dragon Burst, numpy with the same math as the
GLSL; inputs = the resolve readbacks before the draw, output = the resolve after it): **29 draws in 24
captures** (8 Mali draws, 21 Adreno, 23 with a non-empty image, 103–2,869 exact .5 ties per draw):
**27 draws with 0 pixels different**; the other two (a coloured contour: RP5 system driver 15/10
14:14, 52 pixels; Mali 16/10 06:44, 336 pixels) differ by **±1 only, only on exact .5 ties**, all in
the same direction (TMU precision, above). Max error 1, mean error ≤ 0.0004.

- **Recognition** (any mismatch = normal path): PS and VS hashes; quad list of 4, not indexed;
  target pitch 640, 1x, 8888, no exponent bias; opaque, mask F, no alpha test / alpha to mask, no
  stencil, depth off or "always" without writes; full scissor, no window offset; viewport
  320/320/−180/180; VS c0 = (1280, 720, 0, 0) and c1–c4 bit for bit; the 4 vertices (positions ±0.5,
  UV = (x+0.5)·1280 + 1, (0.5−y)·720 + 1); PS c0, c1 finite; tf0 8888 2D tiled 1280x720, bilinear
  (mag and min), no anisotropy, edge clamp, no mips, unsigned, fraction, no exponent, swizzle RGBA or
  BGRA.
- **Readiness / logs:** `reducao 640 ainda nao (N)`: 0 path/scale, 1 destination not learned (first
  frame), 2 destination texture missing, 3 source texture missing/out of date (contour off and no
  direct resolve), 5 view, 6 pipeline; `reducao 640 ainda nao (quad diferente, 1N)` with N as in the
  contour (1 indexed, 2 target, 3 blend/mask/depth, 4 scissor/viewport, 5 VS constants, 6 vertices,
  7 PS constants, 8 tf0). Learning: `reducao 640 -> 0FF19000 (endian 2, troca R/B 1, 1 destino(s))`,
  or `reducao 640, resolve nao bate: ...` with every field. Active: `reducao 640 por compute ativo
  (0FF19000 <- 0F0B9000; 640x360, N textura(s), troca R/B 1)` once; `reducao 640 por compute: P
  passes, F falhas, ainda nao ... (frame N)` every 3000 frames; `reducao 640 falhou (N), volta ao
  caminho normal` (1 resolve differs, 2 texture, 3 source, 4 view/pipeline, 5 buffer, 6 descriptor,
  7 a draw before the resolve, 8 destination not learned).
- **Step 3 / step 4:** as the contour (sources count as read for the dedupe, destination removed from
  the holders, hook before step 4 so the learning frame still learns when the pass is drawn into the
  texture; in the active frame there is no pass for step 4).
- **Switch:** `dbz3_bl_native_downsample` (HotReload, on), self-test "reducao 640 por compute (passo
  3b)", launcher with "lean post-processing".
- **Expected gain on the RP5:** the two draws (0.33 ms/frame) and their resolves (0.29 ms/frame, less
  where step 4 already draws them into the texture), minus two 640x360 computes (9 fetches per
  pixel) and two 0.9 MB copies: ~0.3–0.5 ms per frame.

### 7.8 Step 3b, the two 640x360 blurs (0084)

**What the pass does** (PS 97906B6915CE1A5E, target 640x360, drawn twice per chain): VS
66B048B2F9FEDDB4 blurs vertically (0FF19000 → 10009000), VS 4212920CA5E1B3A8 horizontally
(10009000 → 100F9000). The UV (0.5..640.5, 0.5..360.5)/(640, 360) lands on texel centres, so the
bilinear fetches are exact texels. The VS gives the offsets +1..+5 texels (c255.y, c254.z, c255.z,
c255.w, c255.x = 1, 2, 3, 4, 5) and an offset vector c254 = −6 texels in the blur direction that the
PS adds to them for −5..−1. The PS (the `.xwzy`/`.xzwy` swizzles only permute channels and cancel
out): `oC0 = c0·c255.z · (T0 + (T+1 + T−1)·c255.y + (T+2 + T−2)·c254.x + (T+3 + T−3)·c254.y +
(T+4 + T−4)·c255.x + (T+5 + T−5)·c255.w)`, i.e. weights 1, 0.9, 0.8, 0.6, 0.4, 0.2 normalised by
1/6.8 = 0.147059, accumulated mad by mad in that order; edge clamp.

**Native work:** `KIND 1` of the shared shader: 11 `texelFetch` in the pass direction (flags bit 3 =
vertical), the same accumulation order with `precise`, the scale `c0·c255.z` computed on the CPU in
fp32 (the PS does the same mul).

**Validation off the device** (`tools/ref_glow.py`): **44 draws in 18 captures** (4 Mali, 32 with a
non-empty image, 75–1,649 exact .5 ties per draw): **36 draws with 0 pixels different**; the other 8
(RP5 system driver, 15/10 and 16/10 07:48) have **1–3 pixels at ±1** (11 pixels in 44 × 230,400),
all at values within 1e−5 of a .5 tie — the Qualcomm compiler contracting the PS's mul+add into an
FMA despite NoContraction; the compute goes through the same compiler on the device. Max error 1.
Control: with the Mali conversion (`t/255`) on the Adreno captures the same draws show 1–7 differing
pixels, and the reverse on Mali. Excluded: 14 draws in 7 captures where the blur did not run in that
build (the resolve equals the previous render target content, mostly the Mali captures of 15–16/10);
the tool detects and reports them.

- **Recognition:** as the downsample, plus VS c0 = (640, 360, 0, 0) and **VS c254 and c255 bit for bit**
  (they hold the offsets: vertical c254 = (−6, 0, 2, 0), horizontal (2, 0, −6, 0), both c255 =
  (5, 1, 3, 4)); vertices UV = (x+0.5)·640 + 0.5, (0.5−y)·360 + 0.5; PS c0, c254.xy, c255 finite;
  tf0 8888 640x360 bilinear. One instance (key) per VS and source texture, so the two blurs learn
  their own destinations.
- **Logs:** as the downsample with `desfoque 640`: `desfoque 640 -> 10009000 (...)` and
  `desfoque 640 -> 100F9000 (...)` while learning, `desfoque 640 por compute ativo (10009000 <-
  0FF19000; 640x360, ...)` once, `desfoque 640 por compute: P passes, F falhas, ...` (≈4 passes per
  frame), `desfoque 640 ainda nao (N)` / `falhou (N)` with the same codes. Code 3 on the vertical blur
  while the downsample is off or not active yet (its source must be up to date).
- **Switch:** `dbz3_bl_native_blur` (HotReload, on), self-test "desfoque 640 por compute (passo 3b)",
  launcher with "lean post-processing".
- **Expected gain on the RP5:** the four draws (0.84 ms/frame) and their resolves (0.60 ms/frame,
  less where step 4 already draws them into the texture), minus four 640x360 computes (11 fetches per
  pixel) and four 0.9 MB copies: ~0.8–1.2 ms per frame.

### 7.9 Step 3b, the glow composite (0085)

**What the pass does** (VS 36FB87D39CDD870F — the same VS as step 2's quad —, PS F59256F3F90DE9FF,
target 1280x720): `oC0 = tf1 · c0.x + tf0 · c0.w` with c0 = (8, 0, 0, 1); tf0 = the scene 0DE59000
(point, the pixel's own texel), tf1 = the blurred glow 100F9000 (640x360, **bilinear**, clamp to
halfway). The UV (0.5..1280.5)/(1280, 720) puts the tf1 sample at ((x+0.5)/2 − 0.5) texels: weights
exactly 0.75/0.25 (texel `(x−1)>>1` and the next one; 0.75 on the next one for even x). Resolved to
0E1F1000 and, in the first chain, again to 0F7E9000 (same image); the render target is not read
afterwards (the next draw is the 4x MSAA clear quad), so skipping the draw leaves nothing stale.

**Native work:** `KIND 2`: one `texelFetch` of the scene, 4 of the glow, the bilinear weights as
products of (1−f) and f in fp32, then `t1·c0.x + t0·c0.w` with `precise`. Each resolve of the render
target until the next draw (both 0E1F1000 and 0F7E9000) runs the compute and copies into that
destination's textures; the instance learns both destinations (the two chains share the instance).

**Validation off the device** (`tools/ref_glow.py`, also comparing the second resolve):
**24 draws in 19 captures** (8 Mali; 5 with the second resolve, identical to the first): **max error
1**, 0–4,494 pixels at ±1 per draw (Adreno ≤ 0.09% of the pixels, Mali ≤ 0.5%; 15,959 out of 22.1
million in total), **every one of them on an exact .5 tie** (within 5e−5) and always the reference
rounding up where the GPU rounded down: the TMU's bilinear result is a hair below the exact average
on some ties, the same effect as in the downsample, magnified here by the ×8. Excluded: 4 draws where
the composite did not run in that build. With exact weights the reference has no error away from
ties, so the sample position and weights are right; bit-exactness would need the TMU itself
(hardware sampler with unnormalised coordinates in the compute), left as an option if the device
shows any difference.

- **Recognition:** as the others, plus target pitch 1280 (viewport 640/640/−360/360), VS c0 =
  (1280, 720, 0, 0), vertices UV = (x+0.5)·1280 + 0.5, (0.5−y)·720 + 0.5, PS c0.x and c0.w finite;
  tf0 8888 1280x720 **point**, tf1 8888 640x360 bilinear, both edge/halfway clamp. Code 19 = tf1.
- **Readiness:** code 3 = the scene texture 0DE59000 missing/out of date (it is up to date when the
  scene resolve goes through the direct resolve or step 4), code 4 = the glow texture out of date
  (blur off or not active yet).
- **Logs:** `composicao do brilho -> 0E1F1000 (..., 1 destino(s))` and `-> 0F7E9000 (..., 2
  destino(s))` while learning; `composicao do brilho por compute ativo (0E1F1000 <- 0DE59000 +
  100F9000; 1280x720, N textura(s), troca R/B 1)` once; `composicao do brilho por compute: P passes,
  F falhas, ...` (≈3 passes per frame: 2 + 1 resolves); `ainda nao (N)` / `falhou (N)` as before.
- **Step 4 (0086):** a skipped quad is an opaque full-screen pass; on the normal path its start
  (full overwrite) clears step 4's "render target without the image" mark for that target. The
  module now does the same when it skips the quad; without it, with the composite skipped, the next
  pass that loads the 1280 target (after the 4x clear) would ban the earlier pass drawn into the
  texture.
- **Switch:** `dbz3_bl_native_glow_composite` (HotReload, on; off in 0087, on again in 0090, 7.10), self-test "composicao do brilho por
  compute (passo 3b)", launcher with "lean post-processing".
- **Expected gain on the RP5:** the two draws (0.47 ms/frame) and most of the three resolves
  (1.3–2.0 ms/frame: step 4 cannot take this pass, it is resolved twice), minus three 1280x720
  computes (5 fetches per pixel) and three 3.7 MB copies: ~0.8–1.5 ms per frame.

**The whole chain** (0080 + 0083–0085) on the RP5, from the captured costs: draws 0.9 + 0.33 + 0.84
+ 0.47 ≈ 2.5 ms and resolves 1.2 + 0.3 + 0.6 + 1.3–2.0 ≈ 3.4–4.1 ms per frame (less what step 4
already removes), replaced by 9 small computes and 9 copies (≈ 24 MB of copies per frame).

**Lesson from 0086/0087 (17/10 04:58, RP5):** skipping a full-screen quad is not only "the destination
texture ends up right". That quad also leaves its image **in the render target**, and a later pass may load
it (the HUD draws on top of the composite). With the draw skipped, the render target holds another image.
0086 cleared the step 4 mark that detected exactly this, and the final image ended up as the blurred glow
only. 0087 restores the mark and turns the composite compute off by default; downsample and blur (640
targets nobody loads afterwards) stay on. **Rule:** before skipping a quad, check in the frame map that no
later draw loads its render target; if one does, the compute must also write the render target, or the pass
is not skipped.

**17/10 05:21 (RP5, Qualcomm driver, 0088):** every self-test state "igual" with the fight frozen;
**59.9 FPS and ~13.5–14.5 ms GPU with effects on** (everything off: 32 FPS / 31 ms). 0088 (a barrier
before each step 3b compute reads a texture written by step 4, a copy or another compute) fixed the
yellow image.

### 7.10 The glow composite back on (0090)

**Checking the 0087 claim.** 0087 turned the composite compute off on the theory that a later pass
(the HUD) loads the 1280x720 render target the skipped quad would have written. The frame map says
otherwise. `tools/rt_after_quad.py` (Dragon Burst) follows, for each F59256 draw, the later draws on
the same EDRAM colour base until the first one that overwrites the whole target: **58 composites in
the 24 captures that have one (both frames of each), 0 loads.** After the composite and its resolves
the next draw on C@0 is always either the full-screen 4x Clear (rect 640x360 at 4x = the whole
1280x720) or a full-screen opaque quad (29D1F5, motion-blur prep; or AA377C after a few full-screen
opaque draws on the 640 target). The HUD reads the composite through the **textures** 0E1F1000 and
0F7E9000 (EC9B52 quads that sample them), never through the render target.

**Why 0086 and 0087 broke the image.** 0086: the step 4 "render target without the image" mark was
cleared on the skipped quad (fixed by 0087). 0087: "with composite" differed by 88.6%, the same
signature as "without contour" (88.8%), the yellow image — the compute read 0DE59000, which step 4
had drawn straight into the texture, without a barrier. 0088 added that barrier, and its self-test
(05:21) shows "com composicao do brilho por compute" **igual**, with step 4 still taking its passes
(0 bans while the composite ran). So the rule of 7.9 stands, and this quad passes it.

**0090** flips `dbz3_bl_native_glow_composite` back to on (SDK default and the launcher, tied to
"lean post-processing" again). `tools/ref_glow.py` on the two latest RP5 captures: max error 1,
336–389 pixels at ±1 per draw, all on .5 ties (as in 7.9). Expected gain on the RP5: the 0085
estimate, ~0.8–1.5 ms per frame (two quads and three 1280x720 resolves, minus three computes and
copies). The device test must show `composicao do brilho -> 0E1F1000`, `composicao do brilho por
compute ativo (...)`, the counter with 0 falhas, and in the self-test the line now reads **"sem
composicao do brilho por compute (passo 3b)" → igual**.

### 7.11 The shadow map pass: measured, left alone

**Frame map** (every capture that has the pass): a clear at pitch 1040 1x (rect x 960..1024, a 64x1024
strip) and one at pitch 520 4x (480x512 at 4x = 960x1024): together exactly 1024x1024 — the XDK's
split, **complementary, not redundant** (with `dbz3_clear_to_1x` the 4x one is drawn on the 1x
image). Then 27–29 draws of the two fighters (VS 75605682 / 3D5BF5 + PS CF0D1D, VS 818BD0 + PS
323B49; 30–34k indices, 8% of the frame's) into a 1024x1024 8888 target with depth at D@832, and one
resolve to 0ECB9000, which 14 stage draws per frame sample (PS 36F749, 815BD2, 588262).

**Cost on the RP5** (per-draw timing of the five 16/10 SM8250 captures): the draws take **0.47–0.78
ms per frame, 3–7% of the frame's draw time**; each costs 0.011–0.08 ms, close to the per-draw
floor, so they are vertex/overhead bound, not fill bound. The two clears 0.1 ms. The resolve's time in
capture mode is meaningless (readback); in normal play the perf line puts all 18 resolves at ~6 ms for
12.6 Mpx, so the 1 Mpx shadow resolve is at most ~0.5 ms.

**Options weighed:**
- Lower shadow resolution: only the fill-bound parts scale (clears, resolve): ≤ 0.4–0.5 ms at 512x512,
  for visibly softer shadows. Not worth a quality option.
- Dropping the 4x clear: not redundant (see above).
- Step 4 for this pass (draw into 0ECB9000, no resolve): exact, saves the copy (≤ 0.5 ms), but the
  pass opens with two clear rects instead of one opaque quad, so step 4 does not learn it; teaching it
  clear-opened passes is a separate, riskier change for a sub-millisecond gain.

**Decision:** nothing shipped for the shadow pass on the RP5. The time in heavy scenes (18–20 ms)
is elsewhere (scene passes, resolves); a capture of such a scene is needed to find it. On Mali the
capture timing shows the shadow draws at 15–16 ms (10–13%), but Mali per-draw timing in capture mode
is inflated by a tile flush per timed draw; an A/B perf run on the RG Cube is the way to see whether a
lower shadow resolution would matter there.

### 7.12 The native steps below 1x (0091)

**What 0089 left.** Rendering below 1x (`draw_resolution_percent`, 0089) keeps the render targets at
1x and draws into their top-left `percent`; textures made from resolved data are created at
`DownscaleCeil(size, percent)` and loaded from that corner. 0089 turned every size-dependent native
step off there. On the RG Cube (17/10 07:12, 540p = 75%, FSR) that gave **no gain**: 20–24 FPS,
GPU 42–50 ms with drawing 17–23 ms, resolves 12–14 ms and texture loads 8–9 ms (11–13 per frame),
against drawing 27–37, resolves 7–10 and loads ~0 at 720p with the native steps on. The pixels saved
were eaten by the steps that switched off: every resolved texture was loaded again from memory each
frame (no resolve → texture shortcut) and step 4 no longer removed resolves. The loads listed as
`1280x720f6` were not 720p textures: the counter printed the guest size of a texture that is
960x540 on the host (0091 prints the host size).

**What broke in each step, and the fix.**

- **Resolve → texture shortcut (and its skip-memory mode), step 4.** They looked the texture up by
  the resolve rectangle (960x544, host) and compared the destination pitch (1280, guest) with it;
  the texture is keyed by the guest size (1280x720) and is a `scaled_resolve` texture. `ResolveInfo`
  now also carries the guest rectangle (`dbz3_guest_width/height`, aligned like the host one); the
  steps find the texture with it (`scaled_resolve` below 1x), write the texture's host size
  (`Dbz3TextureWidth/Height`), and require the host rectangle to cover the whole texture. Step 4's
  framebuffer and pass area are the texture's host extent (it used the resolve size: 544 rows for a
  540-row image), and these textures may now be colour attachments / STORAGE. **Exact at any
  percent**: they copy texel for texel from the corner of the render target, which is what the
  resolve followed by the load does.
- **Steps that redo the game's arithmetic (1, 2, 3b).** With guest screen position s, the host pixel
  centre is i + 0.5 = f·(s + 0.5) (f = percent/100; Xenia's half-pixel offset is scaled with the
  viewport). A full-screen quad with UV = UV0 + a·s (guest texels) sampling a host texture of width
  W_h made from a guest width W_g reads X = (UV0 + a·s + k)/W_g·W_h, k = the VS offset in guest
  texels. If W_h = f·W_g exactly, X = a·(i + 0.5) + f·(UV0 − a/2) + f·k, and every Burst Limit quad
  has UV0 = a/2 (downsample 1 and 2, the others 0.5 and 1), so **X = a·(i + 0.5) + f·k**: the 1x
  formula in host texels, with the guest-texel offsets scaled by f. Consequences:
  - Step 1, step 2, glow composite: k = 0, unchanged formulas at the host sizes.
  - Contour: point-sampled neighbours at ±f: still the adjacent host texel for 0.5 < f < 1.5.
  - Downsample and blur: bilinear taps at f·k host texels (75%: 0.75, 1.5, 2.25, 3, 3.75), no longer
    whole texels. A `SCALED` variant of both kernels does the bilinear by hand with those weights
    (exact when 16·percent is a multiple of 100); 1x keeps the validated kernels (separate pipelines).
  - When W_h is rounded (67%: 857.6 → 858, 482.4 → 483) the samples drift: vertically, from row
    402 on, the game's own quad reads the next row. The game at 67% therefore drops a row per
    full-screen pass, and no viewport ratio fixes it for both the 720 and the 360 sizes. A compute
    cannot match that and stay sane, so these steps stay off there.
- **Per-step gate.** `Dbz3NativeStepsAtPercent(percent)` (render_target_cache.h): 75%: all; 67%: only
  the shortcut and step 4; 60%: all but downsample and blur; 50%: all but the contour. Each step also
  checks the real texture extents (`ainda nao (7)` for the contour and glow passes, `(5)` for the
  linear depth). Startup line: `dbz3: render nativo: a 75% ficam ligados ...; desligados ...
  (tamanhos de 1280x720 e 640x360 exatos a esta percentagem)`. 2x/3x stay off.

**Validation off the device** (`tools/ref_below1x.py` in Dragon Burst). (1) For every step and
every target pixel it computes the samples the game's draw makes at a given percent (from the
vertex UVs and the 0089 mapping, with the real `DownscaleCeil` sizes) and the ones the compute
makes: **0 different at 100% and 75%** for all steps; at 67% all differ (hence off). (2) With the
inputs of 5 captures (Mali and Adreno, 27 downsample, blur and composite draws): at 100% the model of
the draw reproduces the game's resolves (0 pixels; the composite only its known .5 ties, 215–4,494),
which checks the UV conventions; at 75% (the inputs cropped to the host size) model of the draw vs
the `SCALED` compute: **max error 1, one pixel in 27 draws** (a tie). This checks the derivation
under the 0089 mapping; the device self-test checks the mapping itself.

**Expected gain on the RG Cube at 540p:** loads 8–9 → ~0.2 ms, resolves 12–14 → ~4–6 ms (720p with the
steps: 7–10 ms for 1.8x the pixels), drawing 17–23 → ~16–19 ms (skipped quads): **GPU ~42–50 →
~25–29 ms, a stable 30 FPS in the Light preset**. At 480p (67%) only the shortcut and step 4 run, so
480p is likely slower than 540p (no step 2, worth 4.5 ms at 720p); 60% (768x432) would keep all but
downsample and blur.

**To check on the device (540p):** the startup line with every step on; `profundidade linear por
compute`, `contorno por compute ativo`, `reducao 640 por compute ativo (...; 480x270, ...)`,
`desfoque 640 por compute ativo (...; 480x270, ...)`, `composicao do brilho por compute ativo (...;
960x540, ...)`, step 4 `feitos` > 0, `atalho=` and `sem_memoria=` > 0 and `cargas` near 0 in the
perf line; in the self-test (reference = the config at 75%, new line `Resolucao interna:
draw_resolution_percent=75`) every native-step line **igual**.

### 7.13 Step 4 bans and resolve cost on Mali at 540p (0095–0097)

**Data (Galaxy M54, Exynos 1380 / Mali-G68 MP5, 75%, 30 FPS cap, every game effect off).** Self-test
all "igual"; fight at 24–27 FPS, GPU 33–40 ms (GPU-bound): drawing 17–18 ms, resolves 11–12 ms at 19
per frame (`atalho=14-16`, `sem_memoria=14-16`), `cargas=0`. Step 4: `5 assinaturas (2 prontas, 3
banidas)` with a single ban line in the log; step 3: `0 sem leitor saltados`.

**Why step 4 banned 3 of 5 — not the percent.** The 0091 size checks (960x544 resolve rectangle vs a
960x540 texture, "the resolve must cover the texture") all pass: no `area` or `texturas` failures. A
Galaxy S20 FE at 720p (1x) banned 9 of 12. The cause is **effects being off**: the draw override skips
the effect's quad, but its resolve still runs and copies whatever the render target holds — the
previous pass's image. If that previous pass was drawn straight into its texture, the render target
does not have the image and the signature is banned. Mapping the M54's five passes with the RG Cube
capture of 16/10 07:07 (effects off) and the override list: f592 → 0E1F1000 (ready); cac2 → 0DE59000,
then the motion-blur quad (1D25) is skipped and its resolve copies the render target to 0E1F1000
(**banned**, "resolvido outra vez"); ec9b at 640 → 0FF19000, both DOF blurs (0A9E) skipped, their
resolves go to 10009000 and 0FF19000 (**banned**); aa37 → 0DE59000, the soft filter (04FC) skipped
and the next, blended quad loads the render target (**banned**, "passe que o carrega"); the final copy
→ 0C000000 (ready). With DOF and glow on (RP5 at 1x) those quads are drawn and none of this happens.
In stages with the a55b pass there was also a false ban: the linear-depth resolve (32_FLOAT on the
same EDRAM base, quad skipped, computed by step 2) counted as "resolved again".

**Why "no reader" was 0 — not a guest/host key mismatch.** Step 3 keys entries by the destination
start (the base, the same at any percent) and marks reads by the texture base; no size is involved.
What used to die now doesn't reach it: 10009000 and 0FF19000 are written by the 640 downsample compute
(which serves all three resolves after the skipped blurs, before step 3 sees them; only 100F9000 is
read — about 0.3 ms of useless writes, left as is), and the depth 0E921000, in stages where the game
resolves it twice per frame, has its first write overwritten with no reader at all, which restarted
the 120-write count every frame.

**What the 11–12 ms of resolves are.** 8888 textures on Mali have no STORAGE (the SNORM view does not
support it, and STORAGE would disable AFBC), so the shortcut did compute (render target → linear
buffer) + `vkCmdCopyBufferToImage`: ~8 MB of traffic per 960x540 resolve plus two barriers, ~0.7 ms
each.

**Patches** (new GPU paths are **off by default** until a device run; the self-test turns each on):

- **0095, copy by draw** (`dbz3_direct_resolve_draw`): the shortcut writes non-STORAGE textures with a
  draw — an own render pass with the texture's colour-attachment view (0074), one full-screen
  triangle, `texelFetch(render target, gl_FragCoord)`, the B8G8R8A8 view for the R/B swap as in step
  4. ~4 MB per resolve, no buffer; exact (UNORM → float → UNORM). Falls back to the buffer path when
  the texture is not renderable (`copia por desenho para a textura nao feita (N; ...)`). The startup
  line now computes exactness directly (`Dbz3PostSizesExactAtPercent`; since 0094 it said
  "arredondados" at 75%).
- **0096, ban reasons and serving from the texture.** Every ban logs one line per signature with the
  reason, destination and hit count (for "resolvido outra vez" also the resolve that caused it); the
  periodic step 4 line adds `banidas por: ...`. The linear-depth resolve no longer bans.
  `dbz3_rit_serve_resolves`: a resolve of the render target that lost the image, with nothing drawn
  since (no pass, transfer, quad-replacing compute, skipped resolve or write to the texture), and the
  same rectangle, format, endian and swap, gets the image from the step-4 texture through the copy by
  draw (the destination ends with the same bytes; requires resolve-without-memory); a resolve back to
  the texture's own destination does nothing. Turning it on live re-learns the signatures banned for
  "resolvido outra vez". Expected on the M54: 4 ready, 1 banned (aa37: it would need the render
  target restored, which costs what the resolve costs).
- **0097, step 3 diagnostics** (`resolves (lidas/sem leitor/so saltados): <dest> R/U/S seq N leitor
  <PS hash>` every 3000 frames; 1 = presenter, 2 = native compute) and
  `dbz3_resolve_dedupe_unread_neutral`: a write nobody read does not restart the count.

**Expected gain on the M54 (GPU 33–40 ms):** copy by draw on ~8–10 colour resolves per frame, ~0.7 →
~0.35 ms each (−3 ms); serving from the texture removes the 0DE59000 and two 0FF19000 resolves and
turns two shortcuts into copies (−1 to −1.5 ms); the neutral writes save the depth resolve (~0.7 ms)
only in stages with the double write. Total ~−4 to −5 ms → **~29–35 ms**: 30 FPS most of the fight,
not guaranteed. Same reasoning for the RG Cube.

**To check on the device (540p):** startup `(tamanhos de 1280x720 e 640x360 exatos a esta
percentagem)`; one `passo 4: assinatura ... banida (<reason>): ...` line per banned signature and
`banidas por: resolvido outra vez 2, passe que o carrega 1`; the three new self-test lines **igual**
with their GPU ms. With the three switches `true`: `copia por desenho para a textura ativa`, `copia
por desenho para a textura: 1 (960x540, troca R/B 1)`, `resolve do render target servido pela textura
do passe (0DE59000 -> 0E1F1000, 960x540, ...)`, `resolve para o proprio destino 0FF19000 sem copia`,
`passo 4: 5 assinaturas (4 prontas, 1 banidas)`, `resolve=` ~6–8 ms in the perf line.

## 8. Self-test results (2026-10-16)

The in-game render self-test ([DIAGNOSTICS.md](DIAGNOSTICS.md#6-in-game-render-self-test)) freezes
a fight and turns one optimization off at a time.

**13:40, RP5 and RG Cube, effects on:** no optimization changes the image. RG Cube:

| State | GPU ms per frame |
|---|---:|
| reference (everything on) | 43.6 (22.4 FPS) |
| step 1 off | +1.4 |
| step 2 off | +4.5 |
| step 3 off | ~+1.5 |
| direct render targets off | 79 |
| resolve without memory off | 69 |

In the reference state, drawing was 28 ms in 16 passes and resolves 13.7 ms at 17.5 per frame. Step 4
targets those resolves.

**14:06, RG Cube:** with `dbz3_rt_direct` on, Goku (P1, in the air) does not appear and the
background has a different blur; on the RP5 it does not happen. Step 4 did not start.

**20:04, RG Cube (build with 0072, `dbz3_rt_elide_restores` off on Mali):** Goku shows up, but with
`dbz3_rt_direct` on Krillin (P2) is half transparent, with the stage drawn over him, and the background
is blurrier (14.7% of pixels differ). None of the parts already split out changes it (restores, depth
restore, uploads, resolve transition: all "igual"; 1x Clear: 1.75%). That leaves the two parts of
direct mode that had no switch of their own: **dropping transfers between images** and **clearing
sibling images**. 0073 gives them switches (`dbz3_rt_direct_drop_transfers`,
`dbz3_rt_direct_clear_siblings`) and logs each transfer source → destination pair once. Cost:
reference 64 ms GPU (15 FPS, all effects on); without `dbz3_rt_direct` 84–105 ms.

**21:08, RP5 (with 0074):** in a scene with a distant background, doing **all** transfers
(`dbz3_rt_direct_drop_transfers` off) changes 22% of the image — the background is sharp instead of
blurred — the same as turning direct mode off. So some transfer that direct mode drops carries
content the blur (depth) needs. Doing all of them costs ~20 ms on Mali, so 0075 splits them by kind
(`dbz3_rt_keep_dd/cd/dc/cc`: depth/color → depth/color) and the self-test tries each kind.

**22:17 RP5 / 22:19 RG Cube (with 0075):** only `com transferencias profundidade->cor` (keeping
depth → color transfers) fixes the image (24% and 11.5% of pixels, the same as turning direct mode
off). Cost: ~3 ms on the RP5, ~8 ms on Mali. 0076 turns them on by default (`dbz3_rt_keep_dc`).
Pairs involved: D0@0 pitch16 → C0@0 pitch13 and pitch16, D0@720 pitch16 → C0@0 pitch13 (the game
reads depth as color through the EDRAM). Next: keep only the pair the blur uses.

**Rule:** direct mode (each configuration with its own image, no transfers) is only safe after testing
**each kind** of transfer in the self-test: the game may read depth as color through the shared
EDRAM, and that only shows in scenes with a distant background (the blur depends on it).

From 0073 on, the self-test reference is **the current configuration** (it used to turn everything
on, which hid differences between the Mali and Adreno configs); each line flips one optimization
(`sem` = turned off, `com` = turned on) and the report starts with the config used.

---

## 9. Lessons learned

1. **Never edit a published patch.** `apply-patches.sh` marks a patch as applied, so a changed version
   does not enter on machines that already applied it. The first fix to 0066 was lost this way; it
   had to ship as 0067.
2. **Check dynamic rendering support before relying on it.** The Adreno 650 system driver is
   Vulkan 1.1; a step that needs dynamic rendering (step 4) must detect it and stay off there.
3. **"No reader" is not "dead".** The first version of the dead-resolve rule stopped resolving any
   destination nobody read for 120 writes. On the RP5, the bloom target 100F9000 had no reader for
   2 s between rounds (the composition does not run) and was read again afterwards. 0069 changed the
   rule to "read **only by skipped draws**" (effect draws skipped by the overrides, the step 2 quad);
   writes with no reader at all no longer count.
4. **A self-test catches what a single device hides.** The Mali-specific problem with direct render
   targets (a fighter missing) did not appear on the RP5. 0072 made each part of the direct render
   targets (restores, depth restore, 1x Clear, uploads, resolve transition) a live switch so the
   self-test can isolate it. Until the part is identified, `dbz3_rt_elide_restores` is on only on
   Adreno (Dragon Burst launcher).
5. **Confirm the capture's assumptions in the new game.** Step 2 reads depth from the render target
   only because nothing draws between the resolve and the quad in Burst Limit.
6. **Learn, then act.** Steps 2 and 4 never skip work on the first frames: they observe the normal
   path, store the destination, and only then replace it, with a fallback on every mismatch.
7. **A resolve is not just "copy".** `RB_COPY_DEST_INFO` can swap R/B, change endianness or apply an
   exponent. A native replacement that skips the resolve has to reproduce all of it (step 4 sat idle
   for a day because of `swap`).
8. **When two optimizations break the image the same way, suspect what they share.** In 0087 "with
   composite" and "without contour" both differed by ~88%: neither was wrong, both computes read a
   texture step 4 had just drawn, without a barrier (0088). Check the frame map before blaming the
   skipped quad (`tools/rt_after_quad.py`), and measure a pass's share before optimizing it (7.11: the
   shadow pass is 3–7% of draw time on the RP5).
9. **Below 1x, the size comes from the texture, not from the resolve or constants.** The texture key
   holds the guest size, the image has its `DownscaleCeil`, and the resolve rectangle is the host one
   rounded up to 8: three different sizes (1280x720, 960x540, 960x544). A counter that prints the key
   size misleads (the "1280x720 loads" at 75% were 960x540). Before turning on a step that redoes the
   game's math at a percent, compute where the game's draw samples (`ref_below1x.py`): at 67% the
   game itself drops rows.

10. **A skipped quad still leaves its resolve.** Draw overrides (effects off) skip a full-screen
   quad but not the resolve that follows it, which then copies the previous pass's image to another
   destination. Any step that moves a pass's output away from the render target (step 4) must expect
   that resolve and serve it from where the image went, not ban the pass.

---

## 10. What remains before the renderer is definitive

In order:

1. **Post-processing chain in compute** (Burst Limit step 3b; the first effect, the contour mask ABBF, is
   done in 0080, [section 7.6](#76-step-3b-first-effect-contour-mask-by-compute-0080)): the whole chain in one compute (outline
   ABBF, bloom B0133E/F59256, mask CAC24, DOF/color AA377), validated off the device against the
   resolve images from the captures. With effects off the chain reduces to copying the scene to the
   HUD target.
2. **Scene passes:** the scene first pass only when an effect reads it; shadow resolution and filter
   adjustable (graphics presets, see the
   [fixed rule](PORTING_GUIDE.md#13-fixed-rule-for-every-port)).
3. **D3D-level renderer:** replace the rendering at the XDK D3D library level, as planned for
   Budokai 3 (hooks on the ~42 D3D functions, a command queue consumed by a Vulkan render thread,
   resolves without copy, game shaders translated offline). The method is in
   [PORTING_GUIDE.md, section 11.2](PORTING_GUIDE.md#112-stage-2-d3d-level-renderer-the-reusable-method).
   At this point the emulated path stays only for what the D3D level does not see (memexport, direct
   PM4, EDRAM reads without a resolve).

---

## 11. Checklist for a new game

- [ ] Correct image on Vulkan (no translator bugs; compare with the PC D3D12 build if there is one).
- [ ] Captures with resolve readback (8), texture events (9) and draw outcomes (10).
- [ ] Frame map (a table like the one in section 4) and cost per pass on the weakest device.
- [ ] Catalog patterns (A–D) and native patterns (E, F) looked for first; the XDK ones (`Clear()`,
  final copy to the frontbuffer) repeat across games.
- [ ] Each step with full recognition, destination learning, fallback, a HotReload switch, logs and a
  test on every device.
- [ ] Render self-test passed on every device (no optimization changes the image).
- [ ] Fixed rule of the ports ([PORTING_GUIDE.md, section 13](PORTING_GUIDE.md#13-fixed-rule-for-every-port)):
  graphics presets by GPU weight, 120 FPS mode, widescreen when viable.

---

## 12. Making the process faster for the next game

**What Burst Limit taught (17/10).** Patches 0073–0090 were 18 rounds of build → device → zip →
fix for the native steps of one game. Each step depended on shader hashes of that game, worked only at
exactly 1x, and broke the image in ways that only showed on the device (missing barrier, stale marks,
skipped quads whose render target was loaded later). The steps that paid back most per hour were the
generic ones that remove emulation waste (dead or duplicate resolves, transfers between direct render
targets, clears at 1x, null draws, discarded loads): written once, they serve every game and every
resolution. The per-game compute replacements gave less per hour of work.

Order of work for the next game:

1. **Generic waste removal first, as a default bundle.** Enable the Phase 5 patches and the
   size-independent native steps (dedupe, null draws, discard, step 4 render-into-texture, which
   learns by itself) on day one, validated by one self-test run per device. Only passes that are
   still at the top of the per-draw timing after that are candidates for a game-specific step.
2. **Patterns instead of hashes.** A new step is written against a shape the SDK can detect (for
   example "full-screen opaque quad that samples texture X, writes a render target that is resolved
   to Y and is fully overwritten before any other load"), not against one game's shader hashes. Step
   4 already works this way. Hash tables per game are the last resort.
3. **Scale-aware steps.** Steps that write 1x-sized textures take the render-target scale into
   their sizes and dispatches, so they keep working below 1x and at 2x/3x instead of switching off.
   This is one SDK change, not one per game. **Below 1x: done in 0091** ([7.12](#712-the-native-steps-below-1x-0091)):
   sizes from the real texture and resolve extents, a per-step gate from the sampling positions
   (copies run at any percent, the steps that redo the game's math only where the host sizes are
   exact). Write the step's sample positions as X = a·(i + 0.5) + f·k from the start, and check
   them with `ref_below1x.py`. 2x/3x are still off.
4. **Automatic candidate list.** `optxbox` reads the two captures and the timing file and prints
   the passes ranked by GPU time, each with the safety checks already run (`rt_after_quad.py`
   generalized: who reads the render target afterwards, is it fully overwritten, which textures
   sample it) and the existing switch or step that applies. The manual frame-map reading of each
   step becomes a report.
5. **Shorter device loop.** One script on the PC does pull → apply patches → build → install on
   every connected device → wait for the self-test zip in `Download/` → copy it to a dated folder.
   With the self-test able to start by itself once the fight is detected, one build is one command
   and one fight per device.
