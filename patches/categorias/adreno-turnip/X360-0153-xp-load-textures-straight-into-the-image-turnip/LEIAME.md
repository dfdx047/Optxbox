# X360-0153 — Xp load textures straight into the image turnip adren

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0153-xp-load-textures-straight-into-the-image-turnip.patch](./X360-0153-xp-load-textures-straight-into-the-image-turnip.patch)

## O que corrige

**CVars definidas:** `vulkan_texture_load_to_image`, `vulkan_texture_load_to_image_auto`, `vulkan_texture_load_levels_to_image`

**Notas técnicas presentes no código do patch:**
- Written by a texture load compute shader through its uint storage alias
- (vulkan_texture_load_to_image).
- vulkan_texture_load_to_image: the uint storage alias of the whole image (R32_UINT or
- R32G32_UINT; level 0, layer 0 for a single-level single-layer 2D view) and of one level and
- layer (vulkan_texture_load_levels_to_image, created on first use).

**Arquivos alterados (18):** `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/shaders/texture_load_32bpb_image.cs.xesl`, `src/graphics/shaders/texture_load_64bpb_image.cs.xesl`, `src/graphics/shaders/texture_load_depth_float_image.cs.xesl`, `src/graphics/shaders/texture_load_depth_unorm_image.cs.xesl`, `src/graphics/shaders/texture_load_r10g11b11_rgba16_image.cs.xesl`, `src/graphics/shaders/texture_load_r10g11b11_rgba16_snorm_image.cs.xesl`, `src/graphics/shaders/texture_load_r11g11b10_rgba16_image.cs.xesl` (+10 arquivos)

## Onde funcionou

GPUs: Adreno; Drivers: Mesa Turnip

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0153-xp-load-textures-straight-into-the-image-turnip-adren.patch` (nº original `0153`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0153-xp-load-textures-straight-into-the-image-turnip-adren.patch` (nº original `0153`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0153-xp-load-textures-straight-into-the-image-turnip-adren.patch` (nº original `0153`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0029, X360-0039, X360-0050, X360-0072 (+25)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/texture_cache.h:264; erro: include/rex/graphics/vulkan/texture_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0050` (`vulkan-texture-replacement`), `X360-0072` (`render-into-texture`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0075` (`rit-non-storage-textures`), `X360-0081` (`bl-native-contour`), `X360-0090` (`vulkan-below-1x`), `X360-0092` (`native-steps-below-1x`) (+20 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0153-xp-load-textures-straight-into-the-image-turnip/X360-0153-xp-load-textures-straight-into-the-image-turnip.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0153-xp-load-textures-straight-into-the-image-turnip/X360-0153-xp-load-textures-straight-into-the-image-turnip.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0153`).

## Como verificar

Verificar a presença e o efeito das CVars: `vulkan_texture_load_to_image`, `vulkan_texture_load_to_image_auto`, `vulkan_texture_load_levels_to_image`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
