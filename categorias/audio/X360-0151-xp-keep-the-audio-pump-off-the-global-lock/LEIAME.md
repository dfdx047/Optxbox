# X360-0151 — Xp keep the audio pump off the global lock

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0151-xp-keep-the-audio-pump-off-the-global-lock.patch](./X360-0151-xp-keep-the-audio-pump-off-the-global-lock.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Guards clients_. The global lock is never taken while holding it, so the
- global lock's holders can't delay the pump.
- Outside clients_mutex_, as the heap takes the global lock.
- Outside clients_mutex_, as the heap takes the global lock.

**Arquivos alterados (2):** `include/rex/audio/audio_system.h`, `src/audio/audio_system.cpp`

## Onde funcionou

não documentado

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0151-xp-keep-the-audio-pump-off-the-global-lock.patch` (nº original `0151`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0151-xp-keep-the-audio-pump-off-the-global-lock.patch` (nº original `0151`, commit `9234274`, 2026-10-21)
- **Dragon-Burst**: `patches/0151-xp-keep-the-audio-pump-off-the-global-lock.patch` (nº original `0151`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0151-xp-keep-the-audio-pump-off-the-global-lock/X360-0151-xp-keep-the-audio-pump-off-the-global-lock.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0151-xp-keep-the-audio-pump-off-the-global-lock/X360-0151-xp-keep-the-audio-pump-off-the-global-lock.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`validado`

## Riscos

Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
