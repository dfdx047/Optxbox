# X360-0311 — Zandatsu (27/10, branch perf/tiler): clears do alvo inteiro viram loadOp CLEAR (GPUs por blocos)...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0311-plume-clear-load-op.patch](./X360-0311-plume-clear-load-op.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (27/10, branch perf/tiler): clears do alvo inteiro viram loadOp CLEAR (GPUs por blocos) + contadores dos passes.


> Zandatsu (27/10, branch perf/tiler): clears do alvo inteiro viram loadOp CLEAR (GPUs por blocos) + contadores dos passes.
> - O plume abre todos os passes com loadOp LOAD: a Mali e o Adreno em GMEM leem o alvo inteiro da memoria no inicio de
>   cada passe. Quando o primeiro comando do passe e um clear do alvo inteiro, essa leitura nao serve: o passe abre com uma
>   variante do render pass (mesmos formatos, compativel com o framebuffer) com loadOp CLEAR e o valor do clear, sem o
>   vkCmdClearAttachments. Clears parciais e clears depois de draws ficam como antes. swordman_renut_clear_fold = false
>   desliga (src/renut_glue.cpp).
> - Linhas "[renut] passes:" e "[renut] texturas:" a cada 10 s: passes...

**Arquivos alterados (4):** `app/thirdparty/plume/plume_vulkan.h`, `app/thirdparty/plume/plume_vulkan.cpp`, `app/src/renut_engine/gpu/banjo_renut_tuning.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno, ARM Mali *(evidência: ProjectSwordMan/docs/TARDE_2026-10-27.md#L16, Dragon-Burst/docs/renut/PROGRESSO.md#L228)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: ProjectSwordMan/docs/TARDE_2026-10-27.md#L16, Dragon-Burst/docs/renut/PROGRESSO.md#L228)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0027-plume-clear-load-op.patch` (nº original `0027`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0027-plume-clear-load-op.patch` (nº original `0027`, commit `d54e497`, 2026-10-27)
- **Dragon-Burst**: `patches/renut/0106-plume-clear-load-op.patch` (nº original `0106`, commit `cd129ce`, 2026-10-28)
- **DragonBlast**: `patches/renut/0106-plume-clear-load-op.patch` (nº original `0106`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0106-plume-clear-load-op.patch` (nº original `0106`, commit `89ef2e4`, 2026-10-30)

**Diferenças entre origens:**
- Variante em Dragon-Burst/patches/renut/0106-plume-clear-load-op.patch (25455 B), DragonBlast/patches/renut/0106-plume-clear-load-op.patch (25455 B), DragonFury/patches/renut/0106-plume-clear-load-op.patch (25455 B): diff diferente (-3 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.h: Arquivo ou diretório inexistente; erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0311-plume-clear-load-op/X360-0311-plume-clear-load-op.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0311-plume-clear-load-op/X360-0311-plume-clear-load-op.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0027`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
