# OptXbox

[English](README.md) · **Português (Brasil)**

Ferramenta de linha de comando e documentação para a **fase de otimização de GPU** de ports para
Android de jogos de Xbox 360 recompilados estaticamente (ReXGlue SDK, emulação de GPU derivada do Xenia
sobre Vulkan), do caminho de GPU emulado até um renderizador nativo.

Portar o código é a parte fácil. Quase todo o tempo do port do **Dragon Ball Z Budokai 3 HD** (Dragon
Fury, DBZ3-Android) foi gasto otimizando a GPU em celulares com GPUs tiler (Adreno, Mali). O trabalho foi
sempre o mesmo ciclo manual:

> capturar → ler a linha do tempo do frame → reconhecer um padrão → escrever uma chave → medir

O OptXbox transforma esse ciclo em poucos comandos. A saída é Markdown (para ler, ou colar numa conversa
com um assistente de IA como o Claude) e JSON (para scripts), e é determinística: a mesma captura sempre
gera o mesmo relatório.

Python 3 puro, sem dependências. Roda no PC de desenvolvimento (Linux/fish) e em sandboxes de IA.

## Comece por aqui

**Siga o [Roteiro do Port](docs/pt-BR/ROTEIRO.md).** Ele lista as fases de um port em ordem —
fixar as entradas, recompilar, port base, diagnóstico, imagem certa em todos os drivers, medir,
otimizar, renderizador nativo, lançamento — e, para cada fase, o que ler, o que fazer e quando
está pronta.

Versão curta:

1. Fases 0–2: [guia de Recompilação](docs/pt-BR/RECOMPILACAO.md) e [Guia de Port](docs/pt-BR/GUIA_DE_PORT.md).
2. Fase 3: [Diagnóstico](docs/pt-BR/DIAGNOSTICO.md); opcionalmente o [loop de autoteste sem ninguém](docs/pt-BR/AUTOTESTE.md).
3. Fase 4: imagem certa primeiro — [TURNIP.md](docs/pt-BR/TURNIP.md) e as correções de driver já
   provadas pelos emuladores XenDroid ([LICOES_EMULADORES.md](docs/pt-BR/LICOES_EMULADORES.md)).
4. Fases 5–6: [guia da Ferramenta](docs/pt-BR/FERRAMENTA.md), [Catálogo de Padrões](docs/pt-BR/PADROES.md),
   as otimizações em ordem em [LICOES_EMULADORES.md §2](docs/pt-BR/LICOES_EMULADORES.md).
5. Fase 7: [método do Renderizador Nativo](docs/pt-BR/RENDER_NATIVO.md).
6. Fase 8: [Taxa de quadros](docs/pt-BR/TAXA_DE_QUADROS.md) e o checklist de lançamento.

## Documentação

