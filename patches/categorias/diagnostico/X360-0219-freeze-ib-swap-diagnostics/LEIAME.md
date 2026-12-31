# X360-0219 — Freeze ib swap diagnostics

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0219-freeze-ib-swap-diagnostics.patch](./X360-0219-freeze-ib-swap-diagnostics.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (dbz3_freeze_frame): fronteira do frame (uma troca neste pacote ou num
- indirect buffer dele) e paragem logo a seguir a troca que fecha o frame gravado.
- DBZ3-Android (dbz3_freeze_frame): a fronteira do frame e tratada no ring principal, depois do
- pacote que trouxe esta troca (no Budokai 3 a troca vem dentro de um indirect buffer: 0059).
- 0059: de onde vem a textura (no RG Cube, 14 destes por frame na luta).

**Arquivos alterados (4):** `include/rex/graphics/command_processor.h`, `src/graphics/command_processor.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57); GPUs: ARM Mali *(evidência: DragonFury/CHANGELOG.md#L397, DragonFury/docs/ESTADO.md#L985)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L397, DragonFury/docs/ESTADO.md#L985)*

## De onde veio

- **DragonFury**: `patches/0059-freeze-ib-swap-diagnostics.patch` (nº original `0059`, commit `b7c3a3b`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/command_processor.h:257; erro: include/rex/graphics/command_processor.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0219-freeze-ib-swap-diagnostics/X360-0219-freeze-ib-swap-diagnostics.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
