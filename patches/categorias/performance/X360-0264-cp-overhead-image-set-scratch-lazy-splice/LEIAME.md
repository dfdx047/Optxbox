# X360-0264 — Cp overhead image set scratch lazy splice

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0264-cp-overhead-image-set-scratch-lazy-splice.patch](./X360-0264-cp-overhead-image-set-scratch-lazy-splice.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Images sampled by the draws of the current pass (hoist conflict checks): an open-addressing
- set cleared by bumping a generation - a std::unordered_set insert per texture per draw (node
- allocation) was ~2.5 % of the command processor.
- lazy: the block is cut out and kept aside, and all blocks for the same destination are inserted
- there at once by CommitPendingSplice() (in recording order). The pass in front of which hoisted

**Arquivos alterados (6):** `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/deferred_command_buffer.h`, `src/graphics/shared_memory.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/deferred_command_buffer.cpp`, `src/graphics/vulkan/shared_memory.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0026-cp-overhead-image-set-scratch-lazy-splice.patch` (nº original `0026`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/command_processor.h:937; erro: include/rex/graphics/vulkan/command_processor.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0264-cp-overhead-image-set-scratch-lazy-splice/X360-0264-cp-overhead-image-set-scratch-lazy-splice.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
