# X360-0188 — Zandatsu (12/11, POCO X6 Pro): o semaforo acorda so quantos o contador deixa entrar (notify_one x...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0188-semaphore-wake-only-needed.patch](./X360-0188-semaphore-wake-only-needed.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (12/11, POCO X6 Pro): o semaforo acorda so quantos o contador deixa entrar (notify_one x n), e consumir


> Zandatsu (12/11, POCO X6 Pro): o semaforo acorda so quantos o contador deixa entrar (notify_one x n), e consumir
> uma unidade nao acorda ninguem. Com notify_all os 5 workers de jobs do MGR acordavam a cada job: ~23% da CPU do
> jogo em futex.

**Arquivos alterados (1):** `src/core/threading_posix.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6)

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0188-semaphore-wake-only-needed.patch` (nº original `0188`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0188-semaphore-wake-only-needed.patch` (nº original `0188`, commit `7ec55bf`, 2026-11-12)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0004, X360-0007, X360-0012, X360-0055, X360-0058 (+1)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/core/threading_posix.cpp:668; erro: src/core/threading_posix.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0004` (`bionic-no-robust-mutex`), `X360-0007` (`waitmultiple-no-polling`), `X360-0012` (`alloc-and-multiwait-fast-paths`), `X360-0055` (`pulse-event-registered-waits`), `X360-0058` (`auto-reset-event-handoff`), `X360-0104` (`thread-name-race`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0188-semaphore-wake-only-needed/X360-0188-semaphore-wake-only-needed.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0188-semaphore-wake-only-needed/X360-0188-semaphore-wake-only-needed.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0188`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
