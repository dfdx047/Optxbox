# X360-0257 — Diag pixel shader inputs only

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0257-diag-pixel-shader-inputs-only.patch](./X360-0257-diag-pixel-shader-inputs-only.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Diagnostic (live flag 268435456): color 0 = sum of the interpolators, the rest of the
- shader becomes dead code (timing of varyings / rasterization only).

**Arquivos alterados (4):** `include/rex/graphics/pipeline/shader/spirv_translator.h`, `src/graphics/pipeline/shader/spirv_translator.cpp`, `src/graphics/pipeline/shader/spirv_translator_rb.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0019-diag-pixel-shader-inputs-only.patch` (nº original `0019`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/shader/spirv_translator.h:108; erro: include/rex/graphics/pipeline/shader/spirv_translator.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0257-diag-pixel-shader-inputs-only/X360-0257-diag-pixel-shader-inputs-only.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
