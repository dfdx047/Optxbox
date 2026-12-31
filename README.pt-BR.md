<p align="center">
  <img src="docs/assets/banner.png" alt="OptXbox — Toolkit de Recompilação Estática, Otimizador de GPU e Catálogo Unificado de Patches" width="100%">
</p>

<h1 align="center">OptXbox</h1>

<p align="center">
  <strong>Suíte completa de engenharia, otimização de GPU e catálogo unificado com 497 patches para ports de Xbox 360 por recompilação estática no Android (ReXGlue, Renut, Vulkan, ARM64).</strong>
</p>

<p align="center">
  <a href="https://github.com/dfdx047/Optxbox/releases/latest"><img alt="Última Versão" src="https://img.shields.io/github/v/release/dfdx047/Optxbox?include_prereleases&style=for-the-badge&color=10B981&labelColor=0F172A"></a>
  <a href="https://github.com/dfdx047/Optxbox/releases"><img alt="Total de Downloads" src="https://img.shields.io/github/downloads/dfdx047/Optxbox/total?style=for-the-badge&color=059669&labelColor=0F172A"></a>
  <a href="https://github.com/dfdx047/Optxbox/stargazers"><img alt="Estrelas no GitHub" src="https://img.shields.io/github/stars/dfdx047/Optxbox?style=for-the-badge&color=34D399&labelColor=0F172A"></a>
  <a href="LICENSE"><img alt="Licença MIT" src="https://img.shields.io/badge/License-MIT-1E293B?style=for-the-badge&labelColor=0F172A"></a>
  <img alt="Plataforma" src="https://img.shields.io/badge/Platform-Android%20ARM64%20%7C%20Vulkan-047857?style=for-the-badge&labelColor=0F172A">
</p>

<p align="center">
  <a href="https://discord.gg/nXSANX9V6k"><img alt="Discord" src="https://img.shields.io/badge/Discord-Comunidade-5865F2?style=for-the-badge&logo=discord&logoColor=white"></a>
  <a href="https://www.youtube.com/@DFDX47"><img alt="YouTube" src="https://img.shields.io/badge/YouTube-DFDX47-FF0000?style=for-the-badge&logo=youtube&logoColor=white"></a>
  <a href="https://ko-fi.com/dfdx047"><img alt="Ko-fi" src="https://img.shields.io/badge/Ko--fi-Apoiar-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white"></a>
  <a href="https://github.com/dfdx047"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-dfdx047-181717?style=for-the-badge&logo=github&logoColor=white"></a>
</p>

<p align="center">
  <a href="README.md">English</a> | <strong>Português (Brasil)</strong> | <a href="README.es.md">Español</a>
</p>

---

## 1. Visão Geral e Arquitetura Unificada

O **OptXbox** agora unifica em um único repositório duas frentes essenciais de engenharia para ports nativos de Xbox 360 no Android:

1. **Ferramenta CLI e Metodologia OptXbox (`optxbox/`, `docs/`, `sdk/`, `maps/`, `templates/`):** utilitário em Python 3 puro (zero dependências externas) para inspeção de `XEX2`, mapeamento estático de Direct3D/hooks, análise de capturas `.dfc`, reconhecimento de padrões de quebra de render pass/resolve, geração de `cvars.txt` e relatórios automáticos via ADB entre múltiplos aparelhos.
2. **Catálogo Completo do antigo `Xbox360-Patches` (`patches/`):** todos os **497 patches deduplicados e verificados** (incluindo os 478 do repositório `Xbox360-Patches` + 19 patches genéricos recentes portados de Bonfire e DragonBlast), organizados em 12 categorias técnicas com índices por sintoma, aparelho/GPU e tabela TSV.

> **Aviso Legal:** Este repositório contém exclusivamente código-fonte, scripts, patches em texto, mapas de hooks e documentação técnica. Nenhum binário comercial, ISO, arquivo `.xex` ou asset extraído de jogos é distribuído aqui.

```mermaid
flowchart LR
    A["Jogo Xbox 360 (.iso / .xex)"] --> B["Fases 1-2: Inspeção XEX e Recompilação ReXGlue"]
    B --> C["Fase 3: Camada Android, Áudio, Controles e ARMv8.0/8.2"]
    C --> D["Fase 4: Vulkan / Renut e Quirks de GPU (Adreno, Turnip, Mali)"]
    D --> E["Fase 5: OptXbox CLI, Redução de Passes, DRS e ZeroFG"]
    E --> F["Fase 6: Aplicação de Patches Verificados em patches/ (497 Patches)"]
```

