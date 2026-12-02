# X360-0332 — Zandatsu (22/11): swordman_renut_scissor_pass so parte o render pass quando o scissor recorta o alvo

- **Categoria:** `mali` (ARM Mali / PanVK)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0332-mali-scissor-pass-only-subrect.patch](./X360-0332-mali-scissor-pass-only-subrect.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (22/11): swordman_renut_scissor_pass so parte o render pass quando o scissor recorta o alvo


> Zandatsu (22/11): swordman_renut_scissor_pass so parte o render pass quando o scissor recorta o alvo
> (ex.: minimapa) ou ao sair de um renderArea reduzido; trocas de scissor de alvo inteiro nao partem o passe.

**Arquivos alterados (1):** `app/thirdparty/plume/plume_vulkan.cpp`

## Onde funcionou

GPUs: ARM Mali

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0048-mali-scissor-pass-only-subrect.patch` (nº original `0048`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0048-mali-scissor-pass-only-subrect.patch` (nº original `0048`, commit `eabc3b4`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0332-mali-scissor-pass-only-subrect/X360-0332-mali-scissor-pass-only-subrect.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/mali/X360-0332-mali-scissor-pass-only-subrect/X360-0332-mali-scissor-pass-only-subrect.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0048`).

## Como verificar

Compilar o alvo Android/Vulkan, executar no dispositivo/driver alvo e validar ausência de erros Vulkan (`VK_ERROR_DEVICE_LOST`, validação/artefatos) e regressões visuais.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
