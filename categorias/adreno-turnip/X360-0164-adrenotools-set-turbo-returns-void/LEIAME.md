# X360-0164 — Adrenotools set turbo returns void

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0164-adrenotools-set-turbo-returns-void.patch](./X360-0164-adrenotools-set-turbo-returns-void.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- SwordMan 0164: the libadrenotools the app pins (8fae8ce) returns void here.
- SwordMan 0164: void in the pinned libadrenotools - judge success by errno.

**Arquivos alterados (1):** `src/ui/vulkan/vulkan_instance.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0164-adrenotools-set-turbo-returns-void.patch` (nº original `0164`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0164-adrenotools-set-turbo-returns-void.patch` (nº original `0164`, commit `a7f90a4`, 2026-10-21)
- **Dragon-Burst**: `patches/0164-adrenotools-set-turbo-returns-void.patch` (nº original `0164`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0010, X360-0155`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/ui/vulkan/vulkan_instance.cpp:113; erro: src/ui/vulkan/vulkan_instance.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0010` (`custom-vulkan-driver`), `X360-0155` (`xp-optional-adrenotools-gpu-turbo-requested-again-aft`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0164-adrenotools-set-turbo-returns-void/X360-0164-adrenotools-set-turbo-returns-void.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0164-adrenotools-set-turbo-returns-void/X360-0164-adrenotools-set-turbo-returns-void.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0164`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
