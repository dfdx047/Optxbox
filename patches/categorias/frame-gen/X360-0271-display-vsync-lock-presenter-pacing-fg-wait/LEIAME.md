# X360-0271 — Display vsync lock presenter pacing fg wait

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0271-display-vsync-lock-presenter-pacing-fg-wait.patch](./X360-0271-display-vsync-lock-presenter-pacing-fg-wait.patch)

## O que corrige

**CVars definidas:** `gpu_vblank_display_lock`, `gpu_vblank_display_phase_pct`, `gpu_vblank_display_slew_us`, `gpu_frame_generation_wait_paint`

**Notas técnicas presentes no código do patch:**
- gpu_vblank_display_lock: moves the grid (by at most gpu_vblank_display_slew_us per vblank)
- towards the configured phase of the display refresh. Vsync thread only.
- Display vsync timing reported by the platform (Android: AChoreographer frame callbacks, sent by
- the app through the exported rex_ui_set_display_vsync): time of the latest vsync in
- std::chrono::steady_clock nanoseconds and the refresh period. Get returns false while unknown or

**Arquivos alterados (5):** `include/rex/graphics/graphics_system.h`, `include/rex/ui/presenter.h`, `src/graphics/graphics_system.cpp`, `src/graphics/vulkan/frame_generation.cpp`, `src/ui/presenter.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0033-display-vsync-lock-presenter-pacing-fg-wait.patch` (nº original `0033`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/graphics_system.h:83; erro: include/rex/graphics/graphics_system.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0271-display-vsync-lock-presenter-pacing-fg-wait/X360-0271-display-vsync-lock-presenter-pacing-fg-wait.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_vblank_display_lock`, `gpu_vblank_display_phase_pct`, `gpu_vblank_display_slew_us`, `gpu_frame_generation_wait_paint`. Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
