# X360-0281 — Gpu plugin suffix

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0281-gpu-plugin-suffix.patch](./X360-0281-gpu-plugin-suffix.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- The app's own name suffix for this set of libraries (Dragon Blast's universal APK: "_v80" for the Armv8.0 runtime,
- which loads librexgpu-xenos_v80*.so). Empty by default.

**Arquivos alterados (1):** `src/system/gpu_plugin_loader.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0046-gpu-plugin-suffix.patch` (nº original `0046`, commit `28d97b3`, 2026-11-15)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0281-gpu-plugin-suffix/X360-0281-gpu-plugin-suffix.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0281-gpu-plugin-suffix/X360-0281-gpu-plugin-suffix.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
