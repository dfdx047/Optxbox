# X360-0470 — Renut: escala nativa de resolução 900p (1600x900, fator 5/4 = 1.25x, código 7)

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0470-renut-900p-resolution-scale.patch](./X360-0470-renut-900p-resolution-scale.patch)

## O que corrige

**CVars / flags:** `sa2_render_height_handheld` (valor `900`)

Substitui o slot não usado de código `7` (antigo Banjo AO `4/3`) na tabela de escalas do Renut Android por `5/4` (`1.25x`, `1600×900`), atualizando simultaneamente `render_scale.h`, `surfaces.cpp` e a tabela de shader `renutTextureScale` em `shader_common.h` para completar a grade de 9 opções (`Tela, 360p, 480p, 540p, 720p, 900p, 1080p, 2K, 4K`).

**Arquivos alterados:** `app/src/renut_engine/gpu/render/render_scale.h`, `app/src/renut_engine/gpu/render/surfaces.cpp`, `app/src/renut_engine/gpu/shaders/shader_common.h`

## Onde funcionou

POCO X6 Pro 5G, Xiaomi Mi A3, AYN Odin 3 *(evidência: Dragon-Burst/CHANGELOG.md v0.2.3, commit e1b2672)*

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: `patches/renut/0135-renut-900p-resolution-scale.patch` (nº original `0135`, commit `e1b2672`, 2026-12-25)

## Base

- **Camada alvo:** Renut (`app/src/renut_engine/gpu/`, base `mgr-nx-deko` `ba1a837d`)
- **Verificação `git apply --check` na base `rexglue-sdk` `465f9ef`:** `precisa de ajuste` (camada Renut fora do SDK)
- **Verificação `git apply --check` na sequência `Dragon-Burst/patches/renut/` (`ba1a837d`):** **aplica limpo**.

## Relações

- **Nota:** como altera `shader_common.h`, exige recompilar os shaders/contentores SPIR-V do Renut após aplicar.

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0470-renut-900p-resolution-scale/X360-0470-renut-900p-resolution-scale.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0470-renut-900p-resolution-scale/X360-0470-renut-900p-resolution-scale.patch
```

## Como verificar

Recompilar os shaders do Renut, selecionar `900p` na launcher ou menu lateral in-game e confirmar renderização `1600×900` sem artefatos de escala.

## Status

`validado`

## Riscos

Se os shaders SPIR-V do Renut não forem recompilados após mudar `shader_common.h`, a escala 900p usará fator `4/3` em vez de `5/4`.
