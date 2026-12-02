# X360-0150 — Xp neon xma frame conversion and 5 1 to stereo fold o

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0150-xp-neon-xma-frame-conversion-and-5-1-to-stereo-f.patch](./X360-0150-xp-neon-xma-frame-conversion-and-5-1-to-stereo-f.patch)

## O que corrige

**CVars definidas:** `audio_neon_conversion`

**Notas técnicas presentes no código do patch:**
- audio_neon_conversion: 4 samples at a time, the same operations as the
- scalar loop below (byte swap in the integer domain, so NaN patterns
- survive; std::clamp semantics, NaN kept), the scalar loop doing the tail.
- Center and LFE land on both sides.
- audio_neon_conversion: 4 or 8 samples at a time, bit-exact with the scalar

**Arquivos alterados (3):** `include/rex/audio/conversion.h`, `include/rex/audio/flags.h`, `src/audio/xma_context.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0150-xp-neon-xma-frame-conversion-and-5-1-to-stereo-fold-o.patch` (nº original `0150`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0150-xp-neon-xma-frame-conversion-and-5-1-to-stereo-fold-o.patch` (nº original `0150`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0150-xp-neon-xma-frame-conversion-and-5-1-to-stereo-fold-o.patch` (nº original `0150`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0150-xp-neon-xma-frame-conversion-and-5-1-to-stereo-f/X360-0150-xp-neon-xma-frame-conversion-and-5-1-to-stereo-f.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0150-xp-neon-xma-frame-conversion-and-5-1-to-stereo-f/X360-0150-xp-neon-xma-frame-conversion-and-5-1-to-stereo-f.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `audio_neon_conversion`. Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`validado`

## Riscos

Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
