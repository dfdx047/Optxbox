# X360-0253 — Frame generation display refresh vote

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0253-frame-generation-display-refresh-vote.patch](./X360-0253-frame-generation-display-refresh-vote.patch)

## O que corrige

**CVars definidas:** `gpu_frame_generation`, `gpu_frame_generation_factor`, `gpu_frame_generation_max_factor`, `gpu_frame_generation_debug_interp_only`, `android_display_refresh_hz`

**Notas técnicas presentes no código do patch:**
- Frame generation: render the frame halfway between the previous guest frame and this one and
- the real frame into a slot of the generator's images; its pacer thread presents them on
- consecutive vblanks, so presentation never blocks the command processor.
- Auto: one shown frame per display refresh at the guest's 30 fps.
- Size change (rare): wait for the GPU instead of tracking the old images' last use.

**Arquivos alterados (9):** `include/rex/graphics/vulkan/command_processor.h`, `include/rex/ui/vulkan/functions/device_1_0.inc`, `src/graphics/CMakeLists.txt`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/frame_generation.cpp`, `src/graphics/vulkan/frame_generation.h`, `src/graphics/vulkan/frame_generation_shaders.inc`, `src/ui/vulkan/vulkan_presenter.cpp` (+1 arquivos)

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0015-frame-generation-display-refresh-vote.patch` (nº original `0015`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/command_processor.h:52; erro: include/rex/graphics/vulkan/command_processor.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0253-frame-generation-display-refresh-vote/X360-0253-frame-generation-display-refresh-vote.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_frame_generation`, `gpu_frame_generation_factor`, `gpu_frame_generation_max_factor`, `gpu_frame_generation_debug_interp_only`, `android_display_refresh_hz`. Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
