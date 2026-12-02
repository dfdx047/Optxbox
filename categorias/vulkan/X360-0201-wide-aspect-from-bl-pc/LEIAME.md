# X360-0201 — backport of the BL PC SDK commit cf75e40 (iExplosiveRage/rexglue-sdk)

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0201-wide-aspect-from-bl-pc.patch](./X360-0201-wide-aspect-from-bl-pc.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0186: backport of the BL PC SDK commit cf75e40 (iExplosiveRage/rexglue-sdk)


> Dragon Burst 0186: backport of the BL PC SDK commit cf75e40 (iExplosiveRage/rexglue-sdk)
> "graphics: wider display aspect ratios (ultrawide) for games that render 16:9".
> Needed by the BL v7.3 game code (burstlimit_widescreen.cpp). The D3D12 part does not build on Android;
> the Vulkan side of the overlay placement is not done here (the projection part works).

**Arquivos alterados (8):** `include/rex/graphics/d3d12/command_processor.h`, `include/rex/graphics/wide_aspect.h`, `src/core/CMakeLists.txt`, `src/core/wide_aspect.cpp`, `src/graphics/d3d12/command_processor.cpp`, `src/graphics/d3d12/dlss.cpp`, `src/graphics/pipeline/texture/cache.cpp`, `src/ui/presenter.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/0186-wide-aspect-from-bl-pc.patch` (nº original `0186`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0201-wide-aspect-from-bl-pc/X360-0201-wide-aspect-from-bl-pc.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0201-wide-aspect-from-bl-pc/X360-0201-wide-aspect-from-bl-pc.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
