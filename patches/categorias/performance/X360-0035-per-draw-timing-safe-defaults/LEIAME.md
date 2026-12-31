# X360-0035 — Per draw timing safe defaults

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0035-per-draw-timing-safe-defaults.patch](./X360-0035-per-draw-timing-safe-defaults.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_rt_elide_restores`: DBZ3-Android: com dbz3_rt_direct, ignora os restauros de ecra inteiro e os resolves que so serviam para eles
- `dbz3_hoist_uploads`: DBZ3-Android (de RB2-Android): grava os uploads da memoria partilhada antes do passe atual quando ele nao leu essas paginas, em vez de terminar o passe (num tiler cada passe novo recarrega e reescreve o ecra)

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: tempo de GPU por draw durante uma captura (patch 0034).
- DBZ3-Android: tempo de GPU por draw durante uma captura de frames (patch 0034). Cada draw
- passa a ter o seu proprio passe de render (o frame capturado fica lento, de proposito) e um
- timestamp antes dele; o intervalo ate ao timestamp seguinte e o custo desse draw, com a
- carga/escrita do passe incluida (igual para todos, por isso a comparacao vale). O resumo

**Arquivos alterados (5):** `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/dbz3_capture.h`, `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/shared_memory.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: ARM Mali *(evidência: Dragon-Burst/docs/ESTADO.md#L376, DragonFury/docs/ESTADO.md#L582, DragonFury/docs/ESTADO.md#L601)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/ESTADO.md#L376, DragonFury/docs/ESTADO.md#L582, DragonFury/docs/ESTADO.md#L601)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0034-per-draw-timing-safe-defaults.patch` (nº original `0034`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0034-per-draw-timing-safe-defaults.patch` (nº original `0034`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0034-per-draw-timing-safe-defaults.patch` (nº original `0034`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0034-per-draw-timing-safe-defaults.patch` (nº original `0034`, commit `673e326`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0034-per-draw-timing-safe-defaults.patch (11783 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0034, X360-0028, X360-0029, X360-0030, X360-0031 (+9)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/command_processor.h:210; erro: include/rex/graphics/vulkan/command_processor.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0028` (`frame-capture`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0031` (`rt-direct-transfer-log`), `X360-0033` (`rt-direct-elide-restores`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`) (+4 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0035-per-draw-timing-safe-defaults/X360-0035-per-draw-timing-safe-defaults.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0035-per-draw-timing-safe-defaults/X360-0035-per-draw-timing-safe-defaults.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0034`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_elide_restores`, `dbz3_hoist_uploads`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
