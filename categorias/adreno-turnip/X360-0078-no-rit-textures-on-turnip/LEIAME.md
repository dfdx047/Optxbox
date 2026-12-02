# X360-0078 — No rit textures on turnip

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0078-no-rit-textures-on-turnip.patch](./X360-0078-no-rit-textures-on-turnip.patch)

## O que corrige

**CVars definidas:** `dbz3_rit_textures`, `dbz3_rit_textures_turnip`

**Notas técnicas presentes no código do patch:**
- Dragon Burst (0077): no Turnip (RP5, 16/10 22:22 e 22:45) as 8888 com MUTABLE_FORMAT e a
- lista {R8G8B8A8, B8G8R8A8} das texturas do passo 4 saem com R e B trocados e o pos fica com a
- imagem errada em todos os estados do autoteste (mesmo tudo desligado: cores R/B trocadas).
- Sem o passo 4 nesse driver as texturas ficam como o Xenia as cria.

**Arquivos alterados (1):** `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); Drivers: Mesa Turnip *(evidência: Dragon-Burst/docs/ESTADO.md#L281, Dragon-Burst/docs/ESTADO.md#L282)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: Dragon-Burst/docs/ESTADO.md#L281, Dragon-Burst/docs/ESTADO.md#L282)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0077-no-rit-textures-on-turnip.patch` (nº original `0077`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0077-no-rit-textures-on-turnip.patch` (nº original `0077`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0077-no-rit-textures-on-turnip.patch` (nº original `0077`, commit `94070f9`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0011, X360-0018, X360-0019, X360-0020, X360-0021 (+12)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/texture_cache.cpp:42; erro: src/graphics/vulkan/texture_cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0020` (`log-large-resolves-and-textures`), `X360-0021` (`direct-resolve-to-texture`), `X360-0025` (`rb2-fixes-turnip-switches`), `X360-0029` (`rt-direct-depth-resolve`), `X360-0039` (`resolve-imagestore-all-cases`), `X360-0044` (`resolve-early-transition`), `X360-0045` (`sample-transition-diagnostic`) (+7 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0078-no-rit-textures-on-turnip/X360-0078-no-rit-textures-on-turnip.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0078-no-rit-textures-on-turnip/X360-0078-no-rit-textures-on-turnip.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0077`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rit_textures`, `dbz3_rit_textures_turnip`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
