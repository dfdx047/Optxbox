# X360-0181 — Project SwordMan: o som que some (issues #3, #5, #8, #9, #11). Uma linha de audio por segundo (er...

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0181-audio-watchdog-1s-stats.patch](./X360-0181-audio-watchdog-1s-stats.patch)

## O que corrige

**Resumo documentado no patch:** Project SwordMan: o som que some (issues #3, #5, #8, #9, #11). Uma linha de audio por segundo (era a cada 5 s, so com


> Project SwordMan: o som que some (issues #3, #5, #8, #9, #11). Uma linha de audio por segundo (era a cada 5 s, so com
> algo anormal): por cliente XAudio, callbacks do SDL ao stream de saida, frames tocados/entregues, underruns, fila;
> vozes XMA ativas (escreveram som no segundo), novas, alocadas de 320, falhas, erros; erros do stream, eventos de
> dispositivo de audio e as idas ao segundo plano (SDL_AddEventWatch). Watchdog: com o app em primeiro plano, 500 ms sem
> callbacks do SDL num stream = o stream e reaberto (no maximo a cada 2 s), com uma linha no log.
> audio_test_stall_s = N pausa uma vez o stream do cliente 0 (teste do watchdog). Contadores do que o jogo pede
> ao XMA (contextos criados,...

**CVars definidas:** `audio_dump_s`, `audio_test_stall_s`

**Arquivos alterados (6):** `include/rex/audio/audio_stats.h`, `include/rex/audio/sdl/sdl_audio_driver.h`, `src/audio/sdl/sdl_audio_driver.cpp`, `src/audio/xma_context.cpp`, `src/audio/xma_decoder.cpp`, `src/kernel/xboxkrnl/xboxkrnl_audio_xma.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650), AYN Odin 3; GPUs: Adreno 830; Drivers: Turnip MrPurple T19 *(evidência: ProjectSwordMan/docs/DAY_2026-10-26.md#L217, ProjectSwordMan/docs/DAY_2026-10-26.md#L238, ProjectSwordMan/docs/DAY_2026-10-26.md#L240)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/DAY_2026-10-26.md#L217, ProjectSwordMan/docs/DAY_2026-10-26.md#L238, ProjectSwordMan/docs/DAY_2026-10-26.md#L240)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0181-audio-watchdog-1s-stats.patch` (nº original `0181`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0181-audio-watchdog-1s-stats.patch` (nº original `0181`, commit `a9c33af`, 2026-10-26)
- **Dragon-Burst**: `patches/0181-audio-watchdog-1s-stats.patch` (nº original `0181`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0180, X360-0006, X360-0150, X360-0014, X360-0149`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/audio/audio_stats.h: Arquivo ou diretório inexistente; erro: falha no patch: include/rex/audio/sdl/sdl_audio_driver.h:40`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0180` (`audio-stats-in-log`), `X360-0006` (`android-stereo-audio`), `X360-0150` (`xp-neon-xma-frame-conversion-and-5-1-to-stereo-fold-o`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0149` (`xp-visit-only-the-enabled-xma-contexts-in-the-decoder`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0181-audio-watchdog-1s-stats/X360-0181-audio-watchdog-1s-stats.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0181-audio-watchdog-1s-stats/X360-0181-audio-watchdog-1s-stats.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0181`).

## Como verificar

Verificar a presença e o efeito das CVars: `audio_dump_s`, `audio_test_stall_s`. Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`validado`

## Riscos

Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
