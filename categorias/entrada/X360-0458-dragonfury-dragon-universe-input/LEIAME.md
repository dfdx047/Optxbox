# X360-0458 — Dragonfury dragon universe input

- **Categoria:** `entrada` (Entrada (toque, gamepad, vibração, teclado))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0458-dragonfury-dragon-universe-input.patch](./X360-0458-dragonfury-dragon-universe-input.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: ultimo instante (ms do steady_clock) em que o jogo correu este estado, ou seja,
- o jogador esta a voar pelo mapa do Dragon Universe. O byte de ecra 0x824BA110 pode continuar a 5
- ("menu principal") durante o Dragon Universe, por isso os filtros do menu principal
- (online_panel.cpp / netplay_hooks.cpp) e os controles por toque (game_state_jni.cpp) usam
- isto para saber que nao estao num menu nem numa luta.

**Arquivos alterados (2):** `src/campaigns.cpp`, `src/ingame/online_panel.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/game/0004-dragon-universe-input.patch` (nº original `0004`, commit `858de52`, 2026-10-30)

## Base

- **Camada alvo:** Código do port Android do jogo em `DragonFury`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/campaigns.cpp: Arquivo ou diretório inexistente; erro: src/ingame/online_panel.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0458-dragonfury-dragon-universe-input/X360-0458-dragonfury-dragon-universe-input.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0458-dragonfury-dragon-universe-input/X360-0458-dragonfury-dragon-universe-input.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
