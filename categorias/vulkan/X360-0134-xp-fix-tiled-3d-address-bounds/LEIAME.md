# X360-0134 — Xp fix tiled 3d address bounds

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0134-xp-fix-tiled-3d-address-bounds.patch](./X360-0134-xp-fix-tiled-3d-address-bounds.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- The tiled address grows monotonically between tiles with Z/4, then Y/32,
- then X/32 blocks. Within 3D tiles, the bank swap in odd Z/4 groups makes
- Y=8 the first stored row, not Y=0.
- There's one extra case where the last bank sits 0x800 past the base
- extent: if pitch and X are both in the second, 32 wide half of their

**Arquivos alterados (2):** `include/rex/graphics/pipeline/texture/util.h`, `src/graphics/pipeline/texture/util.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0134-xp-fix-tiled-3d-address-bounds.patch` (nº original `0134`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0134-xp-fix-tiled-3d-address-bounds.patch` (nº original `0134`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0134-xp-fix-tiled-3d-address-bounds.patch` (nº original `0134`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0134-xp-fix-tiled-3d-address-bounds/X360-0134-xp-fix-tiled-3d-address-bounds.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0134-xp-fix-tiled-3d-address-bounds/X360-0134-xp-fix-tiled-3d-address-bounds.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
