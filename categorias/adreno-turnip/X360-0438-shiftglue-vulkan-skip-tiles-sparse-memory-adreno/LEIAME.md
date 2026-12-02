# X360-0438 — perf(vulkan): skip later tiles early and use sparse memory on

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0438-shiftglue-vulkan-skip-tiles-sparse-memory-adreno.patch](./X360-0438-shiftglue-vulkan-skip-tiles-sparse-memory-adreno.patch)

## O que corrige

**Resumo documentado no patch:** perf(vulkan): skip later tiles early and use sparse memory on


> adreno 740
> 
> - fh1_untile_early_skip drops a later predicated tile's draw at the
>   start of IssueDraw instead of after its setup (NN-2.1).
> - vulkan_sparse_shared_memory_turnip is now 0 never, 1 the Adreno 740
>   only (default), 2 every Adreno: on the Odin the sparse mirror saves
>   292 MB of device memory and renders the same (NN-6.1).
> - Counters for render passes and for buffer uploads that split a pass,
>   by kind, kept from the rejected upload hoist (GPU pass P1).
>  include/rex/graphics/shared_memory.h          |  1 +
>  .../rex/graphics/vulkan/command_processor.h   |  1 +
>  src/graphics/vulkan/command_processor.cpp     | 21 +++++++++
>  src/graphics/vulkan/shared_memory.cpp         | 46 +++++++...

**CVars definidas:** `fh1_untile_early_skip`, `vulkan_sparse_shared_memory_turnip`

**Arquivos alterados (4):** `include/rex/graphics/shared_memory.h`, `include/rex/graphics/vulkan/command_processor.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/shared_memory.cpp`

## Onde funcionou

Aparelhos: nubia NP05J / RedMagic Astra (SD8 Elite / Adreno 830); GPUs: Adreno 740; Drivers: Mesa Turnip, KGSL (Adreno) *(evidência: RoadToHorizons/docs/NEAR_NATIVE_RESEARCH.md#L654, RoadToHorizons/docs/NEAR_NATIVE_RESEARCH.md#L668)*

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit afa9c5ba96)` (sem numeração, commit `afa9c5ba96`, Wed, 14 Oct 2026 04:15:34 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/shared_memory.h:107; erro: include/rex/graphics/shared_memory.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0438-shiftglue-vulkan-skip-tiles-sparse-memory-adreno/X360-0438-shiftglue-vulkan-skip-tiles-sparse-memory-adreno.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0438-shiftglue-vulkan-skip-tiles-sparse-memory-adreno/X360-0438-shiftglue-vulkan-skip-tiles-sparse-memory-adreno.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `fh1_untile_early_skip`, `vulkan_sparse_shared_memory_turnip`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
