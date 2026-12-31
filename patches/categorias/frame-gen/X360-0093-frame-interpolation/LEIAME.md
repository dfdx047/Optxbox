# X360-0093 — Frame interpolation

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0093-frame-interpolation.patch](./X360-0093-frame-interpolation.patch)

## O que corrige

**CVars definidas:** `dbz3_frame_interpolation`, `dbz3_frame_interpolation_quality`, `dbz3_frame_interpolation_display_hz`

**Notas técnicas presentes no código do patch:**
- Dragon Burst (0092): what reaches the screen. Totals since startup; the reader takes
- differences (the perf line every 5 s). Written by the presenter.
- size change) while frame generation is on
- Refresh rate of the display the game is on, from the platform (Android: the activity, which
- also picks the display mode). 0 = unknown.

**Arquivos alterados (10):** `include/rex/perf/frame_rate.h`, `include/rex/ui/vulkan/presenter.h`, `src/core/perf/frame_rate.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/ui/shaders/dbz3_frame_interp.comp`, `src/ui/shaders/vulkan_spirv/dbz3_frame_interp_p1_cs.h`, `src/ui/shaders/vulkan_spirv/dbz3_frame_interp_p2_cs.h`, `src/ui/shaders/vulkan_spirv/dbz3_frame_interp_p3_cs.h` (+2 arquivos)

## Onde funcionou

Aparelhos: AYN Odin 3 *(evidência: Dragon-Burst/docs/COMPATIBILIDADE.md#L20, Dragon-Burst/docs/ESTADO.md#L828, Dragon-Burst/docs/ESTADO.md#L842)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: Dragon-Burst/docs/COMPATIBILIDADE.md#L20, Dragon-Burst/docs/ESTADO.md#L828, Dragon-Burst/docs/ESTADO.md#L842)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0092-frame-interpolation.patch` (nº original `0092`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0092-frame-interpolation.patch` (nº original `0092`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0092-frame-interpolation.patch` (nº original `0092`, commit `55ad51a`, 2026-10-17)
- **DragonFury**: `patches/0057-frame-interpolation.patch` (nº original `0057`, commit `f60f59d`, 2026-10-17)

**Diferenças entre origens:**
- Variante em DragonFury/patches/0057-frame-interpolation.patch (174812 B): diff diferente (+5 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+43)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:3238; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+38 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0093-frame-interpolation/X360-0093-frame-interpolation.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0093-frame-interpolation/X360-0093-frame-interpolation.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0092`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_frame_interpolation`, `dbz3_frame_interpolation_quality`, `dbz3_frame_interpolation_display_hz`. Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`validado`

## Riscos

Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
