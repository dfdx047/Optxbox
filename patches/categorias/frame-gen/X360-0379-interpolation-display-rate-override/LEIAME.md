# X360-0379 — Dragon Fury renut/0206: dbz3_frame_interpolation_display_hz also sets the display rate for Renut'...

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0379-interpolation-display-rate-override.patch](./X360-0379-interpolation-display-rate-override.patch)

## O que corrige

**Resumo documentado no patch:** Dragon Fury renut/0206: dbz3_frame_interpolation_display_hz also sets the display rate for Renut's 120 FPS


> Dragon Fury renut/0206: dbz3_frame_interpolation_display_hz also sets the display rate for Renut's 120 FPS
> interpolation (as in the Xenia presenter), to prove the generated frames on a 60 Hz display.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/present.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3), Xenia / XenDroid Plus (títulos Xbox 360) *(refs: DragonFury/docs/PROGRESSO.md#L191)*

## De onde veio

- **DragonFury**: `patches/renut/0206-interpolation-display-rate-override.patch` (nº original `0206`, commit `dd27174`, 2026-10-30)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0379-interpolation-display-rate-override/X360-0379-interpolation-display-rate-override.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0379-interpolation-display-rate-override/X360-0379-interpolation-display-rate-override.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0206`).

## Como verificar

Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
