# X360-0325 — Zandatsu (Android): ceu preto nas Mali-G615 (issues #24 e #35), 12/11 no POCO X6 Pro.

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0325-finite-shader-constants.patch](./X360-0325-finite-shader-constants.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android): ceu preto nas Mali-G615 (issues #24 e #35), 12/11 no POCO X6 Pro.


> Zandatsu (Android): ceu preto nas Mali-G615 (issues #24 e #35), 12/11 no POCO X6 Pro.
> O ceu do MGR desliga o nevoeiro com fogParam = (+inf, 60000): fator saturate(inf * (60000 + z)). A Xenos multiplica a
> moda do D3D9 (0 x inf = 0); no host da NaN e o saturate de NaN e indefinido (a Mali da o nevoeiro, preto).
> swordman_renut_finite_constants (ligado): +-inf nas constantes float passa a +-FLT_MAX ao subir para a GPU.

**CVars definidas:** `swordman_renut_finite_constants`

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6); GPUs: Adreno 6xx, Mali-G615 MC6; Drivers: Driver Vulkan do sistema *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L18, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L57, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L215)*

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L18, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L57, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L215)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0041-finite-shader-constants.patch` (nº original `0041`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0041-finite-shader-constants.patch` (nº original `0041`, commit `d8f948f`, 2026-11-12)
- **DragonBlast**: `patches/renut/0216-finite-shader-constants.patch` (nº original `0216`, commit `5daaa9b`, 2026-11-19)

**Diferenças entre origens:**
- Variante em DragonBlast/patches/renut/0216-finite-shader-constants.patch (2805 B): diff diferente (+1 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0325-finite-shader-constants/X360-0325-finite-shader-constants.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0325-finite-shader-constants/X360-0325-finite-shader-constants.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0041`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_finite_constants`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
