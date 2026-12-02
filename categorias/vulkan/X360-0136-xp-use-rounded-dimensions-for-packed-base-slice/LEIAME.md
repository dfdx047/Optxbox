# X360-0136 — Xp use rounded dimensions for packed base slice strid

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0136-xp-use-rounded-dimensions-for-packed-base-slice.patch](./X360-0136-xp-use-rounded-dimensions-for-packed-base-slice.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Level 0 packed tails use power-of-two dimensions like the other mips.

**Arquivos alterados (1):** `src/graphics/pipeline/texture/util.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0136-xp-use-rounded-dimensions-for-packed-base-slice-strid.patch` (nº original `0136`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0136-xp-use-rounded-dimensions-for-packed-base-slice-strid.patch` (nº original `0136`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0136-xp-use-rounded-dimensions-for-packed-base-slice-strid.patch` (nº original `0136`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0131, X360-0132, X360-0133, X360-0134, X360-0135`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/texture/util.cpp:347; erro: src/graphics/pipeline/texture/util.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0131` (`xp-fix-base-map-selection-with-a-separate-mip-page`), `X360-0132` (`xp-fix-array-and-volume-mip-layout`), `X360-0133` (`xp-fix-linear-96bpp-mip-row-pitch`), `X360-0134` (`xp-fix-tiled-3d-address-bounds`), `X360-0135` (`xp-use-the-base-address-for-level-0-packed-mip-tails`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0136-xp-use-rounded-dimensions-for-packed-base-slice/X360-0136-xp-use-rounded-dimensions-for-packed-base-slice.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0136-xp-use-rounded-dimensions-for-packed-base-slice/X360-0136-xp-use-rounded-dimensions-for-packed-base-slice.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0136`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
