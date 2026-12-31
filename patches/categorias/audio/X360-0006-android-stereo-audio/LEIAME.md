# X360-0006 — Android stereo audio

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0006-android-stereo-audio.patch](./X360-0006-android-stereo-audio.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: no Android o dispositivo anuncia 6 canais, mas os altifalantes
- do telemovel so tocam L/R e o canal central (onde estao as vozes do jogo)
- perdia-se. Usamos sempre a mistura estereo do runtime, que poe o central e
- o LFE nos dois lados.

**Arquivos alterados (1):** `src/audio/sdl/sdl_audio_driver.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DarkSoulsAndroid**: `patches/0005-android-stereo-audio.patch` (nº original `0005`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0005-android-stereo-audio.patch` (nº original `0005`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0005-android-stereo-audio.patch` (nº original `0005`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0005-android-stereo-audio.patch` (nº original `0005`, commit `7626165`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0005-android-stereo-audio.patch (723 B): diff diferente (-2 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0006-android-stereo-audio/X360-0006-android-stereo-audio.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0006-android-stereo-audio/X360-0006-android-stereo-audio.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`validado`

## Riscos

Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
