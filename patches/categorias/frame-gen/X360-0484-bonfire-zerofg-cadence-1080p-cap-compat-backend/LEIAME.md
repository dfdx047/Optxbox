# X360-0484 — ZeroFG / UI: corrigir cadência de quadros interpolados, teto 1080p e modo compatível de backend

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0205)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0484-bonfire-zerofg-cadence-1080p-cap-compat-backend.patch](./X360-0484-bonfire-zerofg-cadence-1080p-cap-compat-backend.patch)

## O que corrige

Cadência irregular (judder) no ZeroFG, estouro de banda acima de 1080p e falhas em backends Vulkan restritos.

**Arquivos alterados (7):** `include/rex/ui/presenter.h`, `include/rex/ui/surface_android.h`, `src/ui/presenter.cpp`, `src/ui/surface_android.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`, `src/ui/window_sdl.cpp`, `src/ui/windowed_app_context_sdl.cpp`

## Onde funcionou

AYN Odin 3; Retroid Pocket 5 (SD865 / Adreno 650); Anbernic RG Cube (Mali-G57)

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0206-ui-zerofg-fix-ZeroFG-cadence-1080p-cap-compat-backen.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/frame-gen/X360-0484-bonfire-zerofg-cadence-1080p-cap-compat-backend/X360-0484-bonfire-zerofg-cadence-1080p-cap-compat-backend.patch
git apply <caminho-do-Optxbox>/patches/categorias/frame-gen/X360-0484-bonfire-zerofg-cadence-1080p-cap-compat-backend/X360-0484-bonfire-zerofg-cadence-1080p-cap-compat-backend.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
