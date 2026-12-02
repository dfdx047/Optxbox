# X360-0149 — Xp visit only the enabled xma contexts in the decoder

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0149-xp-visit-only-the-enabled-xma-contexts-in-the-de.patch](./X360-0149-xp-visit-only-the-enabled-xma-contexts-in-the-de.patch)

## O que corrige

**CVars definidas:** `xma_worker_enabled_contexts_only`

**Notas técnicas presentes no código do patch:**
- Only set here: the decoder worker clears the bit itself once it sees the
- context disabled (re-checking, so an enable racing the clear is never
- The XmaDecoder's mask of the contexts to visit - the enabled ones
- (xma_worker_enabled_contexts_only).
- The enabled contexts, for the worker to visit

**Arquivos alterados (3):** `include/rex/audio/xma/context.h`, `include/rex/audio/xma/decoder.h`, `src/audio/xma_decoder.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0149-xp-visit-only-the-enabled-xma-contexts-in-the-decoder.patch` (nº original `0149`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0149-xp-visit-only-the-enabled-xma-contexts-in-the-decoder.patch` (nº original `0149`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0149-xp-visit-only-the-enabled-xma-contexts-in-the-decoder.patch` (nº original `0149`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0149-xp-visit-only-the-enabled-xma-contexts-in-the-de/X360-0149-xp-visit-only-the-enabled-xma-contexts-in-the-de.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0149-xp-visit-only-the-enabled-xma-contexts-in-the-de/X360-0149-xp-visit-only-the-enabled-xma-contexts-in-the-de.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `xma_worker_enabled_contexts_only`. Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`validado`

## Riscos

Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
