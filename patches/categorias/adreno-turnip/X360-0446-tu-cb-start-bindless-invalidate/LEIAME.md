# X360-0446 — tu: TU_DEBUG=oldbindlessinv switch, and a bindless

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** Mesa Turnip (driver Vulkan Adreno)
- **Arquivo do patch:** [X360-0446-tu-cb-start-bindless-invalidate.patch](./X360-0446-tu-cb-start-bindless-invalidate.patch)

## O que corrige

**Resumo documentado no patch:** tu: TU_DEBUG=oldbindlessinv switch, and a bindless


> invalidate at the start of every command buffer
> 
> Switch for the 0001 backport: the flag restores the sequence before c88b6eb
> (SP_UPDATE_CNTL only, on every chip), so a bench compares both on one build.
> 
> Xenia never uses descriptor buffers, so the 0001 flush path never runs for
> it. It resets descriptor pools once a submission retires and gets new sets
> at the same addresses with new contents, and the bind path writes only
> SP_UPDATE_CNTL, which c88b6eb found does not drop cached descriptors. Each
> command buffer now starts with the full invalidate at its first cache flush,
> behind the same switch. Once per command buffer, not per bind: a bind inside
> a render pass goes into draw state that repl...

**Arquivos alterados (3):** `src/freedreno/vulkan/tu_cmd_buffer.cc`, `src/freedreno/vulkan/tu_util.cc`, `src/freedreno/vulkan/tu_util.h`

## Onde funcionou

Drivers: Mesa Turnip

## Jogos

Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **Xenaissance**: `tools/turnip/patches/0002-tu-cb-start-bindless-invalidate.patch` (nº original `0002`, commit `a12558c1b`, 2026-11-18)

## Base

- **Camada alvo:** Mesa Turnip (driver Vulkan Adreno, `src/freedreno/vulkan/`); não se aplica ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/freedreno/vulkan/tu_cmd_buffer.cc: Arquivo ou diretório inexistente; erro: src/freedreno/vulkan/tu_util.cc: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-mesa>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0446-tu-cb-start-bindless-invalidate/X360-0446-tu-cb-start-bindless-invalidate.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0446-tu-cb-start-bindless-invalidate/X360-0446-tu-cb-start-bindless-invalidate.patch
```
Ordem: aplicar sobre a árvore Mesa Turnip antes de compilar `libvulkan_freedreno.so`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
