# X360-0189 — Zandatsu (12/11, POCO X6 Pro): sinais sem futex quando ninguem dorme no evento/semaforo, e espera...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0189-wait-spin-and-skip-idle-wakes.patch](./X360-0189-wait-spin-and-skip-idle-wakes.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (12/11, POCO X6 Pro): sinais sem futex quando ninguem dorme no evento/semaforo, e espera com spin opcional


> Zandatsu (12/11, POCO X6 Pro): sinais sem futex quando ninguem dorme no evento/semaforo, e espera com spin opcional
> (swordman_wait_spin_us, 0 por defeito: 30 us gastaram +46% de CPU e +0,4 W sem ganho de fps). O MGR reparte o
> frame em fork/join (um semaforo por worker para comecar e outro para acabar, muitas vezes por frame).

**CVars definidas:** `swordman_wait_spin_us`

**Arquivos alterados (1):** `src/core/threading_posix.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6) *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L232)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L232)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0189-wait-spin-and-skip-idle-wakes.patch` (nº original `0189`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0189-wait-spin-and-skip-idle-wakes.patch` (nº original `0189`, commit `7ec55bf`, 2026-11-12)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0004, X360-0007, X360-0012, X360-0055, X360-0058 (+2)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/core/threading_posix.cpp:287; erro: src/core/threading_posix.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0004` (`bionic-no-robust-mutex`), `X360-0007` (`waitmultiple-no-polling`), `X360-0012` (`alloc-and-multiwait-fast-paths`), `X360-0055` (`pulse-event-registered-waits`), `X360-0058` (`auto-reset-event-handoff`), `X360-0104` (`thread-name-race`), `X360-0188` (`semaphore-wake-only-needed`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0189-wait-spin-and-skip-idle-wakes/X360-0189-wait-spin-and-skip-idle-wakes.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0189-wait-spin-and-skip-idle-wakes/X360-0189-wait-spin-and-skip-idle-wakes.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0189`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_wait_spin_us`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
