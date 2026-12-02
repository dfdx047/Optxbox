# X360-0452 — Dragonfury unlock all characters

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0452-dragonfury-unlock-all-characters.patch](./X360-0452-dragonfury-unlock-all-characters.patch)

## O que corrige

**CVars definidas:** `dbz3_unlock_all_characters`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: cheat `dbz3_unlock_all_characters` (cvars.txt). Junta a mascara
- todos os personagens de fabrica (IDs 0-43) menos os recortados sem modelos
- (22-26 Forcas Ginyu/Zarbon/Dodoria e 31 Android 19), que crashariam. So muda
- o que o select mostra: nao escreve no save.

**Arquivos alterados (1):** `src/roster_ext.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/docs/ESTADO.md#L58, DragonFury/docs/ESTADO.md#L165, DragonFury/docs/GUIA_PORT_XBOX360_ANDROID.md#L35)*

## De onde veio

- **DragonFury**: `patches/game/0001-unlock-all-characters.patch` (nº original `0001`, commit `bd2185a`, 2026-10-12)

## Base

- **Camada alvo:** Código do port Android do jogo em `DragonFury`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/roster_ext.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0452-dragonfury-unlock-all-characters/X360-0452-dragonfury-unlock-all-characters.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0452-dragonfury-unlock-all-characters/X360-0452-dragonfury-unlock-all-characters.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_unlock_all_characters`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
