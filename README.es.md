<p align="center">
  <img src="docs/assets/banner.png" alt="OptXbox — Herramienta de Recompilación Estática, Optimizador GPU y Catálogo Unificado de Parches" width="100%">
</p>

<h1 align="center">OptXbox</h1>

<p align="center">
  <strong>Suite integral de ingeniería, optimización de GPU y catálogo unificado con 497 parches para ports de Xbox 360 por recompilación estática en Android (ReXGlue, Renut, Vulkan, ARM64).</strong>
</p>

<p align="center">
  <a href="https://github.com/dfdx047/Optxbox/releases/latest"><img alt="Última Versión" src="https://img.shields.io/github/v/release/dfdx047/Optxbox?include_prereleases&style=for-the-badge&color=10B981&labelColor=0F172A"></a>
  <a href="https://github.com/dfdx047/Optxbox/releases"><img alt="Descargas Totales" src="https://img.shields.io/github/downloads/dfdx047/Optxbox/total?style=for-the-badge&color=059669&labelColor=0F172A"></a>
  <a href="https://github.com/dfdx047/Optxbox/stargazers"><img alt="Estrellas en GitHub" src="https://img.shields.io/github/stars/dfdx047/Optxbox?style=for-the-badge&color=34D399&labelColor=0F172A"></a>
  <a href="LICENSE"><img alt="Licencia MIT" src="https://img.shields.io/badge/License-MIT-1E293B?style=for-the-badge&labelColor=0F172A"></a>
  <img alt="Plataforma" src="https://img.shields.io/badge/Platform-Android%20ARM64%20%7C%20Vulkan-047857?style=for-the-badge&labelColor=0F172A">
</p>

<p align="center">
  <a href="https://discord.gg/nXSANX9V6k"><img alt="Discord" src="https://img.shields.io/badge/Discord-Comunidad-5865F2?style=for-the-badge&logo=discord&logoColor=white"></a>
  <a href="https://www.youtube.com/@DFDX47"><img alt="YouTube" src="https://img.shields.io/badge/YouTube-DFDX47-FF0000?style=for-the-badge&logo=youtube&logoColor=white"></a>
  <a href="https://ko-fi.com/dfdx047"><img alt="Ko-fi" src="https://img.shields.io/badge/Ko--fi-Apoyar-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white"></a>
  <a href="https://github.com/dfdx047"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-dfdx047-181717?style=for-the-badge&logo=github&logoColor=white"></a>
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.pt-BR.md">Português (Brasil)</a> | <strong>Español</strong>
</p>

---

## 1. Visión General y Arquitectura Unificada

**OptXbox** reúne ahora en un solo repositorio unificado:

1. **La CLI y Metodología OptXbox (`optxbox/`, `docs/`, `sdk/`, `maps/`, `templates/`):** herramienta en Python 3 puro (sin dependencias externas) para inspección de `XEX2`, mapeo estático de Direct3D y hooks, análisis de capturas `.dfc`, detección de patrones de render pass/resolve, generación de `cvars.txt` y reportes automáticos por ADB en múltiples dispositivos.
2. **El Catálogo Completo del antiguo `Xbox360-Patches` (`patches/`):** los **497 parches deduplicados y verificados** (migrados desde el repositorio `Xbox360-Patches` más 19 correcciones genéricas recientes portadas de Bonfire y DragonBlast), organizados en 12 categorías técnicas con índices por síntoma, dispositivo/GPU y tabla TSV.

> **Aviso Legal:** Este repositorio contiene únicamente código fuente, scripts, parches de texto, mapas de hooks y documentación técnica. No se distribuyen archivos comerciales de juegos, ISOs, ejecutables `.xex` ni assets extraídos.

