# X360-0463 — Dragon Burst (2026-10-28): the velocity pass skipped when both the motion blur and the depth of f...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0463-dragon-burst-skip-velocity-without-blur.patch](./X360-0463-dragon-burst-skip-velocity-without-blur.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst (2026-10-28): the velocity pass skipped when both the motion blur and the depth of field are off.


> Dragon Burst (2026-10-28): the velocity pass skipped when both the motion blur and the depth of field are off.
> 
> The per-pixel velocity pass (ucode 29D1F5CC913EBB07, the Renut's FE8B85F12835546D) feeds only the motion blur and
> the depth of field composite; with both off nothing reads it. Mali-G57, 720p fight: GPU 25.3 -> 24.7 ms.

**Arquivos alterados (1):** `src/burstlimit_patches.cpp`

## Onde funcionou

GPUs: Mali-G57

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/game/0007-skip-velocity-without-blur.patch` (nº original `0007`, commit `4864a2e`, 2026-10-28)

## Base

- **Camada alvo:** Código do port Android do jogo em `Dragon-Burst`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/burstlimit_patches.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0463-dragon-burst-skip-velocity-without-blur/X360-0463-dragon-burst-skip-velocity-without-blur.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0463-dragon-burst-skip-velocity-without-blur/X360-0463-dragon-burst-skip-velocity-without-blur.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
