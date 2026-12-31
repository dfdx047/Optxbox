# X360-0252 — Vblank grid delivery shadow skip frame columns

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0252-vblank-grid-delivery-shadow-skip-frame-columns.patch](./X360-0252-vblank-grid-delivery-shadow-skip-frame-columns.patch)

## O que corrige

**CVars definidas:** `gpu_shadow_skip_level`

**Notas técnicas presentes no código do patch:**
- Delivers every guest vblank whose time has come (fixed 60 Hz grid) and that no thread has
- delivered yet. The vsync thread normally does it; the command processor also calls this while
- it waits for a vblank, so a vsync thread kept off the CPU (measured: up to 13 ms on Android
- under core_ctl) cannot delay one. With try_only, returns at once if a delivery is under way.
- Time of the next vblank on the grid (or a default-constructed time point before it starts).

**Arquivos alterados (8):** `include/rex/graphics/graphics_system.h`, `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/perf/counter.h`, `src/core/perf/counter.cpp`, `src/graphics/command_processor.cpp`, `src/graphics/graphics_system.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0014-vblank-grid-delivery-shadow-skip-frame-columns.patch` (nº original `0014`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/perf/counter.h:172; erro: include/rex/perf/counter.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0252-vblank-grid-delivery-shadow-skip-frame-columns/X360-0252-vblank-grid-delivery-shadow-skip-frame-columns.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_shadow_skip_level`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