| Documento | English | Português (Brasil) |
|---|---|---|
| **Roteiro do port: todas as fases em ordem, com critérios de entrada e saída (comece aqui)** | [ROADMAP.md](docs/en/ROADMAP.md) | [ROTEIRO.md](docs/pt-BR/ROTEIRO.md) |
| Lições dos logs de campo: varredura de código não registrado, particularidades de driver por driverID, troca de layout pelo modo do jogo, vibração presa, mira por toque, mapeador de controle, telemetria de áudio | [FIELD_LOG_LESSONS.md](docs/en/FIELD_LOG_LESSONS.md) | [LICOES_LOGS_DE_CAMPO.md](docs/pt-BR/LICOES_LOGS_DE_CAMPO.md) |
| Lições dos emuladores XenDroid / XenDroid Plus: correções do Turnip, otimizações de GPU em ordem, ferramentas de teste | [EMULATOR_LESSONS.md](docs/en/EMULATOR_LESSONS.md) | [LICOES_EMULADORES.md](docs/pt-BR/LICOES_EMULADORES.md) |
| Loop de autoteste sem ninguém (opcional): os aparelhos no PC testam cada commit e publicam os resultados num branch do git | [AUTOTEST.md](docs/en/AUTOTEST.md) | [AUTOTESTE.md](docs/pt-BR/AUTOTESTE.md) |
| Fusão do XenDroid Plus no nosso SDK: plano, lotes em ordem, registro por port; os patches partilhados ficam em `sdk-patches/` | [SDK_MERGE.md](docs/en/SDK_MERGE.md) | [FUSAO_SDK.md](docs/pt-BR/FUSAO_SDK.md) |
| Guia de port: Xbox 360 → Android, da configuração do projeto ao renderizador nativo | [PORTING_GUIDE.md](docs/en/PORTING_GUIDE.md) | [GUIA_DE_PORT.md](docs/pt-BR/GUIA_DE_PORT.md) |
| Descompilar e recompilar o jogo para Android: análise do XEX, codegen do ReXGlue, patches do SDK, funções em falta, build com NDK, APK | [RECOMPILATION.md](docs/en/RECOMPILATION.md) | [RECOMPILACAO.md](docs/pt-BR/RECOMPILACAO.md) |
| Renderizador nativo: método passo a passo, com os passos 1–4 do Burst Limit | [NATIVE_RENDERER.md](docs/en/NATIVE_RENDERER.md) | [RENDER_NATIVO.md](docs/pt-BR/RENDER_NATIVO.md) |
| Renderizador ao nível do Direct3D (Renut, do mgr-nx-deko): o Direct3D do jogo interceptado, sem EDRAM nem resolves; passos M1–M3 | [D3D_RENDERER.md](docs/en/D3D_RENDERER.md) | [RENDERIZADOR_D3D.md](docs/pt-BR/RENDERIZADOR_D3D.md) |
| Diagnóstico: logs, capturas, autoteste do render no jogo, Exportar logs | [DIAGNOSTICS.md](docs/en/DIAGNOSTICS.md) | [DIAGNOSTICO.md](docs/pt-BR/DIAGNOSTICO.md) |
| Teste de GPU que o jogador roda no launcher: um teste por processo, sobrevive a crashes, zip + analisador (modelo para todos os ports) | [GPU_TEST.md](docs/en/GPU_TEST.md) | [TESTE_DE_GPU.md](docs/pt-BR/TESTE_DE_GPU.md) |
| Como usar o OptXbox: rodadas de testes e o ciclo de otimização | [TOOL.md](docs/en/TOOL.md) | [FERRAMENTA.md](docs/pt-BR/FERRAMENTA.md) |
| Catálogo de padrões: A–D (XDK) e E–F (renderizador nativo) | [PATTERNS.md](docs/en/PATTERNS.md) | [PADROES.md](docs/pt-BR/PADROES.md) |
| Turnip (Mesa) no Android: Snapdragons suportados, carregamento, variáveis de ambiente, limites, o que o Dragon Burst faz | [TURNIP.md](docs/en/TURNIP.md) | [TURNIP.md](docs/pt-BR/TURNIP.md) |
| 120 FPS: nativo e interpolado (geração de quadros no presenter Vulkan), modo da tela no Android, como portar | [FRAME_RATE.md](docs/en/FRAME_RATE.md) | [TAXA_DE_QUADROS.md](docs/pt-BR/TAXA_DE_QUADROS.md) |
| Resumo do Dragon Burst para o Dragon Fury: o que o Burst Limit ensinou (autoteste, logs, sombra, resolução, 120 FPS, Turnip) e a ordem para o Budokai 3 | [BURST_LIMIT_SUMMARY.md](docs/en/BURST_LIMIT_SUMMARY.md) | [RESUMO_BURST_LIMIT.md](docs/pt-BR/RESUMO_BURST_LIMIT.md) |

## Por quê: os resultados

**Dragon Fury (Budokai 3 HD):**

- **Snapdragon 865 (Adreno 650), driver do sistema:** de ~37 fps na luta para **60 fps** (GPU ~14,5 ms
  por frame).
- **Unisoc T770 (Mali-G57), driver do sistema:** de **13 para 22–24 fps** na luta.

A maior parte veio de **cortar quebras de passe de render**, não de shaders: numa GPU tiler cada fim de
passe grava e recarrega a cor e a profundidade da tela (~0,5 ms por vez no Mali-G57 a 1280x720), e a
emulação do EDRAM da Xenos gera dezenas deles por frame. No Mali, os fins de passe caíram de 73 para 28
por frame. Os padrões que os causavam (`Clear()` do XDK em 4x MSAA, restauros de profundidade e de cor,
resolves sem leitor) vêm da biblioteca D3D do XDK, e é isso que a ferramenta procura.