```mermaid
flowchart LR
    A["Título Xbox 360 (.iso / .xex)"] --> B["Fases 1-2: Inspección XEX y Recompilación ReXGlue"]
    B --> C["Fase 3: Capa Android, Audio, Controles y ARMv8.0/8.2"]
    C --> D["Fase 4: Vulkan / Renut y Quirks de GPU (Adreno, Turnip, Mali)"]
    D --> E["Fase 5: OptXbox CLI, Reducción de Passes, DRS y ZeroFG"]
    E --> F["Fase 6: Aplicación de Parches Verificados en patches/ (497 Parches)"]
```

### Resultados Verificados en Hardware Real

- **Dragon Fury (DBZ Budokai 3 HD):** Snapdragon 865 (Adreno 650, driver de sistema) pasó de **~37 FPS a 60 FPS** (~14,5 ms de GPU); Unisoc T770 (Mali-G57) pasó de **13 FPS a 22–24 FPS** reduciendo los cortes de render pass de **73 a 28 por cuadro**.
- **Dragon Burst (DBZ Burst Limit):** Snapdragon 865 pasó de **12–16 FPS a 41–57 FPS** con efectos activos; optimizaciones genéricas de Renut (FP16 full-chain, DepthHandOver, triple buffering, native present) validadas en Adreno 610, Adreno 830 y Mali-G615.
- **Bonfire y DragonBlast:** ZeroFG v1.3.0 / 4x puntos medios encadenados, Escala Dinámica de Resolución (DRS), aislamiento LSE para ARMv8.0, cumplimiento Android 14+ W^X (`0444`) y corrección de partidas guardadas en Android FUSE (`DT_UNKNOWN`) — todo catalogado en [`patches/`](patches/README.md).

---

## 2. Mapa Completo del Repositorio

| Ruta | Función |
|---|---|
| [`optxbox/`](optxbox/) | Paquete CLI Python 3 (`python3 -m optxbox` / `optxbox`): lector `.dfc`, detector de patrones, comparador de logs, inspector `XEX2`, mapeador D3D/hooks y reporte ADB |
| [`patches/`](patches/README.md) | Catálogo unificado de **497 parches** Xbox 360 / ReXGlue / Renut / ShiftGlue / Turnip (migrado de `Xbox360-Patches` + puertos genéricos recientes) |
| [`patches/INDICE.tsv`](patches/INDICE.tsv) | Índice tabular maestro con los 497 parches (`id`, `título`, `categoría`, `síntoma`, `dispositivos`, `juegos`, `origen`, `estado`) |
| [`patches/POR-SINTOMA.md`](patches/POR-SINTOMA.md) | Búsqueda directa por problema visual o cuello de botella observado |
| [`patches/POR-APARELHO.md`](patches/POR-APARELHO.md) | Búsqueda filtrada por dispositivo, GPU y driver Vulkan validados |
| [`patches/CLAUDE.md`](patches/CLAUDE.md) | Reglas obligatorias para buscar parches existentes antes de escribir una solución desde cero |
| [`sdk/`](sdk/README.md) | Bootstrap reproducible del ReXGlue SDK ([`setup.sh`](sdk/setup.sh), [`versions.env`](sdk/versions.env) y serie base [`sdk/patches/`](sdk/patches/)) |
| [`sdk-patches/`](sdk-patches/README.md) | Parches compartidos del SDK portados de XenDroid Plus ([`sdk-patches/xendroid-plus/`](sdk-patches/xendroid-plus/)) |
| [`docs/en/`](docs/en/) | Manuales técnicos completos en Inglés ([`ROADMAP.md`](docs/en/ROADMAP.md), [`PORTING_GUIDE.md`](docs/en/PORTING_GUIDE.md), [`RECOMPILATION.md`](docs/en/RECOMPILATION.md), [`D3D_RENDERER.md`](docs/en/D3D_RENDERER.md), etc.) |
| [`docs/pt-BR/`](docs/pt-BR/) | Manuales técnicos completos en Portugués ([`ROTEIRO.md`](docs/pt-BR/ROTEIRO.md), [`GUIA_DE_PORT.md`](docs/pt-BR/GUIA_DE_PORT.md), [`RECOMPILACAO.md`](docs/pt-BR/RECOMPILACAO.md), [`RENDERIZADOR_D3D.md`](docs/pt-BR/RENDERIZADOR_D3D.md), etc.) |
| [`maps/`](maps/README.md) | Mapas de hooks Direct3D / Renut e inventarios estáticos ([`dbz-budokai-hd/`](maps/dbz-budokai-hd/), [`dbz-burst-limit/`](maps/dbz-burst-limit/)) |
| [`templates/`](templates/port/CLAUDE.md) | Plantilla reutilizable de flujo de trabajo para nuevos ports ([`templates/port/CLAUDE.md`](templates/port/CLAUDE.md)) |
| [`tests/`](tests/) | Suite de pruebas unitarias deterministas para `.dfc`, detección de patrones, logs, D3D map y bundles |
| [`CHANGELOG.md`](CHANGELOG.md) | Historial de cambios y versiones |

