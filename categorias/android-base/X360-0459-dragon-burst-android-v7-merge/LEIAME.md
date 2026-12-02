# X360-0459 — Android: build the Burst Limit Recompiled v7.3 sources

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0459-dragon-burst-android-v7-merge.patch](./X360-0459-dragon-burst-android-v7-merge.patch)

## O que corrige

**Resumo documentado no patch:** Android: build the Burst Limit Recompiled v7.3 sources


> Android: build the Burst Limit Recompiled v7.3 sources
> 
> Guards Windows-only and PC-only code (keyboard glyphs, lobby early connect,
> latency probe, Xbox LIVE sign-in, waitable timers) and gives the frame timer a
> POSIX clock and sleep, keeping v7.3's GPU-wait sleep.

**Arquivos alterados (5):** `src/burstlimit_buttons.cpp`, `src/burstlimit_launcher.cpp`, `src/burstlimit_online.cpp`, `src/burstlimit_patches.cpp`, `src/burstlimit_signin.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/game/0005-android-v7-merge.patch` (nº original `0005`, commit `95b620d`, 2026-10-27)

## Base

- **Camada alvo:** Código do port Android do jogo em `Dragon-Burst`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/burstlimit_buttons.cpp: Arquivo ou diretório inexistente; erro: src/burstlimit_launcher.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0459-dragon-burst-android-v7-merge/X360-0459-dragon-burst-android-v7-merge.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0459-dragon-burst-android-v7-merge/X360-0459-dragon-burst-android-v7-merge.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
