# X360-0273 — Audio force stereo dump speaker config

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0273-audio-force-stereo-dump-speaker-config.patch](./X360-0273-audio-force-stereo-dump-speaker-config.patch)

## O que corrige

**CVars definidas:** `audio_force_stereo`, `audio_dump_path`, `audio_speaker_config`

**Notas técnicas presentes no código do patch:**
- One file per driver (= per guest render client): <path>.<n>

**Arquivos alterados (3):** `src/audio/sdl/sdl_audio_driver.cpp`, `src/kernel/xboxkrnl/xboxkrnl_audio.cpp`, `src/kernel/xboxkrnl/xboxkrnl_xconfig.cpp`

## Onde funcionou

Aparelhos: AYN Thor (SD8 Gen 2 / Adreno 740) *(evidência: DragonBlast/PROGRESS.md#L71, DragonBlast/PROGRESS.md#L72, DragonBlast/PROGRESS.md#L79)*

## Jogos

Dragon Ball: Raging Blast 2 *(refs: DragonBlast/PROGRESS.md#L71, DragonBlast/PROGRESS.md#L72, DragonBlast/PROGRESS.md#L79)*

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0035-audio-force-stereo-dump-speaker-config.patch` (nº original `0035`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0273-audio-force-stereo-dump-speaker-config/X360-0273-audio-force-stereo-dump-speaker-config.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0273-audio-force-stereo-dump-speaker-config/X360-0273-audio-force-stereo-dump-speaker-config.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `audio_force_stereo`, `audio_dump_path`, `audio_speaker_config`. Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`validado`

## Riscos

Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
