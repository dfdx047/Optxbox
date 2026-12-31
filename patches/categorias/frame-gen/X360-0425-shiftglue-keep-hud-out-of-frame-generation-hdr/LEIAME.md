# X360-0425 — feat(ui): keep the hud out of frame generation and allow hdr

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0425-shiftglue-keep-hud-out-of-frame-generation-hdr.patch](./X360-0425-shiftglue-keep-hud-out-of-frame-generation-hdr.patch)

## O que corrige

**Resumo documentado no patch:** feat(ui): keep the hud out of frame generation and allow hdr


> FSR 3 and DLSS frame generation warped the HUD and the F3 panel along
> the scene's motion vectors, which showed as ghosts. While frames are
> generated the swap now writes the HUD's coverage into the guest
> output's alpha; the presenter copies the frame into the provider's
> input before the UI is drawn (a temporal upscaler's HUD composite
> moves after that copy), reopens the pass with a load render pass for
> the UI, and a compose pass puts the real frame's HUD and UI over each
> generated frame. The HDR pass now also runs on the generated image,
> so HDR no longer turns frame generation off.
> 
> The F3 panel shows real, generated and shown rates, the provider or
> why it waits, render and output sizes, H...

**CVars definidas:** `debug_overlay_scale`, `present_ffx_frame_generation_debug`, `present_frame_generation_capture`, `present_frame_generation_hud`

**Arquivos alterados (10):** `include/rex/ui/imgui_drawer.h`, `include/rex/ui/overlay/debug_overlay.h`, `include/rex/ui/presenter.h`, `include/rex/ui/vulkan/presenter.h`, `src/graphics/vulkan/command_processor.cpp`, `src/ui/overlay/debug_overlay.cpp`, `src/ui/shaders/frame_generation_compose.cs.glsl`, `src/ui/shaders/vulkan_spirv/frame_generation_compose_cs.h` (+2 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit efa40fe651)` (sem numeração, commit `efa40fe651`, Mon, 16 Nov 2026 18:29:06 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/ui/overlay/debug_overlay.h:44; erro: include/rex/ui/overlay/debug_overlay.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0425-shiftglue-keep-hud-out-of-frame-generation-hdr/X360-0425-shiftglue-keep-hud-out-of-frame-generation-hdr.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0425-shiftglue-keep-hud-out-of-frame-generation-hdr/X360-0425-shiftglue-keep-hud-out-of-frame-generation-hdr.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `debug_overlay_scale`, `present_ffx_frame_generation_debug`, `present_frame_generation_capture`, `present_frame_generation_hud`. Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
