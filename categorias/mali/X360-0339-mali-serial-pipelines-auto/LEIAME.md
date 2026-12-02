# X360-0339 — Zandatsu (Android, Phase 5B+): serialize vkCreateGraphicsPipelines by default on Mali/Immortalis

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0339-mali-serial-pipelines-auto.patch](./X360-0339-mali-serial-pipelines-auto.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 5B+): serialize vkCreateGraphicsPipelines by default on Mali/Immortalis


> Zandatsu (Android, Phase 5B+): serialize vkCreateGraphicsPipelines by default on Mali/Immortalis
> (swordman_renut_serial_pipelines = auto). Prevents SIGSEGV at 0x40 inside libGLES_mali.so
> cmpbe_v2_compile_multiple_shaders under concurrent pipeline builds (issues #47, #83, #101).

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/pipeline.cpp`

## Onde funcionou

GPUs: Mali-G57

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0055-mali-serial-pipelines-auto.patch` (nº original `0055`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0055-mali-serial-pipelines-auto.patch` (nº original `0055`, commit `2fea4bc`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/pipeline.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0339-mali-serial-pipelines-auto/X360-0339-mali-serial-pipelines-auto.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0339-mali-serial-pipelines-auto/X360-0339-mali-serial-pipelines-auto.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0055`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
