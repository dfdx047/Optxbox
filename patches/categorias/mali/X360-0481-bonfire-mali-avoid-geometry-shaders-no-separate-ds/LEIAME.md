# X360-0481 — Mali: evitar geometry shaders pesados e desabilitar depth/stencil separado quando desnecessário

- **Categoria:** `mali` (ARM Mali e PanVK)
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0202)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0481-bonfire-mali-avoid-geometry-shaders-no-separate-ds.patch](./X360-0481-bonfire-mali-avoid-geometry-shaders-no-separate-ds.patch)

## O que corrige

Queda severa de FPS e overhead de tiler em GPUs ARM Mali causados por geometry shaders e depth/stencil separado.

**Arquivos alterados (2):** `src/graphics/vulkan/primitive_processor.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

ARM Mali; Anbernic RG Cube (Mali-G57)

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0203-perf-mali-avoid-geometry-shaders-and-disable-separat.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/mali/X360-0481-bonfire-mali-avoid-geometry-shaders-no-separate-ds/X360-0481-bonfire-mali-avoid-geometry-shaders-no-separate-ds.patch
git apply <caminho-do-Optxbox>/patches/categorias/mali/X360-0481-bonfire-mali-avoid-geometry-shaders-no-separate-ds/X360-0481-bonfire-mali-avoid-geometry-shaders-no-separate-ds.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
