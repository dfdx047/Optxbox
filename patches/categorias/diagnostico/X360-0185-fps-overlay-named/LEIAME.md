# X360-0185 — FPS overlay with named numbers (game, display, frame time, GPU, main thread CPU, 1% low)

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0185-fps-overlay-named.patch](./X360-0185-fps-overlay-named.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan 0185: FPS overlay with named numbers (game, display, frame time, GPU, main thread CPU, 1% low)


> SwordMan 0185: FPS overlay with named numbers (game, display, frame time, GPU, main thread CPU, 1% low)
> 
> Players read the big number as the frame rate, but it was the game frames divided by dbz3_frameskip + 1, and the Renut
> renderer did not skip frames: the overlay showed half of the log's FPS. Now each number has its own name, with the
> meaning of the log lines: "Game" (guest swaps a second), "Display" (frames that reach the screen, each once: PresentStats::shown; the presents
> repeat the last frame at the display rate), frame time (1000 / game FPS), GPU ms per
> drawn frame (rex::perf::RecordGpuFrame: Xenia from the dbz3 timestamps, the Renut from its queries), main thread CPU ms
> per frame...

**CVars / opções adicionadas pelo patch:**
- `debug_overlay_language`: Language of the frame rate overlay: en, pt, es

**Arquivos alterados (7):** `include/rex/perf/frame_rate.h`, `src/core/perf/frame_rate.cpp`, `include/rex/ui/overlay/debug_overlay.h`, `src/ui/overlay/debug_overlay.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/kernel/xboxkrnl/xboxkrnl_video.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/0185-fps-overlay-named.patch` (nº original `0185`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0185-fps-overlay-named.patch` (nº original `0185`, commit `a6aa75a`, 2026-10-27)
- **Dragon-Burst**: `patches/0185-fps-overlay-named.patch` (nº original `0185`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0093, X360-0175, X360-0112, X360-0001, X360-0011 (+73)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/perf/frame_rate.h:77; erro: include/rex/perf/frame_rate.h: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0093` (`frame-interpolation`), `X360-0175` (`debug-overlay-upscaler-override`), `X360-0112` (`overlay-drawn-frame-times`), `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`) (+68 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0185-fps-overlay-named/X360-0185-fps-overlay-named.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0185-fps-overlay-named/X360-0185-fps-overlay-named.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0185`).

## Como verificar

Verificar a presença e o efeito das CVars: `debug_overlay_detail`, `debug_overlay_language`. Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
