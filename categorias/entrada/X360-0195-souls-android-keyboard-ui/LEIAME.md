# X360-0195 — Souls android keyboard ui

- **Categoria:** `entrada` (Entrada (toque, gamepad, vibração, teclado))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0195-souls-android-keyboard-ui.patch](./X360-0195-souls-android-keyboard-ui.patch)

## O que corrige

**Arquivos alterados (1):** `src/kernel/xam/xam_ui.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls (DS1) *(refs: DarkSoulsAndroid/README.md#L230, DarkSoulsAndroid/README.md#L294)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0195-souls-android-keyboard-ui.patch` (nº original `0195`, commit `40aaa52`, 2026-12-01)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0195-souls-android-keyboard-ui/X360-0195-souls-android-keyboard-ui.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0195-souls-android-keyboard-ui/X360-0195-souls-android-keyboard-ui.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
