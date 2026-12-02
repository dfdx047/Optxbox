# X360-0024 — Frameskip 30fps

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0024-frameskip-30fps.patch](./X360-0024-frameskip-30fps.patch)

## O que corrige

**CVars definidas:** `dbz3_frameskip`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: "30 FPS" de verdade (dbz3_frameskip). O jogo continua a correr a
- 60 (a logica segue o vblank do guest), mas so 1 em cada (N+1) frames e desenhado:
- nos outros, os comandos de estado sao processados e os draws, resolves e queries
- de oclusao sao ignorados, e nao ha apresentacao. Corta o trabalho da GPU a metade
- com N=1 sem deixar o jogo em camara lenta em GPUs fracas.

**Arquivos alterados (2):** `src/graphics/vulkan/command_processor.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: ProjectSwordMan/docs/MI_A3_2026-11-07.md#L46, DragonFury/docs/ESTADO.md#L456, DragonFury/docs/ESTADO.md#L771)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/MI_A3_2026-11-07.md#L46, DragonFury/docs/ESTADO.md#L456, DragonFury/docs/ESTADO.md#L771)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0023-frameskip-30fps.patch` (nº original `0023`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0023-frameskip-30fps.patch` (nº original `0023`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0023-frameskip-30fps.patch` (nº original `0023`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0023-frameskip-30fps.patch` (nº original `0023`, commit `330e7e7`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0023-frameskip-30fps.patch (4292 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+4)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:2610; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0024-frameskip-30fps/X360-0024-frameskip-30fps.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0024-frameskip-30fps/X360-0024-frameskip-30fps.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0023`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_frameskip`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
