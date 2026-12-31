# X360-0275 — Background pause android surface lifecycle

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0275-background-pause-android-surface-lifecycle.patch](./X360-0275-background-pause-android-surface-lifecycle.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Stop / restart the audio worker and XMA decoding (the app going to the background).
- Stop / restart the command processor (the app going to the background).
- Called at the start of every guest sleep when set (the Android app parks guest threads there
- while it is in the background).
- Android: the app left (false) or came back to (true) the screen; the ANativeWindow behind

**Arquivos alterados (10):** `include/rex/audio/audio_system.h`, `include/rex/graphics/graphics_system.h`, `include/rex/system/interfaces/audio.h`, `include/rex/system/interfaces/graphics.h`, `include/rex/system/xthread.h`, `include/rex/ui/window_sdl.h`, `src/system/xobject.cpp`, `src/system/xthread.cpp` (+2 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0037-background-pause-android-surface-lifecycle.patch` (nº original `0037`, commit `fdcefae`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/ui/window_sdl.cpp:435; erro: src/ui/window_sdl.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0275-background-pause-android-surface-lifecycle/X360-0275-background-pause-android-surface-lifecycle.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
