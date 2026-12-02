# X360-0077 — Keep depth to color per driver cache

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0077-keep-depth-to-color-per-driver-cache.patch](./X360-0077-keep-depth-to-color-per-driver-cache.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_rt_keep_dc`: Dragon Burst: com dbz3_rt_direct, mantem as transferencias profundidade -> cor

**Notas técnicas presentes no código do patch:**
- 0076: ligado - o autoteste de 16/10 22:17 (RP5) e 22:19 (RG Cube) mostrou que estas fazem falta
- (sem elas o desfoque do fundo fica errado: 24% / 11,5% da imagem).
- Dragon Burst (0076): um ficheiro por driver (sistema da Qualcomm, Turnip, ...): a cache de
- um driver nao serve ao outro e o da Qualcomm nao e de confiar com dados alheios.

**Arquivos alterados (2):** `src/graphics/pipeline/render_target/cache.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650), Anbernic RG Cube (Mali-G57); GPUs: Adreno 6xx; Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: Dragon-Burst/docs/ESTADO.md#L266)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L266)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0076-keep-depth-to-color-per-driver-cache.patch` (nº original `0076`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0076-keep-depth-to-color-per-driver-cache.patch` (nº original `0076`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0076-keep-depth-to-color-per-driver-cache.patch` (nº original `0076`, commit `336d161`, 2026-10-16)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029, X360-0030, X360-0031, X360-0033, X360-0034 (+11)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/render_target/cache.cpp:86; erro: src/graphics/pipeline/render_target/cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0031` (`rt-direct-transfer-log`), `X360-0033` (`rt-direct-elide-restores`), `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0047` (`restore-identity-check`), `X360-0048` (`effects-toggles-defaults`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`) (+6 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0077-keep-depth-to-color-per-driver-cache/X360-0077-keep-depth-to-color-per-driver-cache.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0077-keep-depth-to-color-per-driver-cache/X360-0077-keep-depth-to-color-per-driver-cache.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0076`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_keep_dc`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
