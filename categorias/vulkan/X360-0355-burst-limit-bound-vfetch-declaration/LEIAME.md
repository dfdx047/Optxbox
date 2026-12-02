# X360-0355 — Dragon Burst (2026-10-27): Burst Limit's declaration-less draws (Renut M2).

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0355-burst-limit-bound-vfetch-declaration.patch](./X360-0355-burst-limit-bound-vfetch-declaration.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Burst (2026-10-27): Burst Limit's declaration-less draws (Renut M2).


> Dragon Burst (2026-10-27): Burst Limit's declaration-less draws (Renut M2).
> 
> The 2D quads (BeginVertices: logos, title, menus) draw with no vertex declaration set: the XDK 6683 Direct3D bound
> the vertex shader to one at an earlier draw (0x820B06F8 -> 0x820B05B8 / 0x820B0398), patching its vfetch
> instructions in guest memory. The container's own vfetches are unpatched (format 0), so these draws fell to
> NoDeclaration and wrote nothing. The draw now reads the inputs from the shader object's patched microcode
> (PatchedFetchDeclarationLocked), before the container fallback.

**Arquivos alterados (3):** `app/src/renut_engine/gpu/d3d/hooks/shader.cpp`, `app/src/renut_engine/gpu/guest/resources.h`, `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: Dragon-Burst/docs/renut/PROGRESSO.md#L74)*

## De onde veio

- **Dragon-Burst**: `patches/renut/0101-burst-limit-bound-vfetch-declaration.patch` (nº original `0101`, commit `7978cce`, 2026-10-27)
- **DragonBlast**: `patches/renut/0101-burst-limit-bound-vfetch-declaration.patch` (nº original `0101`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0101-burst-limit-bound-vfetch-declaration.patch` (nº original `0101`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/d3d/hooks/shader.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/guest/resources.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0355-burst-limit-bound-vfetch-declaration/X360-0355-burst-limit-bound-vfetch-declaration.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0355-burst-limit-bound-vfetch-declaration/X360-0355-burst-limit-bound-vfetch-declaration.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0101`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
