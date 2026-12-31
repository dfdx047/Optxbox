# X360-0480 — Vulkan Presenter: integração do ZeroFG v1.1.0 (geração de quadros por fluxo óptico no ReXGlue SDK)

- **Categoria:** `frame-gen` (Frame Generation e Interpolação (ZeroFG, FSR 3.1, LSFG 3.1))
- **Camada / Base:** ReXGlue SDK (465f9ef + série 0000-0201)
- **Status:** `validado`
- **Arquivo do patch:** [X360-0480-bonfire-vulkan-zerofg-v110-frame-generation.patch](./X360-0480-bonfire-vulkan-zerofg-v110-frame-generation.patch)

## O que corrige

Integração nativa de Frame Generation ZeroFG v1.1.0 diretamente no presenter Vulkan do ReXGlue SDK.

**Arquivos alterados (2):** `src/ui/vulkan/vulkan_device.cpp`, `src/ui/vulkan/vulkan_presenter.cpp`

## Onde funcionou

AYN Odin 3; Retroid Pocket 5 (SD865 / Adreno 650); Anbernic RG Cube (Mali-G57)

## Jogos

Dark Souls (Xbox 360), Dark Souls II (Xbox 360)

## De onde veio

- `DarkSoulsAndroid/patches/0202-feat-vulkan-integrate-ZeroFG-v1.1.0-frame-generation.patch`

## Como aplicar

```bash
cd <raiz-do-repositorio-alvo>
git apply --check <caminho-do-Optxbox>/patches/categorias/frame-gen/X360-0480-bonfire-vulkan-zerofg-v110-frame-generation/X360-0480-bonfire-vulkan-zerofg-v110-frame-generation.patch
git apply <caminho-do-Optxbox>/patches/categorias/frame-gen/X360-0480-bonfire-vulkan-zerofg-v110-frame-generation/X360-0480-bonfire-vulkan-zerofg-v110-frame-generation.patch
```

> Se `git apply --check` indicar diferença de contexto (por exemplo, outra revisão do `rexglue-sdk` ou camada `Renut`/`Plume`), aplique com `git apply --3way` ou porte os hunks manualmente consultando o arquivo `.patch`.
