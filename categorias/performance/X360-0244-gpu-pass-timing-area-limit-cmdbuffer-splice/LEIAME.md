# X360-0244 — Gpu pass timing area limit cmdbuffer splice

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0244-gpu-pass-timing-area-limit-cmdbuffer-splice.patch](./X360-0244-gpu-pass-timing-area-limit-cmdbuffer-splice.patch)

## O que corrige

**CVars definidas:** `gpu_pass_timing`, `gpu_render_area_test_div`, `gpu_limit_render_area`

**Notas técnicas presentes no código do patch:**
- Per-pass GPU timing (gpu_pass_timing): a timestamp at every render pass begin and end, tagged
- with the call site that ended the pass; harvested and aggregated into the log.
- Render area limiting (tiled GPUs load and store every attachment of a pass over its render
- area): the area of the pass begun at begin_position is shrunk to the union of the scissors
- that were active while it was recorded (32-pixel aligned). Returns the covered fraction.

**Arquivos alterados (4):** `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/deferred_command_buffer.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/deferred_command_buffer.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0006-gpu-pass-timing-area-limit-cmdbuffer-splice.patch` (nº original `0006`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/command_processor.h:810; erro: include/rex/graphics/vulkan/command_processor.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0244-gpu-pass-timing-area-limit-cmdbuffer-splice/X360-0244-gpu-pass-timing-area-limit-cmdbuffer-splice.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_pass_timing`, `gpu_render_area_test_div`, `gpu_limit_render_area`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