---

## 3. Guía Completa: Cómo Hacer un Port de Xbox 360 de Principio a Fin

Sigue la secuencia completa en [`docs/en/ROADMAP.md`](docs/en/ROADMAP.md) (o [`docs/pt-BR/ROTEIRO.md`](docs/pt-BR/ROTEIRO.md)). Cada fase enlaza directamente con los archivos, scripts y parches reales de este repositorio.

### Fase 1 — Preparación y Extracción

1. **Instala OptXbox (Python 3.8+, cero dependencias externas):**
   ```bash
   git clone https://github.com/dfdx047/Optxbox.git
   cd Optxbox
   python3 -m optxbox --help
   # Instalación editable opcional para usar `optxbox` globalmente:
   pip install -e .
   ```
2. **Valida la ISO / `default.xex` obtenida legalmente:**
   Inspecciona Title ID, Media ID, versión XDK, punto de entrada, imports y secciones PE descifradas con [`optxbox/xex.py`](optxbox/xex.py):
   ```bash
   python3 -m optxbox xex info /ruta/a/default.xex
   # Extrae la imagen PE descifrada localmente para análisis estático (nunca hacer commit):
   python3 -m optxbox xex image /ruta/a/default.xex -o work/default.pe
   ```
3. **Estructura el repositorio del port:**
   Usa [`templates/port/CLAUDE.md`](templates/port/CLAUDE.md) como plantilla base y mantén los binarios del juego fuera de Git. Ver [`docs/en/PORTING_GUIDE.md`](docs/en/PORTING_GUIDE.md) y [`docs/en/RECOMPILATION.md`](docs/en/RECOMPILATION.md).

---

### Fase 2 — Recompilación Estática y Primer Arranque

1. **Inicializa el ReXGlue SDK con la serie base de parches:**
   Ejecuta [`sdk/setup.sh`](sdk/setup.sh) usando el commit fijado en [`sdk/versions.env`](sdk/versions.env) y [`sdk/patches/`](sdk/patches/):
   ```bash
   bash sdk/setup.sh /ruta/de/tu-port/external/rexglue-sdk
   ```
2. **Configura ReXGlue TOML y descubre funciones faltantes:**
   - Genera el código C++ desde PowerPC y resuelve saltos indirectos (`bctr`), vtables, tablas de saltos y punteros de función en datos.
   - Revisa [`patches/categorias/codegen/`](patches/categorias/codegen/) para mejoras de codegen y XenosRecomp ([`X360-0178`](patches/categorias/codegen/X360-0178-codegen-options-from-mgr-nx-deko/LEIAME.md), [`X360-0497`](patches/categorias/codegen/X360-0497-dragonblast-xenosrecomp-semantic-interpolators/LEIAME.md)).
3. **Kernel, XAM, VFS y corrección de crashes iniciales:**
   - Consulta [`docs/en/RECOMPILATION.md`](docs/en/RECOMPILATION.md) y [`docs/en/FIELD_LOG_LESSONS.md`](docs/en/FIELD_LOG_LESSONS.md).
   - Aplica el manejador de excepciones POSIX sin bucle infinito registrando el PC ([`X360-0493`](patches/categorias/diagnostico/X360-0493-dragonblast-exception-handler-no-spin-log-pc/LEIAME.md)) y revisa [`patches/categorias/xam-stfs-rede/`](patches/categorias/xam-stfs-rede/).

