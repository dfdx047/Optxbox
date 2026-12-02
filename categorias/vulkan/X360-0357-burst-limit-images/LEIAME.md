# X360-0357 — Dragon Burst (2026-10-27): Burst Limit in game, image diagnostics (Renut M3).

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0357-burst-limit-images.patch](./X360-0357-burst-limit-images.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst (2026-10-27): Burst Limit in game, image diagnostics (Renut M3).


> Dragon Burst (2026-10-27): Burst Limit in game, image diagnostics (Renut M3).
> 
> The [drawlog] texture lines name the fetch constant swizzle, exponent adjust, signs and number format.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2

## De onde veio

- **Dragon-Burst**: `patches/renut/0103-burst-limit-images.patch` (nº original `0103`, commit `2921198`, 2026-10-27)
- **DragonBlast**: `patches/renut/0103-burst-limit-images.patch` (nº original `0103`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0103-burst-limit-images.patch` (nº original `0103`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0357-burst-limit-images/X360-0357-burst-limit-images.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0357-burst-limit-images/X360-0357-burst-limit-images.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0103`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