### Resultados Medidos em Hardware Real

- **Dragon Fury (DBZ Budokai 3 HD):** Snapdragon 865 (Adreno 650, driver do sistema) subiu de **~37 FPS para 60 FPS** (~14,5 ms de GPU); Unisoc T770 (Mali-G57) subiu de **13 FPS para 22–24 FPS** ao cortar quebras de render pass de **73 para 28 por quadro**.
- **Dragon Burst (DBZ Burst Limit):** Snapdragon 865 subiu de **12–16 FPS para 41–57 FPS** com efeitos ligados; otimizações genéricas no Renut (FP16 full-chain, DepthHandOver, triple buffering, native present) validadas em Adreno 610, Adreno 830 e Mali-G615.
- **Bonfire e DragonBlast:** ZeroFG v1.3.0 / 4x pontos médios encadeados, Resolução Dinâmica (DRS), isolamento de instruções LSE ARMv8.0, conformidade Android 14+ W^X (`0444`) e correção de saves no Android FUSE (`DT_UNKNOWN`) — todos catalogados em [`patches/`](patches/README.md).

---

## 2. Mapa Completo do Repositório

| Caminho | Função |
|---|---|
| [`optxbox/`](optxbox/) | Pacote CLI Python 3 (`python3 -m optxbox` / `optxbox`): leitura de capturas `.dfc`, detecção de padrões, comparador de logs, leitor `XEX2`, mapeador D3D/hooks e relatório via ADB |
| [`patches/`](patches/README.md) | Catálogo unificado com **497 patches** de Xbox 360 / ReXGlue / Renut / ShiftGlue / Turnip (migrado do `Xbox360-Patches` + novas adições genéricas) |
| [`patches/INDICE.tsv`](patches/INDICE.tsv) | Índice tabular completo dos 497 patches (`id`, `título`, `categoria`, `sintoma`, `aparelhos`, `jogos`, `origem`, `status`) |
| [`patches/POR-SINTOMA.md`](patches/POR-SINTOMA.md) | Busca direta pelo bug visível na tela ou sintoma de performance nos logs |
| [`patches/POR-APARELHO.md`](patches/POR-APARELHO.md) | Busca filtrada por aparelho, GPU e driver Vulkan validados em hardware real |
| [`patches/CLAUDE.md`](patches/CLAUDE.md) | Regras obrigatórias de pesquisa e rigor factual antes de escrever qualquer correção do zero |
| [`sdk/`](sdk/README.md) | Bootstrap reproduzível do ReXGlue SDK ([`setup.sh`](sdk/setup.sh), [`versions.env`](sdk/versions.env) e série sequencial [`sdk/patches/`](sdk/patches/)) |
| [`sdk-patches/`](sdk-patches/README.md) | Patches compartilhados portados do XenDroid Plus ([`sdk-patches/xendroid-plus/`](sdk-patches/xendroid-plus/)) |
| [`docs/pt-BR/`](docs/pt-BR/) | Manuais técnicos completos em Português ([`ROTEIRO.md`](docs/pt-BR/ROTEIRO.md), [`GUIA_DE_PORT.md`](docs/pt-BR/GUIA_DE_PORT.md), [`RECOMPILACAO.md`](docs/pt-BR/RECOMPILACAO.md), [`RENDERIZADOR_D3D.md`](docs/pt-BR/RENDERIZADOR_D3D.md), etc.) |
| [`docs/en/`](docs/en/) | Manuais técnicos completos em Inglês ([`ROADMAP.md`](docs/en/ROADMAP.md), [`PORTING_GUIDE.md`](docs/en/PORTING_GUIDE.md), [`RECOMPILATION.md`](docs/en/RECOMPILATION.md), [`D3D_RENDERER.md`](docs/en/D3D_RENDERER.md), etc.) |
| [`maps/`](maps/README.md) | Mapas de hooks Direct3D / Renut e inventários estáticos de funções D3D ([`dbz-budokai-hd/`](maps/dbz-budokai-hd/), [`dbz-burst-limit/`](maps/dbz-burst-limit/)) |
| [`templates/`](templates/port/CLAUDE.md) | Modelo pronto de instruções e fluxo de port ([`templates/port/CLAUDE.md`](templates/port/CLAUDE.md)) |
| [`tests/`](tests/) | Suíte de testes unitários determinísticos cobrindo `.dfc`, detecção de padrões, comparação de logs, mapa D3D e empacotamento |
| [`CHANGELOG.md`](CHANGELOG.md) | Histórico de versões e marcos |

