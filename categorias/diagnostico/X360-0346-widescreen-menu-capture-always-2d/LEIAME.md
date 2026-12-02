# X360-0346 — Zandatsu (Android, Phase 5D+++): remove 500-draw cap on captures-based 2D menu detection.

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0346-widescreen-menu-capture-always-2d.patch](./X360-0346-widescreen-menu-capture-always-2d.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android, Phase 5D+++): remove 500-draw cap on captures-based 2D menu detection.


> Zandatsu (Android, Phase 5D+++): remove 500-draw cap on captures-based 2D menu detection.
> Save Slot 1 hovers at 498-502 draws, which oscillated out of 2D mode; 1280-column back-buffer
> captures only occur on Save/Pause/MISSION FAILED menus.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/d3d/hooks/device.cpp`

## Onde funcionou

não documentado

## Jogos

Metal Gear Rising: Revengeance

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0062-widescreen-menu-capture-always-2d.patch` (nº original `0062`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0062-widescreen-menu-capture-always-2d.patch` (nº original `0062`, commit `dda9e07`, 2026-11-22)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/d3d/hooks/device.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0346-widescreen-menu-capture-always-2d/X360-0346-widescreen-menu-capture-always-2d.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0346-widescreen-menu-capture-always-2d/X360-0346-widescreen-menu-capture-always-2d.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0062`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
