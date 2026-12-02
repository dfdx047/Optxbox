# X360-0080 — Only needed depth to color pair

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0080-only-needed-depth-to-color-pair.patch](./X360-0080-only-needed-depth-to-color-pair.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `dbz3_rt_dc_base0_to_pitch13`: Dragon Burst: transferencia D@0 -> C@0 pitch 13 (1040)
- `dbz3_rt_dc_other`: Dragon Burst: as outras transferencias profundidade -> cor (ex. D@720)

**Notas técnicas presentes no código do patch:**
- 0079: desligado - o autoteste de 17/10 00:42 (RP5) so muda a imagem sem o par D@0 -> C pitch 16.
- 0079: desligado - o autoteste de 17/10 00:42 (RP5) so muda a imagem sem o par D@0 -> C pitch 16.

**Arquivos alterados (1):** `src/graphics/pipeline/render_target/cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: Dragon-Burst/docs/ESTADO.md#L310, Dragon-Burst/docs/ESTADO.md#L316)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L310, Dragon-Burst/docs/ESTADO.md#L316)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0079-only-needed-depth-to-color-pair.patch` (nº original `0079`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0079-only-needed-depth-to-color-pair.patch` (nº original `0079`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0079-only-needed-depth-to-color-pair.patch` (nº original `0079`, commit `7e9d622`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0029, X360-0030, X360-0031, X360-0033, X360-0034 (+8)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/pipeline/render_target/cache.cpp:94; erro: src/graphics/pipeline/render_target/cache.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0029` (`rt-direct-depth-resolve`), `X360-0030` (`rt-direct-keep-msaa-clear-transfer`), `X360-0031` (`rt-direct-transfer-log`), `X360-0033` (`rt-direct-elide-restores`), `X360-0034` (`hoist-uploads-restore-whitelist`), `X360-0035` (`per-draw-timing-safe-defaults`), `X360-0047` (`restore-identity-check`), `X360-0048` (`effects-toggles-defaults`), `X360-0073` (`selftest-switches-rit-diagnostics`), `X360-0074` (`rit-bgra-rt-direct-switches`) (+3 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0080-only-needed-depth-to-color-pair/X360-0080-only-needed-depth-to-color-pair.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0080-only-needed-depth-to-color-pair/X360-0080-only-needed-depth-to-color-pair.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0079`).

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_rt_dc_base0_to_pitch13`, `dbz3_rt_dc_other`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
