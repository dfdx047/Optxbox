# X360-0148 — Xp optionally sleep through long ntyieldexecution spi

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0148-xp-optionally-sleep-through-long-ntyieldexecutio.patch](./X360-0148-xp-optionally-sleep-through-long-ntyieldexecutio.patch)

## O que corrige

**CVars definidas:** `guest_yield_sleep_us`

**Notas técnicas presentes no código do patch:**
- guest_yield_sleep_us: a spin-wait is a long run of yields close together;
- a thread back from doing work between them starts a new run.
- The sleep is not a gap in the spin.

**Arquivos alterados (1):** `src/kernel/xboxkrnl/xboxkrnl_threading.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0148-xp-optionally-sleep-through-long-ntyieldexecution-spi.patch` (nº original `0148`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0148-xp-optionally-sleep-through-long-ntyieldexecution-spi.patch` (nº original `0148`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0148-xp-optionally-sleep-through-long-ntyieldexecution-spi.patch` (nº original `0148`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0148-xp-optionally-sleep-through-long-ntyieldexecutio/X360-0148-xp-optionally-sleep-through-long-ntyieldexecutio.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0148-xp-optionally-sleep-through-long-ntyieldexecutio/X360-0148-xp-optionally-sleep-through-long-ntyieldexecutio.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `guest_yield_sleep_us`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
