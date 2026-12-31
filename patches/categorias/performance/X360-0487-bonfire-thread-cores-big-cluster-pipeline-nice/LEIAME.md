# X360-0487 — Threading POSIX: fixar threads críticas no cluster big e ajustar nice da compilação de pipelines

- **Categoria:** `performance` (Performance, Pacing e Renderização)
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0211)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0487-bonfire-thread-cores-big-cluster-pipeline-nice.patch](./X360-0487-bonfire-thread-cores-big-cluster-pipeline-nice.patch)

## O que corrige

Threads críticas migrando para núcleos LITTLE e compilação de pipelines competindo com a thread principal do jogo.

**Arquivos alterados (2):** `src/core/threading_posix.cpp`, `src/graphics/vulkan/pipeline_cache.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0212-bonfire-thread-cores-big-cluster-pipeline-nice.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/performance/X360-0487-bonfire-thread-cores-big-cluster-pipeline-nice/X360-0487-bonfire-thread-cores-big-cluster-pipeline-nice.patch
git apply <caminho-do-Optxbox>/patches/categorias/performance/X360-0487-bonfire-thread-cores-big-cluster-pipeline-nice/X360-0487-bonfire-thread-cores-big-cluster-pipeline-nice.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
