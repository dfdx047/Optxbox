# X360-0320 — Zandatsu (03/11, minimapa da POCO X7 Pro, Mali-G720): com o 0032 (renderArea = scissor exato) sae...

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0320-mali-scissor-area-modes.patch](./X360-0320-mali-scissor-area-modes.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (03/11, minimapa da POCO X7 Pro, Mali-G720): com o 0032 (renderArea = scissor exato) saem blocos de lixo dentro do minimapa; sem o 0032 nao, mas o mapa vai a tela inteira. swordman_renut_scissor_area escolhe o renderArea desses passes (exato, alargado em blocos de 16 ou 64, ou o alvo inteiro), e os dois cvars passam a ser lidos a cada frame (o menu do jogo troca-os ao vivo nas Mali).

**CVars definidas:** `swordman_renut_scissor_area`

**Arquivos alterados (3):** `app/thirdparty/plume/plume_vulkan.cpp`, `app/thirdparty/plume/plume_vulkan.h`, `app/src/renut_engine/gpu/backend/present.cpp`

## Onde funcionou

GPUs: Mali-G720 *(evidência: ProjectSwordMan/docs/TARDE_2026-11-03.md#L223)*

## Jogos

Metal Gear Rising: Revengeance, Banjo-Kazooie / Renut *(refs: ProjectSwordMan/docs/TARDE_2026-11-03.md#L223)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0036-mali-scissor-area-modes.patch` (nº original `0036`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0036-mali-scissor-area-modes.patch` (nº original `0036`, commit `272da49`, 2026-11-03)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente; erro: app/thirdparty/plume/plume_vulkan.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0320-mali-scissor-area-modes/X360-0320-mali-scissor-area-modes.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0320-mali-scissor-area-modes/X360-0320-mali-scissor-area-modes.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0036`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_scissor_area`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
