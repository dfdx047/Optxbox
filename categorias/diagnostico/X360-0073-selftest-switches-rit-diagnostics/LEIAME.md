# X360-0073 — Selftest switches rit diagnostics

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0073-selftest-switches-rit-diagnostics.patch](./X360-0073-selftest-switches-rit-diagnostics.patch)

## O que corrige

**Arquivos alterados (5):** `include/rex/graphics/vulkan/render_target_cache.h`, `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit

## De onde veio

- **DarkSoulsAndroid**: `patches/0072-selftest-switches-rit-diagnostics.patch` (nº original `0072`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0072-selftest-switches-rit-diagnostics.patch` (nº original `0072`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0072-selftest-switches-rit-diagnostics.patch` (nº original `0072`, commit `97af736`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0021, X360-0022, X360-0029, X360-0039, X360-0067 (+44)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/render_target_cache.h:180; erro: include/rex/graphics/vulkan/render_target_cache.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0021` (`direct-resolve-to-texture`), `X360-0022` (`direct-resolve-skip-memory`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0067` (`bl-native-linear-depth`), `X360-0072` (`render-into-texture`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0031` (`rt-direct-transfer-log`), `X360-0033` (`rt-direct-elide-restores`), `X360-0034` (`hoist-uploads-restore-whitelist`) (+39 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0073-selftest-switches-rit-diagnostics/X360-0073-selftest-switches-rit-diagnostics.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0073-selftest-switches-rit-diagnostics/X360-0073-selftest-switches-rit-diagnostics.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0072`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
