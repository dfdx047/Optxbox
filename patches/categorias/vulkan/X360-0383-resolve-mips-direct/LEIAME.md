# X360-0383 — Dragon Fury renut/0210: a scaled resolve with one host mip level (1.5x, 2x) draws level 1 straigh...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0383-resolve-mips-direct.patch](./X360-0383-resolve-mips-direct.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Fury renut/0210: a scaled resolve with one host mip level (1.5x, 2x) draws level 1 straight into the texture,


> Dragon Fury renut/0210: a scaled resolve with one host mip level (1.5x, 2x) draws level 1 straight into the texture,
> through a framebuffer over that level (plume: the framebuffer takes the view's level size, and levelBarrier moves one
> level between layouts), instead of into a scratch target copied into it afterwards. At 1080p a Budokai 3 fight frame
> has 15 such resolves, six of them full screen. swordman_renut_resolve_mips_direct = false goes back to the copy.

**CVars definidas:** `swordman_renut_resolve_mips_direct`

**Arquivos alterados (6):** `app/thirdparty/plume/plume_render_interface.h`, `app/thirdparty/plume/plume_vulkan.h`, `app/thirdparty/plume/plume_vulkan.cpp`, `app/src/renut_engine/gpu/render/textures.h`, `app/src/renut_engine/gpu/render/textures.cpp`, `app/src/renut_engine/gpu/banjo_renut_record.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali, Samsung Xclipse

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/renut/0210-resolve-mips-direct.patch` (nº original `0210`, commit `5596475`, 2026-11-28)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_render_interface.h: Arquivo ou diretório inexistente; erro: app/thirdparty/plume/plume_vulkan.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0383-resolve-mips-direct/X360-0383-resolve-mips-direct.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0383-resolve-mips-direct/X360-0383-resolve-mips-direct.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0210`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_resolve_mips_direct`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
