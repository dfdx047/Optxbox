# X360-0049 — Android fullscreen window

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0049-android-fullscreen-window.patch](./X360-0049-android-fullscreen-window.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: no Android a janela e sempre o ecra inteiro. Sem isto (o jogo forca
- fullscreen=false no arranque, para o launcher do PC) o SDLActivity aplica o estilo
- "janela": barra de estado e de navegacao visiveis e a superficie fica mais pequena
- que o ecra (1920x918 num Retroid Pocket 5 de 1920x1080), o que corta/encolhe a
- imagem nos portateis 16:9. Em ecra inteiro o SDL usa o modo imersivo.

**Arquivos alterados (1):** `src/ui/window_sdl.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: Dragon-Burst/docs/COMPATIBILIDADE.md#L68)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: Dragon-Burst/docs/COMPATIBILIDADE.md#L68)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0048-android-fullscreen-window.patch` (nº original `0048`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0048-android-fullscreen-window.patch` (nº original `0048`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0048-android-fullscreen-window.patch` (nº original `0048`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0048-android-fullscreen-window.patch` (nº original `0048`, commit `3251592`, 2026-10-14)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0048-android-fullscreen-window.patch (1390 B): diff diferente (-1 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências na série `0.10.0` (`f5337cd`):** `X360-0002` (`android-core`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0049-android-fullscreen-window/X360-0049-android-fullscreen-window.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0049-android-fullscreen-window/X360-0049-android-fullscreen-window.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
