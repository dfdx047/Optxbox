# X360-0062 — Capture texture events

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0062-capture-texture-events.patch](./X360-0062-capture-texture-events.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst: ganchos de diagnostico (captura .dfc): cada textura carregada e cada
- textura invalidada por uma escrita (da GPU ou do CPU). Nulos fora de uma captura.
- flags da carga: bit 0 base, bit 1 mips, bit 2 substituicao, bit 3 scaled_resolve.
- 9 TEX     u32 tipo (1 carga, 2 invalidacao), u32 base, u32 w, u32 h, u32 formato, u32 flags
- (flags: bit 0 base, 1 mips, 2 substituicao, 3 scaled; invalidacao: bit 4 pela GPU)

**Arquivos alterados (4):** `include/rex/graphics/pipeline/texture/cache.h`, `include/rex/graphics/vulkan/dbz3_capture.h`, `src/graphics/pipeline/texture/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L202)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0061-capture-texture-events.patch` (nº original `0061`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0061-capture-texture-events.patch` (nº original `0061`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0061-capture-texture-events.patch` (nº original `0061`, commit `769b300`, 2026-10-15)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0036, X360-0028, X360-0035, X360-0059 (+23)`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/graphics/vulkan/dbz3_capture.h: Arquivo ou diretório inexistente; erro: falha no patch: src/graphics/vulkan/command_processor.cpp:2683`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0028` (`frame-capture`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0059` (`capture-resolve-readback`), `X360-0061` (`swap-diagnostics`), `X360-0054` (`cvar-gpu-debug-log-draws`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`) (+18 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0062-capture-texture-events/X360-0062-capture-texture-events.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0062-capture-texture-events/X360-0062-capture-texture-events.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0061`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
