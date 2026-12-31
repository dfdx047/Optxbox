# X360-0422 — perf(audio): open android output in stereo with 10 ms

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0422-shiftglue-audio-android-stereo-10ms-callbacks.patch](./X360-0422-shiftglue-audio-android-stereo-10ms-callbacks.patch)

## O que corrige

**Resumo documentado no patch:** perf(audio): open android output in stereo with 10 ms


> callbacks
> 
> Android reports 6 channels for a tablet's stereo speakers, so the device
> opened as a 6-channel AAudio stream, which the low latency path does not
> take: on a Snapdragon 8 Elite AudioFlinger put it about 130 ms behind
> the game. On Android the device now opens in stereo (SDL's channel hint;
> the driver already folds 5.1 to stereo) with 10 ms callbacks instead of
> SDL's 20, and runs on an MMAP playback thread.
> 
> Tests: Android fh1-race-start-wait passed; dumpsys media.audio_flinger
> shows the stream as stereo float on AudioMmapOut
>  src/audio/sdl/sdl_audio_driver.cpp | 17 +++++++++++++++--
>  1 file changed, 15 insertions(+), 2 deletions(-)

**Arquivos alterados (1):** `src/audio/sdl/sdl_audio_driver.cpp`

## Onde funcionou

GPUs: Snapdragon 8 Elite

## Jogos

Forza Horizon (Xbox 360)

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 73f0dfb443)` (sem numeração, commit `73f0dfb443`, Thu, 1 Oct 2026 20:57:34 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0422-shiftglue-audio-android-stereo-10ms-callbacks/X360-0422-shiftglue-audio-android-stereo-10ms-callbacks.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0422-shiftglue-audio-android-stereo-10ms-callbacks/X360-0422-shiftglue-audio-android-stereo-10ms-callbacks.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`validado`

## Riscos

Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
