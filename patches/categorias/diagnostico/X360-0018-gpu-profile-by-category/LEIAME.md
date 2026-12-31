# X360-0018 — Gpu profile by category

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0018-gpu-profile-by-category.patch](./X360-0018-gpu-profile-by-category.patch)

## O que corrige

**CVars definidas:** `dbz3_perf_logging`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: perfil da GPU por categoria (so com `dbz3_perf_logging`).
- Escreve timestamps Vulkan FORA dos render passes (nos tilers, como os Adreno, um
- timestamp dentro de um pass nao diz nada): antes de cada pass comecar e depois
- de cada pass acabar, e ao entrar/sair de zonas de trabalho conhecidas (resolve,
- transferencias de render targets, carga de texturas, apresentacao). Cada

**Arquivos alterados (7):** `include/rex/graphics/vulkan/dbz3_gpuprof.h`, `include/rex/graphics/vulkan/deferred_command_buffer.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/deferred_command_buffer.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

Aparelhos: AYN Odin 3, Anbernic RG Cube (Mali-G57); GPUs: Adreno *(evidência: DarkSoulsAndroid/PROGRESS.md#L106, DarkSoulsAndroid/README.md#L401, Dragon-Burst/docs/ESTADO.md#L151)*

## Jogos

Dark Souls (DS1), Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DarkSoulsAndroid/PROGRESS.md#L106, DarkSoulsAndroid/README.md#L401, Dragon-Burst/docs/ESTADO.md#L151)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0017-gpu-profile-by-category.patch` (nº original `0017`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0017-gpu-profile-by-category.patch` (nº original `0017`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0017-gpu-profile-by-category.patch` (nº original `0017`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0017-gpu-profile-by-category.patch` (nº original `0017`, commit `056d229`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0017-gpu-profile-by-category.patch (27345 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0009`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:36; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0009` (`vulkan-driver-pipeline-cache`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0018-gpu-profile-by-category/X360-0018-gpu-profile-by-category.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0018-gpu-profile-by-category/X360-0018-gpu-profile-by-category.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0017`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_perf_logging`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
