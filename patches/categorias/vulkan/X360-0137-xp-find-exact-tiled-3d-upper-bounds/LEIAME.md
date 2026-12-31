# X360-0137 — Xp find exact tiled 3d upper bounds

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0137-xp-find-exact-tiled-3d-upper-bounds.patch](./X360-0137-xp-find-exact-tiled-3d-upper-bounds.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Find the highest block address within the last 32 row x 4 slice portion.
- Addresses increase within aligned runs of 8 blocks walking x, where only
- x[2:0] changes. Bank/pipe selection can place earlier runs at a higher
- address, so check every run's last block.
- For 1 byte per block, two 32x16x4 macro tiles share a page. The bank bit

**Arquivos alterados (1):** `src/graphics/pipeline/texture/util.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0137-xp-find-exact-tiled-3d-upper-bounds.patch` (nº original `0137`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0137-xp-find-exact-tiled-3d-upper-bounds.patch` (nº original `0137`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0137-xp-find-exact-tiled-3d-upper-bounds.patch` (nº original `0137`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0131, X360-0132, X360-0133, X360-0134, X360-0135 (+1)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/texture/util.cpp:511; erro: src/graphics/pipeline/texture/util.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0131` (`xp-fix-base-map-selection-with-a-separate-mip-page`), `X360-0132` (`xp-fix-array-and-volume-mip-layout`), `X360-0133` (`xp-fix-linear-96bpp-mip-row-pitch`), `X360-0134` (`xp-fix-tiled-3d-address-bounds`), `X360-0135` (`xp-use-the-base-address-for-level-0-packed-mip-tails`), `X360-0136` (`xp-use-rounded-dimensions-for-packed-base-slice-strid`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0137-xp-find-exact-tiled-3d-upper-bounds/X360-0137-xp-find-exact-tiled-3d-upper-bounds.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0137-xp-find-exact-tiled-3d-upper-bounds/X360-0137-xp-find-exact-tiled-3d-upper-bounds.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0137`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
