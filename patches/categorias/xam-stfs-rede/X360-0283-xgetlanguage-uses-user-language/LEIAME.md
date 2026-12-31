# X360-0283 — Xgetlanguage uses user language

- **Categoria:** `xam-stfs-rede` (XAM, STFS, Rede POSIX e Sistema de Arquivos (AFS/XMem))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0283-xgetlanguage-uses-user-language.patch](./X360-0283-xgetlanguage-uses-user-language.patch)

## O que corrige

**Arquivos alterados (1):** `src/kernel/xam/xam_info.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0048-xgetlanguage-uses-user-language.patch` (nº original `0048`, commit `0176b6f`, 2026-11-28)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0283-xgetlanguage-uses-user-language/X360-0283-xgetlanguage-uses-user-language.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/xam-stfs-rede/X360-0283-xgetlanguage-uses-user-language/X360-0283-xgetlanguage-uses-user-language.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
