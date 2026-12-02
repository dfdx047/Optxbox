# X360-0382 — Dragon Fury renut/0209: the host mip levels of scaled resolves take one bilinear sample a texel (...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0382-resolve-mips-bilinear.patch](./X360-0382-resolve-mips-bilinear.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Fury renut/0209: the host mip levels of scaled resolves take one bilinear sample a texel (on the corner of the


> Dragon Fury renut/0209: the host mip levels of scaled resolves take one bilinear sample a texel (on the corner of the
> 2x2 block) instead of four Loads, for the formats every Vulkan device filters linearly. Same average; a quarter of the
> texture operations, which bounded the pass on the Poco X6 Pro (Mali-G615): 4.7 ms a frame of a Budokai 3 fight at 1080p.
> swordman_renut_resolve_mips_bilinear = false goes back to the Loads.

**CVars definidas:** `swordman_renut_resolve_mips_bilinear`

**Arquivos alterados (2):** `app/src/renut_engine/gpu/render/textures.cpp`, `app/src/renut_engine/gpu/shaders/host/texture_mip_ps.hlsl`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6); GPUs: Adreno, Mali-G615 MC6, Samsung Xclipse

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/renut/0209-resolve-mips-bilinear.patch` (nº original `0209`, commit `5596475`, 2026-11-28)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/textures.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/shaders/host/texture_mip_ps.hlsl: Arquivo ou diretório inexiste`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0382-resolve-mips-bilinear/X360-0382-resolve-mips-bilinear.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0382-resolve-mips-bilinear/X360-0382-resolve-mips-bilinear.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0209`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_resolve_mips_bilinear`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
