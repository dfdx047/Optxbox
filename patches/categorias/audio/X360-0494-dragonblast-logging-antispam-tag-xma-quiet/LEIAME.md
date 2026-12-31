# X360-0494 — Logging / XMA: tag anti-spam no logger e silenciamento de avisos repetitivos do decodificador XMA

- **Categoria:** `audio` (Áudio (AAudio, SDL, XMA))
- **Camada / Base:** ReXGlue SDK 0.10.0 (f5337cd + série Android)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0494-dragonblast-logging-antispam-tag-xma-quiet.patch](./X360-0494-dragonblast-logging-antispam-tag-xma-quiet.patch)

## O que corrige

Flood de avisos do decodificador XMA poluindo logcat e consumindo ciclos de CPU em gameplay.

**Arquivos alterados (2):** `src/core/logging.cpp`, `src/audio/xma_decoder.cpp`

## Onde funcionou

não documentado

## Jogos

Dragon Ball: Raging Blast 1/2

## De onde veio

- `DragonBlast/patches/rexglue-sdk-android/0051-logging-antispam-tag-and-xma-quiet.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/audio/X360-0494-dragonblast-logging-antispam-tag-xma-quiet/X360-0494-dragonblast-logging-antispam-tag-xma-quiet.patch
git apply <caminho-do-Optxbox>/patches/categorias/audio/X360-0494-dragonblast-logging-antispam-tag-xma-quiet/X360-0494-dragonblast-logging-antispam-tag-xma-quiet.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