---

## 3. Guia Completo: Como Fazer um Port de Xbox 360 do Início ao Fim

Siga a ordem de fases do roteiro mestre em [`docs/pt-BR/ROTEIRO.md`](docs/pt-BR/ROTEIRO.md). Cada etapa abaixo aponta diretamente para os arquivos, scripts e patches reais deste repositório.

### Fase 1 — Preparação e Extração

1. **Instale o OptXbox (Python 3.8+, sem dependências externas):**
   ```bash
   git clone https://github.com/dfdx047/Optxbox.git
   cd Optxbox
   python3 -m optxbox --help
   # Instalação editável opcional para o comando global `optxbox`:
   pip install -e .
   ```
2. **Valide a ISO / `default.xex` extraída legalmente:**
   Verifique Title ID, Media ID, versão do XDK, entry point, imports e imagem PE descriptografada com [`optxbox/xex.py`](optxbox/xex.py):
   ```bash
   python3 -m optxbox xex info /caminho/para/default.xex
   # Extrai a imagem PE descriptografada localmente para análise estática (nunca commitar):
   python3 -m optxbox xex image /caminho/para/default.xex -o work/default.pe
   ```
3. **Estruture o projeto e fixe as entradas:**
   Use [`templates/port/CLAUDE.md`](templates/port/CLAUDE.md) como modelo base e mantenha binários do jogo fora do Git. Consulte [`docs/pt-BR/GUIA_DE_PORT.md`](docs/pt-BR/GUIA_DE_PORT.md) e [`docs/pt-BR/RECOMPILACAO.md`](docs/pt-BR/RECOMPILACAO.md).

---

### Fase 2 — Recompilação Estática e Primeiro Boot

1. **Prepare o ReXGlue SDK já corrigido:**
   Execute [`sdk/setup.sh`](sdk/setup.sh) para clonar o commit fixado em [`sdk/versions.env`](sdk/versions.env) e aplicar a série base em [`sdk/patches/`](sdk/patches/):
   ```bash
   bash sdk/setup.sh /caminho/do/seu-port/external/rexglue-sdk
   ```
2. **Configure o TOML do ReXGlue e descubra funções faltantes:**
   - Gere o código C++ a partir do PowerPC e mapeie desvios indiretos (`bctr`), vtables, jump tables e ponteiros de função em dados.
   - Confira [`patches/categorias/codegen/`](patches/categorias/codegen/) para melhorias de codegen e XenosRecomp (como [`X360-0178`](patches/categorias/codegen/X360-0178-codegen-options-from-mgr-nx-deko/LEIAME.md) e [`X360-0497`](patches/categorias/codegen/X360-0497-dragonblast-xenosrecomp-semantic-interpolators/LEIAME.md)).
3. **Kernel, XAM, VFS e triagem dos primeiros crashes:**
   - Consulte [`docs/pt-BR/RECOMPILACAO.md`](docs/pt-BR/RECOMPILACAO.md) e [`docs/pt-BR/LICOES_LOGS_DE_CAMPO.md`](docs/pt-BR/LICOES_LOGS_DE_CAMPO.md) para varredura de código não registrado e análise de falhas iniciais.
   - Aplique o handler de exceção POSIX sem spin infinito registrando o PC da falha ([`X360-0493`](patches/categorias/diagnostico/X360-0493-dragonblast-exception-handler-no-spin-log-pc/LEIAME.md)) e consulte [`patches/categorias/xam-stfs-rede/`](patches/categorias/xam-stfs-rede/) para correções de XAM, STFS/DLC e rede.

---

### Fase 3 — Camada Android, Controles, Áudio, Saves e ARMv8.0 / ARMv8.2

