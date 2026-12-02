# X360-0171 — Turnip rit textures without format list

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0171-turnip-rit-textures-without-format-list.patch](./X360-0171-turnip-rit-textures-without-format-list.patch)

## O que corrige

**CVars definidas:** `swordman_rit_turnip_no_format_list`

**Notas técnicas presentes no código do patch:**
- Project SwordMan (0171): hipotese para as cores trocadas do 0077 no Turnip - a lista de
- formatos {R8G8B8A8, B8G8R8A8} deixa o Turnip comprimir a imagem (UBWC) e a vista trocada le
- a compressao com R/B errados. Sem a lista, MUTABLE_FORMAT obriga o driver a nao comprimir.
- 0171: no Turnip sem lista de formatos so as que ainda nao tem lista (sem a vista com sinal).

**Arquivos alterados (1):** `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

Drivers: Mesa Turnip

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0171-turnip-rit-textures-without-format-list.patch` (nº original `0171`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0171-turnip-rit-textures-without-format-list.patch` (nº original `0171`, commit `8696633`, 2026-10-23)
- **Dragon-Burst**: `patches/0171-turnip-rit-textures-without-format-list.patch` (nº original `0171`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0011, X360-0018, X360-0019, X360-0020, X360-0021 (+26)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:54; erro: src/graphics/vulkan/texture_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0021` (`direct-resolve-to-texture`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0044` (`resolve-early-transition`), `X360-0045` (`sample-transition-diagnostic`) (+21 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0171-turnip-rit-textures-without-format-list/X360-0171-turnip-rit-textures-without-format-list.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0171-turnip-rit-textures-without-format-list/X360-0171-turnip-rit-textures-without-format-list.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0171`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_rit_turnip_no_format_list`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
