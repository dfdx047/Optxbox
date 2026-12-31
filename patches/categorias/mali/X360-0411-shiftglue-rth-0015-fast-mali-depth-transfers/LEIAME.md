# X360-0411 — diff -ruN a/include/rex/graphics/vulkan/fh1_native_executor.h b/include/rex/graphics/vulkan/fh1_n...

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** ShiftGlue SDK (fork ReXGlue)
- **Arquivo do patch:** [X360-0411-shiftglue-rth-0015-fast-mali-depth-transfers.patch](./X360-0411-shiftglue-rth-0015-fast-mali-depth-transfers.patch)

## O que corrige

**Resumo documentado no patch:** diff -ruN a/include/rex/graphics/vulkan/fh1_native_executor.h b/include/rex/graphics/vulkan/fh1_native_executor.h

**Arquivos alterados (2):** `include/rex/graphics/vulkan/fh1_native_executor.h	2026-11-24 14:00:09.428089765 +0000`, `src/graphics/vulkan/fh1_native_executor.cpp	2026-11-24 14:00:09.428772301 +0000`

## Onde funcionou

GPUs: ARM Mali

## Jogos

não documentado

## De onde veio

- **RoadToHorizons**: `cmake/patches/shiftglue-rth-0015-fast-mali-depth-transfers.patch` (sem numeração, commit `6b162b1c`, 2026-11-24)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: include/rex/graphics/vulkan/fh1_native_executor.h: Arquivo ou diretório inexistente; erro: src/graphics/vulkan/fh1_native_executor.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0411-shiftglue-rth-0015-fast-mali-depth-transfers/X360-0411-shiftglue-rth-0015-fast-mali-depth-transfers.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0411-shiftglue-rth-0015-fast-mali-depth-transfers/X360-0411-shiftglue-rth-0015-fast-mali-depth-transfers.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (fork ReXGlue)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
