# X360-0310 — Zandatsu (27/10): a GPU reinicia sem o jogo fechar.

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0310-plume-android-gpu-reset-gate.patch](./X360-0310-plume-android-gpu-reset-gate.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (27/10): a GPU reinicia sem o jogo fechar.


> Zandatsu (27/10): a GPU reinicia sem o jogo fechar.
> 
> No RP5 com o Turnip MrPurple T19 o kgsl recupera de um hang da GPU e o submit seguinte cai dentro do driver
> (SIGSEGV em kgsl_queue_submit). O app (app/src/main/cpp/gpu_reset.cpp) vigia o faultcount do kgsl; aqui o plume
> chama zandatsu_gpu_gate() antes de cada vkQueueSubmit e vkQueuePresentKHR (a thread fica parada quando o app ja
> sabe do hang, ate o app voltar ao launcher) e zandatsu_gpu_lost() em cada VK_ERROR_DEVICE_LOST (submit, espera de
> fence, acquire, present). So no Android.

**Arquivos alterados (1):** `app/thirdparty/plume/plume_vulkan.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); Drivers: Turnip MrPurple T19, Driver Vulkan do sistema, KGSL (Adreno) *(evidência: ProjectSwordMan/docs/TARDE_2026-10-27.md#L37)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: ProjectSwordMan/docs/TARDE_2026-10-27.md#L37)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0026-plume-android-gpu-reset-gate.patch` (nº original `0026`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0026-plume-android-gpu-reset-gate.patch` (nº original `0026`, commit `0089ee3`, 2026-10-27)
- **Dragon-Burst**: `patches/renut/0026-plume-android-gpu-reset-gate.patch` (nº original `0026`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0026-plume-android-gpu-reset-gate.patch` (nº original `0026`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0026-plume-android-gpu-reset-gate.patch` (nº original `0026`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0310-plume-android-gpu-reset-gate/X360-0310-plume-android-gpu-reset-gate.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0310-plume-android-gpu-reset-gate/X360-0310-plume-android-gpu-reset-gate.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0026`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
