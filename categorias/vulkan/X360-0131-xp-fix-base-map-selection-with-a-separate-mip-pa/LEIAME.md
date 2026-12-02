# X360-0131 — Xp fix base map selection with a separate mip page

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0131-xp-fix-base-map-selection-with-a-separate-mip-pa.patch](./X360-0131-xp-fix-base-map-selection-with-a-separate-mip-pa.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- - If the texture has a mip address, but the base address is 0, a mipmapped
- texture is created with the minimum LOD clamped to 1.
- - If the base and mip addresses are the same with a nonzero minimum mip
- level, level 0 is already excluded, so the base upload is skipped.
- The base map is level 0 when the base is available.

**Arquivos alterados (4):** `include/rex/graphics/pipeline/texture/cache.h`, `src/graphics/d3d12/texture_cache.cpp`, `src/graphics/pipeline/texture/util.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0131-xp-fix-base-map-selection-with-a-separate-mip-page.patch` (nº original `0131`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0131-xp-fix-base-map-selection-with-a-separate-mip-page.patch` (nº original `0131`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0131-xp-fix-base-map-selection-with-a-separate-mip-page.patch` (nº original `0131`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0131-xp-fix-base-map-selection-with-a-separate-mip-pa/X360-0131-xp-fix-base-map-selection-with-a-separate-mip-pa.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0131-xp-fix-base-map-selection-with-a-separate-mip-pa/X360-0131-xp-fix-base-map-selection-with-a-separate-mip-pa.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
