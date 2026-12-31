# X360-0147 — Xp block the timer queue thread instead of spinning o

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0147-xp-block-the-timer-queue-thread-instead-of-spinn.patch](./X360-0147-xp-block-the-timer-queue-thread-instead-of-spinn.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Android: the spin wait yields without end between timers, and every wait
- re-read the CPU count from sysfs - ~13% of a core on a POCO F7 (XenDroid
- Plus). Block on a condition variable until the next due time or a newly
- queued timer instead (futex wakeups are well under the timers' millisecond
- granularity). A compile-time choice: the queue is a static object, made

**Arquivos alterados (3):** `src/core/timer_queue.cpp`, `thirdparty/disruptorplus/include/disruptorplus/blocking_wait_strategy.hpp`, `thirdparty/disruptorplus/include/disruptorplus/spin_wait.hpp`

## Onde funcionou

Aparelhos: POCO F7

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0147-xp-block-the-timer-queue-thread-instead-of-spinning-o.patch` (nº original `0147`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0147-xp-block-the-timer-queue-thread-instead-of-spinning-o.patch` (nº original `0147`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0147-xp-block-the-timer-queue-thread-instead-of-spinning-o.patch` (nº original `0147`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0147-xp-block-the-timer-queue-thread-instead-of-spinn/X360-0147-xp-block-the-timer-queue-thread-instead-of-spinn.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0147-xp-block-the-timer-queue-thread-instead-of-spinn/X360-0147-xp-block-the-timer-queue-thread-instead-of-spinn.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
