# X360-0492 — Vulkan / Kernel: tradução assíncrona de shaders em anel (ring) e redução de contenção em wait objects

- **Categoria:** `performance` (Performance, Pacing e Renderização)
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0216)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0492-bonfire-async-shader-translation-ring-wait-object-lock.patch](./X360-0492-bonfire-async-shader-translation-ring-wait-object-lock.patch)

## O que corrige

Stutters de tradução síncrona de shaders Xenos→SPIR-V e contenção de lock em objetos de espera do kernel.

**Arquivos alterados (0):** (ver arquivo `.patch`)

## Onde funcionou

não documentado

## Jogos

Dark Souls II (Xbox 360), Dark Souls (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0217-bonfire-ds2-async-shader-translation-ring-wait-object-lock.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/performance/X360-0492-bonfire-async-shader-translation-ring-wait-object-lock/X360-0492-bonfire-async-shader-translation-ring-wait-object-lock.patch
git apply <caminho-do-Optxbox>/patches/categorias/performance/X360-0492-bonfire-async-shader-translation-ring-wait-object-lock/X360-0492-bonfire-async-shader-translation-ring-wait-object-lock.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
