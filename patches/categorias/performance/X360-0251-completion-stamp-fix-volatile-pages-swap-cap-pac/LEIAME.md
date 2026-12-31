# X360-0251 — Completion stamp fix volatile pages swap cap pacing

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0251-completion-stamp-fix-volatile-pages-swap-cap-pac.patch](./X360-0251-completion-stamp-fix-volatile-pages-swap-cap-pac.patch)

## O que corrige

**CVars definidas:** `gpu_swap_fps_cap`, `gpu_volatile_pages`

**Notas técnicas presentes no código do patch:**
- Call once per guest frame (at the swap): ages the volatile-page heuristics and applies the
- backend's VolatilePagesAllowed() switch.
- Call when the command processor finishes a primary (ring) buffer batch. Volatile pages are
- compared with their shadow at most once per batch: the guest cannot change data a kicked
- batch refers to until the GPU is past it.

**Arquivos alterados (10):** `cmake/rexglue_helpers.cmake`, `include/rex/graphics/shared_memory.h`, `include/rex/graphics/vulkan/shared_memory.h`, `include/rex/perf/counter.h`, `src/core/perf/counter.cpp`, `src/graphics/command_processor.cpp`, `src/graphics/graphics_system.cpp`, `src/graphics/shared_memory.cpp` (+2 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0013-completion-stamp-fix-volatile-pages-swap-cap-pacing.patch` (nº original `0013`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/shared_memory.h:176; erro: include/rex/graphics/shared_memory.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0251-completion-stamp-fix-volatile-pages-swap-cap-pac/X360-0251-completion-stamp-fix-volatile-pages-swap-cap-pac.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_swap_fps_cap`, `gpu_volatile_pages`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