1. **Compatibilidade Dual ARMv8.2 + ARMv8.0 (zero `SIGILL` por LSE):**
   - Isole estritamente os diretórios de saída das bibliotecas estáticas ARMv8.2 e ARMv8.0 aplicando [`X360-0468`](patches/categorias/cpu-armv8.0/X360-0468-sdk-respect-output-dir/LEIAME.md) (`REXGLUE_OUTPUT_DIR`) para evitar vazamento de instruções LSE no `.so` ARMv8.0. Veja também [`patches/categorias/cpu-armv8.0/`](patches/categorias/cpu-armv8.0/) (incl. correção SIMDe AltiVec [`X360-0482`](patches/categorias/cpu-armv8.0/X360-0482-bonfire-ppc-fix-simde-vsl-vsr-bit-shift-intrinsics/LEIAME.md)).
2. **Conformidade Android 14+ W^X (`0444`) e ciclo de vida:**
   - No Android 14/15 (`targetSdk 35`), o `System.load()` bloqueia `.so` com permissão de escrita. Aplique staging somente leitura (`0444`) e detecção de fallback silencioso do Turnip via [`X360-0474`](patches/categorias/android-base/X360-0474-android-wx-readonly-so-turnip-fallback-soc-detect/LEIAME.md).
   - Evite travamentos ao retornar do segundo plano e `SIGABRT` em `pthread_gettid_np` ao encerrar com [`X360-0485`](patches/categorias/android-base/X360-0485-bonfire-android-exit-pthread-gettid-abort-apc-deadlock/LEIAME.md) e [`patches/categorias/android-base/`](patches/categorias/android-base/).
3. **Saves no Android FUSE (`DT_UNKNOWN`):**
   - Quando o FUSE/sdcardfs retorna `d_type == DT_UNKNOWN` em `readdir()`, o `ContentManager::ListContent()` enxerga 0 saves. Corrija com [`X360-0467`](patches/categorias/xam-stfs-rede/X360-0467-posix-listfiles-dt-unknown/LEIAME.md).
4. **Áudio (AAudio / SDL / XMA) e Controles (Físico / Touch):**
   - Elimine estalos/underruns e flood de logs XMA com [`X360-0488`](patches/categorias/audio/X360-0488-bonfire-audio-pace-callbacks-thread-nice/LEIAME.md), [`X360-0494`](patches/categorias/audio/X360-0494-dragonblast-logging-antispam-tag-xma-quiet/LEIAME.md) e [`patches/categorias/audio/`](patches/categorias/audio/).
   - Corrija gatilhos analógicos L2/R2, toque como jogador 1 e vibração presa com [`X360-0496`](patches/categorias/entrada/X360-0496-dragonblast-android-l2-r2-triggers/LEIAME.md) e [`patches/categorias/entrada/`](patches/categorias/entrada/).

---

### Fase 4 — Renderização Vulkan / Renut e Compatibilidade de GPU

1. **Escolha ou evolução do caminho gráfico:**
   - **GPU Xenos emulada sobre Vulkan (ReXGlue):** caminho mais rápido para a primeira imagem; otimize quebras de passe com o OptXbox.
   - **Renderizador Direto em Direct3D (Renut / Plume):** intercepta chamadas Direct3D do Xbox 360 para eliminar o custo de EDRAM e resolves. Siga [`docs/pt-BR/RENDERIZADOR_D3D.md`](docs/pt-BR/RENDERIZADOR_D3D.md), [`docs/pt-BR/RENDER_NATIVO.md`](docs/pt-BR/RENDER_NATIVO.md) e gere os mapas estáticos com:
     ```bash
     python3 -m optxbox d3dmap /caminho/codigo_gerado -o d3d_map.md
     python3 -m optxbox hookmap /caminho/mapa_ou_pe ...
     ```
2. **Adreno (Driver Stock Qualcomm + Mesa Turnip):**
   - Consulte [`docs/pt-BR/TURNIP.md`](docs/pt-BR/TURNIP.md) e [`docs/pt-BR/LICOES_EMULADORES.md`](docs/pt-BR/LICOES_EMULADORES.md).
   - Aplique os workarounds validados em [`patches/categorias/adreno-turnip/`](patches/categorias/adreno-turnip/) (Adreno 6xx/7xx/8xx, isolamento de SONAME de driver customizado e limites de descriptor sets).
