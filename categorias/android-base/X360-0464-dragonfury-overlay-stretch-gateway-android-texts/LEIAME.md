# X360-0464 — Dragon Fury (2026-11-02): the game's overlay (HUB, Gateway, Tag Team...) with the image stretched...

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0464-dragonfury-overlay-stretch-gateway-android-texts.patch](./X360-0464-dragonfury-overlay-stretch-gateway-android-texts.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Fury (2026-11-02): the game's overlay (HUB, Gateway, Tag Team...) with the image stretched to a non 16:9 screen (Cube, 1:1):


> Dragon Fury (2026-11-02): the game's overlay (HUB, Gateway, Tag Team...) with the image stretched to a non 16:9 screen (Cube, 1:1):
> one scale per axis in GameArea, and a uniform area for the Budokai 2 screens. On Android the Gateway points to Settings > Gateway
> (no file picker in the game) and says that the Mod Kit modes are not available.

**Arquivos alterados (5):** `src/hub_menu.cpp`, `src/ingame/game_style.cpp`, `src/ingame/game_style.h`, `src/pasarela.cpp`, `src/pasarela_misiones.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/game/0007-overlay-stretch-gateway-android-texts.patch` (nº original `0007`, commit `cc89f81`, 2026-11-03)

## Base

- **Camada alvo:** Código do port Android do jogo em `DragonFury`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/hub_menu.cpp: Arquivo ou diretório inexistente; erro: src/ingame/game_style.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0464-dragonfury-overlay-stretch-gateway-android-texts/X360-0464-dragonfury-overlay-stretch-gateway-android-texts.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0464-dragonfury-overlay-stretch-gateway-android-texts/X360-0464-dragonfury-overlay-stretch-gateway-android-texts.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
