# X360-0222 — Postfx off learned

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0222-postfx-off-learned.patch](./X360-0222-postfx-off-learned.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- DBZ3-Android (0062): FXAA e profundidade de campo desligados. Os dois leem uma copia do ecra
- (resolve) e voltam a desenha-lo; o resolve do FXAA LIMPA o ecra. Saltar o draw so e seguro se
- a entrada dele veio, neste frame, de um resolve do mesmo render target em que ele desenha e
- esse resolve nao limpou. Antes (0047) a limpeza era tirada so a um resolve 1x de 1280x720 na
- base 0, e o draw era sempre saltado: a entrar no jogo com o FXAA desligado (menus com outro

**Arquivos alterados (2):** `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L360, DragonFury/docs/ESTADO.md#L1051)*

## De onde veio

- **DragonFury**: `patches/0062-postfx-off-learned.patch` (nº original `0062`, commit `c97f3f1`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: src/graphics/vulkan/command_processor.cpp:196; erro: src/graphics/vulkan/command_processor.cpp: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0222-postfx-off-learned/X360-0222-postfx-off-learned.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
