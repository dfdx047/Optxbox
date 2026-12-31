# X360-0144 — Xp skip already watched 64 page blocks when enabling 

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0144-xp-skip-already-watched-64-page-blocks-when-enab.patch](./X360-0144-xp-skip-already-watched-64-page-blocks-when-enab.patch)

## O que corrige

**CVars definidas:** `memory_watch_skip_watched_blocks`

**Notas técnicas presentes no código do patch:**
- memory_watch_skip_watched_blocks: a whole block of 64 pages already
- watched needs nothing per page (the GPU re-enables the callbacks of the
- ranges it uses after every resolve and upload, most are still watched) -
- close the pending protection run and skip it, as the per-page path would.

**Arquivos alterados (1):** `src/system/xmemory.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0144-xp-skip-already-watched-64-page-blocks-when-enabling-.patch` (nº original `0144`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0144-xp-skip-already-watched-64-page-blocks-when-enabling-.patch` (nº original `0144`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0144-xp-skip-already-watched-64-page-blocks-when-enabling-.patch` (nº original `0144`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0144-xp-skip-already-watched-64-page-blocks-when-enab/X360-0144-xp-skip-already-watched-64-page-blocks-when-enab.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0144-xp-skip-already-watched-64-page-blocks-when-enab/X360-0144-xp-skip-already-watched-64-page-blocks-when-enab.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `memory_watch_skip_watched_blocks`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
