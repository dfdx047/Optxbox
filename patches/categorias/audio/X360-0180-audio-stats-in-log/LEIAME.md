# X360-0180 — Project SwordMan: contadores do audio no log (issues #3 e #5, o som some em lutas). Por cliente X...

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0180-audio-stats-in-log.patch](./X360-0180-audio-stats-in-log.patch)

## O que corrige

**Resumo documentado no patch:** Project SwordMan: contadores do audio no log (issues #3 e #5, o som some em lutas). Por cliente XAudio (o MGR usa


> Project SwordMan: contadores do audio no log (issues #3 e #5, o som some em lutas). Por cliente XAudio (o MGR usa
> dois): frames entregues, tocados, underruns, callbacks do jogo e o mais lento; dos contextos XMA, erros e quantos
> tinham trabalho. Registo e remocao de cliente em INFO. Uma linha a cada 5 s com algo anormal, senao a cada 60 s.

**CVars / opções adicionadas pelo patch:**
- `audio_mute`: Mute audio output

**Arquivos alterados (8):** `include/rex/audio/sdl/sdl_audio_driver.h`, `src/filesystem/devices/disc_image_file.cpp`, `src/audio/audio_system.cpp`, `src/audio/sdl/sdl_audio_driver.cpp`, `src/audio/sdl/sdl_audio_system.cpp`, `src/audio/xma_context.cpp`, `src/audio/xma_decoder.cpp`, `include/rex/audio/audio_stats.h`

## Onde funcionou

Drivers: Mesa Turnip *(evidência: ProjectSwordMan/docs/DAY_2026-10-26.md#L193)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/DAY_2026-10-26.md#L193)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0180-audio-stats-in-log.patch` (nº original `0180`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0180-audio-stats-in-log.patch` (nº original `0180`, commit `ca71d60`, 2026-10-26)
- **Dragon-Burst**: `patches/0180-audio-stats-in-log.patch` (nº original `0180`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0151, X360-0006, X360-0150, X360-0014, X360-0149`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/audio/audio_system.cpp:255; erro: src/audio/audio_system.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0151` (`xp-keep-the-audio-pump-off-the-global-lock`), `X360-0006` (`android-stereo-audio`), `X360-0150` (`xp-neon-xma-frame-conversion-and-5-1-to-stereo-fold-o`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0149` (`xp-visit-only-the-enabled-xma-contexts-in-the-decoder`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0180-audio-stats-in-log/X360-0180-audio-stats-in-log.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0180-audio-stats-in-log/X360-0180-audio-stats-in-log.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0180`).

## Como verificar

Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`validado`

## Riscos

Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
