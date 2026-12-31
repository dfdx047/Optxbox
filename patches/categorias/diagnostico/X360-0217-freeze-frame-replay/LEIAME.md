# X360-0217 — Freeze frame replay

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0217-freeze-frame-replay.patch](./X360-0217-freeze-frame-replay.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `clear_memory_page_state`: Refresh page-valid state from GPU-written memory at frame end. Disable for minor CPU overhead reduction, but may break memory coherency.

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (dbz3_freeze_frame, autoteste do render): a GPU para logo depois de uma troca
- e repete o ultimo frame completo (os comandos copiados do ring e dos indirect buffers), com
- os registos do inicio dele, ~60 vezes por segundo, ate a cvar voltar a false.
- DBZ3-Android (dbz3_freeze_frame): estado do congelamento. Tudo na thread do command processor.
- O Budokai 3 nao tem um "congelar a luta" como o freeze_game do Burst Limit: aqui e a GPU que

**Arquivos alterados (2):** `include/rex/graphics/command_processor.h`, `src/graphics/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/ESTADO.md#L937, DragonFury/docs/ESTADO.md#L950)*

## De onde veio

- **DragonFury**: `patches/0056-freeze-frame-replay.patch` (nº original `0056`, commit `f60f59d`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/command_processor.cpp:43; erro: src/graphics/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0217-freeze-frame-replay/X360-0217-freeze-frame-replay.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_freeze_frame`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
