# X360-0058 — Auto reset event handoff

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0058-auto-reset-event-handoff.patch](./X360-0058-auto-reset-event-handoff.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst (0057): e cada espera registada entra numa fila (FIFO). Num evento
- automatico, Set/Pulse com alguem na fila ENTREGA o sinal ao primeiro da fila,
- como o KeSetEvent do NT: quem chega depois (ex. a propria thread que sinalizou e
- logo volta a esperar no mesmo evento) ja nao o pode "roubar". O Burst Limit usa
- um so evento para as duas direcoes do aperto de mao thread principal <-> worker e

**Arquivos alterados (1):** `src/core/threading_posix.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L190)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0057-auto-reset-event-handoff.patch` (nº original `0057`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0057-auto-reset-event-handoff.patch` (nº original `0057`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0057-auto-reset-event-handoff.patch` (nº original `0057`, commit `cd601a6`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0004, X360-0007, X360-0012, X360-0055`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/core/threading_posix.cpp:318; erro: src/core/threading_posix.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0004` (`bionic-no-robust-mutex`), `X360-0007` (`waitmultiple-no-polling`), `X360-0012` (`alloc-and-multiwait-fast-paths`), `X360-0055` (`pulse-event-registered-waits`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0058-auto-reset-event-handoff/X360-0058-auto-reset-event-handoff.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0058-auto-reset-event-handoff/X360-0058-auto-reset-event-handoff.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0057`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
