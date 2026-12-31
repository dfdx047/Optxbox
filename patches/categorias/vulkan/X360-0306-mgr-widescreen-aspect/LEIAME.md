# X360-0306 — SwordMan (Android): proporcao da imagem e widescreen do MGR no Renut, 26/10.

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0306-mgr-widescreen-aspect.patch](./X360-0306-mgr-widescreen-aspect.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan (Android): proporcao da imagem e widescreen do MGR no Renut, 26/10.


> SwordMan (Android): proporcao da imagem e widescreen do MGR no Renut, 26/10.
> - swordman_aspect: original (16:9 inteiro, com barras; antes cortava ate 15% de cada borda), stretch (esticar), widescreen.
> - guest/sa2_screen.cpp: a largura da tela do jogo e a que o MGR usou ao criar o dispositivo (src/mgr_widescreen.cpp).
> - Os alvos 1280x720 da cena (o MGR cria-os a parte do dispositivo), as texturas onde os resolve, os viewports e
>   scissors de 1280 nesses alvos e os retangulos dos resolves passam a largura da tela (hor+).
> - Frames 2D (menos de 8 draws em alvos alargados: logos, videos) mostram as 1280 colunas da consola, 16:9 com barras;
>   o quad dos videos (PS 6E6A2121A431D6E8) desenha-se n...

**CVars definidas:** `swordman_aspect`

**Arquivos alterados (6):** `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/surfaces.cpp`, `app/src/renut_engine/gpu/backend/present.cpp`, `app/src/renut_engine/gpu/guest/sa2_screen.cpp`, `app/src/renut_engine/gpu/guest/widescreen.h`, `app/src/renut_engine/gpu/d3d/hooks/device.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: ARM Mali *(evidência: ProjectSwordMan/docs/DAY_2026-10-26.md#L128, Dragon-Burst/docs/renut/PROGRESSO.md#L625, DragonFury/docs/PROGRESSO.md#L129)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/DAY_2026-10-26.md#L128, Dragon-Burst/docs/renut/PROGRESSO.md#L625, DragonFury/docs/PROGRESSO.md#L129)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0022-mgr-widescreen-aspect.patch` (nº original `0022`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0022-mgr-widescreen-aspect.patch` (nº original `0022`, commit `1d741c4`, 2026-10-26)
- **Dragon-Burst**: `patches/renut/0022-mgr-widescreen-aspect.patch` (nº original `0022`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0022-mgr-widescreen-aspect.patch` (nº original `0022`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0022-mgr-widescreen-aspect.patch` (nº original `0022`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/render/surfaces.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0306-mgr-widescreen-aspect/X360-0306-mgr-widescreen-aspect.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0306-mgr-widescreen-aspect/X360-0306-mgr-widescreen-aspect.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0022`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_aspect`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
