# X360-0102 — Mali empty fs depth only

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0102-mali-empty-fs-depth-only.patch](./X360-0102-mali-empty-fs-depth-only.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_ignore_fetch_lod_bias`: Dragon Burst (diagnostico): ignora o LOD bias dos fetch constants das texturas

**Notas técnicas presentes no código do patch:**
- Project SwordMan: fragment shader vazio para pipelines so de profundidade (Mali).
- Project SwordMan: fragment shader vazio para os pipelines so de profundidade (Mali).
- Project SwordMan: Mali - nunca um pipeline sem fragment shader.

**Arquivos alterados (2):** `include/rex/graphics/vulkan/pipeline_cache.h`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

GPUs: ARM Mali

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0102-mali-empty-fs-depth-only.patch` (nº original `0102`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0102-mali-empty-fs-depth-only.patch` (nº original `0102`, commit `d538512`, 2026-10-19)
- **Dragon-Burst**: `patches/0102-mali-empty-fs-depth-only.patch` (nº original `0102`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0036, X360-0009, X360-0011, X360-0025, X360-0064 (+3)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/pipeline_cache.cpp:69; erro: src/graphics/vulkan/pipeline_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0036` (`spec-texture-signs-implicit-lod`), `X360-0009` (`vulkan-driver-pipeline-cache`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0064` (`ignore-fetch-lod-bias-diagnostic`), `X360-0074` (`rit-bgra-rt-direct-switches`), `X360-0077` (`keep-depth-to-color-per-driver-cache`), `X360-0090` (`vulkan-below-1x`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0102-mali-empty-fs-depth-only/X360-0102-mali-empty-fs-depth-only.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0102-mali-empty-fs-depth-only/X360-0102-mali-empty-fs-depth-only.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0102`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_empty_fs_for_depth_only`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
