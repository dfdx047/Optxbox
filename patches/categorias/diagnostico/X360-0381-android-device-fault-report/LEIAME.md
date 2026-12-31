# X360-0381 — Dragon Fury renut/0208: on Android a device loss says why. VK_EXT_device_fault (the driver's faul...

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0381-android-device-fault-report.patch](./X360-0381-android-device-fault-report.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Fury renut/0208: on Android a device loss says why. VK_EXT_device_fault (the driver's fault address and


> Dragon Fury renut/0208: on Android a device loss says why. VK_EXT_device_fault (the driver's fault address and
> description), VK_EXT_device_address_binding_report through a debug-utils messenger (a ring of the GPU address ranges
> bound and unbound, with each image's and buffer's size, format and usage), and plume_android_binding_dump() for
> renut_glue to write gpu_bindings.txt. All optional: without the extensions nothing changes.

**Arquivos alterados (1):** `app/thirdparty/plume/plume_vulkan.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali, Samsung Xclipse

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3)

## De onde veio

- **DragonFury**: `patches/renut/0208-android-device-fault-report.patch` (nº original `0208`, commit `5596475`, 2026-11-28)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0381-android-device-fault-report/X360-0381-android-device-fault-report.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0381-android-device-fault-report/X360-0381-android-device-fault-report.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0208`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
