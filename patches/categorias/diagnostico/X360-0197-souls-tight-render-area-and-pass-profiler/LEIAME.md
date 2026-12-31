# X360-0197 — Souls tight render area and pass profiler

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0197-souls-tight-render-area-and-pass-profiler.patch](./X360-0197-souls-tight-render-area-and-pass-profiler.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_readback_resolve`: Read render-to-texture results on the CPU
- `vulkan_async_skip_incomplete_frames`: When async shader compilation is enabled, skip presenting frames that used placeholder pipelines to avoid visible flashing

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (de RB2-Android, BSD-3): posicao do proximo comando (em elementos do stream)
- e mover os comandos escritos desde tail_start para destination (<= tail_start), mantendo
- a ordem. Os comandos levam o proprio tamanho e nenhum offset absoluto.
- DBZ3-Android (dbz3_gpuprof.h): timestamp para o perfil da GPU.
- Project SwordMan (0107): saltar draws por pixel shader, censo de pixel shaders e o tempo de

**Arquivos alterados (3):** `include/rex/graphics/vulkan/deferred_command_buffer.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/deferred_command_buffer.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno; Drivers: Driver Qualcomm do sistema *(evidência: DarkSoulsAndroid/README.md#L296)*

## Jogos

Dark Souls (DS1), Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DarkSoulsAndroid/README.md#L296)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0197-souls-tight-render-area-and-pass-profiler.patch` (nº original `0197`, commit `40aaa52`, 2026-12-01)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).
- **Conflito conhecido:** exportado como diff cumulativo a partir de `465f9ef` limpo; conflita ao aplicar em cima de patches anteriores que já modificaram os mesmos arquivos (`deferred_command_buffer.h`, `command_processor.cpp`, `render_target/cache.cpp`). Requer merge manual ou extração incremental se combinado com `X360-0001`..`X360-0196`.

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0197-souls-tight-render-area-and-pass-profiler/X360-0197-souls-tight-render-area-and-pass-profiler.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0197-souls-tight-render-area-and-pass-profiler/X360-0197-souls-tight-render-area-and-pass-profiler.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_skip_vertex_shaders`, `swordman_skip_ps`, `swordman_ps_census`, `dbz3_bl_native_present`, `dbz3_bl_native_linear_depth`, `dbz3_bl_native_contour`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
