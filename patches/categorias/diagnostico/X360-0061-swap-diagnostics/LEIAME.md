# X360-0061 — Swap diagnostics

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0061-swap-diagnostics.patch](./X360-0061-swap-diagnostics.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Os registos do swap (o fetch constant 0 do frontbuffer, escrito pelo VdSwap).
- Dragon Burst: o fetch constant do frontbuffer que o VdSwap escreveu (o presenter le a
- imagem por ele); regista cada variante nova, para comparar menus com a luta.

**Arquivos alterados (2):** `include/rex/graphics/vulkan/dbz3_capture.h`, `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650) *(evidência: Dragon-Burst/docs/ESTADO.md#L201, Dragon-Burst/docs/ESTADO.md#L448)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L201, Dragon-Burst/docs/ESTADO.md#L448)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0060-swap-diagnostics.patch` (nº original `0060`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0060-swap-diagnostics.patch` (nº original `0060`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0060-swap-diagnostics.patch` (nº original `0060`, commit `5443186`, 2026-10-14)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0028, X360-0035, X360-0059, X360-0001, X360-0011 (+20)`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/graphics/vulkan/dbz3_capture.h: Arquivo ou diretório inexistente`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0028` (`frame-capture`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0059` (`capture-resolve-readback`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`) (+15 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0061-swap-diagnostics/X360-0061-swap-diagnostics.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0061-swap-diagnostics/X360-0061-swap-diagnostics.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0060`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
