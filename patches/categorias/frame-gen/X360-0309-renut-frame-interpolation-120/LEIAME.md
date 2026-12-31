# X360-0309 — SwordMan (Android): 120 FPS interpolado no passe final do Renut, 27/10.

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0309-renut-frame-interpolation-120.patch](./X360-0309-renut-frame-interpolation-120.patch)

## O que corrige

**Resumo documentado no patch:** SwordMan (Android): 120 FPS interpolado no passe final do Renut, 27/10.


> SwordMan (Android): 120 FPS interpolado no passe final do Renut, 27/10.
> - A interpolacao do Xenia (patch 0092, dbz3_frame_interpolation e dbz3_frame_interpolation_quality, as mesmas
>   contas) agora no Renut: shaders/host/frame_interp_ps.hlsl, passes de pixel em vez de compute. Cada frame novo do
>   jogo (60/s) e apresentado duas vezes: primeiro um gerado a meio entre o anterior e ele, depois ele (FIFO a 120 Hz).
> - O gerado vai na lista do proprio frame (draws do jogo, passes, scan-out); o real numa lista pequena propria a seguir,
>   para o anel de frames continuar com dois em voo. So com tela de 100 Hz ou mais e sem o hack de 30 FPS.
> - As capturas de teste continuam a ser os frames do propr...

**Arquivos alterados (3):** `app/src/renut_engine/gpu/backend/present.cpp`, `app/src/renut_engine/gpu/gpu.cmake`, `app/src/renut_engine/gpu/shaders/host/frame_interp_ps.hlsl`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance, Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Dragon Ball: Raging Blast 2, Banjo-Kazooie / Renut, Xenia / XenDroid Plus (títulos Xbox 360)

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0025-renut-frame-interpolation-120.patch` (nº original `0025`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0025-renut-frame-interpolation-120.patch` (nº original `0025`, commit `433795d`, 2026-10-27)
- **Dragon-Burst**: `patches/renut/0025-renut-frame-interpolation-120.patch` (nº original `0025`, commit `98b4728`, 2026-10-27)
- **DragonBlast**: `patches/renut/0025-renut-frame-interpolation-120.patch` (nº original `0025`, commit `07928db`, 2026-11-13)
- **DragonFury**: `patches/renut/0025-renut-frame-interpolation-120.patch` (nº original `0025`, commit `89ef2e4`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/gpu.cmake: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0309-renut-frame-interpolation-120/X360-0309-renut-frame-interpolation-120.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0309-renut-frame-interpolation-120/X360-0309-renut-frame-interpolation-120.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0025`).

## Como verificar

Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
