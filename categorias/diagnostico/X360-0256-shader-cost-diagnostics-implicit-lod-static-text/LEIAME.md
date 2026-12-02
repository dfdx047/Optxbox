# X360-0256 — Shader cost diagnostics implicit lod static texture signs

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0256-shader-cost-diagnostics-implicit-lod-static-text.patch](./X360-0256-shader-cost-diagnostics-implicit-lod-static-text.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `gpu_diag_trivial_ps`: Diagnostic: replace every translated pixel shader with a constant-colour shader (timing only, output is wrong)

**Notas técnicas presentes no código do patch:**
- With contraction allowed, the createNoContraction* functions don't add NoContraction.
- IEEE multiplication by zero (gpu_ieee_vertex_shader_mul): 0 * inf / NaN not forced to 0.
- Results for finite values are unchanged (NoContraction is kept).
- Faster, not bit-exact pixel shader math (gpu_fast_pixel_shader_math): multiply-add may be
- fused, and multiplication by zero follows IEEE rules (0 * inf / NaN is not forced to 0).

**Arquivos alterados (10):** `include/rex/graphics/pipeline/shader/spirv_builder.h`, `include/rex/graphics/pipeline/shader/spirv_translator.h`, `include/rex/graphics/vulkan/pipeline_cache.h`, `src/graphics/pipeline/shader/spirv_builder.cpp`, `src/graphics/pipeline/shader/spirv_translator.cpp`, `src/graphics/pipeline/shader/spirv_translator_alu.cpp`, `src/graphics/pipeline/shader/spirv_translator_fetch.cpp`, `src/graphics/vulkan/command_processor.cpp` (+2 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0018-shader-cost-diagnostics-implicit-lod-static-texture-signs.patch` (nº original `0018`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/shader/spirv_translator.h:72; erro: include/rex/graphics/pipeline/shader/spirv_translator.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0256-shader-cost-diagnostics-implicit-lod-static-text/X360-0256-shader-cost-diagnostics-implicit-lod-static-text.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_fast_pixel_shader_math`, `gpu_implicit_texture_lod`, `gpu_static_texture_signs`, `gpu_ieee_vertex_shader_mul`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
