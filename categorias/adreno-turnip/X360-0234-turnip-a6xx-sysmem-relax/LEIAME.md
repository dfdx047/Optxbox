# X360-0234 — Turnip a6xx sysmem relax

- **Categoria:** `adreno-turnip` (Adreno / Mesa Turnip / Qualcomm KGSL)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0234-turnip-a6xx-sysmem-relax.patch](./X360-0234-turnip-a6xx-sysmem-relax.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0074: modo seguro do Turnip A6xx com o driver em sysmem (TU_DEBUG com "sysmem", posto pelo
- launcher): sem GMEM, a renderArea justa, o descarte da cor e os timestamps voltam a valer.
- 0065: modo seguro do Turnip 6xx: renderArea inteira (como antes do 0049). 0074: em sysmem
- (sem GMEM) a area justa volta: os clears/loads de 1280x2048 custavam banda a cada passe.

**Arquivos alterados (3):** `include/rex/ui/vulkan/device.h`, `src/graphics/vulkan/command_processor.cpp`, `src/ui/vulkan/vulkan_device.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx; Drivers: Mesa Turnip *(evidência: DragonFury/CHANGELOG.md#L192, DragonFury/docs/ESTADO.md#L1294)*

## Jogos

não documentado

## De onde veio

- **DragonFury**: `patches/0074-turnip-a6xx-sysmem-relax.patch` (nº original `0074`, commit `01496ba`, 2026-10-18)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/ui/vulkan/device.h:24; erro: include/rex/ui/vulkan/device.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/adreno-turnip/X360-0234-turnip-a6xx-sysmem-relax/X360-0234-turnip-a6xx-sysmem-relax.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
