# X360-0169 — Strip quads as fullscreen quads

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0169-strip-quads-as-fullscreen-quads.patch](./X360-0169-strip-quads-as-fullscreen-quads.patch)

## O que corrige

**CVars definidas:** `swordman_strip_quad_ps`

**Notas técnicas presentes no código do patch:**
- Project SwordMan (0169): o MGR desenha os quads de ecra inteiro (brilho, imagem final) como
- strips de 4 vertices, nao como quad/rect list: o passe sem carregar a cor e o passo 4 (desenhar
- direto na textura do resolve) nunca os viam. So os pixel shaders desta lista (quads que cobrem
- o scissor todo, confirmado na captura de 22/10) contam como quad.

**Arquivos alterados (1):** `src/graphics/vulkan/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/0169-strip-quads-as-fullscreen-quads.patch` (nº original `0169`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0169-strip-quads-as-fullscreen-quads.patch` (nº original `0169`, commit `a9b7332`, 2026-10-23)
- **Dragon-Burst**: `patches/0169-strip-quads-as-fullscreen-quads.patch` (nº original `0169`, commit `95b620d`, 2026-10-27)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0001, X360-0011, X360-0014, X360-0017, X360-0018 (+64)`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:860; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0001` (`dragon-fury-base-telemetry`), `X360-0011` (`vulkan-hitch-diagnostics`), `X360-0014` (`quiet-per-frame-debug-logs`), `X360-0017` (`gpu-frame-timing`), `X360-0018` (`gpu-profile-by-category`), `X360-0019` (`gpu-profile-resolve-texture-counts`), `X360-0023` (`perf-worst-frame-breakdown`), `X360-0024` (`frameskip-30fps`), `X360-0028` (`frame-capture`), `X360-0033` (`rt-direct-elide-restores`) (+59 patches anteriores nos mesmos arquivos)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0169-strip-quads-as-fullscreen-quads/X360-0169-strip-quads-as-fullscreen-quads.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0169-strip-quads-as-fullscreen-quads/X360-0169-strip-quads-as-fullscreen-quads.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0169`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_strip_quad_ps`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
