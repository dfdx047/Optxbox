# X360-0432 — perf(android): compile turnip shaders without preambles

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ShiftGlue SDK (commit exportado)
- **Arquivo do patch:** [X360-0432-shiftglue-turnip-compile-shaders-without-preambl.patch](./X360-0432-shiftglue-turnip-compile-shaders-without-preambl.patch)

## O que corrige

**Resumo documentado no patch:** perf(android): compile turnip shaders without preambles


> ir3 hoists each shader's uniform work into a preamble that runs before
> the draw's waves, and FH1 issues about 1,800 small draws a frame. With
> IR3_SHADER_DEBUG=nopreamble the Odin 2 Portal's frame-600 replay falls
> from 13.88 to 13.65 ms, byte-identical. A custom Mesa driver now loads
> with it unless the environment or android_gpu_driver_env set
> IR3_SHADER_DEBUG (android_gpu_driver_no_preamble). Mesa's shader cache
> keys on the flag, so cached binaries are not reused.
> 
> Tests: Odin replay two pairs 13.65/13.63 against 13.88/13.86 ms;
> shadows drive two pairs 8.4/7.8 % of frames over 17.5 ms against
> 11.3/12.3 %, GPU median 15.54/15.47 against 15.72/15.64 ms
>  src/ui/vulkan/android_gpu_driver.cpp...

**CVars definidas:** `android_gpu_driver_no_preamble`

**Arquivos alterados (1):** `src/ui/vulkan/android_gpu_driver.cpp`

## Onde funcionou

Aparelhos: AYN Odin 2 Portal (SD8 Gen 2 / Adreno 740); Drivers: Mesa Turnip *(evidência: RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L834)*

## Jogos

Forza Horizon (Xbox 360) *(refs: RoadToHorizons/docs/ANDROID_ODIN_BACKLOG.md#L834)*

## De onde veio

- **RoadToHorizons**: `thirdparty/shiftglue-sdk (commit 8857164673)` (sem numeração, commit `8857164673`, Fri, 9 Oct 2026 19:34:40 -0600)

## Base

- **SDK alvo original:** `arcanite24/shiftglue-sdk` (fork de `rexglue-sdk` baseado em `f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`, HEAD `537b2b64`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/ui/vulkan/android_gpu_driver.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0432-shiftglue-turnip-compile-shaders-without-preambl/X360-0432-shiftglue-turnip-compile-shaders-without-preambl.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0432-shiftglue-turnip-compile-shaders-without-preambl/X360-0432-shiftglue-turnip-compile-shaders-without-preambl.patch
```
Ordem: aplicar sobre a árvore correspondente (ShiftGlue SDK (commit exportado)); se portar para `rexglue-sdk` `465f9ef`, usar `--3way` ou portar manualmente.

## Como verificar

Verificar a presença e o efeito das CVars: `android_gpu_driver_no_preamble`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
