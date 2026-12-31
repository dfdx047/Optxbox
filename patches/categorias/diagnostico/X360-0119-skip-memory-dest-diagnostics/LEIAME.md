# X360-0119 — Skip memory dest diagnostics

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0119-skip-memory-dest-diagnostics.patch](./X360-0119-skip-memory-dest-diagnostics.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0119 (diagnostico do Turnip): que texturas existem em cada destino do resolve sem
- memoria (uma linha por destino) - se uma delas nao for a que o atalho escreveu, e lida da
- memoria velha.

**Arquivos alterados (2):** `src/graphics/pipeline/texture/cache.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

Drivers: Mesa Turnip

## Jogos

não documentado

## De onde veio

- **DarkSoulsAndroid**: `patches/0119-skip-memory-dest-diagnostics.patch` (nº original `0119`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0119-skip-memory-dest-diagnostics.patch` (nº original `0119`, commit `d6292b2`, 2026-10-21)
- **Dragon-Burst**: `patches/0119-skip-memory-dest-diagnostics.patch` (nº original `0119`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0036, X360-0054, X360-0062, X360-0090 (+37)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/texture/cache.cpp:1153; erro: src/graphics/pipeline/texture/cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0054` (`cvar-gpu-debug-log-draws`), `X360-0062` (`capture-texture-events`), `X360-0090` (`vulkan-below-1x`), `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`) (+32 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0119-skip-memory-dest-diagnostics/X360-0119-skip-memory-dest-diagnostics.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0119-skip-memory-dest-diagnostics/X360-0119-skip-memory-dest-diagnostics.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0119`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
