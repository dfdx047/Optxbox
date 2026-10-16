# Pattern Catalog

**English** · [Português (Brasil)](../pt-BR/PADROES.md)

This catalog lists the GPU patterns that OptXbox looks for in a `.dfc` capture and the native
renderer patterns found while replacing passes. For each pattern it says what the game does, why it
is expensive on a tile-based GPU (Adreno, Mali) with Xenia emulation, how it is detected, and the
switch used in the ports with its measured result.

Patterns A–D come from the XDK D3D library, or from how games use it with the 10 MB Xenos EDRAM. All
of them were found by hand in the Budokai 3 HD port (DBZ3-Android) and became runtime switches
(cvars). They are expected to repeat in other games, especially A, which uses shaders embedded in the
XDK itself; A was confirmed in Burst Limit. Patterns E and F were found in Burst Limit while building
the native renderer.

> Switch names are the DBZ3 ones (`dbz3_*`), also kept in Dragon Burst. For another game, generate a
> profile with `optxbox profile > mygame.json`, change the names and pass `--profile mygame.json`.

## Contents

- [A. XDK `Clear()` as a half-width 4x MSAA rectangle](#a-xdk-clear-as-a-half-width-4x-msaa-rectangle-a_clear_msaa)
- [B. Depth restore drawn as color](#b-depth-restore-drawn-as-color-b_depth_restore_as_color)
- [C. Color copy + identity restore](#c-color-copy--identity-restore-c_identity_restore)
- [D. Resolves without a reader](#d-resolves-without-a-reader-d_unread_resolve-d_restore_only_resolve)
- [E. Identity final copy to the frontbuffer](#e-identity-final-copy-to-the-frontbuffer-e_final_copy_identity-native-renderer)
- [F. Linear depth in a quad](#f-linear-depth-in-a-quad-f_linear_depth_quad-native-renderer)
- [Generic findings](#generic-findings)
- [Estimates](#estimates)

---

## A. XDK `Clear()` as a half-width 4x MSAA rectangle (`A_clear_msaa`)

**What the game does.** The XDK D3D `Clear()` does not use a clear command: it draws a rectangle
(RECTLIST, 3 vertices) with embedded shaders, with positions in pixels (`PA_CL_VTE_CNTL = 0x300`),
into a **4x MSAA render target with pitch 640**, which in EDRAM takes the same space as a 1280 target
at 1x. One color+depth draw and one depth-only draw (`RB_MODECONTROL = 5`) with the same vertices.
Right after, the game draws at 1x (pitch 1280) on the same EDRAM base.

| Game | VS | PS |
|---|---|---|
| Budokai 3 HD | `1E6883FCCDE1F688` (position xyz + color from vf95, stride 28 B) | `A4A965C189287B99` (`oC0 = r0`) |
| Burst Limit (another XDK version) | `0A6D1DD7767FDF27` | `2E372EA28CC404B7` |

**Why it costs.** Xenia keeps each render target configuration in its own image: the clear goes to a
4x image, and switching to 1x forces a 4x → 1x transfer (a full-screen copy pass) and extra pass ends.

**Detection.** VS and PS hashes from the profile (`xdk_clear_vs` / `xdk_clear_ps`), or, without a
hash, the shape: RECTLIST of 3 vertices, 4x target, `PA_CL_VTE_CNTL & 0x300`. Consecutive draws with
the same shaders on the same target count as one call. It checks whether the next draw is 1x, with
the same color and depth base and pitch × 2 ("seguido de 1x: sim"). The default profile lists only
the Budokai 3 pair.

**Fix.** `dbz3_clear_to_1x` (DBZ3 0041/0042; Burst Limit hashes added in Dragon Burst 0059): only
during the clear draw, viewport scale × 2 and `RB_SURFACE_INFO` at 1x with pitch × 2; the registers
are restored at the end (the D3D library only resends dirty blocks). Known pitfall: the fetch constant
of UP draws declares 48 B; do not trust the size. Result in DBZ3: **transfer 1.6 → 0.12 ms on the
Adreno 650, 8.7 → 0.8 ms on the Mali-G57**. In Burst Limit, before 0059 the shortcut never fired:
4 transfers 4x → 1x per frame (Mali: transfer ~12 ms per frame).

## B. Depth restore drawn as color (`B_depth_restore_as_color`)

**What the game does.** Before a pass that, in the real EDRAM, overwrites the depth area (in DBZ3,
the 512x512 silhouette of each fighter, pitch 560), the game copies the depth (24_8 resolve) and then
draws it back **as color on the depth base** (color base = depth base, PS `ADCA7FBBCBF53B57` in DBZ3).

**Why it costs.** It is another render target configuration: two target switches (in and out) per
occurrence, plus the depth resolve that only exists for this. With direct render targets (each
configuration in its own image) the intermediate pass never touches the depth image, so the restore
is useless.

**Detection.** Draws with `RB_COLOR_INFO.base == RB_DEPTH_INFO.base`, color+depth mode, color mask
≠ 0, at least one texture, and not the clear PS. Confidence "high" when the group reads a depth copy
resolved in the same frame. The pass savings consider the neighbors: if the target before and after
the group is the same, the two passes merge (2 fewer pass ends).

**Fix.** `dbz3_skip_depth_restore` (0045). Result in DBZ3: **pass ends 37 → 28 per frame on both
devices; Adreno 650 56–57 → 59–60 fps; Mali 19–20 → 20–24 fps**.

## C. Color copy + identity restore (`C_identity_restore`)

**What the game does.** Screen color resolve → pass on another target that aliases the same EDRAM →
copy draw back: pass-through VS (`B4ED697CB92C1759` in DBZ3), rectangle (0,0)-(W,0)-(0,H) with UV
0/1, PS `oC0 = tfetch` (`6E57A6E305D5D69B`).

**Why it costs.** One extra full-screen pass, the resolve that feeds it, and pass ends. With direct
render targets it is useless (the screen image was not touched).

**Pitfall.** Screen effects (bloom, special attacks) use **the same PS** with transformed vertices.
Detecting by hash alone broke the special attacks in DBZ3 (black screen). The tool, like patch 0046,
looks at the vertices.

**Detection.** Opaque draw, ≤ 6 vertices, whose VS was disassembled enough to read the `vfetch`
(slot, stride, offset, format) and whose vertices (read from the capture memory blocks, with the
fetch constant's endian swap) form a full-screen rectangle with identity UV; PS with exactly one
`tfetch`; reads a texture that is the destination of a color resolve of the same frame from the same
base/pitch/MSAA; and no draw on that target between the resolve and the copy. It also counts draws
with the same PS that are **not** restores (`same_ps_non_restore_draws`): if > 0, the switch must
check the vertices.

**Fix.** `dbz3_rt_elide_restores` (0032) + `dbz3_rt_restore_identity_only` (0046). Expected: −4
full-screen resolves and −4 pass ends per frame in a fight. In Dragon Burst the self-test of
2026-10-16 showed a fighter missing on the Mali with the direct render target parts on; until the
part is identified, the launcher turns `dbz3_rt_elide_restores` on only on Adreno.

## D. Resolves without a reader (`D_unread_resolve`, `D_restore_only_resolve`)

**What the game does.** A resolve to a destination that is overwritten by another resolve to the
same destination with nobody reading in between; or a resolve whose only readers are B/C restores
(which will be skipped).

**Why it costs.** Each resolve closes the pass (the tiler stores color + depth) and forces the GPU to
drain. On the Adreno 650, with `dbz3_resolve_debug = 1` (resolves doing no work at all), the
"resolve" category stayed at ~9 ms: the cost is the pass break, not the compute.

**Detection.** For each resolve, walk the following events (across frames) up to the next resolve to
the same destination; readers = draws whose PS does a `tfetch` from a slot with that texture (slots
come from the ucode, not from stale fetch constants) and swaps with that frontbuffer. With no readers
inside the capture and no overwrite it appears as `D_no_reader_in_capture` (low confidence: it can be
read by the CPU or later).

**Fix.** The resolve part of `dbz3_rt_elide_restores` (0032): it decides from the previous frame; if
someone really reads it, the resolve is done again. Dragon Burst extends the idea in native renderer
step 3 (`dbz3_resolve_dedupe`): a destination read **only by skipped draws** for 120 writes stops
being resolved ([NATIVE_RENDERER.md](NATIVE_RENDERER.md#73-step-3-lean-post-processing-0068-0069-0070)).

---

## E. Identity final copy to the frontbuffer (`E_final_copy_identity`, native renderer)

**What the game does.** At the end of the frame, a 4x Clear + a quad that copies the finished image
(already with the HUD) to the render target, multiplied by a constant color, and a resolve to the
frontbuffer. In Burst Limit: VS `4666C5A9092B03DD`, PS `EC9B52789DD888F2` (`oC0 = tex · VS c5`).

**Why it costs.** A full-screen pass + a 1280x720 resolve just to move the image; on the Mali, 14% of
the frame.

**Detection.** The last quad of the frame before the resolve to the frontbuffer, a screen-size
texture, constant color = (1,1,1,1). Not yet detected by `optxbox analyze`.

**Native replacement.** Skip the quad and the resolve and present the texture directly (step 1 in
[NATIVE_RENDERER.md](NATIVE_RENDERER.md#71-step-1-final-copy-presented-directly-0065)). With a color
≠ white (fades), the normal path.

## F. Linear depth in a quad (`F_linear_depth_quad`, native renderer)

**What the game does.** Reads the resolved depth in a full-screen quad and writes view depth
(`A / (A - d·B)`, A and B in the constants) into a 32-bit float render target, which is resolved to a
texture read by the effects (DOF, motion blur, glow).

**Why it costs.** A full-screen pass + a resolve + the render target format switch (a transfer in
Xenia); on the Mali, 22% of the frame.

**Detection.** A quad with a screen-size `24_8` texture writing to a `32_FLOAT` target, followed by a
`32_FLOAT` resolve. Not yet detected by `optxbox analyze`.

**Native replacement.** A compute that reads the depth render target and writes the formula into the
destination texture (step 2 in
[NATIVE_RENDERER.md](NATIVE_RENDERER.md#72-step-2-linear-depth-by-compute-0066-fixed-in-0067)).

---

## Generic findings

| Id | What it is | How it is detected | DBZ3 switch |
|---|---|---|---|
| `rt_aliasing` | switches between render target configurations that share the EDRAM base | consecutive passes with a different target and some equal base | `dbz3_rt_direct` (0028/0029), the largest gain of the port |
| `resolve_cost` | base cost of the resolves | all resolves; estimate = ¼ pass end each | `dbz3_direct_resolve_texture`, `dbz3_direct_resolve_skip_memory`, `dbz3_resolve_early_transition` |
| `heavy_fullscreen_shaders` | full-screen passes with ≥ 4 `tfetch` | full-screen vertices + `tfetch` count in the ucode | `dbz3_spec_texture_signs`, `dbz3_tex_implicit_lod` (0035: drawing ~14 → ~9 ms on the 865) |
| `fx_*` | known effects (DOF, FXAA, bloom) | PS hash in the profile (`effects`); without a hash, a chain of reduced resolves with the screen aspect ratio | `dbz3_fx_dof`, `dbz3_fx_fxaa`, `dbz3_fx_bloom` (optional: they change the image) |

`pass_breaks` (`dbz3_hoist_uploads`) does not come from the capture: uploads and barriers are not in
the `.dfc`. Read the `fins de passe` line with `optxbox perf`.

## Estimates

- **Pass ends saved** are counted on the minimum pass model of the capture (a pass = consecutive
  draws on the same target with no resolve in between). The real runtime has more passes (uploads,
  barriers), so the real number is equal or larger.
- **Estimated ms** = pass ends saved × the cost per pass end of the device (`--device`: `mali` 0.5 ms
  measured on the G57; `adreno6xx` 0.4 ms derived on the 650; `generic` 0.3 ms without measurement),
  scaled by the target area. It underestimates 4x → 1x transfers (pattern A: the model gives
  ~1 ms/f; on the Mali the measured gain was ~8 ms/f).
- **Capture ms** = sum of the time per draw from `.timing.txt`, where each draw runs in its own pass:
  inflated, useful to compare findings, not to add them.
- Findings **do not add up**: B, C and D often remove the same passes.
