# X360-0478 — SDK ImGuiDrawer: suporte a `VtxOffset` (>65.535 vértices) e callbacks de blend aditivo

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** `rexglue-sdk` (`src/ui/imgui_drawer.cpp`, `include/rex/ui/imgui_drawer.h`)
- **Arquivo do patch:** [X360-0478-sdk-imgui-drawer-vtxoffset-and-additive.patch](./X360-0478-sdk-imgui-drawer-vtxoffset-and-additive.patch)

## O que corrige

1. Habilita `ImGuiBackendFlags_RendererHasVtxOffset` no `ImGuiDrawer` e particiona automaticamente os batches de `ImmediateDraw` sempre que `cmd.VtxOffset` muda, ajustando `vertices` e `vertex_count` por faixa. Sem isso, cenas ImGui com mais de 65.535 vértices (ex.: modelos 3D em overlay com `ImDrawIdx` de 16 bits) corrompem vértices e UVs.
2. Expõe callbacks públicos `rex::ui::kImDrawBlendAdditive` e `rex::ui::kImDrawBlendAlpha` para alternar `ImmediateDraw::additive` por comando de desenho.

**Arquivos alterados:** `include/rex/ui/imgui_drawer.h`, `src/ui/imgui_drawer.cpp`

## Onde funcionou

- **AYN Odin 3** (Snapdragon 8 Elite / Adreno 830, Android 15): tabuleiro 3D Dragon World (Budokai 2 PS2) e overlays ImGui do Dragon HUB sem corrupção de vértices/UVs a **60.00 FPS**.
- **POCO X6 Pro** (Dimensity 8300-Ultra / Mali-G615 MC6, Android 16): Dragon HUB e Tag Team em PT-BR a **60.00 FPS**.

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/0084-imgui-drawer-vtxoffset-and-additive.patch` (2026-12-25)

## Base

- **Camada alvo:** `rexglue-sdk` 0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `rexglue-sdk` `f5337cd`:** **aplica limpo**.

## Relações

- **Requer:** campo `bool additive = false;` em `rex::ui::ImmediateDraw` (`include/rex/ui/immediate_drawer.h`).
- **Complementar a:** [`X360-0477`](../X360-0477-renut-overlay-drawer-additive-and-wrap/LEIAME.md) (implementa o pipeline aditivo no `OverlayDrawer` do Renut).

## Como aplicar

```bash
cd <raiz-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0478-sdk-imgui-drawer-vtxoffset-and-additive/X360-0478-sdk-imgui-drawer-vtxoffset-and-additive.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0478-sdk-imgui-drawer-vtxoffset-and-additive/X360-0478-sdk-imgui-drawer-vtxoffset-and-additive.patch
```

## Como verificar

Desenhar uma `ImDrawList` com mais de 65.535 vértices (usando `VtxOffset > 0`) e comandos com `AddCallback(rex::ui::kImDrawBlendAdditive, nullptr)` e confirmar geometria íntegra e blending correto.

## Status

`validado`

## Riscos

Se o backend de `ImmediateDrawer` ignorar `draw.additive`, os comandos aditivos cairão silenciosamente para alpha blend padrão sem causar crash.
