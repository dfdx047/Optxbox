# X360-0483 — Vulkan: eliminar engasgos (stutters) pré-alocando recursos de textura e buffers

- **Categoria:** `vulkan` (Vulkan, Shaders, Upscalers e Renut/Plume)
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0204)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0483-bonfire-vulkan-preallocate-texture-eliminate-stutters.patch](./X360-0483-bonfire-vulkan-preallocate-texture-eliminate-stutters.patch)

## O que corrige

Picos de frametime (stutters) durante streaming de cena por alocação tardia de recursos de textura no Vulkan.

**Arquivos alterados (5):** `include/rex/graphics/vulkan/texture_cache.h`, `src/graphics/primitive_processor.cpp`, `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`, `src/graphics/vulkan/texture_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0205-vulkan-eliminate-frame-stutters-preallocate-texture-.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/vulkan/X360-0483-bonfire-vulkan-preallocate-texture-eliminate-stutters/X360-0483-bonfire-vulkan-preallocate-texture-eliminate-stutters.patch
git apply <caminho-do-Optxbox>/patches/categorias/vulkan/X360-0483-bonfire-vulkan-preallocate-texture-eliminate-stutters/X360-0483-bonfire-vulkan-preallocate-texture-eliminate-stutters.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
