# X360-0241 — Vulkan pass diagnostics upload hoisting msaa off

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0241-vulkan-pass-diagnostics-upload-hoisting-msaa-off.patch](./X360-0241-vulkan-pass-diagnostics-upload-hoisting-msaa-off.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_async_skip_incomplete_frames`: When async shader compilation is enabled, skip presenting frames that used placeholder pipelines to avoid visible flashing

**Notas técnicas presentes no código do patch:**
- Called by RequestRanges once the requested (sorted, merged) ranges are resident - after
- UploadRanges, so the backend sees what earlier requests read when it decides how to upload.
- Every one of these ranges is about to be read by the draw that asked for it.
- scope. Submission must be open. The defaults are evaluated at the call site:
- with gpu_pass_reason_stats on they identify which call ended the pass, which

**Arquivos alterados (7):** `include/rex/graphics/shared_memory.h`, `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/deferred_command_buffer.h`, `include/rex/graphics/vulkan/shared_memory.h`, `src/graphics/shared_memory.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/shared_memory.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0003-vulkan-pass-diagnostics-upload-hoisting-msaa-off.patch` (nº original `0003`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/shared_memory.h:218; erro: include/rex/graphics/shared_memory.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0241-vulkan-pass-diagnostics-upload-hoisting-msaa-off/X360-0241-vulkan-pass-diagnostics-upload-hoisting-msaa-off.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_force_msaa_off`, `gpu_pass_reason_stats`, `gpu_hoist_shared_memory_uploads`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
