# X360-0121 — Xp optionally clamp depth of draws without depth sten

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0121-xp-optionally-clamp-depth-of-draws-without-depth.patch](./X360-0121-xp-optionally-clamp-depth-of-draws-without-depth.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_tessellation_wireframe`: Render tessellation as wireframe

**Notas técnicas presentes no código do patch:**
- Draws without depth/stencil are clamped instead of clipped when the cvar is
- on: the Xenos draws them even outside the depth range (XenDroid Plus).

**Arquivos alterados (1):** `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0121-xp-optionally-clamp-depth-of-draws-without-depth-sten.patch` (nº original `0121`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0121-xp-optionally-clamp-depth-of-draws-without-depth-sten.patch` (nº original `0121`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0121-xp-optionally-clamp-depth-of-draws-without-depth-sten.patch` (nº original `0121`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0009, X360-0011, X360-0025, X360-0036, X360-0064 (+5)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/pipeline_cache.cpp:89; erro: src/graphics/vulkan/pipeline_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0064` (`ignore-fetch-lod-bias-diagnostic`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0077` (`keep-depth-to-color-per-driver-cache`), `X360-0090` (`vulkan-below-1x`), `X360-0102` (`mali-empty-fs-depth-only`), `X360-0120` (`xendroid-plus-turnip-fixes`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0121-xp-optionally-clamp-depth-of-draws-without-depth/X360-0121-xp-optionally-clamp-depth-of-draws-without-depth.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0121-xp-optionally-clamp-depth-of-draws-without-depth/X360-0121-xp-optionally-clamp-depth-of-draws-without-depth.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0121`).

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_depth_clamp_without_depth`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
