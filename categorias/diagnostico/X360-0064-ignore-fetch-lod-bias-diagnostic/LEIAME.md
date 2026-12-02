# X360-0064 — Ignore fetch lod bias diagnostic

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0064-ignore-fetch-lod-bias-diagnostic.patch](./X360-0064-ignore-fetch-lod-bias-diagnostic.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_tessellation_wireframe`: Render tessellation as wireframe

**Notas técnicas presentes no código do patch:**
- Dragon Burst (diagnostico): ignora o LOD bias do fetch constant (bits 12:21 da word 4).

**Arquivos alterados (3):** `include/rex/graphics/pipeline/shader/spirv_translator.h`, `src/graphics/pipeline/shader/spirv_translator_fetch.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: Dragon-Burst/docs/ESTADO.md#L204, Dragon-Burst/docs/ESTADO.md#L504, Dragon-Burst/docs/ESTADO.md#L515)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0063-ignore-fetch-lod-bias-diagnostic.patch` (nº original `0063`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0063-ignore-fetch-lod-bias-diagnostic.patch` (nº original `0063`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0063-ignore-fetch-lod-bias-diagnostic.patch` (nº original `0063`, commit `e0b4868`, 2026-10-15)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0027, X360-0036, X360-0009, X360-0011, X360-0025`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/shader/spirv_translator.h:392; erro: include/rex/graphics/pipeline/shader/spirv_translator.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0027` (`std140-system-constants`), `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0025` (`rb2-fixes-turnip-switches`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0064-ignore-fetch-lod-bias-diagnostic/X360-0064-ignore-fetch-lod-bias-diagnostic.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0064-ignore-fetch-lod-bias-diagnostic/X360-0064-ignore-fetch-lod-bias-diagnostic.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0063`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_ignore_fetch_lod_bias`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
