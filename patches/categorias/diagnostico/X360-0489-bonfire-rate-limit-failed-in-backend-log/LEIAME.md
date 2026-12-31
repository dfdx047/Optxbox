# X360-0489 — CommandProcessor: aplicar rate-limit ao log failed-in-backend

- **Categoria:** `diagnostico` (Diagnóstico e Telemetria)
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0213)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0489-bonfire-rate-limit-failed-in-backend-log.patch](./X360-0489-bonfire-rate-limit-failed-in-backend-log.patch)

## O que corrige

Spam contínuo de mensagens de erro de backend no log reduzindo performance em cenas problemáticas.

**Arquivos alterados (1):** `src/graphics/command_processor.cpp`

## Onde funcionou

não documentado

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0214-bonfire-failed-in-backend-log-rate-limit.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/diagnostico/X360-0489-bonfire-rate-limit-failed-in-backend-log/X360-0489-bonfire-rate-limit-failed-in-backend-log.patch
git apply <caminho-do-Optxbox>/patches/categorias/diagnostico/X360-0489-bonfire-rate-limit-failed-in-backend-log/X360-0489-bonfire-rate-limit-failed-in-backend-log.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
