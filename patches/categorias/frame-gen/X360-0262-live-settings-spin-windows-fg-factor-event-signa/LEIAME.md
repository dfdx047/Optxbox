# X360-0262 — Live settings spin windows fg factor event signal

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0262-live-settings-spin-windows-fg-factor-event-signa.patch](./X360-0262-live-settings-spin-windows-fg-factor-event-signa.patch)

## O que corrige

**CVars definidas:** `event_signal_fast`, `gpu_swap_cap_spin_us`, `vblank_spin_us`, `gpu_frame_generation_available`, `rtl_critical_section_spin_cap`, `present_effect_live`

**Notas técnicas presentes no código do patch:**
- WaitMultiple polls (it never sleeps on cond_), so only Wait() callers need a wake-up.
- Auto: one shown frame per display refresh at the guest's capped rate.
- gpu_swap_fps_cap is defined in the runtime library (not exported to this plugin).
- Switched off while running: let the pacer finish what it queued before presenting directly.
- Blocks until the pacer thread has presented everything queued (no-op when idle).

**Arquivos alterados (8):** `src/core/threading_posix.cpp`, `src/graphics/command_processor.cpp`, `src/graphics/graphics_system.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/frame_generation.cpp`, `src/graphics/vulkan/frame_generation.h`, `src/kernel/xboxkrnl/xboxkrnl_rtl.cpp`, `src/ui/presenter.cpp`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0024-live-settings-spin-windows-fg-factor-event-signal.patch` (nº original `0024`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/command_processor.cpp:131; erro: src/graphics/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0262-live-settings-spin-windows-fg-factor-event-signa/X360-0262-live-settings-spin-windows-fg-factor-event-signa.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `event_signal_fast`, `gpu_swap_cap_spin_us`, `vblank_spin_us`, `gpu_frame_generation_available`, `rtl_critical_section_spin_cap`, `present_effect_live`. Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
