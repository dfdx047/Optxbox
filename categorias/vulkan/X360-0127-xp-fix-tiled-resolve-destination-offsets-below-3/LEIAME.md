# X360-0127 — Xp fix tiled resolve destination offsets below 32bpp

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0127-xp-fix-tiled-resolve-destination-offsets-below-3.patch](./X360-0127-xp-fix-tiled-resolve-destination-offsets-below-3.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- D3D advances RB_COPY_DEST_BASE in 32x32 macro tiles based on the
- destination point. 8bpp/16bpp macro tiles are smaller than 4KB, so part
- of the x offset can be left in the base's low bits - move it back into
- the x origin before the tiled calculation (534307D5's water refraction).

**Arquivos alterados (1):** `src/graphics/util/draw.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0127-xp-fix-tiled-resolve-destination-offsets-below-32bpp.patch` (nº original `0127`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0127-xp-fix-tiled-resolve-destination-offsets-below-32bpp.patch` (nº original `0127`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0127-xp-fix-tiled-resolve-destination-offsets-below-32bpp.patch` (nº original `0127`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0127-xp-fix-tiled-resolve-destination-offsets-below-3/X360-0127-xp-fix-tiled-resolve-destination-offsets-below-3.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0127-xp-fix-tiled-resolve-destination-offsets-below-3/X360-0127-xp-fix-tiled-resolve-destination-offsets-below-3.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
