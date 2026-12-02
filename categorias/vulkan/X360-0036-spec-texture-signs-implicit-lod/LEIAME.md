# X360-0036 — Spec texture signs implicit lod

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0036-spec-texture-signs-implicit-lod.patch](./X360-0036-spec-texture-signs-implicit-lod.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_tessellation_wireframe`: Render tessellation as wireframe

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: sinais das texturas (unsigned/signed/biased/gamma, ja com o swizzle) como
- specialization constants, uma por fetch constant (SpecId = base + indice, 8 bits). O driver
- dobra entao os switch por componente, as duas amostragens condicionais (unsigned e signed) e a
- conversao gamma por partes, que de outro modo correm em cada tfetch de cada pixel.
- DBZ3-Android: tfetch2D no pixel shader com LOD calculado pela GPU (amostragem implicita com

**Arquivos alterados (9):** `include/rex/graphics/pipeline/shader/spirv_translator.h`, `include/rex/graphics/pipeline/texture/cache.h`, `include/rex/graphics/vulkan/pipeline_cache.h`, `src/graphics/pipeline/shader/spirv_translator.cpp`, `src/graphics/pipeline/shader/spirv_translator_fetch.cpp`, `src/graphics/pipeline/texture/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/pipeline_cache.cpp` (+1 arquivos)

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650), Anbernic RG Cube (Mali-G57); GPUs: Adreno, ARM Mali; Drivers: Driver Vulkan do sistema *(evidência: DragonFury/docs/ESTADO.md#L621, DragonFury/docs/ESTADO.md#L636, DragonFury/docs/ESTADO.md#L637)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/docs/ESTADO.md#L621, DragonFury/docs/ESTADO.md#L636, DragonFury/docs/ESTADO.md#L637)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0035-spec-texture-signs-implicit-lod.patch` (nº original `0035`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0035-spec-texture-signs-implicit-lod.patch` (nº original `0035`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0035-spec-texture-signs-implicit-lod.patch` (nº original `0035`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0035-spec-texture-signs-implicit-lod.patch` (nº original `0035`, commit `bf82d22`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0035-spec-texture-signs-implicit-lod.patch (25854 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0027, X360-0021, X360-0001, X360-0011, X360-0014 (+15)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/texture/cache.cpp:1125; erro: src/graphics/pipeline/texture/cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0027` (`std140-system-constants`), `X360-0021` (`direct-resolve-to-texture`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`) (+10 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0036-spec-texture-signs-implicit-lod/X360-0036-spec-texture-signs-implicit-lod.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0036-spec-texture-signs-implicit-lod/X360-0036-spec-texture-signs-implicit-lod.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0035`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_spec_texture_signs`, `dbz3_tex_implicit_lod`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
