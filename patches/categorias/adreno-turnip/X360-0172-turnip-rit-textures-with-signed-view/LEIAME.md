# X360-0172 — Turnip rit textures with signed view

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0172-turnip-rit-textures-with-signed-view.patch](./X360-0172-turnip-rit-textures-with-signed-view.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0172: no Turnip sem lista tambem as que ja tinham a lista {com sinal, sem sinal}: a lista
- fica com 0 formatos (= sem lista; MUTABLE_FORMAT aceita as tres vistas). Com o 0171 todas as
- 8888 do MGR (tem a vista com sinal) ficavam "nao renderizavel" (RP5 23/10 08:02: 14373).

**Arquivos alterados (1):** `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx; Drivers: Mesa Turnip

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0172-turnip-rit-textures-with-signed-view.patch` (nº original `0172`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0172-turnip-rit-textures-with-signed-view.patch` (nº original `0172`, commit `32e5757`, 2026-10-23)
- **Dragon-Burst**: `patches/0172-turnip-rit-textures-with-signed-view.patch` (nº original `0172`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0011, X360-0018, X360-0019, X360-0020, X360-0021 (+27)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:1548; erro: src/graphics/vulkan/texture_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0021` (`direct-resolve-to-texture`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0044` (`resolve-early-transition`), `X360-0045` (`sample-transition-diagnostic`) (+22 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0172-turnip-rit-textures-with-signed-view/X360-0172-turnip-rit-textures-with-signed-view.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0172-turnip-rit-textures-with-signed-view/X360-0172-turnip-rit-textures-with-signed-view.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0172`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
