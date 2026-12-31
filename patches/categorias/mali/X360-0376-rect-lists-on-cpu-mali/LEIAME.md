# X360-0376 — Rect lists on cpu mali

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0376-rect-lists-on-cpu-mali.patch](./X360-0376-rect-lists-on-cpu-mali.patch)

## O que corrige

**CVars definidas:** `swordman_renut_rect_lists`, `swordman_renut_pipeline_log`

**Notas técnicas presentes no código do patch:**
- Dragon Fury (2026-10-30): a rectangle list drawn without the geometry shader (RectangleListOnCpu): BindStreams
- adds each rectangle's fourth corner to the converted streams and makes the triangles' indices.
- Dragon Fury (2026-10-30): rectangle lists without the geometry shader. On the Mali-G57 (RG Cube, driver r40) a
- pipeline with rectangle_list_gs and the Budokai 3's FXAA pixel shader never finished compiling (any geometry shader,
- even one passing the three vertices through: the game hung at its first frame), while the same shaders without it

**Arquivos alterados (2):** `app/src/renut_engine/gpu/render/draw.cpp`, `app/src/renut_engine/gpu/render/pipeline.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650), Anbernic RG Cube (Mali-G57); GPUs: Mali-G57 *(evidência: DragonFury/docs/PROGRESSO.md#L109, DragonFury/docs/PROGRESSO.md#L114)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/docs/PROGRESSO.md#L109, DragonFury/docs/PROGRESSO.md#L114)*

## De onde veio

- **DragonFury**: `patches/renut/0203-rect-lists-on-cpu-mali.patch` (nº original `0203`, commit `0a3e1f7`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/render/pipeline.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0376-rect-lists-on-cpu-mali/X360-0376-rect-lists-on-cpu-mali.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0376-rect-lists-on-cpu-mali/X360-0376-rect-lists-on-cpu-mali.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0203`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_rect_lists`, `swordman_renut_pipeline_log`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
