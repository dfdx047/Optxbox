# X360-0456 — Dragonfury online android identity

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0456-dragonfury-online-android-identity.patch](./X360-0456-dragonfury-online-android-identity.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: o "executavel" e o app_process do sistema (muda de aparelho para
- aparelho). A identidade sao as bibliotecas do APK (REX_NATIVE_LIB_DIR, definido
- pelo GameActivity): dois aparelhos com o mesmo APK entendem-se; Android contra PC
- nunca (codigo diferente, o lockstep dessincronizava).

**Arquivos alterados (1):** `src/ingame/online_panel.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/PROGRESSO.md#L264)*

## De onde veio

- **DragonFury**: `patches/game/0003-online-android-identity.patch` (nº original `0003`, commit `858de52`, 2026-10-30)

## Base

- **Camada alvo:** Código do port Android do jogo em `DragonFury`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/ingame/online_panel.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0456-dragonfury-online-android-identity/X360-0456-dragonfury-online-android-identity.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0456-dragonfury-online-android-identity/X360-0456-dragonfury-online-android-identity.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
