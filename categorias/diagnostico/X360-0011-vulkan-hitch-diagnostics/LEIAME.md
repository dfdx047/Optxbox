# X360-0011 — Vulkan hitch diagnostics

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0011-vulkan-hitch-diagnostics.patch](./X360-0011-vulkan-hitch-diagnostics.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: diagnostico dos travoes (stutter) no backend Vulkan.
- Conta, entre dois frames, quanto tempo a thread da GPU passou em cada
- operacao que pode bloquear: traduzir shaders, criar pipelines de forma
- sincrona, criar pipelines de transferencia de render targets, carregar
- texturas e esperar pela GPU. O command_processor junta isto as linhas

**Arquivos alterados (5):** `include/rex/graphics/vulkan/dbz3_hitch.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

GPUs: Adreno; Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: ProjectSwordMan/docs/RENUT_ANDROID.md#L112, DragonFury/docs/ESTADO.md#L86)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/RENUT_ANDROID.md#L112, DragonFury/docs/ESTADO.md#L86)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0010-vulkan-hitch-diagnostics.patch` (nº original `0010`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0010-vulkan-hitch-diagnostics.patch` (nº original `0010`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0010-vulkan-hitch-diagnostics.patch` (nº original `0010`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0010-vulkan-hitch-diagnostics.patch` (nº original `0010`, commit `c9b8a96`, 2026-10-12)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0010-vulkan-hitch-diagnostics.patch (11334 B): diff diferente (-11 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0009`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:2281; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0009` (`vulkan-driver-pipeline-cache`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0011-vulkan-hitch-diagnostics/X360-0011-vulkan-hitch-diagnostics.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0011-vulkan-hitch-diagnostics/X360-0011-vulkan-hitch-diagnostics.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0010`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