**Dragon Burst (Burst Limit):** as mesmas otimizações valeram (Snapdragon 865: de 12–16 para 41–57 fps
na luta com efeitos ligados), e os primeiros passos do renderizador nativo levaram o Mali-G57 a uma
referência de 43,6 ms / 22,4 fps no autoteste do render de 2026-10-16.

## Uso rápido: uma rodada de testes num comando

Depois de jogar e tocar em **Exportar logs** em cada aparelho (com os aparelhos ligados por USB):

```
cd ~/Optxbox && python3 -m optxbox report --adb
```

O comando puxa o zip mais recente de cada aparelho para `optxbox-logs/<serial>/`, resume cada aparelho
em algumas dezenas de linhas e compara com a rodada anterior guardada na mesma pasta. É esse texto que
você cola na conversa; os zips completos só são necessários quando o resumo não basta para explicar um
problema.

Com zips já no PC: `python3 -m optxbox report zip1.zip zip2.zip` (e `--previous antigo.zip` para comparar
com uma rodada escolhida). Para o Dragon Burst, acrescente `--adb-pattern "DragonBurst-logs-*.zip"`.

## Instalação

```fish
git clone https://github.com/dfdx047/Optxbox.git optxbox
cd optxbox
python3 -m optxbox --help          # sem instalar
pip install -e .                   # opcional: instala o comando `optxbox`
```

Requer Python 3.8 ou mais recente. Externo e opcional: o desmontador de ucode `xdisasm` (feito a partir do
`shader.cpp` + `translator_disasm.cpp` do SDK; uso `xdisasm s <arquivo.bin>`) para o comando `shaders`.

## Fluxo em passos

1. **Linha de base:** jogue a cena fixa por alguns minutos e exporte o log.
   `optxbox perf dragonfury_last.log --min-draws 200`
2. **Captura:** "Capturar 2 frames" no app, na mesma cena.
   `optxbox timeline captura.dfc --frame 0`
3. **Análise:** `optxbox analyze captura.dfc --device mali` → tabela "O que tentar".
4. **Chave:** `optxbox analyze captura.dfc --json -o a.json && optxbox cvars --from-analysis a.json`
   → copie uma linha para o `cvars.txt` do app (ou escreva a chave no runtime, se o padrão for novo).
5. **Medir:** `optxbox compare base.log depois.log --min-draws 200`, e confira a imagem.
6. Repita a partir do passo 2.

Detalhes em [FERRAMENTA.md](docs/pt-BR/FERRAMENTA.md).

## Comandos

| Comando | O que faz |
|---|---|
| `optxbox report [zips…] [--adb]` | resumo curto dos zips do Exportar logs (um por aparelho), comparado com a rodada anterior |
| `optxbox timeline <captura.dfc> [--frame N] [--draws]` | linha do tempo por frame: passes por configuração de render target, resolves (origem, tamanho, destino, leitores), swap |
| `optxbox analyze <captura.dfc> [--device mali\|adreno6xx\|generic] [--json]` | padrões A–D, aliasing de EDRAM, resolves por tamanho, passes de tela cheia, shaders por draws, candidatos a pós-processamento, lista ordenada "o que tentar" |
| `optxbox perf <log> [--min-draws N] [--max-draws N] [--device NOME]` | média/p50/p95 de fps, GPU ms e cada categoria, fins de passe e causas, resolves por tamanho |
| `optxbox compare <logA> <logB> [filtros]` | diferença B − A das mesmas métricas, marcando melhor/pior |
| `optxbox cvars (--from-analysis a.json \| <captura.dfc>) [--include-optional] [--min-ms X]` | bloco de `cvars.txt` com comentários; efeitos que mudam a imagem saem comentados |
| `optxbox shaders <captura.dfc> --dump PASTA [--disasm xdisasm]` | extrai o ucode de cada shader (`vs_<hash>.bin` / `ps_<hash>.bin`) e desmonta se existir `xdisasm` |
| `optxbox d3dmap --generated <generated/> [--sdk SDK] [--anchor sub_X]` | mapa estático das funções D3D do XDK no código gerado pelo ReXGlue (cópia incluída do `tools/d3d_map.py` do DBZ3-Android) |
| `optxbox profile` | imprime o perfil padrão (DBZ3) em JSON, para adaptar a outro jogo com `--profile` |

