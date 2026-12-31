# X360-0276 — Sdk version from own tree

- **Categoria:** `android-base` (Base Android (build, ciclo de vida, loader, Bionic/libc++))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0276-sdk-version-from-own-tree.patch](./X360-0276-sdk-version-from-own-tree.patch)

## O que corrige

**Arquivos alterados (1):** `CMakeLists.txt`

## Onde funcionou

GPUs: ARM Mali

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0038-sdk-version-from-own-tree.patch` (nº original `0038`, commit `7f2b69a`, 2026-11-13)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0276-sdk-version-from-own-tree/X360-0276-sdk-version-from-own-tree.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0276-sdk-version-from-own-tree/X360-0276-sdk-version-from-own-tree.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
