# X360-0418 — fix(ui): present hdr10 on android instead of scrgb

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0418-shiftglue-android-present-hdr10-instead-of-scrgb.patch](./X360-0418-shiftglue-android-present-hdr10-instead-of-scrgb.patch)

## O que corrige

**Resumo documentado no patch:** fix(ui): present hdr10 on android instead of scrgb


> Android takes scRGB 1.0 as SDR white and clips above it unless the app
> requests headroom, so the 200-nit paper white (2.5 in scRGB) blew the
> whole image out (pinyon-shift #500). On Android the HDR swapchain is
> now HDR10: the last pass converts to BT.2020 and encodes with PQ.
> 
> Android 13 offers no HDR10 color space to Vulkan even on an HDR10
> panel, so when the display reports HDR10 (Display.getHdrCapabilities
> over JNI) a 10-bit sRGB swapchain is created and its window buffers
> are marked BT.2020 PQ with ANativeWindow_setBuffersDataSpace.
> Highlights are capped at the peak the display reports. Windows keeps
> scRGB.
> 
> Tests: Odin 2 Portal (Android 13, Adreno 740): layer RGBA_1010102 in
> BT2020_PQ...

**Arquivos alterados (7):** `include/rex/ui/vulkan/android_gpu_driver.h`, `include/rex/ui/vulkan/presenter.h`, `src/ui/CMakeLists.txt`, `src/ui/shaders/hdr_output.ps.glsl`, `src/ui/shaders/vulkan_spirv/hdr_output_ps.h`, `src/ui/vulkan/android_gpu_driver.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740); GPUs: Adreno 740

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 5c128e14ae)` (sem numeração, commit `5c128e14ae`, Sun, 11 Oct 2026 18:33:06 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/ui/vulkan/android_gpu_driver.h: Arquivo ou diretório inexistente; erro: falha no patch: include/rex/ui/vulkan/presenter.h:369`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0418-shiftglue-android-present-hdr10-instead-of-scrgb/X360-0418-shiftglue-android-present-hdr10-instead-of-scrgb.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0418-shiftglue-android-present-hdr10-instead-of-scrgb/X360-0418-shiftglue-android-present-hdr10-instead-of-scrgb.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
