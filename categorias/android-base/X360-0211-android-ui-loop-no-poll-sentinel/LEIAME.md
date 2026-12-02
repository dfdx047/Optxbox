# X360-0211 — the UI thread no longer spins in SDL_WaitEvent on Android

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0211-android-ui-loop-no-poll-sentinel.patch](./X360-0211-android-ui-loop-no-poll-sentinel.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0196: the UI thread no longer spins in SDL_WaitEvent on Android


> Dragon Burst 0196: the UI thread no longer spins in SDL_WaitEvent on Android
> 
> On Android SDL_WaitEvent pumps the events with a poll sentinel each pass, and adding the sentinel wakes the Android
> event wait (Android_SendLifecycleEvent WAKE), so the wait never blocked: the UI thread (SDLThread) used a whole core
> with the Renut, SDL_UpdateJoysticks and clock_gettime on a loop (simpleperf, RG Cube and Odin 3, 2026-10-29). The
> loop turns the sentinel off with SDL_HINT_POLL_SENTINEL (public SDL API; SDL itself is not changed). Nothing here
> uses SDL_PollEvent's end-of-cycle stop.

**Arquivos alterados (1):** `src/ui/windowed_app_context_sdl.cpp`

## Onde funcionou

Aparelhos: AYN Odin 3, Anbernic RG Cube (Mali-G57)

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/0196-android-ui-loop-no-poll-sentinel.patch` (nº original `0196`, commit `c7a1643`, 2026-10-29)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/ui/windowed_app_context_sdl.cpp:87; erro: src/ui/windowed_app_context_sdl.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0211-android-ui-loop-no-poll-sentinel/X360-0211-android-ui-loop-no-poll-sentinel.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
