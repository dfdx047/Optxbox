# X360-0205 — the online transport's timer waits instead of polling every 1 ms

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0205-transport-timer-wait.patch](./X360-0205-transport-timer-wait.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0190: the online transport's timer waits instead of polling every 1 ms


> Dragon Burst 0190: the online transport's timer waits instead of polling every 1 ms
> 
> On POSIX Transport::TimerLoop slept 1 ms at a time even with no job queued: about 1000 wake-ups a second for the
> whole session, offline too and with the app in the background. It now waits on a condition variable until the next
> job is due or a new one is queued (SendWire and SendWireDeferred notify it). Windows is unchanged.

**Arquivos alterados (2):** `src/system/net/peer_transport.cpp`, `src/system/net/peer_transport.h`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/0190-transport-timer-wait.patch` (nº original `0190`, commit `cfdffa4`, 2026-10-29)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0205-transport-timer-wait/X360-0205-transport-timer-wait.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0205-transport-timer-wait/X360-0205-transport-timer-wait.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
