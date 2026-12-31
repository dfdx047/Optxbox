# X360-0015 — Touch pad is player one

- **Categoria:** `entrada` (Entrada (toque, gamepad, vibração, teclado))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0015-touch-pad-is-player-one.patch](./X360-0015-touch-pad-is-player-one.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: os controles por toque do Dragon Fury sao um comando virtual
- do SDL (VID 0x1209 / PID 0xDF03). Como sintetico vai sempre para o jogador 1,
- junto com o comando fisico, em vez de ficar com o jogador 2.

**Arquivos alterados (1):** `src/input/sdl/sdl_input_driver.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **DarkSoulsAndroid**: `patches/0014-touch-pad-is-player-one.patch` (nº original `0014`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0014-touch-pad-is-player-one.patch` (nº original `0014`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0014-touch-pad-is-player-one.patch` (nº original `0014`, commit `cb17b08`, 2026-10-14)
- **DragonBlast**: `patches/rexglue-sdk-android/0041-touch-pad-is-player-one.patch` (nº original `0041`, commit `39e8270`, 2026-11-13)
- **DragonFury**: `patches/0014-touch-pad-is-player-one.patch` (nº original `0014`, commit `b9e9af6`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonBlast/patches/rexglue-sdk-android/0041-touch-pad-is-player-one.patch (902 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).
- Variante em DragonFury/patches/0014-touch-pad-is-player-one.patch (914 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0015-touch-pad-is-player-one/X360-0015-touch-pad-is-player-one.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0015-touch-pad-is-player-one/X360-0015-touch-pad-is-player-one.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
