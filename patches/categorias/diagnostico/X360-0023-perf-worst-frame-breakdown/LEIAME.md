# X360-0023 — Perf worst frame breakdown

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0023-perf-worst-frame-breakdown.patch](./X360-0023-perf-worst-frame-breakdown.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Pior frame da janela: para ver que categoria rebenta nos frames longos.

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit

## De onde veio

- **DarkSoulsAndroid**: `patches/0022-perf-worst-frame-breakdown.patch` (nº original `0022`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0022-perf-worst-frame-breakdown.patch` (nº original `0022`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0022-perf-worst-frame-breakdown.patch` (nº original `0022`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0022-perf-worst-frame-breakdown.patch` (nº original `0022`, commit `7aa5ecc`, 2026-10-13)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0022-perf-worst-frame-breakdown.patch (1781 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+1)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:2303; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0023-perf-worst-frame-breakdown/X360-0023-perf-worst-frame-breakdown.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0023-perf-worst-frame-breakdown/X360-0023-perf-worst-frame-breakdown.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0022`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
