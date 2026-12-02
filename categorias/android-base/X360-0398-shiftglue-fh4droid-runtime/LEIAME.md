# X360-0398 — Shiftglue fh4droid runtime

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0398-shiftglue-fh4droid-runtime.patch](./X360-0398-shiftglue-fh4droid-runtime.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `swap_post_effect`: Swap post effect: none, fxaa, fxaa_extreme

**Notas técnicas presentes no código do patch:**
- Whether the decoder waits for the recorder after the swap of `frame` (the
- recorder's observation_frame_sequence_ at it), so that what the recorder
- sets up at that swap, such as a frame dump's packet recorder, is in place
- before the next packet decodes.
- The decoder's count of swaps: observation_frame_sequence_ as the recorder

**Arquivos alterados (63):** `include/rex/filesystem/devices/disc_image_device.h`, `include/rex/filesystem/devices/disc_image_entry.h`, `include/rex/graphics/command_processor.h`, `include/rex/graphics/fh1_frame_dump.h`, `include/rex/graphics/fh1_motion_blur.h`, `include/rex/graphics/fh1_raster_scale.h`, `include/rex/graphics/flags.h`, `include/rex/graphics/shared_memory.h` (+55 arquivos)

## Onde funcionou

GPUs: ARM Mali *(evidência: RoadToHorizons/docs/rth/ROADMAP.md#L16)*

## Jogos

Forza Horizon (Xbox 360) *(refs: RoadToHorizons/docs/rth/ROADMAP.md#L16)*

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-fh4droid-runtime.patch` (sem numeração, commit `f9f6a982`, 2026-11-21)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/command_processor.h:413; erro: include/rex/graphics/command_processor.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0398-shiftglue-fh4droid-runtime/X360-0398-shiftglue-fh4droid-runtime.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0398-shiftglue-fh4droid-runtime/X360-0398-shiftglue-fh4droid-runtime.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `fh1_render_scale_percent`, `android_vblank_display_lock`, `vulkan_hoist_split_uploads`, `vulkan_debug_skip_split_uploads`, `vulkan_bc_transcode`, `android_audio_bank_diagnostics`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
