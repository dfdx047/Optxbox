# X360-0407 — Shiftglue rth 0006 clamp 7e3 render targets

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0407-shiftglue-rth-0006-clamp-7e3-render-targets.patch](./X360-0407-shiftglue-rth-0006-clamp-7e3-render-targets.patch)

## O que corrige

**CVars definidas:** `clamp_7e3_render_targets`

**Notas técnicas presentes no código do patch:**
- A 7e3 target kept as 16-bit float on the host stores what the Xenos
- would clamp to 0...31.875 (and NaN as 0): the negative scale tells the
- shader to clamp (bright speculars otherwise reach 65504 or infinity and
- bloom into blocks that persist across frames).
- A negative scale marks a 7e3 target kept as 16-bit float on the host:

**Arquivos alterados (3):** `src/graphics/vulkan/command_processor.cpp`, `src/graphics/pipeline/shader/spirv_translator_rb.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-rth-0006-clamp-7e3-render-targets.patch` (sem numeração, commit `2b358665`, 2026-11-15)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:94; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0407-shiftglue-rth-0006-clamp-7e3-render-targets/X360-0407-shiftglue-rth-0006-clamp-7e3-render-targets.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0407-shiftglue-rth-0006-clamp-7e3-render-targets/X360-0407-shiftglue-rth-0006-clamp-7e3-render-targets.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `clamp_7e3_render_targets`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