3. **ARM Mali (Stock + PanVK):**
   - Separe sempre correções genéricas de `GpuQuirks` isolados por `driverID`.
   - Principais correções em [`patches/categorias/mali/`](patches/categorias/mali/): layout mesclado de 4 descriptor sets quando `maxBoundDescriptorSets < 5` ([`X360-0469`](patches/categorias/mali/X360-0469-mali-four-descriptor-sets/LEIAME.md)), eliminação de geometry shaders e depth/stencil separado ([`X360-0481`](patches/categorias/mali/X360-0481-bonfire-mali-avoid-geometry-shaders-no-separate-ds/LEIAME.md)), constantes finitas de shader (céu preto NaN), scissor pass e formatos de profundidade/eDRAM (`noafbc`).
4. **Diagnóstico e Autoteste de GPU à Prova de Crash:**
   - Implemente o modelo de teste de GPU isolado por processo documentado em [`docs/pt-BR/TESTE_DE_GPU.md`](docs/pt-BR/TESTE_DE_GPU.md) e [`docs/pt-BR/DIAGNOSTICO.md`](docs/pt-BR/DIAGNOSTICO.md).

---

### Fase 5 — Otimização Profunda de Performance

O OptXbox transforma o ciclo manual de otimização (`captura -> linha do tempo -> padrão -> cvar/patch -> comparação`) em comandos determinísticos:

```bash
# 1. Puxar os zips de logs mais recentes de todos os aparelhos conectados via ADB e comparar com a rodada anterior
python3 -m optxbox report --adb

# 2. Resumir FPS, ms de GPU, draws e fins de passe de um log
python3 -m optxbox perf jogo_last.log --min-draws 200

# 3. Inspecionar a linha do tempo de passes, resolves e swap de uma captura .dfc
python3 -m optxbox timeline capture.dfc --frame 0

# 4. Detectar padrões de gargalo D3D do XDK (A-D, efeitos) ordenados por impacto na GPU alvo
python3 -m optxbox analyze capture.dfc --device mali --json -o analise.json

# 5. Gerar bloco pronto de cvars.txt a partir da análise
python3 -m optxbox cvars --from-analysis analise.json

# 6. Comparar objetivamente antes e depois na mesma cena
python3 -m optxbox compare antes.log depois.log --min-draws 200
```

Principais frentes de otimização documentadas em [`docs/pt-BR/PADROES.md`](docs/pt-BR/PADROES.md), [`docs/pt-BR/TAXA_DE_QUADROS.md`](docs/pt-BR/TAXA_DE_QUADROS.md) e [`patches/categorias/performance/`](patches/categorias/performance/):

- **Eliminação de Busy-Wait, Spinlocks e Duplo Pacing:** remoção de polling de CPU, correção de duplo relógio VBlank, afinidade big.LITTLE e prioridade de threads ([`X360-0475`](patches/categorias/performance/X360-0475-renut-glue-vblank-pacing-cores-handshake-kgsl-turbo/LEIAME.md), [`X360-0487`](patches/categorias/performance/X360-0487-bonfire-thread-cores-big-cluster-pipeline-nice/LEIAME.md)).
- **Banda de Memória e Shaders:** FP16 full-chain (`RelaxedPrecision`), `LOAD_OP_CLEAR` em pós-processamento fullscreen, DepthHandOver, salto de dead resolves e triple buffering ([`X360-0472`](patches/categorias/performance/X360-0472-renut-generic-perf-native-present-handover-triple-buffer/LEIAME.md), [`X360-0473`](patches/categorias/performance/X360-0473-renut-ps-fp16-discard-load-and-triple-buffer/LEIAME.md)).
- **Cache de Shaders/Pipelines e Fim de Stutters:** cache persistente separado por driver, tradução assíncrona em anel e pré-alocação de texturas ([`X360-0483`](patches/categorias/vulkan/X360-0483-bonfire-vulkan-preallocate-texture-eliminate-stutters/LEIAME.md), [`X360-0492`](patches/categorias/performance/X360-0492-bonfire-async-shader-translation-ring-wait-object-lock/LEIAME.md)).
- **Resolução Dinâmica (DRS), Upscaling e Frame Generation:** DRS por percentual ([`X360-0491`](patches/categorias/performance/X360-0491-bonfire-drs-dynamic-draw-resolution-percent/LEIAME.md)), Qualcomm SGSR 1.0 ([`X360-0476`](patches/categorias/vulkan/X360-0476-renut-present-sgsr-and-min-tex-1024/LEIAME.md)), ZeroFG v1.3.0 com guarda de preempção Adreno 8xx ([`X360-0471`](patches/categorias/frame-gen/X360-0471-zerofg-v130-and-turnip-a8xx-guard/LEIAME.md)) e ZeroFG 4x pontos médios encadeados ([`X360-0490`](patches/categorias/frame-gen/X360-0490-bonfire-zerofg-4x-chained-midpoints/LEIAME.md)).

