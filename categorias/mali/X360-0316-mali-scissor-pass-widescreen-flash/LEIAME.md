# X360-0316 — Zandatsu (02/11, issues #2 e #36): nas Mali de tres digitos cada troca de scissor abre outro pass...

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0316-mali-scissor-pass-widescreen-flash.patch](./X360-0316-mali-scissor-pass-widescreen-flash.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (02/11, issues #2 e #36): nas Mali de tres digitos cada troca de scissor abre outro passe, com o renderArea do scissor (o minimapa saia na tela inteira). Em widescreen, um resolve nao e largado quando so a largura da tela difere (as piscadas). Tentativa nas Mali, sem aparelho no projeto para confirmar.

**CVars definidas:** `swordman_renut_scissor_pass`

**Arquivos alterados (4):** `app/thirdparty/plume/plume_vulkan.cpp`, `app/thirdparty/plume/plume_vulkan.h`, `app/src/renut_engine/gpu/backend/present.cpp`, `app/src/renut_engine/gpu/render/textures.cpp`

## Onde funcionou

GPUs: Adreno, Mali-G720 *(evidência: ProjectSwordMan/docs/NOITE_2026-11-02.md#L11, ProjectSwordMan/docs/NOITE_2026-11-02.md#L12, ProjectSwordMan/docs/NOITE_2026-11-02.md#L35)*

## Jogos

Metal Gear Rising: Revengeance, Banjo-Kazooie / Renut *(refs: ProjectSwordMan/docs/NOITE_2026-11-02.md#L11, ProjectSwordMan/docs/NOITE_2026-11-02.md#L12, ProjectSwordMan/docs/NOITE_2026-11-02.md#L35)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0032-mali-scissor-pass-widescreen-flash.patch` (nº original `0032`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0032-mali-scissor-pass-widescreen-flash.patch` (nº original `0032`, commit `f12c1b2`, 2026-11-03)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente; erro: app/thirdparty/plume/plume_vulkan.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0316-mali-scissor-pass-widescreen-flash/X360-0316-mali-scissor-pass-widescreen-flash.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0316-mali-scissor-pass-widescreen-flash/X360-0316-mali-scissor-pass-widescreen-flash.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0032`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_renut_scissor_pass`. Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
