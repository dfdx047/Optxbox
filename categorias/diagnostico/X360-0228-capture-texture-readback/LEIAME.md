# X360-0228 — Capture texture readback

- **Categoria:** `diagnostico` (Diagnóstico, Telemetria, Profilers e Captura)
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0228-capture-texture-readback.patch](./X360-0228-capture-texture-readback.patch)

## O que corrige

**Notas técnicas presentes no código do patch:**
- 0068: inicio de uma captura de frames: todas as texturas (salvo as 2D tiled sem mips, que
- podem ser destino de resolves sem copia na memoria) voltam a ser carregadas da memoria.
- Devolve quantas.
- 9 TEXTURE (0068) u32 etapa (0 = saida do shader de carga, 1 = imagem Vulkan, nivel 0),
- u32 base fisica, u32 fmt do guest, u32 largura, u32 altura, u32 VkFormat,

**Arquivos alterados (9):** `include/rex/graphics/pipeline/texture/cache.h`, `include/rex/graphics/vulkan/command_processor.h`, `include/rex/graphics/vulkan/dbz3_capture.h`, `include/rex/graphics/vulkan/deferred_command_buffer.h`, `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/pipeline/texture/cache.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/deferred_command_buffer.cpp` (+1 arquivos)

## Onde funcionou

GPUs: Adreno 6xx; Drivers: Mesa Turnip *(evidência: DragonFury/CHANGELOG.md#L249, DragonFury/docs/ESTADO.md#L1217)*

## Jogos

Dragon Ball Z: Budokai HD Collection (DBZ1/DBZ3) *(refs: DragonFury/CHANGELOG.md#L249, DragonFury/docs/ESTADO.md#L1217)*

## De onde veio

- **DragonFury**: `patches/0068-capture-texture-readback.patch` (nº original `0068`, commit `2053063`, 2026-10-18)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: falha no patch: include/rex/graphics/pipeline/texture/cache.h:593; erro: include/rex/graphics/pipeline/texture/cache.h: patch não se aplica`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/diagnostico/X360-0228-capture-texture-readback/X360-0228-capture-texture-readback.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Confirmar no log (`logcat` / log do runtime) o aparecimento das métricas ou registros esperados sem degradar a estabilidade.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Instrumentação e logs extras podem adicionar overhead de CPU/I/O se deixados ativos em builds de produção.
