# X360-0216 — Render into texture hot reload

- **Categoria:** `performance` (Performance (pacing, waits, resolves, render targets, CPU/GPU))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0216-render-into-texture-hot-reload.patch](./X360-0216-render-into-texture-hot-reload.patch)

## O que corrige

**CVars / opções adicionadas pelo patch:**
- `vulkan_async_skip_incomplete_frames`: When async shader compilation is enabled, skip presenting frames that used placeholder pipelines to avoid visible flashing

**Notas técnicas presentes no código do patch:**
- Dragon Burst (render nativo, passo 4): a cor 0 e uma vista B8G8R8A8 de uma textura
- (desenho direto com a troca R/B do resolve). So com dynamic rendering.
- Dragon Burst: render nativo, passo 4 (dbz3_render_into_texture) - um passe que acaba num
- resolve de cor para uma textura desenha direto nessa textura (sem o resolve).
- Devolve a vista da textura para o alvo de cor (e poe-na em COLOR_ATTACHMENT_OPTIMAL) ou

**Arquivos alterados (5):** `include/rex/graphics/vulkan/render_target_cache.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/render_target_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

Aparelhos: Retroid Pocket 5 (SD865 / Adreno 650); GPUs: ARM Mali; Drivers: Mesa Turnip, Driver Qualcomm do sistema *(evidência: DragonFury/CHANGELOG.md#L416, DragonFury/docs/ESTADO.md#L923)*

## Jogos

Dragon Ball Z: Burst Limit, Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L416, DragonFury/docs/ESTADO.md#L923)*

## De onde veio

- **DragonFury**: `patches/0054-render-into-texture-hot-reload.patch` (nº original `0054`, commit `f60f59d`, 2026-10-17)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/vulkan/texture_cache.h:60; erro: include/rex/graphics/vulkan/texture_cache.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/performance/X360-0216-render-into-texture-hot-reload/X360-0216-render-into-texture-hot-reload.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `dbz3_render_into_texture`, `dbz3_rit_textures`, `dbz3_rit_textures_turnip`. Medir FPS médio, 1% low, p95/p99 de frame time e tempo de CPU/GPU em cena fixa antes e depois do patch (teste A/B).

## Status

`validado`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Alterações no pipeline Vulkan, render targets ou sincronização podem variar entre drivers (Qualcomm stock, Turnip, Mali, PanVK) e causar corrupção visual ou `VK_ERROR_DEVICE_LOST` fora do cenário validado.
