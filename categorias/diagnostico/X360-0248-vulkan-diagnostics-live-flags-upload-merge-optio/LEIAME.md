# X360-0248 — Vulkan diagnostics live flags upload merge option

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0248-vulkan-diagnostics-live-flags-upload-merge-optio.patch](./X360-0248-vulkan-diagnostics-live-flags-upload-merge-optio.patch)

## O que corrige

**CVars definidas:** `gpu_merge_hoisted_uploads`

**Notas técnicas presentes no código do patch:**
- Increments every time a render pass begins (identifies "this pass" across calls).
- gpu_pass_timing: a named GPU timestamp (the time since the previous stamp is attributed to it).
- Live diagnostic bits (see LiveDiagnosticFlags in command_processor.cpp).
- The hoisted upload block of the current render pass: later uploads of the same pass add their
- copies in front of its trailing barrier (merge_position_) instead of each paying for a

**Arquivos alterados (6):** `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/shared_memory.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/deferred_command_buffer.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/shared_memory.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0010-vulkan-diagnostics-live-flags-upload-merge-option.patch` (nº original `0010`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/command_processor.h:225; erro: include/rex/graphics/vulkan/command_processor.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0248-vulkan-diagnostics-live-flags-upload-merge-optio/X360-0248-vulkan-diagnostics-live-flags-upload-merge-optio.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_merge_hoisted_uploads`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
