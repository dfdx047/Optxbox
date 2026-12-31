# X360-0270 — Volatile compare outside global lock

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0270-volatile-compare-outside-global-lock.patch](./X360-0270-volatile-compare-outside-global-lock.patch)

## O que corrige

**CVars definidas:** `gpu_volatile_compare_unlocked`

**Notas técnicas presentes no código do patch:**
- Volatile pages: compared with their shadow copies BEFORE taking the global critical region.
- The shadows, the per-batch check epochs and page_volatile_ are only touched by the command
- processor thread (the write-watch callbacks never touch volatile pages), so only the valid
- bits need the lock; the memcmp under the lock kept the guest's kernel object calls (which
- take the same lock) waiting, and every unlock had to wake one of them.

**Arquivos alterados (1):** `src/graphics/shared_memory.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0032-volatile-compare-outside-global-lock.patch` (nº original `0032`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/shared_memory.cpp:25; erro: src/graphics/shared_memory.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0270-volatile-compare-outside-global-lock/X360-0270-volatile-compare-outside-global-lock.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_volatile_compare_unlocked`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
