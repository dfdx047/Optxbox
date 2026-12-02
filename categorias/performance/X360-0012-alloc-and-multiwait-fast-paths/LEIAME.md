# X360-0012 — Alloc and multiwait fast paths

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0012-alloc-and-multiwait-fast-paths.patch](./X360-0012-alloc-and-multiwait-fast-paths.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (0011): sem ler /proc/self/maps. Cada commit do guest
- (MmAllocatePhysicalMemoryEx) percorria o ficheiro inteiro, com milhares
- de linhas, e isso era ~90% dos travoes de 200-400 ms nas transformacoes.
- O proprio mprotect falha com ENOMEM se parte do intervalo nao estiver
- mapeada, que e exatamente o que IsRangeFullyMapped verificava.

**Arquivos alterados (2):** `src/core/memory_posix.cpp`, `src/core/threading_posix.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DarkSoulsAndroid**: `patches/0011-alloc-and-multiwait-fast-paths.patch` (nº original `0011`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0011-alloc-and-multiwait-fast-paths.patch` (nº original `0011`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0011-alloc-and-multiwait-fast-paths.patch` (nº original `0011`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0011-alloc-and-multiwait-fast-paths.patch` (nº original `0011`, commit `9fcb2c3`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0011-alloc-and-multiwait-fast-paths.patch (3570 B): diff diferente (-4 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0002, X360-0004, X360-0007`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/core/threading_posix.cpp:292; erro: src/core/threading_posix.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0002` (`android-core`), `X360-0004` (`bionic-no-robust-mutex`), `X360-0007` (`waitmultiple-no-polling`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0012-alloc-and-multiwait-fast-paths/X360-0012-alloc-and-multiwait-fast-paths.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0012-alloc-and-multiwait-fast-paths/X360-0012-alloc-and-multiwait-fast-paths.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0011`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
