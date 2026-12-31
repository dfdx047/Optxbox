# X360-0213 — Lifecycle turnip fx render area

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0213-lifecycle-turnip-fx-render-area.patch](./X360-0213-lifecycle-turnip-fx-render-area.patch)

## O que corrige

**CVars definidas:** `dbz3_rt_elide_depth_resolves`, `dbz3_tight_render_area`, `dbz3_vk_turnip_single_shared_buffer`

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (dbz3_tight_render_area): area realmente desenhada no passe atual (uniao dos
- scissors / retangulos dos draws). No fim do passe a renderArea gravada no buffer diferido
- passa a ser esta, em vez da imagem inteira do render target (1280x2048 para um ecra de
- 1280x720): num GPU de tiles a carga/gravacao dos tiles e proporcional a renderArea.
- DBZ3-Android: renderArea do primeiro inicio de passe (BeginRenderPass/BeginRendering)

**Arquivos alterados (13):** `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/deferred_command_buffer.h`, `include/rex/ui/surface_android.h`, `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/deferred_command_buffer.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp` (+5 arquivos)

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx, ARM Mali, Samsung Xclipse; Drivers: Mesa Turnip, Driver Vulkan do sistema, KGSL (Adreno) *(evidência: DragonFury/docs/ESTADO.md#L851, DragonFury/docs/ESTADO.md#L869, DragonFury/docs/ESTADO.md#L874)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/docs/ESTADO.md#L851, DragonFury/docs/ESTADO.md#L869, DragonFury/docs/ESTADO.md#L874)*

## De onde veio

- **DragonFury**: `patches/0049-lifecycle-turnip-fx-render-area.patch` (nº original `0049`, commit `269c931`, 2026-10-15)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/command_processor.h:812; erro: include/rex/graphics/vulkan/command_processor.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0213-lifecycle-turnip-fx-render-area/X360-0213-lifecycle-turnip-fx-render-area.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_elide_depth_resolves`, `dbz3_tight_render_area`, `dbz3_vk_turnip_single_shared_buffer`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
