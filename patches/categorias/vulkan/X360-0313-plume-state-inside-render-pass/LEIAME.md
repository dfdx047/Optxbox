# X360-0313 — Zandatsu (01/11, issues #13 e #23): viewport e scissor repetidos dentro de cada passe de render,...

- **Categoria:** `vulkan` (Vulkan (renderer, pipeline cache, shaders, swapchain, Renut/Plume))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0313-plume-state-inside-render-pass.patch](./X360-0313-plume-state-inside-render-pass.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (01/11, issues #13 e #23): viewport e scissor repetidos dentro de cada passe de render, contra o recorte herdado nas Mali-G710/G720.

**Arquivos alterados (1):** `app/thirdparty/plume/plume_vulkan.cpp`

## Onde funcionou

GPUs: Adreno 6xx, Mali-G710; Drivers: Driver Vulkan do sistema

## Jogos

Metal Gear Rising: Revengeance, Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0029-plume-state-inside-render-pass.patch` (nº original `0029`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0029-plume-state-inside-render-pass.patch` (nº original `0029`, commit `5d26c1d`, 2026-11-02)
- **DragonBlast**: `patches/renut/0210-plume-state-inside-render-pass.patch` (nº original `0210`, commit `5daaa9b`, 2026-11-19)

**Diferenças entre origens:**
- Variante em DragonBlast/patches/renut/0210-plume-state-inside-render-pass.patch (1611 B): diff diferente (+3 linhas em relação à versão armazenada; geralmente adaptação de contexto entre bases do SDK, ex. rexglue-sdk 0.10.0 `f5337cd` vs `465f9ef`, ou ordem de patches Renut).

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0313-plume-state-inside-render-pass/X360-0313-plume-state-inside-render-pass.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/vulkan/X360-0313-plume-state-inside-render-pass/X360-0313-plume-state-inside-render-pass.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0029`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
