# X360-0424 — feat(ui): generate frames with fsr 3.1 in the vulkan

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0424-shiftglue-fsr31-frame-generation-vulkan-presente.patch](./X360-0424-shiftglue-fsr31-frame-generation-vulkan-presente.patch)

## O que corrige

**Resumo documentado no patch:** feat(ui): generate frames with fsr 3.1 in the vulkan


> presenter
> 
> present_frame_generation=fsr3 shows a generated frame between each two
> real ones (UP-4.1, UP-4.2, UP-4.5). The presenter drives the FidelityFX
> API's frame generation provider itself, without AMD's swapchain: after
> the paint it copies the finished image, interpolates from it and the
> game's depth and camera motion, acquires a second swapchain image for
> the generated frame and presents it before the real one.
> 
> - FIFO spaces the two presents; mailbox is left out while frame
>   generation is on (on the Deck it had 3-5x the late real frames and
>   the GPU at its top clock); immediate sleeps half a frame instead.
> - The game renders at no more than half the refresh while frames are
>   gen...

**CVars / opções adicionadas pelo patch:**
- `present_capture_readable`: Create the swapchain readable so render tests can capture the presented image (CapturePresentedOutput)

**Arquivos alterados (10):** `cmake/rexglue_ffx_api_headers.cmake`, `include/rex/ui/presenter.h`, `include/rex/ui/vulkan/frame_generator.h`, `include/rex/ui/vulkan/functions/device_1_0.inc`, `include/rex/ui/vulkan/presenter.h`, `src/graphics/graphics_system.cpp`, `src/ui/vulkan/vulkan_ffx_upscaler.cpp`, `src/ui/vulkan/vulkan_presenter.cpp` (+2 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 8a95306ec8)` (sem numeração, commit `8a95306ec8`, Mon, 16 Nov 2026 15:30:24 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: cmake/rexglue_ffx_api_headers.cmake: Arquivo ou diretório inexistente; erro: falha no patch: include/rex/ui/presenter.h:392`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0424-shiftglue-fsr31-frame-generation-vulkan-presente/X360-0424-shiftglue-fsr31-frame-generation-vulkan-presente.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0424-shiftglue-fsr31-frame-generation-vulkan-presente/X360-0424-shiftglue-fsr31-frame-generation-vulkan-presente.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `present_frame_generation`, `present_frame_generation_log`, `present_frame_generation_capture`. Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