---

### Fase 6 — Como Aplicar e Contribuir com o Catálogo de Patches

Antes de escrever uma correção do zero, consulte sempre o catálogo unificado de **497 patches** em [`patches/`](patches/README.md):

1. **Busca pelo sintoma:** [`patches/POR-SINTOMA.md`](patches/POR-SINTOMA.md)
2. **Busca pelo aparelho / GPU / driver:** [`patches/POR-APARELHO.md`](patches/POR-APARELHO.md)
3. **Busca instantânea no índice tabular:**
   ```bash
   grep -iE "mali|turnip|zerofg|pipeline|xma|armv8" patches/INDICE.tsv
   ```
4. **Valide sempre com `git apply --check` antes de aplicar:**
   ```bash
   cd /caminho/do/rexglue-sdk
   git apply --check /caminho/do/Optxbox/patches/categorias/<categoria>/X360-NNNN-<nome>/X360-NNNN-<nome>.patch
   git apply /caminho/do/Optxbox/patches/categorias/<categoria>/X360-NNNN-<nome>/X360-NNNN-<nome>.patch
   ```
5. **Como contribuir com novos patches:** siga as regras de rigor factual em [`patches/CLAUDE.md`](patches/CLAUDE.md) (deduplicar antes de adicionar, nunca inventar aparelhos ou testes, incluir `LEIAME.md` e atualizar `INDICE.tsv`, `POR-SINTOMA.md`, `POR-APARELHO.md` e `patches/README.md`).

---

## 4. Referência de Comandos da CLI OptXbox

Todos os comandos rodam via `python3 -m optxbox <comando>` (ou `optxbox <comando>` após `pip install -e .`). Detalhes completos em [`docs/pt-BR/FERRAMENTA.md`](docs/pt-BR/FERRAMENTA.md).

| Comando | Função |
|---|---|
| `timeline` | Exibe linha do tempo por quadro: render passes, resolves EDRAM e swap a partir de uma captura `.dfc` |
| `analyze` | Detecta padrões de gargalo do D3D do XDK (A–D, efeitos) e ordena o que testar por GPU |
| `perf` | Resume FPS, ms de quadro/GPU, draws e fins de passe a partir de logs exportados |
| `compare` | Calcula diferenças objetivas entre dois logs (antes vs. depois) |
| `cvars` | Gera bloco pronto de `cvars.txt` a partir do JSON de `analyze` |
| `shaders` | Extrai microcódigo de shaders das capturas `.dfc` (e desmonta com `xdisasm` externo, se disponível) |
| `hookmap` | Gera mapas de hooks do Direct3D para o caminho do renderizador nativo Renut |
| `xex` | Lê cabeçalhos `XEX2` (Title ID, Media ID, versão XDK) e extrai imagem PE descriptografada |
| `d3dmap` | Mapeia estaticamente funções D3D do XDK no código C++ gerado pelo ReXGlue |
| `report` | Coleta zips de logs via ADB (`--adb`) ou arquivos locais e gera resumo comparativo por aparelho |
| `profile` | Imprime o perfil JSON padrão para copiar e adaptar a novos jogos |

### Executando os Testes

```bash
python3 -m unittest discover -s tests -t . -v
```

---

## 5. Licença

Distribuído sob a [Licença MIT](LICENSE). Os patches individuais em [`patches/`](patches/README.md) preservam suas atribuições originais e licenças open-source (ReXGlue, Xenia, XenDroid, Renut/Plume, Mesa Turnip, FidelityFX FSR, lsfg-vk).
