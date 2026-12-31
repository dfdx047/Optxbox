# X360-0447 — tu: restore the a7xx RB clear/buffer/CCU registers when

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** Mesa Turnip (driver Vulkan Adreno)
- **Arquivo do patch:** [X360-0447-tu-a7xx-restore-rb-regs-on-preempt.patch](./X360-0447-tu-a7xx-restore-rb-regs-on-preempt.patch)

## O que corrige

**Resumo documentado no patch:** tu: restore the a7xx RB clear/buffer/CCU registers when


> switching back into a command buffer
> 
> On an Adreno 722 under KGSL, the CP switches to a higher priority context
> (SurfaceFlinger's GLES composition, in the app) inside the bins of a GMEM
> render pass, not at the end of a bin, so the bin restore preamble that
> rewrites RB_CLEAR_TARGET, RB_BUFFER_CNTL and RB_CCU_CACHE_CNTL never runs, and
> the CP's own restore leaves them as the other context set them. With
> RB_CLEAR_TARGET in sysmem mode, the GMEM clears in the rest of the pass go to
> the attachment in memory instead of the tile, and the pass comes out with its
> earlier bins black or stale and only its last bin correct.
> 
> Every write of the three registers on a7xx now also writes the value to
> tu6_...

**Arquivos alterados (6):** `src/freedreno/vulkan/tu_clear_blit.cc`, `src/freedreno/vulkan/tu_cmd_buffer.cc`, `src/freedreno/vulkan/tu_cmd_buffer.h`, `src/freedreno/vulkan/tu_device.h`, `src/freedreno/vulkan/tu_util.cc`, `src/freedreno/vulkan/tu_util.h`

## Onde funcionou

GPUs: Adreno 722, Adreno 7xx; Drivers: Mesa Turnip, KGSL (Adreno)

## Jogos

não documentado

## De onde veio

- **Xenaissance**: `tools/turnip/patches/0003-tu-a7xx-restore-rb-regs-on-preempt.patch` (nº original `0003`, commit `a12558c1b`, 2026-11-18)

## Base

- **Camada alvo:** Mesa Turnip (driver Vulkan Adreno, `src/freedreno/vulkan/`); não se aplica ao `rexglue-sdk`.
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/freedreno/vulkan/tu_clear_blit.cc: Arquivo ou diretório inexistente; erro: src/freedreno/vulkan/tu_cmd_buffer.cc: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-mesa>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0447-tu-a7xx-restore-rb-regs-on-preempt/X360-0447-tu-a7xx-restore-rb-regs-on-preempt.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0447-tu-a7xx-restore-rb-regs-on-preempt/X360-0447-tu-a7xx-restore-rb-regs-on-preempt.patch
```
Ordem: aplicar sobre a árvore Mesa Turnip antes de compilar `libvulkan_freedreno.so`.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
