# X360-0246 — Android app provided vulkan loader

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0246-android-app-provided-vulkan-loader.patch](./X360-0246-android-app-provided-vulkan-loader.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Takes over a handle opened elsewhere (the app's custom-driver loader). Never dlclose'd.
- A custom driver loader in the app (adrenotools) can hand over its own libvulkan instance.

**Arquivos alterados (3):** `include/rex/platform/dynlib.h`, `src/core/dynlib_posix.cpp`, `src/ui/vulkan/vulkan_instance.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0008-android-app-provided-vulkan-loader.patch` (nº original `0008`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0246-android-app-provided-vulkan-loader/X360-0246-android-app-provided-vulkan-loader.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0246-android-app-provided-vulkan-loader/X360-0246-android-app-provided-vulkan-loader.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
