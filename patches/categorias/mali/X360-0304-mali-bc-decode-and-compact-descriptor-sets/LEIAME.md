# X360-0304 — SwordMan (Android): Renut na Mali (RG Cube, Mali-G57 r40).

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0304-mali-bc-decode-and-compact-descriptor-sets.patch](./X360-0304-mali-bc-decode-and-compact-descriptor-sets.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan (Android): Renut na Mali (RG Cube, Mali-G57 r40).


> SwordMan (Android): Renut na Mali (RG Cube, Mali-G57 r40).
> - Texturas BC (DXT1/3/5, DXT5A, DXN) sem textureCompressionBC: descomprimidas no upload por compute
>   (bc_decode_cs, enderecos do anel de upload) ou na CPU. swordman_renut_bc_decode = auto|native|compute|cpu.
> - maxBoundDescriptorSets < 8 (Mali: 7): layout dos draws compactado em 5 sets e SPIR-V renumerado.
> - Capacidades textureCompressionBC e maxBoundDescriptorSets no plume.

**CVars definidas:** `swordman_renut_bc_decode`

**Arquivos alterados (12):** `app/thirdparty/plume/plume_render_interface_types.h`, `app/thirdparty/plume/plume_vulkan.cpp`, `app/src/renut_engine/gpu/render/format.h`, `app/src/renut_engine/gpu/render/format.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`, `app/src/renut_engine/gpu/render/pipeline.h`, `app/src/renut_engine/gpu/render/pipeline.cpp`, `app/src/renut_engine/gpu/render/draw.cpp` (+4 arquivos)

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650), Anbernic RG Cube (Mali-G57); GPUs: Adreno, Mali-G57, Samsung Xclipse; Drivers: Mesa Turnip, Mesa RADV *(evidência: ProjectSwordMan/docs/NIGHT_2026-10-25.md#L23, ProjectSwordMan/docs/NIGHT_2026-10-25.md#L125, ProjectSwordMan/docs/TARDE_2026-10-27.md#L95)*

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2 *(refs: ProjectSwordMan/docs/NIGHT_2026-10-25.md#L23, ProjectSwordMan/docs/NIGHT_2026-10-25.md#L125, ProjectSwordMan/docs/TARDE_2026-10-27.md#L95)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0020-mali-bc-decode-and-compact-descriptor-sets.patch` (nº original `0020`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0020-mali-bc-decode-and-compact-descriptor-sets.patch` (nº original `0020`, commit `2658e19`, 2026-10-26)
- **Dragon-Burst**: `patches/renut/0020-mali-bc-decode-and-compact-descriptor-sets.patch` (nº original `0020`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0020-mali-bc-decode-and-compact-descriptor-sets.patch` (nº original `0020`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0020-mali-bc-decode-and-compact-descriptor-sets.patch` (nº original `0020`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_render_interface_types.h: Arquivo ou diretório inexistente; erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0304-mali-bc-decode-and-compact-descriptor-sets/X360-0304-mali-bc-decode-and-compact-descriptor-sets.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0304-mali-bc-decode-and-compact-descriptor-sets/X360-0304-mali-bc-decode-and-compact-descriptor-sets.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0020`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_bc_decode`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
