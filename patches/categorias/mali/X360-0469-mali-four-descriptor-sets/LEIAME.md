# X360-0469 — Renut: layout mesclado de 4 descriptor sets em qualquer GPU não-Turnip com maxBoundDescriptorSets < 5 (Mali-G52/G57)

- **Categoria:** `mali` (Correções específicas para GPUs ARM Mali e PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0469-mali-four-descriptor-sets.patch](./X360-0469-mali-four-descriptor-sets.patch)

## O que corrige

**CVars / flags:** nenhuma

Generaliza a seleção de `SetDrawSetsCompact()` e `SetDrawSetsMerged(true)` para qualquer driver Vulkan não-Turnip (incluindo drivers ARM Mali stock como Mali-G52/G57/G615) que reporte `maxBoundDescriptorSets < 5` ou `< 8`, em vez de restringir o fallback de 4 sets apenas a drivers Qualcomm Adreno.

**Arquivos alterados:** `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

ARM Mali (Mali-G52, Mali-G57, Mali-G615 MC6 / POCO X6 Pro 5G) *(evidência: Dragon-Burst/patches/renut/0130-mali-four-descriptor-sets.patch, commit 4f7afa9)*

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball: Raging Blast 2

## De onde veio

- **Dragon-Burst**: `patches/renut/0130-mali-four-descriptor-sets.patch` (nº original `0130`, commit `4f7afa9`, 2026-12-25; baseado em Dragon Blast Issue #13)

## Base

- **Camada alvo:** Renut (`app/src/renut_engine/gpu/backend/video.cpp`, base `mgr-nx-deko` `ba1a837d`)
- **Verificação `git apply --check` na base `rexglue-sdk` `465f9ef`:** `precisa de ajuste` (camada Renut fora do SDK)
- **Verificação `git apply --check` na sequência `Dragon-Burst/patches/renut/` (`ba1a837d`):** **aplica limpo**.

## Relações

- **Relações:** estende `X360-0361` (`qualcomm-driver-four-descriptor-sets`) e `X360-0371` (`qualcomm-driver-compact-sets`) para GPUs ARM Mali.

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0469-mali-four-descriptor-sets/X360-0469-mali-four-descriptor-sets.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0469-mali-four-descriptor-sets/X360-0469-mali-four-descriptor-sets.patch
```

## Como verificar

Executar Renut em driver Mali com `maxBoundDescriptorSets == 4` e confirmar no log `Draw layout: textures and samplers in one set, 4 sets` sem erro em `vkCreatePipelineLayout`.

## Status

`validado`

## Riscos

Altera apenas a condição de seleção do layout de descritores para drivers não-Turnip com `< 8` / `< 5` sets.
