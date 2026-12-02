# X360-0341 — Zandatsu (Android, Mali Phase 5B+++): read SharedConstants from dynamic UBO (set 7, remapped to s...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0341-point-sprite-gs-ubo.patch](./X360-0341-point-sprite-gs-ubo.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Mali Phase 5B+++): read SharedConstants from dynamic UBO (set 7, remapped to set 4


> Zandatsu (Android, Mali Phase 5B+++): read SharedConstants from dynamic UBO (set 7, remapped to set 4
> when compact sets are active) in point_sprite_gs.hlsl instead of vk::RawBufferLoad (PhysicalStorageBuffer).
> Fixes deterministic SIGSEGV at 0x40 in libGLES_mali.so cmpbe_v2_compile_multiple_shaders on Mali-G57/G615/G78
> (issues #47, #83, #101) while preserving point sprites and geometry shaders on both Mali and Adreno.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/shaders/host/point_sprite_gs.hlsl`

## Onde funcionou

GPUs: Adreno, Mali-G57

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0057-point-sprite-gs-ubo.patch` (nº original `0057`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0057-point-sprite-gs-ubo.patch` (nº original `0057`, commit `4f2546b`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/shaders/host/point_sprite_gs.hlsl: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0341-point-sprite-gs-ubo/X360-0341-point-sprite-gs-ubo.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0341-point-sprite-gs-ubo/X360-0341-point-sprite-gs-ubo.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0057`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
