# X360-0351 — Zandatsu (Android, Phase 6): integrate ZeroFG v1.1.0 (ReallyZero / Zero) into Renut present.

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0351-renut-zerofg-framegen.patch](./X360-0351-renut-zerofg-framegen.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 6): integrate ZeroFG v1.1.0 (ReallyZero / Zero) into Renut present.


> Zandatsu (Android, Phase 6): integrate ZeroFG v1.1.0 (ReallyZero / Zero) into Renut present.
> Uses 3-slot history ring + per-frame-in-flight output, own present list on Mali for kGenerated,
> Backend::kCompat on Mali (0x13B5) to avoid subgroup/quad checkerboard artifacts, linear gamma=1.0 copy, and 720p work cap.

**CVars definidas:** `swordman_zerofg_mode`, `swordman_zerofg_max_height`

**Arquivos alterados (1):** `app/src/renut_engine/gpu/backend/present.cpp`

## Onde funcionou

GPUs: ARM Mali

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0067-renut-zerofg-framegen.patch` (nº original `0067`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0067-renut-zerofg-framegen.patch` (nº original `0067`, commit `51dfb9f`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/backend/present.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).
- **Dependência:** requer `X360-0350` (`plume-vulkan13-sync2-for-zerofg`) e a biblioteca `third_party/zerofg` (v1.1.0); complementado por `X360-0353` (`fix-mali-robustness-zerofg-cutscene-pacing`).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0351-renut-zerofg-framegen/X360-0351-renut-zerofg-framegen.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0351-renut-zerofg-framegen/X360-0351-renut-zerofg-framegen.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0067`).

## Como verificar

Verificar a presença e o efeito das CVars: `swordman_zerofg_mode`, `swordman_zerofg_max_height`. Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
