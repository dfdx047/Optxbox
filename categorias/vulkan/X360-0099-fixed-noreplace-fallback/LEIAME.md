# X360-0099 — Fixed noreplace fallback

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0099-fixed-noreplace-fallback.patch](./X360-0099-fixed-noreplace-fallback.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `protect_zero`: Protect the zero page from reads and writes

**Notas técnicas presentes no código do patch:**
- Dragon Burst (0098): whether mmap honours MAP_FIXED_NOREPLACE. Linux before
- 4.17 (e.g. the 4.14 kernels of Snapdragon 855/860 phones) ignores the flag
- and treats the address as a hint, returning a different address when the
- requested one is already mapped. Probed once; always true off Linux.
- Dragon Burst (0098): the /proc/self/maps line that contains the address

**Arquivos alterados (6):** `include/rex/memory/utils.h`, `include/rex/system/xmemory.h`, `src/core/exception_handler_posix.cpp`, `src/core/memory_posix.cpp`, `src/core/memory_win.cpp`, `src/system/xmemory.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit *(refs: Dragon-Burst/docs/ESTADO.md#L40)*

## De onde veio

- **DarkSoulsAndroid**: `patches/0098-fixed-noreplace-fallback.patch` (nº original `0098`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/0098-fixed-noreplace-fallback.patch` (nº original `0098`, commit `d413d3d`, 2026-10-19)
- **Dragon-Burst**: `patches/0098-fixed-noreplace-fallback.patch` (nº original `0098`, commit `8938f6c`, 2026-10-17)

## Base

- **SDK alvo original:** `iExplosiveRage/rexglue-sdk` commit `465f9ef502f96c3652b85daa223608920faf451a`
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `depende de X360-0002, X360-0012`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/core/memory_posix.cpp:315; erro: src/core/memory_posix.cpp: patch não se aplica`).
  - Sequencial na série `465f9ef`: **aplica limpo** após pré-requisitos.

## Relações

- **Dependências na série `465f9ef`:** `X360-0002` (`android-core`), `X360-0012` (`alloc-and-multiwait-fast-paths`)

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
# Aplicar primeiro os pré-requisitos listados em Relações
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0099-fixed-noreplace-fallback/X360-0099-fixed-noreplace-fallback.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0099-fixed-noreplace-fallback/X360-0099-fixed-noreplace-fallback.patch
```
Ordem: aplicar na sequência da série `465f9ef` (número original `0098`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
