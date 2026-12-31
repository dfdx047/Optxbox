# X360-0269 — Fg static pixels pixel vectors

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada:** ReXGlue SDK
- **Arquivo do patch:** [X360-0269-fg-static-pixels-pixel-vectors.patch](./X360-0269-fg-static-pixels-pixel-vectors.patch)

## O que corrige

**CVars definidas:** `gpu_frame_generation_pixel_vectors`

**Notas técnicas presentes no código do patch:**
- still_: per-pixel count of unchanged real frame pairs (0..2), for static HUD pixels.

**Arquivos alterados (3):** `src/graphics/vulkan/frame_generation.cpp`, `src/graphics/vulkan/frame_generation.h`, `src/graphics/vulkan/frame_generation_shaders.inc`

## Onde funcionou

não documentado

## Jogos

não documentado

## De onde veio

- **DragonBlast**: `patches/rexglue-sdk-android/0031-fg-static-pixels-pixel-vectors.patch` (nº original `0031`, commit `654b2ab`, 2026-10-12)

## Base

- **SDK alvo original:** `rexglue-sdk` v0.10.0 (`f5337cdc947ff6d4c4196737e2c807a48f2a1fc2`)
- **Verificação `git apply --check` na base `465f9ef502f96c3652b85daa223608920faf451a`:** `precisa de ajuste`
  - Standalone em `465f9ef` limpo: falhou (`erro: src/graphics/vulkan/frame_generation.cpp: Arquivo ou diretório inexistente; erro: src/graphics/vulkan/frame_generation.h: Arquivo ou diretório inexistente`).

## Relações

- **Dependências diretas detectadas:** nenhuma dependência de hunk obrigatória em `465f9ef` (ou camada própria fora do SDK).

## Como aplicar

```bash
cd <caminho-do-rexglue-sdk>
git apply --3way /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/frame-gen/X360-0269-fg-static-pixels-pixel-vectors/X360-0269-fg-static-pixels-pixel-vectors.patch
```
Ordem: verificar a base alvo (0.10.0 `f5337cd` ou checkpoint `b769fa4`) e resolver eventuais conflitos de contexto antes de compilar.

## Como verificar

Verificar a presença e o efeito das CVars: `gpu_frame_generation_pixel_vectors`. Ativar o modo correspondente em execução, conferir a cadência de apresentação (FPS exibido / intervalos de refresh) e checar ausência de artefatos graves ou `VK_ERROR_DEVICE_LOST`.

## Status

`experimental`

## Riscos

Não aplica diretamente em `465f9ef` limpo — exige adaptação de contexto ou aplicação na camada/versão correta para evitar regressões silenciosas. Geração/interpolação de quadros adiciona latência (em geral +1 quadro ou mais), exige suporte Vulkan/refresh compatível e pode introduzir artefatos em HUD ou cutscenes se o pacing não estiver alinhado.