---

### Fase 3 — Capa Android, Controles, Audio, Guardados y ARMv8.0 / ARMv8.2

1. **Compatibilidad dual ARMv8.2 + ARMv8.0 (sin `SIGILL` por LSE):**
   - Aísla los directorios de salida de bibliotecas estáticas ARMv8.2 y ARMv8.0 con [`X360-0468`](patches/categorias/cpu-armv8.0/X360-0468-sdk-respect-output-dir/LEIAME.md) (`REXGLUE_OUTPUT_DIR`) y revisa [`patches/categorias/cpu-armv8.0/`](patches/categorias/cpu-armv8.0/) (incl. corrección SIMDe AltiVec [`X360-0482`](patches/categorias/cpu-armv8.0/X360-0482-bonfire-ppc-fix-simde-vsl-vsr-bit-shift-intrinsics/LEIAME.md)).
2. **Android 14+ W^X (`0444`) y ciclo de vida:**
   - Aplica staging solo lectura (`0444`) y detección de fallback silencioso de Turnip mediante [`X360-0474`](patches/categorias/android-base/X360-0474-android-wx-readonly-so-turnip-fallback-soc-detect/LEIAME.md).
   - Evita cuelgues en segundo plano y `SIGABRT` en `pthread_gettid_np` al cerrar con [`X360-0485`](patches/categorias/android-base/X360-0485-bonfire-android-exit-pthread-gettid-abort-apc-deadlock/LEIAME.md) y [`patches/categorias/android-base/`](patches/categorias/android-base/).
3. **Partidas guardadas en Android FUSE (`DT_UNKNOWN`):**
   - Corrige la detección de directorios cuando `readdir()` devuelve `DT_UNKNOWN` con [`X360-0467`](patches/categorias/xam-stfs-rede/X360-0467-posix-listfiles-dt-unknown/LEIAME.md).
4. **Audio (AAudio / SDL / XMA) y Controles:**
   - Soluciona underruns de audio y spam de XMA con [`X360-0488`](patches/categorias/audio/X360-0488-bonfire-audio-pace-callbacks-thread-nice/LEIAME.md), [`X360-0494`](patches/categorias/audio/X360-0494-dragonblast-logging-antispam-tag-xma-quiet/LEIAME.md) y [`patches/categorias/audio/`](patches/categorias/audio/).
   - Corrige gatillos analógicos L2/R2 y controles táctiles con [`X360-0496`](patches/categorias/entrada/X360-0496-dragonblast-android-l2-r2-triggers/LEIAME.md) y [`patches/categorias/entrada/`](patches/categorias/entrada/).

---

### Fase 4 — Renderizado Vulkan / Renut y Compatibilidad de GPU

1. **Elección de ruta gráfica:**
   - **GPU Xenos emulada sobre Vulkan (ReXGlue):** primer arranque más rápido; optimiza cortes de render pass con OptXbox.
   - **Renderizador Direct3D nativo (Renut / Plume):** intercepta Direct3D para eliminar el costo de EDRAM/resolves. Consulta [`docs/en/D3D_RENDERER.md`](docs/en/D3D_RENDERER.md), [`docs/en/NATIVE_RENDERER.md`](docs/en/NATIVE_RENDERER.md) y genera mapas estáticos con:
     ```bash
     python3 -m optxbox d3dmap /ruta/codigo_generado -o d3d_map.md
     python3 -m optxbox hookmap /ruta/mapa_o_pe ...
     ```
2. **Adreno (Driver Stock Qualcomm + Mesa Turnip):**
   - Consulta [`docs/en/TURNIP.md`](docs/en/TURNIP.md), [`docs/en/EMULATOR_LESSONS.md`](docs/en/EMULATOR_LESSONS.md) y [`patches/categorias/adreno-turnip/`](patches/categorias/adreno-turnip/).
