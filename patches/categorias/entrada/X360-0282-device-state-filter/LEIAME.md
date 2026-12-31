# X360-0282 — Device state filter

- **Categoria:** `entrada` (Entrada (toque, gamepad, vibração, teclado))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0282-device-state-filter.patch](./X360-0282-device-state-filter.patch)

## O que corrige

**Arquivos alterados (2):** `include/rex/input/state_filter.h`, `src/input/input_system.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0047-device-state-filter.patch` (nº original `0047`, commit `f267b1e`, 2026-11-15)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste (em 0.10.0 f5337cd depende de X360-0277; diverge em 465f9ef)`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/input/state_filter.h: Arquivo ou diretório inexistente; erro: falha no patch: src/input/input_system.cpp:217`).
  - Sequencial em `rexglue-sdk` 0.10.0 (`f5337cd`): **aplica limpo** após pré-requisitos da série 0.10.0.

## Relações

- **Dependências na série `0.10.0` (`f5337cd`):** `X360-0277` (`input-state-filter`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/entrada/X360-0282-device-state-filter/X360-0282-device-state-filter.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar sem erros e confirmar em execução no aparelho que o comportamento/sintoma corrigido não ocorre mais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Pode depender de hooks ou convenções específicas do projeto de origem; revisar impacto em outros jogos antes de ativar por padrão.
