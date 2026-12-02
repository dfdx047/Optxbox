# X360-0396 — Dragon Blast (2026-11-19): Zandatsu's renut/0032 (Mali parts only, without MGR's widescreen resol...

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0396-mali-scissor-pass.patch](./X360-0396-mali-scissor-pass.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Blast (2026-11-19): Zandatsu's renut/0032 (Mali parts only, without MGR's widescreen resolve change) and


> Dragon Blast (2026-11-19): Zandatsu's renut/0032 (Mali parts only, without MGR's widescreen resolve change) and
> renut/0036. On three-digit Mali GPUs a scissor change in the middle of a pass was ignored (a small HUD box drawn over the
> whole screen): each scissor change closes the pass and the next one opens with the scissor as its render area.
> swordman_renut_scissor_pass: auto (default: three-digit Mali), true or false; swordman_renut_scissor_area: exact
> (default, Zandatsu's choice after the POCO X7 Pro tests), 16, 64 (widened to Mali tiles) or full. Both read every frame.

**CVars definidas:** `swordman_renut_scissor_pass`, `swordman_renut_scissor_area`

**Arquivos alterados (3):** `app/src/renut_engine/gpu/backend/present.cpp`, `app/thirdparty/plume/plume_vulkan.cpp`, `app/thirdparty/plume/plume_vulkan.h`

## Onde funcionou

GPUs: Adreno 6xx, Mali-G720; Drivers: Driver Vulkan do sistema

## Jogos

Metal Gear Rising: Revengeance, Banjo-Kazooie / Renut, Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DragonBlast**: `patches/renut/0212-mali-scissor-pass.patch` (nº original `0212`, commit `5daaa9b`, 2026-11-19)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente; erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0396-mali-scissor-pass/X360-0396-mali-scissor-pass.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0396-mali-scissor-pass/X360-0396-mali-scissor-pass.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0212`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_scissor_pass`, `swordman_renut_scissor_area`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
