# X360-0056 — Gpu startup diagnostics

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0056-gpu-startup-diagnostics.patch](./X360-0056-gpu-startup-diagnostics.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Dragon Burst (0055): diagnostico do arranque (graphics_system.cpp, linha
- "dbz3: gpu-diag"): frames apresentados e interrupcoes por fonte (0 = vblank,
- 1 = a do CP, ex. fim de frame).
- Dragon Burst (0055): para o diagnostico (leitura sem sincronizar, so log).
- Dragon Burst (0055): estado da GPU a cada 2 s nos primeiros 30 s (e a

**Arquivos alterados (5):** `include/rex/graphics/command_processor.h`, `src/graphics/command_processor.cpp`, `src/graphics/graphics_system.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/kernel/xboxkrnl/xboxkrnl_video.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit

## De onde veio

- **DarkSoulsAndroid**: `patches/0055-gpu-startup-diagnostics.patch` (nº original `0055`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0055-gpu-startup-diagnostics.patch` (nº original `0055`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0055-gpu-startup-diagnostics.patch` (nº original `0055`, commit `88f71d3`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+17)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/command_processor.h:39; erro: include/rex/graphics/command_processor.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+12 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0056-gpu-startup-diagnostics/X360-0056-gpu-startup-diagnostics.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0056-gpu-startup-diagnostics/X360-0056-gpu-startup-diagnostics.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0055`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
