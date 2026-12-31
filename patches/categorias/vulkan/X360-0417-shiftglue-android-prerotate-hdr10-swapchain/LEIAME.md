# X360-0417 — fix(ui): pre-rotate the android hdr10 swapchain for the panel

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0417-shiftglue-android-prerotate-hdr10-swapchain.patch](./X360-0417-shiftglue-android-prerotate-hdr10-swapchain.patch)

## O que corrige

**Resumo documentado no patch:** fix(ui): pre-rotate the android hdr10 swapchain for the panel


> The Odin 2 Portal's panel is portrait, so the compositor rotated the
> landscape HDR10 layer, and its inline rotator only takes 8-bit: the
> GPU tone-mapped the layer to 8-bit SDR first (HWC: GPU into the
> rotator, RGBA_8888, sRGB transfer). The image looked washed out with
> or without metadata, and the peak calibration square never clipped.
> 
> On Android the HDR10 swapchain now takes the display's current
> transform and the panel's extent, and the last pass, which alone
> writes it, reads the stand-in rotated. The rest of the presenter keeps
> the unrotated extent.
> 
> Tests: Odin 2 Portal free-roam route: the layer goes to a display pipe
> as RGBA_1010102 BT.2020 PQ, transform 0, no GPU composition; imag...

**Arquivos alterados (3):** `src/ui/shaders/hdr_output.ps.glsl`, `src/ui/shaders/vulkan_spirv/hdr_output_ps.h`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740)

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 85236f163b)` (sem numeração, commit `85236f163b`, Sun, 11 Oct 2026 18:54:31 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/ui/shaders/hdr_output.ps.glsl: Arquivo ou diretório inexistente; erro: src/ui/shaders/vulkan_spirv/hdr_output_ps.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0417-shiftglue-android-prerotate-hdr10-swapchain/X360-0417-shiftglue-android-prerotate-hdr10-swapchain.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0417-shiftglue-android-prerotate-hdr10-swapchain/X360-0417-shiftglue-android-prerotate-hdr10-swapchain.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
