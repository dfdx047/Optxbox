# X360-0353 — Fix mali robustness zerofg cutscene pacing

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0353-fix-mali-robustness-zerofg-cutscene-pacing.patch](./X360-0353-fix-mali-robustness-zerofg-cutscene-pacing.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- Zandatsu (renut/0069, issues #151, #16): Mali r54p1/r54p3 (Vulkan 1.4, e.g. Pixel 6 Mali-G78) exposes
- VK_EXT_pipeline_robustness; disabling robustness on game pipelines triggers VK_ERROR_DEVICE_LOST on startup.
- Zandatsu (renut/0069, issue #131): in 60->120 mode, pause ZeroFG during 30 fps videos/cutscenes/menus
- (swordman_renut_frame_refreshes() >= 2) to avoid cadence jitter and optical-flow flicker on cuts.
- On Mali (0x13B5) and Qualcomm proprietary Adreno drivers (0x5143 without Turnip/Freedreno, e.g. Adreno

**Arquivos alterados (3):** `app/thirdparty/plume/plume_vulkan.cpp`, `app/src/renut_engine/gpu/backend/present.cpp`, `app/src/renut_engine/display_sync.cpp`

## Onde funcionou

Aparelhos: POCO F7; GPUs: Adreno, ARM Mali; Drivers: Mesa Turnip, Driver Qualcomm do sistema

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0069-fix-mali-robustness-zerofg-cutscene-pacing.patch` (nº original `0069`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0069-fix-mali-robustness-zerofg-cutscene-pacing.patch` (nº original `0069`, commit `0d98d11`, 2026-11-28)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).
- **Dependência:** aplica-se após `X360-0350` (`plume-vulkan13-sync2-for-zerofg`) e `X360-0351` (`renut-zerofg-framegen`).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0353-fix-mali-robustness-zerofg-cutscene-pacing/X360-0353-fix-mali-robustness-zerofg-cutscene-pacing.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0353-fix-mali-robustness-zerofg-cutscene-pacing/X360-0353-fix-mali-robustness-zerofg-cutscene-pacing.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0069`).

## Como verificar

Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
