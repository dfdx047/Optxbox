# X360-0103 — Mali skip crashing vertex shaders

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0103-mali-skip-crashing-vertex-shaders.patch](./X360-0103-mali-skip-crashing-vertex-shaders.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_readback_resolve`: Read render-to-texture results on the CPU

**Notas técnicas presentes no código do patch:**
- Project SwordMan: vertex shaders que derrubam o driver ao criar o pipeline.
- MGR no RG Cube (Mali-G57 r40p0): pipelines so de profundidade.

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

Aparelhos: Anbernic RG Cube (Mali-G57); GPUs: Mali-G57

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0103-mali-skip-crashing-vertex-shaders.patch` (nº original `0103`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0103-mali-skip-crashing-vertex-shaders.patch` (nº original `0103`, commit `c9e1762`, 2026-10-20)
- **Dragon-Burst**: `patches/0103-mali-skip-crashing-vertex-shaders.patch` (nº original `0103`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+45)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:5090; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+40 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0103-mali-skip-crashing-vertex-shaders/X360-0103-mali-skip-crashing-vertex-shaders.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0103-mali-skip-crashing-vertex-shaders/X360-0103-mali-skip-crashing-vertex-shaders.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0103`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_skip_vertex_shaders`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
