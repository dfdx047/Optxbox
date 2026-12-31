# X360-0479 — Vulkan: telemetria de contenção de lock da VkQueue e fallback seguro de driver Vulkan customizado

- **Categoria:** `vulkan` (Vulkan, Shaders, Upscalers e Renut/Plume)
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0199)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0479-bonfire-queue-lock-perf-print-custom-vulkan-fallback.patch](./X360-0479-bonfire-queue-lock-perf-print-custom-vulkan-fallback.patch)

## O que corrige

Contenção da VkQueue sem visibilidade e falha ao carregar driver Vulkan customizado sem fallback.

**Arquivos alterados (4):** `src/graphics/vulkan/command_processor.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`, `src/ui/vulkan/vulkan_instance.cpp`, `src/ui/vulkan/vulkan_provider.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0200-Finish-0199-queue-lock-perf-print-custom-Vulkan-fall.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/vulkan/X360-0479-bonfire-queue-lock-perf-print-custom-vulkan-fallback/X360-0479-bonfire-queue-lock-perf-print-custom-vulkan-fallback.patch
git apply <caminho-do-Optxbox>/patches/categorias/vulkan/X360-0479-bonfire-queue-lock-perf-print-custom-vulkan-fallback/X360-0479-bonfire-queue-lock-perf-print-custom-vulkan-fallback.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
