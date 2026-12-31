# X360-0277 — Input state filter

- **Categoria:** `entrada` (Entrada (toque, gamepad, vibração, teclado))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0277-input-state-filter.patch](./X360-0277-input-state-filter.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Blast (0042): a function that may rewrite a player's merged controller state (state_filter.h).

**Arquivos alterados (2):** `include/rex/input/state_filter.h`, `src/input/input_system.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0042-input-state-filter.patch` (nº original `0042`, commit `3e31678`, 2026-11-13)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste (aplica limpo em rexglue-sdk 0.10.0 f5337cd; diverge em 465f9ef)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/input/input_system.cpp:10; erro: src/input/input_system.cpp: patch não se aplica`).
  - Standalone em `rexglue-sdk` 0.10.0 (`f5337cd`): **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0277-input-state-filter/X360-0277-input-state-filter.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
