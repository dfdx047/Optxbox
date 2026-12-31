# X360-0312 — Zandatsu (01/11, logs 30/10): driver Qualcomm no Adreno 7xx Gen 3/8xx com menos de 8 descriptor s...

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0312-qualcomm-compact-descriptor-sets.patch](./X360-0312-qualcomm-compact-descriptor-sets.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (01/11, logs 30/10): driver Qualcomm no Adreno 7xx Gen 3/8xx com menos de 8 descriptor sets usa o layout compacto (swordman_renut_compact_sets).

**CVars / opções adicionadas pelo patch:**
- `swordman_renut_no_gs`: Renut (diagnostic): no geometry shaders (rectangle lists as triangle lists, point sprites as points)

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

GPUs: Adreno 7xx; Drivers: Driver Qualcomm do sistema

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0028-qualcomm-compact-descriptor-sets.patch` (nº original `0028`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0028-qualcomm-compact-descriptor-sets.patch` (nº original `0028`, commit `5d26c1d`, 2026-11-02)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0312-qualcomm-compact-descriptor-sets/X360-0312-qualcomm-compact-descriptor-sets.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0312-qualcomm-compact-descriptor-sets/X360-0312-qualcomm-compact-descriptor-sets.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0028`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_compact_sets`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
