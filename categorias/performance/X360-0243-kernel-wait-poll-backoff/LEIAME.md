# X360-0243 — Kernel wait poll backoff

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0243-kernel-wait-poll-backoff.patch](./X360-0243-kernel-wait-poll-backoff.patch)

## O que corrige

**CVars definidas:** `kernel_wait_poll_backoff_us`

**Notas técnicas presentes no código do patch:**
- Called where a wait has just timed out. The original behaviour is a plain yield. With the cvar
- set, a thread whose waits keep timing out back to back (gaps under 2 ms, so it is not a thread
- doing real timed waits) sleeps briefly: the guest still gets its TIMEOUT result, just not as
- fast as the CPU can produce it.

**Arquivos alterados (1):** `src/system/xobject.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0005-kernel-wait-poll-backoff.patch` (nº original `0005`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0243-kernel-wait-poll-backoff/X360-0243-kernel-wait-poll-backoff.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0243-kernel-wait-poll-backoff/X360-0243-kernel-wait-poll-backoff.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `kernel_wait_poll_backoff_us`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
