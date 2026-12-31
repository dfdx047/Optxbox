# X360-0385 — Dragon Fury renut/0212: dynamic bindless texture descriptor count (2048-8192) and D24_UNORM_S8_UI...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0385-android-gpu-compat-and-tuning.patch](./X360-0385-android-gpu-compat-and-tuning.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Fury renut/0212: dynamic bindless texture descriptor count (2048-8192) and D24_UNORM_S8_UINT fallback when a


> Dragon Fury renut/0212: dynamic bindless texture descriptor count (2048-8192) and D24_UNORM_S8_UINT fallback when a
> Vulkan driver lacks D32_SFLOAT_S8_UINT, so mid-range Mali and Adreno drivers with lower update-after-bind limits or
> D24S8-only depth can run Renut.

**Arquivos alterados (7):** `app/src/renut_engine/gpu/backend/video.h`, `app/src/renut_engine/gpu/backend/video.cpp`, `app/src/renut_engine/gpu/backend/present.cpp`, `app/src/renut_engine/gpu/render/pipeline.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`, `app/src/renut_engine/gpu/render/format.h`, `app/src/renut_engine/gpu/render/format.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali, Samsung Xclipse *(evidência: DragonFury/CHANGELOG.md#L12)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L12)*

## De onde veio

- **DragonFury**: `patches/renut/0212-android-gpu-compat-and-tuning.patch` (nº original `0212`, commit `5596475`, 2026-11-28)
- **Dragon-Burst**: `patches/renut/0133-android-gpu-compat-dynamic-descriptors.patch` (nº original `0133`, commit `4f7afa9`, 2026-12-25 — reduz o piso `kMinTextureDescriptorCount` de `2048` para `1024` para melhor compatibilidade com GPUs Mali-G52 e drivers móveis com menos descritores)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.h: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0385-android-gpu-compat-and-tuning/X360-0385-android-gpu-compat-and-tuning.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0385-android-gpu-compat-and-tuning/X360-0385-android-gpu-compat-and-tuning.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0212`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
