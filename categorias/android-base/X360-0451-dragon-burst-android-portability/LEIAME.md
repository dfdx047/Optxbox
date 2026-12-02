# X360-0451 — Dragon burst android portability

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** Camada de jogo (port Android ReXGlue)
- **Arquivo do patch:** [X360-0451-dragon-burst-android-portability.patch](./X360-0451-dragon-burst-android-portability.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `start_screen`: Show the start screen (Play, mods, settings, updates, who's online) before the game starts

**Notas técnicas presentes no código do patch:**
- Dragon Burst (Android): sem janela, Discord, teclado nem as opcoes que so
- existem no renderizador D3D12 do PC (DLSS, FSR 4/3 da cena, FSR 2/3 do
- presenter, nitidez das texturas). Ver docs/COMPATIBILIDADE.md: o que for
- portado para o Vulkan volta a aparecer aqui.
- Dragon Burst (Android): a pasta da app (REX_APP_DIR), onde ficam

**Arquivos alterados (7):** `src/burstlimit_app.h`, `src/burstlimit_discord.cpp`, `src/burstlimit_install.cpp`, `src/burstlimit_launcher.cpp`, `src/burstlimit_menusound.cpp`, `src/burstlimit_patches.cpp`, `src/burstlimit_saves.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/COMPATIBILIDADE.md#L16, Dragon-Burst/docs/COMPATIBILIDADE.md#L18)*

## De onde veio

- **Dragon-Burst**: `patches/game/0001-android-portability.patch` (nº original `0001`, commit `95b620d`, 2026-10-27)

## Base

- **Camada alvo:** Código do port Android do jogo em `Dragon-Burst`; não se aplica diretamente ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/burstlimit_app.h: Arquivo ou diretório inexistente; erro: src/burstlimit_discord.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0451-dragon-burst-android-portability/X360-0451-dragon-burst-android-portability.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0451-dragon-burst-android-portability/X360-0451-dragon-burst-android-portability.patch
```
Ordem: aplicar sobre a árvore correspondente (Camada de jogo (port Android ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `start_screen`. Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
