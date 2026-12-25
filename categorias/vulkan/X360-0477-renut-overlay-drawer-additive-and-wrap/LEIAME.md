# X360-0477 — Renut: OverlayDrawer com blend aditivo por hardware e samplers WRAP (`is_repeated`)

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (`OverlayDrawer`)
- **Arquivo do patch:** [X360-0477-renut-overlay-drawer-additive-and-wrap.patch](./X360-0477-renut-overlay-drawer-additive-and-wrap.patch)

## O que corrige

Corrige três limitações do `OverlayDrawer` do Renut ao desenhar overlays ImGui complexos (como menus customizados e telas de renderização 3D em overlay no Android):
1. Adiciona pipeline com **additive blending** (`SRC_ALPHA, ONE`) acionado por `ImmediateDraw::additive` (antes todos os draws usavam alpha blend padrão).
2. Adiciona slots de sampler com modo de endereçamento `WRAP` (`kLinearWrapSamplerSlot` / `kPointWrapSamplerSlot`) no `video.h`/`video.cpp` e respeita `is_repeated = true` em `OverlayDrawer::CreateTexture` (antes texturas repetidas ficavam presas em `CLAMP`, esticando bordas em superfícies com UV tiling).
3. Seleciona `R8G8B8A8_UNORM` no Android (`#if defined(__ANDROID__)`) em `CreateOverlayPipeline` para casar com o formato do swapchain Android do Renut (antes usava `B8G8R8A8_UNORM` fixo).

**Arquivos alterados:** `app/src/renut_engine/gpu/overlay/overlay_drawer.cpp`, `app/src/renut_engine/gpu/backend/video.h`, `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

- **AYN Odin 3** (Snapdragon 8 Elite / Adreno 830, Android 15): Gateway PS2 (Budokai 1, Budokai 2 Dragon World 3D e Infinite World) a **60.00 FPS** com blend aditivo, tiling WRAP e cores corretas (`R8G8B8A8_UNORM`).
- **POCO X6 Pro** (Dimensity 8300-Ultra / Mali-G615 MC6, Android 16): Dragon HUB e overlays ImGui PT-BR a **60.00 FPS**.

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/renut/0228-overlay-drawer-additive-blend.patch` + `patches/renut/0229-overlay-drawer-wrap-samplers.patch` + `patches/renut/0230-overlay-drawer-android-swapchain-format.patch` (2026-12-25)

## Base

- **Camada alvo:** Renut (`app/src/renut_engine/gpu/`, base `mgr-nx-deko` `ba1a837d` + série `DragonFury/patches/renut/0200..0227`)
- **Verificação `git apply --check` na base `rexglue-sdk` `465f9ef`:** `precisa de ajuste` (camada Renut fora do SDK)
- **Verificação `git apply --check` na sequência `DragonFury/patches/renut/`:** **aplica limpo**.

## Relações

- **Complementar a:** [`X360-0478`](../X360-0478-sdk-imgui-drawer-vtxoffset-and-additive/LEIAME.md) (expõe `ImmediateDraw::additive` e callbacks `kImDrawBlendAdditive` no `ImGuiDrawer` do SDK).

## Como aplicar

```bash
cd <raiz-do-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0477-renut-overlay-drawer-additive-and-wrap/X360-0477-renut-overlay-drawer-additive-and-wrap.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0477-renut-overlay-drawer-additive-and-wrap/X360-0477-renut-overlay-drawer-additive-and-wrap.patch
```

## Como verificar

Renderizar um overlay ImGui usando texturas com `is_repeated = true` (UV > 1.0) e efeitos aditivos (`kImDrawBlendAdditive`) e confirmar tiling limpo e brilho aditivo correto.

## Status

`validado`

## Riscos

Aumenta `kReservedSamplerSlots` no heap de samplers do Renut em 2 entradas; conferir se o código do jogo não fixa índices absolutos de sampler abaixo do novo limite.