Opções comuns: `--json`, `-o/--out ARQUIVO`, `--profile perfil.json`; `timeline` e `analyze` leem
`<captura>.timing.txt` automaticamente se ele existir (`--timing` para outro caminho).

### Exemplos (dados reais do DBZ3, saída cortada)

`optxbox timeline 20261014-002630.dfc --frame 0` (Mali-G57, luta):

```text
P1   p640 4x C@0 D@1328          2 draws  vs=1 ps=1 tex=0  scissor 0,0-8192,8192  ms 10.78  @draw 0 [A]
P2   p1280 1x C@0 D@1328       136 draws  vs=9 ps=5 tex=38  scissor 0,0-1280,720  ms 132.46  @draw 2
 R   depth  1280x720  -> 1EC2F000 8_8_8_8  de p1280 1x C@0 D@1328  leitores: 162,163 [D*]
 R   color0 1280x720  -> 1F35F000 8_8_8_8  de p1280 1x C@0 D@1328  leitores: 161 [D*]
P3   p560 1x C@0 D@1328         20 draws  vs=3 ps=2 tex=0  scissor 0,0-512,512  ms 2.54  @draw 140
 R   color0  512x512  -> 1E2D3000 8_8_8_8  de p560 1x C@0 D@1328  leitores: 164
P4   p1280 1x C@0 D@1328         1 draws  vs=1 ps=1 tex=1  scissor 0,0-1280,720  ms 1.25  @draw 161 [C]
P5   p1280 1x C@1328 D@1328      2 draws  vs=1 ps=1 tex=1  scissor 0,0-1280,720  ms 0.49  @draw 162 [B]
P6   p1280 1x C@0 D@1328        47 draws  vs=7 ps=4 tex=22  scissor 0,0-1280,720  ms 25.08  @draw 164
...
P26  p1280 1x C@0 D@1328         1 draws  vs=1 ps=1 tex=1  scissor 0,0-1280,720  ms 5.35  @draw 396 [fx:fxaa]
 R   color0 1280x720  -> 1F6F8000 8_8_8_8  de p1280 1x C@0 D@1328  leitores: swap
 S   swap frontbuffer=1F6F8000 1280x720
```

`optxbox analyze 20261014-002630.dfc --device mali`:

```text
| draws | resolves | passes (min) | trocas de RT | configs de RT | draws de ecra inteiro |
| 377.0 | 21.0     | 26.0         | 19.0         | 12.0          | 27.0                  |

| # | achado                                              | ms/f est. | passes/f poupados | ms/f captura | interruptores |
| 1 | Trocas entre configuracoes de RT que partilham EDRAM | 5.16 | 0.00 | -     | dbz3_rt_direct = true |
| 2 | Restauro da profundidade desenhado como cor (B)      | 2.53 | 6.00 | 2.87  | dbz3_skip_depth_restore = true |
| 3 | Resolves lidos so por restauros (B/C)                | 2.03 | 5.00 | 5.24  | dbz3_rt_elide_restores = true |
| 4 | Custo base dos resolves                              | 1.37 | 0.00 | 16.63 | dbz3_direct_resolve_texture = 1, ... |
| 5 | Clear() do XDK como retangulo 4x MSAA (A)            | 1.25 | 3.00 | 11.25 | dbz3_clear_to_1x = true |
| 6 | Copia da cor + restauro identidade (C)               | 1.00 | 2.00 | 1.78  | dbz3_rt_elide_restores = true, dbz3_rt_restore_identity_only = true |
...
Cadeia de resolves a descer de tamanho (provavel brilho): 320x184 -> 160x96 -> 80x48
```

`optxbox perf dragonfury_last.log --min-draws 200` (Mali-G57, só janelas de luta):

