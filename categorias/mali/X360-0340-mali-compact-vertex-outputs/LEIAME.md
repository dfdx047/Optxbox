# X360-0340 — Zandatsu (Android, Mali Phase 5B++): compact vertex shader outputs from 29 (Location 0..28, 120 c...

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0340-mali-compact-vertex-outputs.patch](./X360-0340-mali-compact-vertex-outputs.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Mali Phase 5B++): compact vertex shader outputs from 29 (Location 0..28, 120 components)


> Zandatsu (Android, Mali Phase 5B++): compact vertex shader outputs from 29 (Location 0..28, 120 components)
> to 14 (Location 0..13/14, <= 56 components) so every MGR shader fits within Mali's Vulkan limit
> (maxVertexOutputComponents = 64). Fixes deterministic SIGSEGV at 0x40 in libGLES_mali.so
> cmpbe_v2_compile_multiple_shaders (vs 937F4E320E232406 / ps 1995A5D0668660EE, issues #47, #83, #101)
> and cuts Mali tiler varying bandwidth in half across all 298 vertex shaders.

**Arquivos alterados (3):** `app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_recompiler.cpp`, `app/src/renut_engine/gpu/shaders/host/rectangle_list_gs.hlsl`, `app/src/renut_engine/gpu/shaders/host/point_sprite_gs.hlsl`

## Onde funcionou

GPUs: ARM Mali

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0056-mali-compact-vertex-outputs.patch` (nº original `0056`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0056-mali-compact-vertex-outputs.patch` (nº original `0056`, commit `5ce0157`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/reblue-XenosRecomp/XenosRecomp/shader_recompiler.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/shaders/host/rectangle_list_gs.hlsl: Arq`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0340-mali-compact-vertex-outputs/X360-0340-mali-compact-vertex-outputs.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0340-mali-compact-vertex-outputs/X360-0340-mali-compact-vertex-outputs.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0056`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
