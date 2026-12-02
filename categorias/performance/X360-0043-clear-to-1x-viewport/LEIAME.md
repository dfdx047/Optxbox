# X360-0043 — Clear to 1x viewport

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0043-clear-to-1x-viewport.patch](./X360-0043-clear-to-1x-viewport.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- (pitch 640, o mesmo EDRAM que 1280 a 1x): um draw de cor (edram_mode kColorDepth) e um
- de profundidade (kDepth), com os mesmos vertices. Depois o render target cache tem de
- transferir 4x -> 1x. Com render targets diretos desenha-se o mesmo retangulo na imagem
- 1x: so durante este draw, RB_SURFACE_INFO passa a 1x com o dobro do pitch e a escala do
- viewport (desligada pelo D3D, VTE_CNTL = 0x300) passa a 2 em X e Y. Os registos sao

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit

## De onde veio

- **DarkSoulsAndroid**: `patches/0042-clear-to-1x-viewport.patch` (nº original `0042`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0042-clear-to-1x-viewport.patch` (nº original `0042`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0042-clear-to-1x-viewport.patch` (nº original `0042`, commit `cb17b08`, 2026-10-14)
- **DragonFury**: `patches/0042-clear-to-1x-viewport.patch` (nº original `0042`, commit `4e9cc33`, 2026-10-14)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0042-clear-to-1x-viewport.patch (6072 B): diff diferente (+0 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+11)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:4301; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+6 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0043-clear-to-1x-viewport/X360-0043-clear-to-1x-viewport.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0043-clear-to-1x-viewport/X360-0043-clear-to-1x-viewport.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0042`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
