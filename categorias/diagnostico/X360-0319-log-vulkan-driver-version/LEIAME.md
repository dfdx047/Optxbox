# X360-0319 — Zandatsu (03/11, issues #16, #20 e #40): o log do Renut diz o driver Vulkan por extenso (nome, ve...

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0319-log-vulkan-driver-version.patch](./X360-0319-log-vulkan-driver-version.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (03/11, issues #16, #20 e #40): o log do Renut diz o driver Vulkan por extenso (nome, versao e API, pela VK_KHR_driver_properties). O G99 perde o dispositivo e o log nao dizia qual driver Mali era. So log.

**Arquivos alterados (3):** `app/thirdparty/plume/plume_render_interface_types.h`, `app/thirdparty/plume/plume_vulkan.cpp`, `app/src/renut_engine/gpu/backend/video.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: Adreno 6xx, ARM Mali; Drivers: Driver Vulkan do sistema *(evidência: ProjectSwordMan/docs/TARDE_2026-11-03.md#L143)*

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360) *(refs: ProjectSwordMan/docs/TARDE_2026-11-03.md#L143)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0035-log-vulkan-driver-version.patch` (nº original `0035`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0035-log-vulkan-driver-version.patch` (nº original `0035`, commit `5e03737`, 2026-11-03)
- **DragonBlast**: `patches/renut/0214-log-vulkan-driver-version.patch` (nº original `0214`, commit `5daaa9b`, 2026-11-19)

**Diferenças entre origens:**
- Variante em DragonBlast/patches/renut/0214-log-vulkan-driver-version.patch (3877 B): diff diferente (+4 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_render_interface_types.h: Arquivo ou diretório inexistente; erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0319-log-vulkan-driver-version/X360-0319-log-vulkan-driver-version.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0319-log-vulkan-driver-version/X360-0319-log-vulkan-driver-version.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0035`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
