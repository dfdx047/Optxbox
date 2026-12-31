# X360-0126 — Xp mask vertex fetch index and memexport addresses to

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0126-xp-mask-vertex-fetch-index-and-memexport-address.patch](./X360-0126-xp-mask-vertex-fetch-index-and-memexport-address.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Mask to physical like the shader - the guest may use a mirror window.
- Mask to physical, in dwords - the guest may use a mirror window.
- Masked to physical - the guest may use a mirror window.
- Mask to physical like the shader - the guest may use a mirror window.
- Mask to physical like the shader - the guest may use a mirror window.

**Arquivos alterados (6):** `src/graphics/d3d12/command_processor.cpp`, `src/graphics/pipeline/shader/spirv_translator_fetch.cpp`, `src/graphics/pipeline/shader/spirv_translator_memexport.cpp`, `src/graphics/primitive_processor.cpp`, `src/graphics/util/draw.cpp`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0126-xp-mask-vertex-fetch-index-and-memexport-addresses-to.patch` (nº original `0126`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0126-xp-mask-vertex-fetch-index-and-memexport-addresses-to.patch` (nº original `0126`, commit `88283e2`, 2026-10-21)
- **Dragon-Burst**: `patches/0126-xp-mask-vertex-fetch-index-and-memexport-addresses-to.patch` (nº original `0126`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0036, X360-0064, X360-0065, X360-0092, X360-0001 (+52)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:6076; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0064` (`ignore-fetch-lod-bias-diagnostic`), `X360-0065` (`spirv-texture-exp-adjust-word3`), `X360-0092` (`native-steps-below-1x`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`) (+47 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0126-xp-mask-vertex-fetch-index-and-memexport-address/X360-0126-xp-mask-vertex-fetch-index-and-memexport-address.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0126-xp-mask-vertex-fetch-index-and-memexport-address/X360-0126-xp-mask-vertex-fetch-index-and-memexport-address.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0126`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
