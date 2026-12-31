# X360-0323 — Zandatsu (Android): o teste "frame 2D" do widescreen na thread de render, 12/11 (POCO X6 Pro, "pu...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0323-widescreen-2d-test-on-render-thread.patch](./X360-0323-widescreen-2d-test-on-render-thread.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android): o teste "frame 2D" do widescreen na thread de render, 12/11 (POCO X6 Pro, "pulos" no ultrawide).


> Zandatsu (Android): o teste "frame 2D" do widescreen na thread de render, 12/11 (POCO X6 Pro, "pulos" no ultrawide).
> - O numero de draws alargados de um frame era lido no Swap (thread do jogo), com a thread de render atrasada: um frame
>   de jogo podia contar menos de 8 e sair um frame em 16:9 com barras. Agora lido no QueueFrame (thread de render).
> - Contados todos os draws num alvo alargado, tambem os de viewport reaproveitado (sa2_renut_chain_reuse).
> - 2D so depois de 3 frames seguidos; log das trocas (ate 40).

**Arquivos alterados (2):** `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/d3d/hooks/device.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6); GPUs: Mali-G615 MC6 *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L17, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L45, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L211)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L17, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L45, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L211)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0039-widescreen-2d-test-on-render-thread.patch` (nº original `0039`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0039-widescreen-2d-test-on-render-thread.patch` (nº original `0039`, commit `da4d64a`, 2026-11-12)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/d3d/hooks/device.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0323-widescreen-2d-test-on-render-thread/X360-0323-widescreen-2d-test-on-render-thread.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0323-widescreen-2d-test-on-render-thread/X360-0323-widescreen-2d-test-on-render-thread.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0039`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
