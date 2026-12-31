# X360-0123 — Xp keep constant 0 1 swizzle components of invalid fe

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0123-xp-keep-constant-0-1-swizzle-components-of-inval.patch](./X360-0123-xp-keep-constant-0-1-swizzle-components-of-inval.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- For an invalid binding, the constant components of the fetch constant's
- destination swizzle, the others 0 (see RequestTextures).
- The null image view for the dimension, with the components the host
- swizzle makes constant 1 mapped to 1.
- Null views per dimension (2D array, cube, 3D) and mask of constant 1

**Arquivos alterados (4):** `include/rex/graphics/pipeline/texture/cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/pipeline/texture/cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0123-xp-keep-constant-0-1-swizzle-components-of-invalid-fe.patch` (nº original `0123`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0123-xp-keep-constant-0-1-swizzle-components-of-invalid-fe.patch` (nº original `0123`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0123-xp-keep-constant-0-1-swizzle-components-of-invalid-fe.patch` (nº original `0123`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0036, X360-0062, X360-0029, X360-0039 (+24)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/texture/cache.h:155; erro: include/rex/graphics/pipeline/texture/cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0062` (`capture-texture-events`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0050` (`vulkan-texture-replacement`), `X360-0072` (`render-into-texture`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0075` (`rit-non-storage-textures`), `X360-0081` (`bl-native-contour`) (+19 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0123-xp-keep-constant-0-1-swizzle-components-of-inval/X360-0123-xp-keep-constant-0-1-swizzle-components-of-inval.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0123-xp-keep-constant-0-1-swizzle-components-of-inval/X360-0123-xp-keep-constant-0-1-swizzle-components-of-inval.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0123`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
