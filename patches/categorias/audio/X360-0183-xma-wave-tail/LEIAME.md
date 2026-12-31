# X360-0183 — XMA waves came out one frame short; Wwise voices never ended

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0183-xma-wave-tail.patch](./X360-0183-xma-wave-tail.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan 0183: XMA waves came out one frame short; Wwise voices never ended


> SwordMan 0183: XMA waves came out one frame short; Wwise voices never ended
> 
> The start-padding realignment (upstream f24299f) holds each decoded frame's tail until the next frame is decoded.
> The last frame of a wave stayed in the carry, so every wave produced 512 samples less than its SamplesEncoded.
> Wwise (CAkSrcXMA::GetBuffer, 0x825B0C60 in MGR) only ends an XMA voice when it has read the wave's full length:
> the voice sat at "no data ready" forever, kept its XMA context and kept being kicked. Once ~165 contexts were held,
> new sound effects no longer got a voice (enemy sounds, hits in fast combos). Flush the carry as the final frame
> (tail + silent head) when the input runs dry. Counter "...

**Arquivos alterados (4):** `include/rex/audio/audio_stats.h`, `include/rex/audio/xma/context.h`, `src/audio/sdl/sdl_audio_driver.cpp`, `src/audio/xma_context.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0183-xma-wave-tail.patch` (nº original `0183`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0183-xma-wave-tail.patch` (nº original `0183`, commit `fdea791`, 2026-10-27)
- **Dragon-Burst**: `patches/0183-xma-wave-tail.patch` (nº original `0183`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0180, X360-0181, X360-0182, X360-0149, X360-0006 (+1)`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/audio/audio_stats.h: Arquivo ou diretório inexistente; erro: falha no patch: src/audio/sdl/sdl_audio_driver.cpp:532`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0180` (`audio-stats-in-log`), `X360-0181` (`audio-watchdog-1s-stats`), `X360-0182` (`audio-trace`), `X360-0149` (`xp-visit-only-the-enabled-xma-contexts-in-the-decoder`), `X360-0006` (`android-stereo-audio`), `X360-0150` (`xp-neon-xma-frame-conversion-and-5-1-to-stereo-fold-o`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0183-xma-wave-tail/X360-0183-xma-wave-tail.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0183-xma-wave-tail/X360-0183-xma-wave-tail.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0183`).

## Como verificar

Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`validado`

## Riscos

Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
