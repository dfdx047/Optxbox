# X360-0461 — Dragon Burst (2026-10-27): the Renut on the app phases, as Zandatsu's MgrApp does, and the v6 GPU...

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0461-dragon-burst-android-renut.patch](./X360-0461-dragon-burst-android-renut.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst (2026-10-27): the Renut on the app phases, as Zandatsu's MgrApp does, and the v6 GPU-wait hook


> Dragon Burst (2026-10-27): the Renut on the app phases, as Zandatsu's MgrApp does, and the v6 GPU-wait hook
> handing over to the Renut's (only with DB_RENUT).

**Arquivos alterados (2):** `src/burstlimit_app.h`, `src/burstlimit_patches.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/game/0006-android-renut.patch` (nº original `0006`, commit `98b4728`, 2026-10-27)

## Base

- **Camada alvo:** Código do port Android do jogo em `Dragon-Burst`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/burstlimit_app.h: Arquivo ou diretório inexistente; erro: src/burstlimit_patches.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0461-dragon-burst-android-renut/X360-0461-dragon-burst-android-renut.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0461-dragon-burst-android-renut/X360-0461-dragon-burst-android-renut.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
