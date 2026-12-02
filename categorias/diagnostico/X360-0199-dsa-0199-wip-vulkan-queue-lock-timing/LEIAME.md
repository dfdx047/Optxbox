# X360-0199 — WIP 0199: Vulkan queue lock timing (NOT built or tested yet)

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0199-dsa-0199-wip-vulkan-queue-lock-timing.patch](./X360-0199-dsa-0199-wip-vulkan-queue-lock-timing.patch)

## O que corrige

**Resumo documentado no patch:** WIP 0199: Vulkan queue lock timing (NOT built or tested yet)


> Records mutex wait and hold time for CP submit, guest output submit, paint submit and
> vkQueuePresentKHR (rex::perf::RecordQueueOp). Still missing: print in the dbz3 perf line.
> 
>  include/rex/perf/frame_rate.h             | 15 +++++++++++++++
>  src/core/perf/frame_rate.cpp              | 16 ++++++++++++++++
>  src/graphics/vulkan/command_processor.cpp |  5 +++++
>  src/ui/vulkan/vulkan_presenter.cpp        | 13 +++++++++++++
>  4 files changed, 49 insertions(+)

**Arquivos alterados (4):** `include/rex/perf/frame_rate.h`, `src/core/perf/frame_rate.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

Aparelhos: Xiaomi Mi A3 (SD665 / Adreno 610) — em diagnóstico (não compilado/testado); GPUs: Adreno 610; Drivers: Turnip PurpleVK 25.1 *(evidência: DarkSoulsAndroid/PROGRESS.md#L76-L96)*

## Jogos

Dark Souls (DS1) *(refs: DarkSoulsAndroid/PROGRESS.md#L76-L96)*

## De onde veio

- **DarkSoulsAndroid**: `external/rexglue-sdk (commit 1324074f)` (sem numeração, commit `1324074f`, 2026-12-01)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001..X360-0198 (checkpoint b769fa4)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/perf/frame_rate.h:106; erro: include/rex/perf/frame_rate.h: patch não se aplica`).
  - Sobre o checkpoint `b769fa4` de `DarkSoulsAndroid/external/rexglue-sdk`: **aplica limpo**.

## Relações

- **Dependências:** requer o estado completo do checkpoint `b769fa4` (`X360-0001`..`X360-0198`).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0199-dsa-0199-wip-vulkan-queue-lock-timing/X360-0199-dsa-0199-wip-vulkan-queue-lock-timing.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Alteração em progresso (WIP), ainda não compilada ou validada em dispositivo. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
