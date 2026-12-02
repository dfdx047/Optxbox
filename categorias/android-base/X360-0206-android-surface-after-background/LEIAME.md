# X360-0206 — the presenter gets the new Android surface after the background (from DBZ3-Android 0049)

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0206-android-surface-after-background.patch](./X360-0206-android-surface-after-background.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst 0191: the presenter gets the new Android surface after the background (from DBZ3-Android 0049)


> Dragon Burst 0191: the presenter gets the new Android surface after the background (from DBZ3-Android 0049)
> 
> Back from the background (Home, recents, screen off) the Xenia renderer crashed: the presenter was still bound to the
> VkSurfaceKHR of the destroyed ANativeWindow, vkCreateSwapchainKHR failed ("Failed to create a swapchain") and a
> null pointer was read (SIGSEGV at 0x4), the same in 0.2.0 before the background pause. As in DBZ3-Android 0049: on
> SDL_EVENT_WINDOW_MINIMIZED the presenter lets go of the surface, on SDL_EVENT_WINDOW_RESTORED (sent after
> surfaceCreated) it takes the new window and paints; the surface keeps its own reference to the ANativeWindow
> (ANativeWindow_acquire/relea...

**Arquivos alterados (3):** `include/rex/ui/surface_android.h`, `src/ui/surface_android.cpp`, `src/ui/window_sdl.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **Dragon-Burst**: `patches/0191-android-surface-after-background.patch` (nº original `0191`, commit `cfdffa4`, 2026-10-29)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0002, X360-0049`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/ui/surface_android.h: Arquivo ou diretório inexistente; erro: src/ui/surface_android.cpp: Arquivo ou diretório inexistente`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0002` (`android-core`), `X360-0049` (`android-fullscreen-window`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0206-android-surface-after-background/X360-0206-android-surface-after-background.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0206-android-surface-after-background/X360-0206-android-surface-after-background.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0191`).

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
