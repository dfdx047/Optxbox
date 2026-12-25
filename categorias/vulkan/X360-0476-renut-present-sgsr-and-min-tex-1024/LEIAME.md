# X360-0476 — Renut: upscaler Qualcomm SGSR 1.0 (Fast/HQ) em passe único + `kMinTextureDescriptorCount = 1024`

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0476-renut-present-sgsr-and-min-tex-1024.patch](./X360-0476-renut-present-sgsr-and-min-tex-1024.patch)

## O que corrige

**CVars / flags:** `present_effect` (`sgsr`, `sgsr_hq`), `swordman_renut_sgsr_sharpness` (`0.0..2.0`, padrão `1.0`)

1. Integra os shaders espaciais Qualcomm **Snapdragon Game Super Resolution (SGSR 1.0)** em passe único diretamente no pipeline de apresentação do Renut (`present_sgsr_ps.hlsl` modo Fast e `present_sgsr_hq_ps.hlsl` modo Quality), com controle ao vivo de nitidez via `swordman_renut_sgsr_sharpness`.
2. Reduz `kMinTextureDescriptorCount` de `2048` para `1024` para permitir inicialização do Renut em GPUs ARM Mali de entrada (ex.: Mali-G52 MC2) que reportam `maxPerStageDescriptorSampledImages < 2048`.

**Arquivos alterados:** `app/src/renut_engine/gpu/backend/present.cpp`, `app/src/renut_engine/gpu/backend/video.cpp`, `app/src/renut_engine/gpu/backend/host_shaders/present_sgsr_ps.hlsl`, `app/src/renut_engine/gpu/backend/host_shaders/present_sgsr_hq_ps.hlsl`

## Onde funcionou

não documentado *(em validação de bancada no DragonFury v0.9.0)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/renut/0227-renut-present-sgsr-and-min-tex-1024.patch` (2026-12-25)

## Base

- **Camada alvo:** Renut (`app/src/renut_engine/gpu/`, base `mgr-nx-deko` `ba1a837d` + série `DragonFury/patches/renut/0200..0226`)
- **Verificação `git apply --check` na base `rexglue-sdk` `465f9ef`:** `precisa de ajuste` (camada Renut fora do SDK)
- **Verificação `git apply --check` na sequência `DragonFury/patches/renut/`:** **aplica limpo**.

## Relações

- **Nota:** exige compilar os dois novos shaders de host (`present_sgsr_ps.hlsl` e `present_sgsr_hq_ps.hlsl`) para `host_shaders/*.spirv.h` (ex.: `tools/renut-shaders.sh --force`) e adicionar `"sgsr"` / `"sgsr_hq"` na lista `.allowed(...)` da CVar `present_effect` do SDK.

## Como aplicar

```bash
cd <raiz-do-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0476-renut-present-sgsr-and-min-tex-1024/X360-0476-renut-present-sgsr-and-min-tex-1024.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0476-renut-present-sgsr-and-min-tex-1024/X360-0476-renut-present-sgsr-and-min-tex-1024.patch
```

## Como verificar

Recompilar os shaders de host do Renut, selecionar `present_effect = sgsr` ou `sgsr_hq` e ajustar `swordman_renut_sgsr_sharpness` ao vivo verificando nitidez nas bordas sem artefatos.

## Status

`experimental`

## Riscos

Sem compilar `present_sgsr_ps.spirv.h` e `present_sgsr_hq_ps.spirv.h`, o build C++ falhará no `#include`.