```text
GPU: Mali-G57 (Vulkan 1.3.225) | janelas de 5 s com gpu_ms: 13 de 40 | filtro: min_draws=200.0
| fps                 | 23.25 | p50 22.9 | p95 25.6 |
| gpu ms/frame        | 42.29 | p50 42.6 | p95 46.0 |
| fins de passe/frame | 22.35 |
| desenho  | 22.19 ms | 20.7 passes/f |
| resolve  | 12.79 ms |
| transfer |  2.24 ms |  5.0 passes/f |
Causas de fim de passe: barreira de imagem (amostrar) 12.4, mudanca_de_render_target 4.7,
barreira de imagem (render target) 3.2, command_processor.cpp:6103 1.8, ...
```

`optxbox cvars --from-analysis a.json` (trecho):

```text
# [B_depth_restore_as_color] Restauro da profundidade desenhado como cor (color base = depth base): 4.00 ocorr./frame, ~6.00 fins de passe/f poupados, ~2.53 ms/f estimados; tempo por draw 2.87 ms/f
#   salta o restauro da profundidade desenhado como cor (color base = depth base) (0045)
dbz3_skip_depth_restore = true
...
# [fx_bloom] Efeito de ecra conhecido: bloom: ...
#   desliga o brilho (perde qualidade; so para GPUs fracos)
# dbz3_fx_bloom = false
```

### Como ler as estimativas

"ms/f est." = fins de passe poupados × custo de um fim de passe no aparelho (`--device`), escalado pela
área do alvo. É uma heurística para **ordenar** os achados, não uma previsão: subestima as transferências
4x → 1x (o padrão A deu ~8 ms/f de ganho real no Mali) e os achados não somam. "ms/f captura" soma o
tempo por draw da captura, em que cada draw roda no seu próprio passe (inflacionado). A medida que vale
é sempre o `compare` antes/depois.

## Contrato de instrumentação

O OptXbox não fala com o aparelho: lê o que o runtime do port escreve. O port precisa implementar as
linhas de log perf e de fins de passe a cada 5 s, a captura `.dfc` de dois frames, opcionalmente o
arquivo de tempo por draw, e um zip do Exportar logs. A implementação de referência é o conjunto de
patches do DBZ3-Android e do Dragon Burst ao ReXGlue SDK v0.10 (0016/0017/0018/0022 linha `perf`, 0027
captura, 0033/0043 fins de passe por causa, 0034 tempo por draw, 0032 `rt_direct`; Dragon Burst
0058/0061/0062 para os registros 8–10 da captura).

Os formatos completos (registros 1–10 da captura, todas as linhas de log, o zip do Exportar logs) estão
em [DIAGNOSTICO.md](docs/pt-BR/DIAGNOSTICO.md). O prefixo de log padrão é `dbz3: ` (`--prefix` para
outro). O nome da GPU vem da linha do SDK `Vulkan device '<nome>': API …`.

## Limitações conhecidas

- A captura vê registradores, draws, resolves e memória, **não** vê uploads, barreiras nem os passes
  extras que o runtime cria. O modelo de passes da captura é o mínimo; os fins de passe reais vêm do
  `perf`.
- Os vértices só são lidos em draws com ≤ 6 vértices e formatos float de 32 bits (o bastante para
  retângulos de tela cheia). MRT (`RB_COLOR1..3`) não é considerado.
- Os padrões e os nomes das chaves foram validados no DBZ3 e valeram também no Burst Limit. Os hashes do
  `Clear()` do XDK mudam entre versões do XDK (o Burst Limit usa outro par); o perfil padrão só lista o
  par do DBZ3 e, sem um hash que bata, a detecção usa a forma do draw.
- Os padrões E e F do renderizador nativo estão documentados, mas ainda não são detectados pelo
  `analyze`.

## Roadmap

- Gerar automaticamente os hooks e as chaves do renderizador nativo a partir do mapa do `d3dmap` e dos
  padrões encontrados.
- Detecção automática dos padrões E e F do renderizador nativo.
- Relatório HTML com a linha do tempo navegável.
- Biblioteca de padrões crescendo por jogo; próximos alvos: **Dragon Ball Raging Blast** e os jogos de
  **Naruto** do Xbox 360.
- Custos por fim de passe medidos para mais GPUs (Adreno 7xx/8xx, Mali G610/G710).

## Licença

MIT, © 2026 dfdx047.
