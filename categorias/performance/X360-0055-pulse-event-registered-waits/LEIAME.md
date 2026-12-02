# X360-0055 — Pulse event registered waits

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0055-pulse-event-registered-waits.patch](./X360-0055-pulse-event-registered-waits.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst (0054): espera "registada". Um PulseEvent so acorda quem ja esta a
- espera; no Windows o SignalObjectAndWait solta o mutex e comeca a esperar num so
- passo, por isso um pulso nunca cai no meio. Aqui o SignalAndWait regista-se no
- objeto da espera ANTES de sinalizar o outro (BeginWait), e o pulso acorda todos
- os registados (ver PosixCondition<Event>::Pulse). Sem isto o Burst Limit encrava

**Arquivos alterados (1):** `src/core/threading_posix.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L183)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0054-pulse-event-registered-waits.patch` (nº original `0054`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0054-pulse-event-registered-waits.patch` (nº original `0054`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0054-pulse-event-registered-waits.patch` (nº original `0054`, commit `fa1810e`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0004, X360-0007, X360-0012`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/core/threading_posix.cpp:312; erro: src/core/threading_posix.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0004` (`bionic-no-robust-mutex`), `X360-0007` (`waitmultiple-no-polling`), `X360-0012` (`alloc-and-multiwait-fast-paths`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0055-pulse-event-registered-waits/X360-0055-pulse-event-registered-waits.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0055-pulse-event-registered-waits/X360-0055-pulse-event-registered-waits.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0054`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
