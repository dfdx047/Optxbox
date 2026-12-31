# X360-0008 — Mmio fault fast path

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0008-mmio-fault-fast-path.patch](./X360-0008-mmio-fault-fast-path.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: no Linux o QueryProtect le e analisa /proc/self/maps, que
- no Android tem milhares de linhas; fazia-se isso em cada falta de pagina
- vigiada (escritas do jogo em memoria que a GPU observa). Primeiro tenta-se
- o callback, que conhece as vigias; so se ele nao tratar a falta e que se
- faz a verificacao cara da corrida (outra thread levantou a vigia).

**Arquivos alterados (1):** `src/system/mmio_handler.cpp`

## Onde funcionou

GPUs: Adreno *(evidência: ProjectSwordMan/docs/RENUT_ANDROID.md#L70)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: ProjectSwordMan/docs/RENUT_ANDROID.md#L70)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0007-mmio-fault-fast-path.patch` (nº original `0007`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0007-mmio-fault-fast-path.patch` (nº original `0007`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0007-mmio-fault-fast-path.patch` (nº original `0007`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0007-mmio-fault-fast-path.patch` (nº original `0007`, commit `da57cfb`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0007-mmio-fault-fast-path.patch (1506 B): diff diferente (-2 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0008-mmio-fault-fast-path/X360-0008-mmio-fault-fast-path.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0008-mmio-fault-fast-path/X360-0008-mmio-fault-fast-path.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
