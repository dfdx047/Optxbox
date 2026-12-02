# X360-0317 — Zandatsu (02/11, correcao do renut/0030): o envio de texturas do overlay na saida em lista propri...

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0317-own-present-list-overlay-uploads.patch](./X360-0317-own-present-list-overlay-uploads.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (02/11, correcao do renut/0030): o envio de texturas do overlay na saida em lista propria. Sem ele o overlay falhava de vez e o medidor de FPS sumia nas Mali de tres digitos.

**Arquivos alterados (3):** `app/src/renut_engine/gpu/backend/video.cpp`, `app/src/renut_engine/gpu/backend/video.h`, `app/src/renut_engine/gpu/backend/present.cpp`

## Onde funcionou

GPUs: ARM Mali *(evidência: ProjectSwordMan/docs/NOITE_2026-11-02.md#L13)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/NOITE_2026-11-02.md#L13)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0033-own-present-list-overlay-uploads.patch` (nº original `0033`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0033-own-present-list-overlay-uploads.patch` (nº original `0033`, commit `216b5ba`, 2026-11-03)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/video.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/backend/video.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0317-own-present-list-overlay-uploads/X360-0317-own-present-list-overlay-uploads.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0317-own-present-list-overlay-uploads/X360-0317-own-present-list-overlay-uploads.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0033`).

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
