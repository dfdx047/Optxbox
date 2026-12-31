# X360-0250 — Vulkan completion queries upload ahead pacing diagnostics

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0250-vulkan-completion-queries-upload-ahead-pacing-di.patch](./X360-0250-vulkan-completion-queries-upload-ahead-pacing-di.patch)

## O que corrige

**CVars definidas:** `gpu_pacing_trace`, `vulkan_completion_queries`, `gpu_diag_trivial_ps`, `gpu_upload_ahead`

**Notas técnicas presentes no código do patch:**
- Upload-ahead: widens each (sorted) page run over the contiguous invalid pages around it within
- its 64-page block and merges runs that then touch. A guest write invalidates a whole 256 KB
- block, which draws would otherwise re-upload (and re-protect) a few pages at a time.
- GPU execution time of the Vulkan submissions harvested this frame (sum of per-submission
- top->bottom timestamps; needs gpu_timestamp_queries), how many were harvested, and how long the

**Arquivos alterados (10):** `include/rex/graphics/shared_memory.h`, `include/rex/graphics/vulkan/shared_memory.h`, `include/rex/perf/counter.h`, `src/core/perf/counter.cpp`, `src/graphics/command_processor.cpp`, `src/graphics/graphics_system.cpp`, `src/graphics/shared_memory.cpp`, `src/graphics/vulkan/command_processor.cpp` (+2 arquivos)

## Onde funcionou

Drivers: KGSL (Adreno)

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0012-vulkan-completion-queries-upload-ahead-pacing-diagnostics.patch` (nº original `0012`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/shared_memory.h:87; erro: include/rex/graphics/vulkan/shared_memory.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0250-vulkan-completion-queries-upload-ahead-pacing-di/X360-0250-vulkan-completion-queries-upload-ahead-pacing-di.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_pacing_trace`, `vulkan_completion_queries`, `gpu_diag_trivial_ps`, `gpu_upload_ahead`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