3. **ARM Mali (Stock + PanVK):**
   - Aísla siempre las reglas específicas de driver (`GpuQuirks` por `driverID`) sin afectar la ruta genérica.
   - Parches clave en [`patches/categorias/mali/`](patches/categorias/mali/): 4 descriptor sets combinados para `maxBoundDescriptorSets < 5` ([`X360-0469`](patches/categorias/mali/X360-0469-mali-four-descriptor-sets/LEIAME.md)), eliminación de geometry shaders y depth/stencil separado ([`X360-0481`](patches/categorias/mali/X360-0481-bonfire-mali-avoid-geometry-shaders-no-separate-ds/LEIAME.md)), constantes finitas de shader, scissor pass y `noafbc`.
4. **Diagnóstico GPU a prueba de fallos:**
   - Implementa el autodiagnóstico aislado por proceso descrito en [`docs/en/GPU_TEST.md`](docs/en/GPU_TEST.md) y [`docs/en/DIAGNOSTICS.md`](docs/en/DIAGNOSTICS.md).

---

### Fase 5 — Optimización Profunda de Rendimiento

OptXbox automatiza el bucle de medición y optimización (`captura -> línea de tiempo -> patrón -> cvar/parche -> comparación`):

```bash
# 1. Extraer últimos zips de logs por ADB de todos los dispositivos conectados y comparar con la ronda anterior
python3 -m optxbox report --adb

# 2. Resumir FPS, ms de GPU, draws y cierres de pase desde un log
python3 -m optxbox perf game_last.log --min-draws 200

# 3. Inspeccionar línea de tiempo de pases, resolves y swap de una captura .dfc
python3 -m optxbox timeline capture.dfc --frame 0

# 4. Detectar patrones de cuello de botella D3D del XDK (A-D, efectos) ordenados por impacto
python3 -m optxbox analyze capture.dfc --device mali --json -o analysis.json

# 5. Generar bloque listo para cvars.txt desde el análisis
python3 -m optxbox cvars --from-analysis analysis.json

# 6. Comparar antes y después objetivamente
python3 -m optxbox compare before.log after.log --min-draws 200
```

Optimizaciones clave documentadas en [`docs/en/PATTERNS.md`](docs/en/PATTERNS.md), [`docs/en/FRAME_RATE.md`](docs/en/FRAME_RATE.md) y [`patches/categorias/performance/`](patches/categorias/performance/):

- **CPU Busy-Wait, Spinlocks y Pacing:** eliminación de polling, doble pacing VBlank y afinidad big.LITTLE ([`X360-0475`](patches/categorias/performance/X360-0475-renut-glue-vblank-pacing-cores-handshake-kgsl-turbo/LEIAME.md), [`X360-0487`](patches/categorias/performance/X360-0487-bonfire-thread-cores-big-cluster-pipeline-nice/LEIAME.md)).
- **Ancho de Banda y Shaders:** FP16 full-chain (`RelaxedPrecision`), `LOAD_OP_CLEAR` en pases fullscreen opacos, DepthHandOver, salto de dead resolves y triple buffering ([`X360-0472`](patches/categorias/performance/X360-0472-renut-generic-perf-native-present-handover-triple-buffer/LEIAME.md), [`X360-0473`](patches/categorias/performance/X360-0473-renut-ps-fp16-discard-load-and-triple-buffer/LEIAME.md)).
- **Caché de Shaders/Pipelines:** caché persistente por driver, traducción asíncrona en anillo y preasignación de texturas ([`X360-0483`](patches/categorias/vulkan/X360-0483-bonfire-vulkan-preallocate-texture-eliminate-stutters/LEIAME.md), [`X360-0492`](patches/categorias/performance/X360-0492-bonfire-async-shader-translation-ring-wait-object-lock/LEIAME.md)).
- **DRS, Escalado y Frame Generation:** DRS dinámico ([`X360-0491`](patches/categorias/performance/X360-0491-bonfire-drs-dynamic-draw-resolution-percent/LEIAME.md)), Qualcomm SGSR 1.0 ([`X360-0476`](patches/categorias/vulkan/X360-0476-renut-present-sgsr-and-min-tex-1024/LEIAME.md)), ZeroFG v1.3.0 con guarda Adreno 8xx ([`X360-0471`](patches/categorias/frame-gen/X360-0471-zerofg-v130-and-turnip-a8xx-guard/LEIAME.md)) y ZeroFG 4x puntos medios encadenados ([`X360-0490`](patches/categorias/frame-gen/X360-0490-bonfire-zerofg-4x-chained-midpoints/LEIAME.md)).

