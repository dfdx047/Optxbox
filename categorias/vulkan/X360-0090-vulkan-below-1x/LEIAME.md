# X360-0090 — Vulkan below 1x

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0090-vulkan-below-1x.patch](./X360-0090-vulkan-below-1x.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Rendering below 1x (draw_resolution_percent of the render target cache, as
- DxbcShaderTranslator::SetDrawResolutionPercent): host pixel positions are
- that percent of the guest ones. Before translating any shader.
- Dragon Burst: os passos do render nativo que substituem passes do jogo por computes e
- texturas de 1280x720 (passos 2, 3b e 4, imagem final direta, atalho resolve -> textura)

**Arquivos alterados (9):** `include/rex/graphics/pipeline/shader/spirv_translator.h`, `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/pipeline/shader/spirv_translator.cpp`, `src/graphics/pipeline/texture/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`, `src/graphics/vulkan/render_target_cache.cpp` (+1 arquivos)

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L717, Dragon-Burst/docs/ESTADO.md#L719)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0089-vulkan-below-1x.patch` (nº original `0089`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0089-vulkan-below-1x.patch` (nº original `0089`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0089-vulkan-below-1x.patch` (nº original `0089`, commit `a26ab3a`, 2026-10-17)
- **DragonFury**: `patches/0055-vulkan-below-1x.patch` (nº original `0055`, commit `f60f59d`, 2026-10-17)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0055-vulkan-below-1x.patch (63400 B): diff diferente (+556 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0027, X360-0036, X360-0064, X360-0021, X360-0022 (+60)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/shader/spirv_translator.h:394; erro: include/rex/graphics/pipeline/shader/spirv_translator.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0027` (`std140-system-constants`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0064` (`ignore-fetch-lod-bias-diagnostic`), `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0073` (`selftest-switches-rit-diagnostics`) (+55 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0090-vulkan-below-1x/X360-0090-vulkan-below-1x.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0090-vulkan-below-1x/X360-0090-vulkan-below-1x.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0089`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
