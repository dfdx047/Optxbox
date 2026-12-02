# X360-0345 — Zandatsu (Android, Phase 5D++): skip point_sprite_gs on Mali GPUs (vendor 0x13B5) only.

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0345-mali-no-point-sprite-gs.patch](./X360-0345-mali-no-point-sprite-gs.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 5D++): skip point_sprite_gs on Mali GPUs (vendor 0x13B5) only.


> Zandatsu (Android, Phase 5D++): skip point_sprite_gs on Mali GPUs (vendor 0x13B5) only.
> libGLES_mali.so cmpbe_v2_compile_multiple_shaders crashes deterministically with SIGSEGV at 0x40 on
> point-topology geometry shaders (vs 937F4E320E232406 / ps 1995A5D0668660EE) on Mali-G57/G615/G78
> (issues #47, #83, #101). Keeps rectangle_list_gs on Mali and both geometry shaders on Adreno.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

GPUs: Adreno, Mali-G57

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0061-mali-no-point-sprite-gs.patch` (nº original `0061`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0061-mali-no-point-sprite-gs.patch` (nº original `0061`, commit `6023d49`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0345-mali-no-point-sprite-gs/X360-0345-mali-no-point-sprite-gs.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0345-mali-no-point-sprite-gs/X360-0345-mali-no-point-sprite-gs.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0061`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
