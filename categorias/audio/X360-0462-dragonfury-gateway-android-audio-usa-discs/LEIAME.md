# X360-0462 — Dragon Fury (2026-11-02): Gateway on Android: PS2 voices, ADX, music and effects through AAudio (...

- **Categoria:** `audio` (Áudio (AAudio, SDL stereo, XMA, underruns))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0462-dragonfury-gateway-android-audio-usa-discs.patch](./X360-0462-dragonfury-gateway-android-audio-usa-discs.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Fury (2026-11-02): Gateway on Android: PS2 voices, ADX, music and effects through AAudio (the PC uses winmm only);


> Dragon Fury (2026-11-02): Gateway on Android: PS2 voices, ADX, music and effects through AAudio (the PC uses winmm only);
> USA discs of Budokai 1 and 2: DATA_US.AFS and ADX_US.AFS as fallbacks for the European names.

**Arquivos alterados (1):** `src/pasarela_b1.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/game/0006-gateway-android-audio-usa-discs.patch` (nº original `0006`, commit `cc89f81`, 2026-11-03)

## Base

- **Camada alvo:** Código do port Android do jogo em `DragonFury`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/pasarela_b1.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0462-dragonfury-gateway-android-audio-usa-discs/X360-0462-dragonfury-gateway-android-audio-usa-discs.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/audio/X360-0462-dragonfury-gateway-android-audio-usa-discs/X360-0462-dragonfury-gateway-android-audio-usa-discs.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Executar cena com áudio contínuo, checar contadores de underruns/xruns no log e confirmar ausência de estalos ou corte de vozes.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Ajustes em buffers/mixagem/XMA podem afetar latência de áudio ou compatibilidade em dispositivos com taxas de amostragem diferentes.
