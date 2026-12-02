# X360-0198 — Souls adreno 30fps optimizations

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0198-souls-adreno-30fps-optimizations.patch](./X360-0198-souls-adreno-30fps-optimizations.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_readback_resolve`: Read render-to-texture results on the CPU
- `vulkan_async_skip_incomplete_frames`: When async shader compilation is enabled, skip presenting frames that used placeholder pipelines to avoid visible flashing
- `render_target_path_vulkan`: Vulkan render target implementation path

**Notas técnicas presentes no código do patch:**
- DBZ3-Android: modo "direto" dos render targets. Cada combinacao (base no EDRAM, pitch,
- MSAA, formato) tem a sua imagem no host; as copias entre imagens quando o jogo muda de
- configuracao sobre a mesma zona do EDRAM (as "transferencias de propriedade" do Xenia,
- 8-9 ms por frame num Adreno 650) ficam reduzidas as que levam uma limpeza feita com
- outra contagem de amostras (ver Dbz3DirectAllowsTransfer). As limpezas por resolve

**Arquivos alterados (6):** `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/util/draw.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/deferred_command_buffer.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/kernel/xboxkrnl/xboxkrnl_io.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650), Anbernic RG Cube (Mali-G57); GPUs: Adreno 650, ARM Mali *(evidência: DarkSoulsAndroid/README.md#L297)*

## Jogos

Dark Souls (DS1), Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DarkSoulsAndroid/README.md#L297)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0198-souls-adreno-30fps-optimizations.patch` (nº original `0198`, commit `40aaa52`, 2026-12-01)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `aplica limpo`
  - Standalone em `465f9ef` limpo: **aplica limpo**.

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).
- **Conflito conhecido:** exportado como diff cumulativo a partir de `465f9ef` limpo; conflita ao aplicar em cima de patches anteriores que já modificaram os mesmos arquivos (`deferred_command_buffer.h`, `command_processor.cpp`, `render_target/cache.cpp`). Requer merge manual ou extração incremental se combinado com `X360-0001`..`X360-0196`.

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0198-souls-adreno-30fps-optimizations/X360-0198-souls-adreno-30fps-optimizations.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0198-souls-adreno-30fps-optimizations/X360-0198-souls-adreno-30fps-optimizations.patch
```
Ordem: aplica de forma independente sobre `465f9ef`.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_restore_shaders`, `dbz3_rt_restore_identity_only`, `dbz3_rt_elide_restores`, `skip_overwritten_transfers`, `skip_overwritten_transfers_cutout`, `dbz3_rt_direct`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
