# X360-0427 — feat(ui): run lsfg 3.1 frame generation from the player's dll

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0427-shiftglue-lsfg31-frame-generation-dll.patch](./X360-0427-shiftglue-lsfg31-frame-generation-dll.patch)

## O que corrige

**Resumo documentado no patch:** feat(ui): run lsfg 3.1 frame generation from the player's dll


> Ports lsfg-vk 1.0.0's framegen (MIT) and DXVK 2.6.2's DXBC compiler
> (zlib) into thirdparty/lsfg. The provider reads the shaders from the
> player's own Lossless.dll into memory, translates them to SPIR-V and
> records the LSFG 3.1 passes into the presenter's command buffer on its
> own device: the real frame is copied into the history and the
> generated one copied out. lsfg-vk's own instance, device, fd-shared
> images and semaphores are gone; a function table replaces volk.
> 
> It stays off unless present_lsfg_dll or present_lsfg_experimental is
> set. present_lsfg_performance and present_lsfg_flow_scale pick the
> mode and flow scale. A reset only skips generation after a generated
> frame, since the pre...

**CVars definidas:** `present_lsfg_performance`, `present_lsfg_flow_scale`

**Arquivos alterados (116):** `cmake/rexglue_install.cmake`, `include/rex/ui/vulkan/frame_generator.h`, `src/ui/CMakeLists.txt`, `src/ui/vulkan/vulkan_lsfg_frame_generator.cpp`, `thirdparty/CMakeLists.txt`, `thirdparty/lsfg/CMakeLists.txt`, `thirdparty/lsfg/README.md`, `thirdparty/lsfg/dxbc/LICENSE` (+108 arquivos)

## Onde funcionou

não documentado

## Jogos

Forza Horizon (Xbox 360)

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit cf2824ff09)` (sem numeração, commit `cf2824ff09`, Mon, 16 Nov 2026 16:47:20 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/ui/vulkan/frame_generator.h: Arquivo ou diretório inexistente; erro: falha no patch: src/ui/CMakeLists.txt:156`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0427-shiftglue-lsfg31-frame-generation-dll/X360-0427-shiftglue-lsfg31-frame-generation-dll.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0427-shiftglue-lsfg31-frame-generation-dll/X360-0427-shiftglue-lsfg31-frame-generation-dll.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `present_lsfg_performance`, `present_lsfg_flow_scale`. Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
