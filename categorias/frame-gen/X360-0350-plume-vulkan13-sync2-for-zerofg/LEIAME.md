# X360-0350 — Zandatsu (Android, Phase 6): negotiate Vulkan 1.3 + synchronization2 + subgroup properties in plu...

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0350-plume-vulkan13-sync2-for-zerofg.patch](./X360-0350-plume-vulkan13-sync2-for-zerofg.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 6): negotiate Vulkan 1.3 + synchronization2 + subgroup properties in plume for ZeroFG v1.1.0.


> Zandatsu (Android, Phase 6): negotiate Vulkan 1.3 + synchronization2 + subgroup properties in plume for ZeroFG v1.1.0.
> Falls back cleanly to Vulkan 1.2 on older GPUs without Vulkan 1.3.

**Arquivos alterados (2):** `app/thirdparty/plume/plume_vulkan.h`, `app/thirdparty/plume/plume_vulkan.cpp`

## Onde funcionou

GPUs: Adreno, ARM Mali

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0066-plume-vulkan13-sync2-for-zerofg.patch` (nº original `0066`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0066-plume-vulkan13-sync2-for-zerofg.patch` (nº original `0066`, commit `25ec695`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/thirdparty/plume/plume_vulkan.h: Arquivo ou diretório inexistente; erro: app/thirdparty/plume/plume_vulkan.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0350-plume-vulkan13-sync2-for-zerofg/X360-0350-plume-vulkan13-sync2-for-zerofg.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0350-plume-vulkan13-sync2-for-zerofg/X360-0350-plume-vulkan13-sync2-for-zerofg.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0066`).

## Como verificar

Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
