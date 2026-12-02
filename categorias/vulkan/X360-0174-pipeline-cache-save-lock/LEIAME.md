# X360-0174 — Pipeline cache save lock

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0174-pipeline-cache-save-lock.patch](./X360-0174-pipeline-cache-save-lock.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0174 (ARMSX2: guardar a cache de pipelines enquanto outras threads criam pipelines crashava no
- Adreno e no Xclipse): criar pipelines = leitura partilhada, vkGetPipelineCacheData = exclusiva.

**Arquivos alterados (2):** `src/graphics/vulkan/pipeline_cache.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali, Samsung Xclipse; Drivers: Mesa Turnip

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DarkSoulsAndroid**: `patches/0174-pipeline-cache-save-lock.patch` (nº original `0174`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0174-pipeline-cache-save-lock.patch` (nº original `0174`, commit `30682e1`, 2026-10-23)
- **Dragon-Burst**: `patches/0174-pipeline-cache-save-lock.patch` (nº original `0174`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0009, X360-0011, X360-0025, X360-0036, X360-0064 (+45)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/pipeline_cache.cpp:140; erro: src/graphics/vulkan/pipeline_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0064` (`ignore-fetch-lod-bias-diagnostic`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0077` (`keep-depth-to-color-per-driver-cache`), `X360-0090` (`vulkan-below-1x`), `X360-0102` (`mali-empty-fs-depth-only`), `X360-0120` (`xendroid-plus-turnip-fixes`) (+40 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0174-pipeline-cache-save-lock/X360-0174-pipeline-cache-save-lock.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0174-pipeline-cache-save-lock/X360-0174-pipeline-cache-save-lock.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0174`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
