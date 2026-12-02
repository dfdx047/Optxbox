# X360-0334 — Zandatsu (22/11, Fase 4A Mali): transcodifica texturas BC1 (DXT1) direto para ASTC 4x4 LDR no bc_...

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0334-mali-bc1-to-astc.patch](./X360-0334-mali-bc1-to-astc.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (22/11, Fase 4A Mali): transcodifica texturas BC1 (DXT1) direto para ASTC 4x4 LDR no bc_decode_cs.


> Zandatsu (22/11, Fase 4A Mali): transcodifica texturas BC1 (DXT1) direto para ASTC 4x4 LDR no bc_decode_cs.
> - Corta 4x o tamanho em VRAM, o staging de upload e a banda de amostragem na cache L2/DRAM da Mali
>   (16 bytes/bloco em ASTC 4x4 contra 64 bytes/bloco em RGBA8).
> - cvar swordman_renut_bc_astc = auto|on|off (auto = ligado sem BC nativo e com ASTC LDR em hardware).

**CVars / opções adicionadas pelo patch:**
- `swordman_renut_bc_decode`: Renut: BC textures native, decoded on the GPU (compute) or on the CPU (cpu); auto = native where the device has BC formats, compute elsewhere

**Arquivos alterados (8):** `app/thirdparty/plume/plume_render_interface_types.h`, `app/thirdparty/plume/plume_vulkan.cpp`, `app/src/renut_engine/gpu/render/format.h`, `app/src/renut_engine/gpu/render/format.cpp`, `app/src/renut_engine/gpu/backend/video.h`, `app/src/renut_engine/gpu/backend/video.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`, `app/src/renut_engine/gpu/shaders/host/bc_decode_cs.hlsl`

## Onde funcionou

GPUs: ARM Mali

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0050-mali-bc1-to-astc.patch` (nº original `0050`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0050-mali-bc1-to-astc.patch` (nº original `0050`, commit `b3d89f5`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_render_interface_types.h: Arquivo ou diretório inexistente; erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0334-mali-bc1-to-astc/X360-0334-mali-bc1-to-astc.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0334-mali-bc1-to-astc/X360-0334-mali-bc1-to-astc.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0050`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_bc_astc`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
