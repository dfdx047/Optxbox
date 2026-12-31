# X360-0465 — Dragon Burst game 0008: the wait for the GPU stops while the app is in the background

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0465-dragon-burst-gpu-wait-background.patch](./X360-0465-dragon-burst-gpu-wait-background.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst game 0008: the wait for the GPU stops while the app is in the background


> Dragon Burst game 0008: the wait for the GPU stops while the app is in the background
> 
> sub_820B10E8 (every D3D wait for the GPU, in a loop) slept 250 us at a time; with the app off screen the GPU is
> stopped too (SDK 0189), so the render thread woke about 3000 times a second for nothing. It now waits in
> rex_background_wait until the app is back, and starts a new wait from there.

**Arquivos alterados (1):** `src/burstlimit_patches.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/game/0008-gpu-wait-background.patch` (nº original `0008`, commit `cfdffa4`, 2026-10-29)

## Base

- **Camada alvo:** Código do port Android do jogo em `Dragon-Burst`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/burstlimit_patches.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0465-dragon-burst-gpu-wait-background/X360-0465-dragon-burst-gpu-wait-background.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0465-dragon-burst-gpu-wait-background/X360-0465-dragon-burst-gpu-wait-background.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
