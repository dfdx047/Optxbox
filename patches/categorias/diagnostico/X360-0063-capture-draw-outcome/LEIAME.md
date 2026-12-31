# X360-0063 — Capture draw outcome

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0063-capture-draw-outcome.patch](./X360-0063-capture-draw-outcome.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 10 OUTCOME u32 draw_index (o ultimo DRAW), u32 linha do return em IssueDraw, u32 resultado
- Dragon Burst: na captura, onde cada draw acabou (linha do return; registo 10).

**Arquivos alterados (2):** `include/rex/graphics/vulkan/dbz3_capture.h`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L203)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0062-capture-draw-outcome.patch` (nº original `0062`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0062-capture-draw-outcome.patch` (nº original `0062`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0062-capture-draw-outcome.patch` (nº original `0062`, commit `6ff8ded`, 2026-10-15)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0028, X360-0035, X360-0059, X360-0061, X360-0062 (+22)`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/graphics/vulkan/dbz3_capture.h: Arquivo ou diretório inexistente; erro: falha no patch: src/graphics/vulkan/command_processor.cpp:4246`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0028` (`frame-capture`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0059` (`capture-resolve-readback`), `X360-0061` (`swap-diagnostics`), `X360-0062` (`capture-texture-events`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`) (+17 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0063-capture-draw-outcome/X360-0063-capture-draw-outcome.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0063-capture-draw-outcome/X360-0063-capture-draw-outcome.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0062`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
