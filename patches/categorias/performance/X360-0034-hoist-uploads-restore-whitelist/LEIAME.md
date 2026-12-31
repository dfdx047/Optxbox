# X360-0034 — Hoist uploads restore whitelist

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0034-hoist-uploads-restore-whitelist.patch](./X360-0034-hoist-uploads-restore-whitelist.patch)

## O que corrige

**CVars definidas:** `dbz3_rt_restore_shaders`, `dbz3_hoist_uploads`

**Notas técnicas presentes no código do patch:**
- Pares que falharam -> frame ate ao qual ficam proibidos (os especiais leem a copia a
- serio durante uns segundos; depois volta a aprender).
- DBZ3-Android (de RB2-Android): intervalos pedidos (ja residentes) que o draw vai ler.
- DBZ3-Android: o local da chamada fica registado (estatistica de fins de passe, com
- dbz3_perf_logging), porque num tiler cada fim de passe custa uma carga/escrita do ecra.

**Arquivos alterados (9):** `include/rex/graphics/pipeline/render_target/cache.h`, `include/rex/graphics/shared_memory.h`, `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/deferred_command_buffer.h`, `include/rex/graphics/vulkan/shared_memory.h`, `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/shared_memory.cpp`, `src/graphics/vulkan/command_processor.cpp` (+1 arquivos)

## Onde funcionou

GPUs: ARM Mali *(evidência: DragonFury/docs/ESTADO.md#L597, DragonFury/docs/ESTADO.md#L598, DragonFury/docs/ESTADO.md#L601)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: DragonFury/docs/ESTADO.md#L597, DragonFury/docs/ESTADO.md#L598, DragonFury/docs/ESTADO.md#L601)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0033-hoist-uploads-restore-whitelist.patch` (nº original `0033`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0033-hoist-uploads-restore-whitelist.patch` (nº original `0033`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0033-hoist-uploads-restore-whitelist.patch` (nº original `0033`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0033-hoist-uploads-restore-whitelist.patch` (nº original `0033`, commit `956d4bf`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0033-hoist-uploads-restore-whitelist.patch (26931 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029, X360-0030, X360-0033, X360-0018, X360-0031 (+8)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/render_target/cache.h:333; erro: include/rex/graphics/pipeline/render_target/cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0033` (`rt-direct-elide-restores`), `X360-0018` (`gpu-profile-by-category`), `X360-0031` (`rt-direct-transfer-log`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0019` (`gpu-profile-resolve-texture-counts`) (+3 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0034-hoist-uploads-restore-whitelist/X360-0034-hoist-uploads-restore-whitelist.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0034-hoist-uploads-restore-whitelist/X360-0034-hoist-uploads-restore-whitelist.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0033`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_restore_shaders`, `dbz3_hoist_uploads`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