---

### Fase 6 — Cómo Aplicar y Contribuir al Catálogo de Parches

Antes de programar un fix desde cero, consulta el catálogo unificado de **497 parches** en [`patches/`](patches/README.md):

1. **Por síntoma:** [`patches/POR-SINTOMA.md`](patches/POR-SINTOMA.md)
2. **Por dispositivo / GPU / driver:** [`patches/POR-APARELHO.md`](patches/POR-APARELHO.md)
3. **Búsqueda rápida en el índice TSV:**
   ```bash
   grep -iE "mali|turnip|zerofg|pipeline|xma|armv8" patches/INDICE.tsv
   ```
4. **Valida siempre con `git apply --check` antes de aplicar:**
   ```bash
   cd /ruta/al/rexglue-sdk
   git apply --check /ruta/a/Optxbox/patches/categorias/<categoria>/X360-NNNN-<nombre>/X360-NNNN-<nombre>.patch
   git apply /ruta/a/Optxbox/patches/categorias/<categoria>/X360-NNNN-<nombre>/X360-NNNN-<nombre>.patch
   ```
5. **Contribuir nuevos parches:** sigue las reglas de evidencia estricta en [`patches/CLAUDE.md`](patches/CLAUDE.md) (deduplicar primero, no inventar hardware, incluir `LEIAME.md` y actualizar todos los índices).

---

## 4. Referencia de Comandos CLI OptXbox

Todos los comandos se ejecutan con `python3 -m optxbox <comando>` (o `optxbox <comando>` tras `pip install -e .`). Guía detallada en [`docs/en/TOOL.md`](docs/en/TOOL.md).

| Comando | Propósito |
|---|---|
| `timeline` | Muestra la línea de tiempo por cuadro: render passes, resolves EDRAM y swap de una captura `.dfc` |
| `analyze` | Detecta patrones de cuello de botella D3D del XDK (A–D, efectos) ordenados por impacto |
| `perf` | Resume FPS, ms de cuadro/GPU, draws y cierres de pase desde logs exportados |
| `compare` | Calcula diferencias objetivas entre dos logs (antes vs. después) |
| `cvars` | Genera un bloque listo de `cvars.txt` a partir del JSON de `analyze` |
| `shaders` | Extrae microcódigo de shaders de `.dfc` (y desensambla con `xdisasm` externo si existe) |
| `hookmap` | Genera mapas de hooks Direct3D para la ruta Renut |
| `xex` | Inspecciona cabeceras `XEX2` (Title ID, Media ID, XDK) y extrae la imagen PE descifrada |
| `d3dmap` | Mapea estáticamente funciones D3D del XDK en listados C++ generados por ReXGlue |
| `report` | Descarga últimos zips de logs por ADB (`--adb`) o archivos locales y resume por dispositivo |
| `profile` | Imprime el perfil JSON predeterminado para clonar y personalizar |

### Ejecutar las Pruebas

```bash
python3 -m unittest discover -s tests -t . -v
```

---

## 5. Licencia

Publicado bajo la [Licencia MIT](LICENSE). Los parches individuales en [`patches/`](patches/README.md) mantienen sus atribuciones y licencias open-source originales (ReXGlue, Xenia, XenDroid, Renut/Plume, Mesa Turnip, FidelityFX FSR, lsfg-vk).
