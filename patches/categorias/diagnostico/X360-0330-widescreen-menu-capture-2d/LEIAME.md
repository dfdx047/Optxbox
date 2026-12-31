# X360-0330 — Zandatsu (Android): menus sobre a cena no ultrawide (12/11): o frame com copia das 1280 colunas d...

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0330-widescreen-menu-capture-2d.patch](./X360-0330-widescreen-menu-capture-2d.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (Android): menus sobre a cena no ultrawide (12/11): o frame com copia das 1280 colunas do back buffer (save depois do


> Zandatsu (Android): menus sobre a cena no ultrawide (12/11): o frame com copia das 1280 colunas do back buffer (save depois do
> Start, pausa, MISSION FAILED) e 2D (16:9), e a camada de vidro do XUI (PS 35FDD96124A9C8E2) nao se desenha (a emenda).

**Arquivos alterados (4):** `app/src/renut_engine/gpu/d3d/hooks/device.cpp`, `app/src/renut_engine/gpu/guest/sa2_screen.cpp`, `app/src/renut_engine/gpu/guest/widescreen.h`, `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

Aparelhos: POCO X6 Pro 5G (Dimensity 8300 Ultra / Mali-G615 MC6) *(evidência: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L29, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L253)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L29, ProjectSwordMan/docs/POCO_X6_PRO_2026-11-12.md#L253)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0046-widescreen-menu-capture-2d.patch` (nº original `0046`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0046-widescreen-menu-capture-2d.patch` (nº original `0046`, commit `265b7a9`, 2026-11-12)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/d3d/hooks/device.cpp: Arquivo ou diretório inexistente; erro: app/src/renut_engine/gpu/guest/sa2_screen.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0330-widescreen-menu-capture-2d/X360-0330-widescreen-menu-capture-2d.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0330-widescreen-menu-capture-2d/X360-0330-widescreen-menu-capture-2d.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0046`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
