# X360-0296 — Swordman renut no gs

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0296-swordman-renut-no-gs.patch](./X360-0296-swordman-renut-no-gs.patch)

## O que corrige

**CVars definidas:** `swordman_renut_no_gs`

**Notas técnicas presentes no código do patch:**
- SwordMan (Android): swordman_renut_no_gs = true skips the geometry shaders (BuildRectangleListShader) on a device that has them (a test of Turnip's geometry
- shaders: the intermittent GPU hang in combat, 24/10).

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

Drivers: Mesa Turnip *(evidência: ProjectSwordMan/docs/RENUT_ANDROID.md#L215)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: ProjectSwordMan/docs/RENUT_ANDROID.md#L215)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0012-swordman-renut-no-gs.patch` (nº original `0012`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0012-swordman-renut-no-gs.patch` (nº original `0012`, commit `99bdbef`, 2026-10-24)
- **Dragon-Burst**: `patches/renut/0012-swordman-renut-no-gs.patch` (nº original `0012`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0012-swordman-renut-no-gs.patch` (nº original `0012`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0012-swordman-renut-no-gs.patch` (nº original `0012`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0296-swordman-renut-no-gs/X360-0296-swordman-renut-no-gs.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0296-swordman-renut-no-gs/X360-0296-swordman-renut-no-gs.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0012`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_no_gs`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
