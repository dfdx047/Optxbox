# X360-0457 — Dragon burst android app menu

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0457-dragon-burst-android-app-menu.patch](./X360-0457-dragon-burst-android-app-menu.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst (Android): o menu e o do app (InGameMenu.kt, por toque e por comando,
- aberto com Back + Start ou o botao de pausa). O menu do PC nao existe aqui: sem
- secoes, nem Back + Start nem F1 o abrem.

**Arquivos alterados (1):** `src/burstlimit_app.h`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/game/0004-android-app-menu.patch` (nº original `0004`, commit `95b620d`, 2026-10-27)

## Base

- **Camada alvo:** Código do port Android do jogo em `Dragon-Burst`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/burstlimit_app.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0457-dragon-burst-android-app-menu/X360-0457-dragon-burst-android-app-menu.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0457-dragon-burst-android-app-menu/X360-0457-dragon-burst-android-app-menu.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
