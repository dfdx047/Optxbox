# X360-0453 — Dragon burst android pause point

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0453-dragon-burst-android-pause-point.patch](./X360-0453-dragon-burst-android-pause-point.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst (app/src/main/cpp/android_hooks.cpp): com um menu do launcher por
- cima do jogo, a thread do jogo para aqui, no inicio do tick.
- Online as duas consolas tem de avancar juntas: la so o menu fica por cima.

**Arquivos alterados (1):** `src/burstlimit_camera.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/game/0002-android-pause-point.patch` (nº original `0002`, commit `95b620d`, 2026-10-27)

## Base

- **Camada alvo:** Código do port Android do jogo em `Dragon-Burst`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/burstlimit_camera.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0453-dragon-burst-android-pause-point/X360-0453-dragon-burst-android-pause-point.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0453-dragon-burst-android-pause-point/X360-0453-dragon-burst-android-pause-point.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
