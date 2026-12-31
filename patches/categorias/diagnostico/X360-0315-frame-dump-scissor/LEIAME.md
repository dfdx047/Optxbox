# X360-0315 — Zandatsu (02/11, minimapa nas Mali de tres digitos): o dump de um frame passa a dizer o scissor,...

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** Renut / Plume (renderer nativo D3D9→Vulkan)
- **Arquivo do patch:** [X360-0315-frame-dump-scissor.patch](./X360-0315-frame-dump-scissor.patch)

## O que corrige

**Resumo documentado no patch:** Zandatsu (02/11, minimapa nas Mali de tres digitos): o dump de um frame passa a dizer o scissor, o viewport e os planos de recorte de cada draw. So diagnostico: sem efeito com o dump desligado.

**Arquivos alterados (1):** `app/src/renut_engine/gpu/render/draw.cpp`

## Onde funcionou

Aparelhos: AYN Odin 3; GPUs: ARM Mali *(evidência: ProjectSwordMan/docs/NOITE_2026-11-02.md#L24)*

## Jogos

Metal Gear Rising: Revengeance *(refs: ProjectSwordMan/docs/NOITE_2026-11-02.md#L24)*

## De onde veio

- **DarkSoulsAndroid**: `patches/renut/0031-frame-dump-scissor.patch` (nº original `0031`, commit `40aaa52`, 2026-12-01)
- **ProjectSwordMan**: `patches/renut/0031-frame-dump-scissor.patch` (nº original `0031`, commit `f12c1b2`, 2026-11-03)

## Base

- **Camada alvo:** Renut / Plume (renderer nativo D3D9→Vulkan integrado em `app/src/renut_engine/` e `third_party/plume/`; não se aplica diretamente à raiz do `rexglue-sdk`).
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: app/src/renut_engine/gpu/render/draw.cpp: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <raiz-do-projeto-android-com-renut>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0315-frame-dump-scissor/X360-0315-frame-dump-scissor.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0315-frame-dump-scissor/X360-0315-frame-dump-scissor.patch
```
Ordem: aplicar na sequência `patches/renut/` do projeto (número original `0031`).

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
