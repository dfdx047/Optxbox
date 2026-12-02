# X360-0156 — Xp texture exponent specialization and relaxed shader

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0156-xp-texture-exponent-specialization-and-relaxed-s.patch](./X360-0156-xp-texture-exponent-specialization-and-relaxed-s.patch)

## O que corrige

**CVars definidas:** `spirv_texture_exp_adjust_specialization`, `spirv_ps_relaxed_math`, `spirv_vs_relaxed_math`

**Notas técnicas presentes no código do patch:**
- XenDroid Plus spirv_ps_relaxed_math / spirv_vs_relaxed_math bit 8: the NoContraction
- decorations are left out, so fused multiply-add is allowed.
- XenDroid Plus spirv_ps_relaxed_math / spirv_vs_relaxed_math (f46cea46b, 9031d521c): parts of
- the Xenos math emulation skipped in pixel and vertex shaders.
- No Shader Model 3 "0 * anything = 0" in multiplications.

**Arquivos alterados (8):** `include/rex/graphics/pipeline/shader/spirv_builder.h`, `include/rex/graphics/pipeline/shader/spirv_translator.h`, `include/rex/graphics/vulkan/pipeline_cache.h`, `src/graphics/pipeline/shader/spirv_builder.cpp`, `src/graphics/pipeline/shader/spirv_translator.cpp`, `src/graphics/pipeline/shader/spirv_translator_alu.cpp`, `src/graphics/pipeline/shader/spirv_translator_fetch.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0156-xp-texture-exponent-specialization-and-relaxed-shader.patch` (nº original `0156`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0156-xp-texture-exponent-specialization-and-relaxed-shader.patch` (nº original `0156`, commit `16c252e`, 2026-10-21)
- **Dragon-Burst**: `patches/0156-xp-texture-exponent-specialization-and-relaxed-shader.patch` (nº original `0156`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0027, X360-0036, X360-0064, X360-0090, X360-0120 (+10)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/shader/spirv_translator.h:394; erro: include/rex/graphics/pipeline/shader/spirv_translator.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0027` (`std140-system-constants`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0064` (`ignore-fetch-lod-bias-diagnostic`), `X360-0090` (`vulkan-below-1x`), `X360-0120` (`xendroid-plus-turnip-fixes`), `X360-0102` (`mali-empty-fs-depth-only`), `X360-0124` (`xp-write-1-0-0-0-as-the-result-of-spir-v-kill-instruc`), `X360-0065` (`spirv-texture-exp-adjust-word3`), `X360-0126` (`xp-mask-vertex-fetch-index-and-memexport-addresses-to`), `X360-0009` (`vulkan-driver-pipeline-cache`) (+5 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0156-xp-texture-exponent-specialization-and-relaxed-s/X360-0156-xp-texture-exponent-specialization-and-relaxed-s.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0156-xp-texture-exponent-specialization-and-relaxed-s/X360-0156-xp-texture-exponent-specialization-and-relaxed-s.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0156`).

## Como verificar

Verificar a presença e o efeito das CVars: `spirv_texture_exp_adjust_specialization`, `spirv_ps_relaxed_math`, `spirv_vs_relaxed_math`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
