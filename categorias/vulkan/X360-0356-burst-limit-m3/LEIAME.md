# X360-0356 — Dragon Burst (2026-10-27): Burst Limit in game (Renut M3).

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0356-burst-limit-m3.patch](./X360-0356-burst-limit-m3.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst (2026-10-27): Burst Limit in game (Renut M3).


> Dragon Burst (2026-10-27): Burst Limit in game (Renut M3).
> 
> Diagnostics: the guest texture formats Burst Limit samples, once each ([db-tex]), and the texture behind each fetch
> slot of the draws banjo_renut_diag_draw_log_s logs.

**Arquivos alterados (2):** `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **Dragon-Burst**: `patches/renut/0102-burst-limit-m3.patch` (nº original `0102`, commit `6bc7cf2`, 2026-10-27)
- **DragonBlast**: `patches/renut/0102-burst-limit-m3.patch` (nº original `0102`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0102-burst-limit-m3.patch` (nº original `0102`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/render/textures.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0356-burst-limit-m3/X360-0356-burst-limit-m3.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0356-burst-limit-m3/X360-0356-burst-limit-m3.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0102`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
