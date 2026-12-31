# X360-0007 — Waitmultiple no polling

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0007-waitmultiple-no-polling.patch](./X360-0007-waitmultiple-no-polling.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: WaitMultiple fazia polling (trylock em todos os handles,
- vetor novo e sleep de 1 ms em cada volta) e gastava ~50% de um nucleo na
- thread de audio. Agora qualquer sinal (Set/Release/fim de thread) avanca um
- contador global e acorda quem esta em WaitMultiple, que dorme de verdade
- entre verificacoes.

**Arquivos alterados (1):** `src/core/threading_posix.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: ProjectSwordMan/docs/RENUT_ANDROID.md#L63)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: ProjectSwordMan/docs/RENUT_ANDROID.md#L63)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0006-waitmultiple-no-polling.patch` (nº original `0006`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0006-waitmultiple-no-polling.patch` (nº original `0006`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0006-waitmultiple-no-polling.patch` (nº original `0006`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0006-waitmultiple-no-polling.patch` (nº original `0006`, commit `da57cfb`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0006-waitmultiple-no-polling.patch (4552 B): diff diferente (-1 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0004`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/core/threading_posix.cpp:335; erro: src/core/threading_posix.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0004` (`bionic-no-robust-mutex`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0007-waitmultiple-no-polling/X360-0007-waitmultiple-no-polling.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0007-waitmultiple-no-polling/X360-0007-waitmultiple-no-polling.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0006`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
