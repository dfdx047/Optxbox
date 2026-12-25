# X360-0474 — Android 14+ W^X (libgame.so somente leitura), detecção de fallback silencioso do Turnip e fallback de SoC por placa

- **Categoria:** `android-base` (Build Android, Bionic/libc++, ciclo de vida, W^X e loader de drivers)
- **Camada:** Android App / Renut Glue
- **Arquivo do patch:** [X360-0474-android-wx-readonly-so-turnip-fallback-soc-detect.patch](./X360-0474-android-wx-readonly-so-turnip-fallback-soc-detect.patch)

## O que corrige

**CVars / flags:** nenhuma

Três correções genéricas de camada Android reutilizáveis em qualquer port Xbox 360 ReXGlue:
1. **Android 14+ / `targetSdk 35` (DCL W^X):** marca `libgame.so` como somente leitura (`setReadOnly()`) antes do `renameTo()` e ao validar `ready()`, evitando `Attempt to load writable file` (`SecurityException`/recusa do ART), e restaura permissão de escrita antes de apagar ao atualizar;
2. **Detecção de fallback silencioso do Turnip (`dlopen`):** quando `REX_VULKAN_DRIVER_NAME` foi solicitado (ex.: Turnip T29 em Android 12 falhando em `pthread_getaffinity_np`), compara `VkPhysicalDeviceDriverProperties::driverID` com `VK_DRIVER_ID_QUALCOMM_PROPRIETARY` e devolve motivo `turnip-load-failed` ao launcher em vez de parecer falha genérica do Renut;
3. **Fallback de SoC pela placa (`Build.BOARD` / `Build.HARDWARE`):** consulta `BOARDS` sempre que `Build.SOC_MODEL` não casa na tabela (não apenas quando vazio), além de mapear `CQ8725` → Adreno 830 (AYN Odin 3).

**Arquivos alterados:** `app/src/main/java/.../data/GameLib.kt`, `app/src/main/java/.../drivers/TurnipSupport.java`, `app/src/main/cpp/renut/renut_glue.cpp`

## Onde funcionou

AYN Odin 3 (Android 15, `CQ8725S` / `sun` → Adreno 830), POCO X6 Pro 5G (Android 16), Xiaomi Mi A3 (Android 17) *(evidência: Dragon-Burst/CHANGELOG.md v0.2.3, commits 2250f6b e 4f7afa9)*

## Jogos

Dragon Ball Z: Burst Limit

## De onde veio

- **Dragon-Burst**: commits `2250f6b` (`GameLib.kt`, `TurnipSupport.java`) e `4f7afa9` (`renut_glue.cpp`), 2026-12-25

## Base

- **Camada alvo:** App Android / Kotlin + glue C++ (não se aplica à raiz do `rexglue-sdk`)
- **Verificação `git apply --check` na base `rexglue-sdk` `465f9ef`:** `precisa de ajuste` (arquivos da camada Android do port).

## Relações

- **Relações:** complementa `X360-0010` (`custom-vulkan-driver`) e `X360-0420` (carregamento de drivers customizados).

## Como aplicar

```bash
cd <raiz-do-projeto-android>
git apply --check /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0474-android-wx-readonly-so-turnip-fallback-soc-detect/X360-0474-android-wx-readonly-so-turnip-fallback-soc-detect.patch
git apply /home/dfdx047/AndroidStudioProjects/Xbox360-Patches/categorias/android-base/X360-0474-android-wx-readonly-so-turnip-fallback-soc-detect/X360-0474-android-wx-readonly-so-turnip-fallback-soc-detect.patch
```

## Como verificar

Testar boot em Android 14/15/16/17 confirmando `libgame.so` com permissão somente leitura (`0444`/`0400`), testar Turnip incompatível confirmando diagnóstico `turnip-load-failed`, e abrir Drivers no AYN Odin 3 confirmando detecção de Adreno 830.

## Status

`validado`

## Riscos

Caminhos de pacote Kotlin (`com/dfdx047/dragonburst/...`) devem ser adaptados ao pacote do novo port.
