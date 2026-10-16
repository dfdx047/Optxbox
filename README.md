# OptXbox

Ferramenta de linha de comando para a **fase de otimização de GPU** de jogos de Xbox 360
recompilados estaticamente (ReXGlue SDK, emulação de GPU derivada do Xenia sobre Vulkan) e
portados para Android.

Portar o código é a parte fácil. O que tomou quase todo o tempo no port do
**Dragon Ball Z Budokai 3 HD** (DBZ3-Android) foi otimizar a GPU em telemóveis com GPUs tiler
(Adreno, Mali). O trabalho foi sempre o mesmo ciclo manual:

> capturar → ler a linha do tempo do frame → reconhecer um padrão → escrever um interruptor → medir

O OptXbox transforma esse ciclo em poucos comandos. As saídas são Markdown (para ler e colar
numa conversa com um assistente de IA como o Claude) e JSON (para scripts), e são
determinísticas: a mesma captura gera sempre o mesmo relatório.

Python 3 puro, sem dependências. Roda no PC de desenvolvimento (Linux/fish) e em sandboxes de IA.

## Por quê: o DBZ3 em números

- **Snapdragon 865 (Adreno 650), driver do sistema:** de ~37 fps na luta para **60 fps travados**
  (GPU ~16 ms por frame).
- **Unisoc T770 (Mali-G57), driver do sistema:** de **13 para 22–24 fps** na luta.

A maior parte veio de **cortar quebras de passe de render**, não de shaders: numa GPU tiler cada
fim de passe grava e recarrega a cor e a profundidade do ecrã (~0,5 ms por vez no Mali-G57 a
1280x720), e a emulação do EDRAM da Xenos gera dezenas deles por frame. No Mali, os fins de passe
caíram de 73 para 28 por frame. Os padrões que os causavam (Clear do XDK em 4x MSAA, restauros
de profundidade e de cor, resolves sem leitor) vêm da biblioteca D3D do XDK e devem repetir-se em
outros jogos — é isso que a ferramenta procura.

## Uso rápido: uma rodada de testes num comando

Depois de jogar e tocar em **Exportar logs** em cada aparelho (com os aparelhos ligados por USB):

```
cd ~/Optxbox && python3 -m optxbox report --adb
```

O comando puxa o zip mais recente de cada aparelho para `optxbox-logs/<serial>/`, resume tudo em
algumas dezenas de linhas por aparelho e compara com a rodada anterior guardada na mesma pasta.
É esse texto que você cola na conversa com o Claude; os zips completos só são necessários quando o
resumo não basta para explicar um problema (aí você anexa o zip daquele aparelho).

Com zips já no PC: `python3 -m optxbox report zip1.zip zip2.zip` (e `--previous antigo.zip` para
comparar com uma rodada escolhida).

## Instalação

```fish
git clone <este repositório> optxbox
cd optxbox
python3 -m optxbox --help          # sem instalar
pip install -e .                   # opcional: instala o comando `optxbox`
```

Requer Python ≥ 3.8. Externo e opcional: o desmontador de ucode `xdisasm` (feito a partir do
`shader.cpp` + `translator_disasm.cpp` do SDK; uso `xdisasm s <arquivo.bin>`) para o comando
`shaders`.

## Fluxo em passos

1. **Linha de base:** jogue o cenário fixo uns minutos e exporte o log.
   `optxbox perf dragonfury_last.log --min-draws 200`
2. **Captura:** "Capturar 2 frames" no app, no mesmo cenário.
   `optxbox timeline captura.dfc --frame 0`
3. **Análise:** `optxbox analyze captura.dfc --device mali` → tabela "O que tentar".
4. **Interruptor:** `optxbox analyze captura.dfc --json -o a.json && optxbox cvars --from-analysis a.json`
   → copie uma linha para o `cvars.txt` do app (ou escreva o interruptor no runtime, se o padrão
   for novo).
5. **Medir:** `optxbox compare base.log depois.log --min-draws 200`, e conferir a imagem.
6. Repita a partir do 2.

Detalhes, significado de cada categoria de GPU e classes de aparelho: [docs/WORKFLOW.md](docs/WORKFLOW.md).
Catálogo de padrões e como cada um é detectado: [docs/PATTERNS.md](docs/PATTERNS.md).
Render nativo (trocar passes do jogo por código nativo, passo a passo): [docs/RENDER_NATIVO.md](docs/RENDER_NATIVO.md).

## Comandos

| comando | o que faz |
|---|---|
| `optxbox timeline <captura.dfc> [--frame N] [--draws]` | linha do tempo por frame: passes por configuração de RT, resolves (origem, tamanho, destino, leitores), swap |
| `optxbox analyze <captura.dfc> [--device mali\|adreno6xx\|generic] [--json]` | padrões A–D, aliasing de EDRAM, resolves por tamanho, passes de tela cheia, shaders por draws, candidatos a pós-processamento, lista ordenada "o que tentar" |
| `optxbox perf <log> [--min-draws N] [--max-draws N] [--device NOME]` | avg/p50/p95 de fps, GPU ms e cada categoria, fins de passe e causas, resolves por tamanho |
| `optxbox compare <logA> <logB> [filtros]` | diferença B − A das mesmas métricas, marcando melhor/pior |
| `optxbox cvars (--from-analysis a.json \| <captura.dfc>) [--include-optional] [--min-ms X]` | bloco de `cvars.txt` com comentários; efeitos que mudam a imagem saem comentados |
| `optxbox shaders <captura.dfc> --dump PASTA [--disasm xdisasm]` | extrai o ucode de cada shader (`vs_<hash>.bin`/`ps_<hash>.bin`) e desmonta se houver `xdisasm` |
| `optxbox d3dmap --generated <generated/> [--sdk SDK] [--anchor sub_X]` | mapa estático das funções D3D do XDK no código gerado pelo ReXGlue (cópia incluída do `tools/d3d_map.py` do DBZ3-Android) |
| `optxbox profile` | imprime o perfil por omissão (DBZ3) em JSON, para adaptar a outro jogo com `--profile` |

Opções comuns: `--json`, `-o/--out ARQUIVO`, `--profile perfil.json`; `timeline`/`analyze`
leem `<captura>.timing.txt` automaticamente se existir (`--timing` para outro caminho).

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

"ms/f est." = fins de passe poupados × custo de um fim de passe no aparelho (`--device`), escalado
pela área do alvo. É uma heurística para **ordenar**, não uma previsão: subestima as
transferências 4x → 1x (o padrão A deu ~8 ms/f de ganho real no Mali) e os achados não somam.
"ms/f captura" soma o tempo por draw da captura, em que cada draw roda no seu próprio passe
(inflacionado). A medida que vale é sempre o `compare` antes/depois.

## Contrato de instrumentação

O OptXbox não fala com o aparelho: lê o que o runtime do port escreve. O port tem de
implementar isto (a implementação de referência são os patches do DBZ3-Android ao ReXGlue SDK
v0.10: 0016/0017/0018/0022 linha `perf`, 0027 captura, 0033/0043 fins de passe por causa, 0034 tempo por draw, 0032
`rt_direct`).

### Captura `.dfc` (2 frames)

Arquivo binário little-endian: `b"DFC1"` e depois registros `<u32 tipo><u32 tamanho><corpo>`.

| tipo | nome | corpo |
|---|---|---|
| 1 | regs | `u32 n`, n × (`u32 índice`, `u32 valor`): registos da GPU escritos desde o último registro |
| 2 | draw | `u32 prim, u32 index_count, u32 ib_32bit, u32 ib_endian, u32 ib_base, u32 ib_size, u64 vs_hash, u64 ps_hash, u32 draw_index` |
| 3 | copy | resolve, com o estado de registos atual (`RB_COPY_*`, scissor). O draw anterior com `RB_MODECONTROL = 6` é o retângulo do resolve |
| 4 | swap | `u32 frontbuffer, u32 largura, u32 altura, u32 frame_index` |
| 5 | shader | `u32 tipo (0 VS, 1 PS), u64 hash, u32 n_dwords`, ucode Xenos em dwords na ordem do host |
| 6 | memory | `u32 endereço físico, u32 n`, n bytes de memória do guest lida pelos draws seguintes (vértices, índices, texturas) |
| 7 | text | comentário UTF-8 (ex. `dbz3 capture frames=2`) |

Os hashes são os do Xenia (`ucode_data_hash`), os mesmos que os interruptores do runtime usam.

Opcional: `<captura>.dfc.timing.txt` com uma linha por draw da captura,
`draw ms acima_do_minimo vs ps prim indices rt_pitch rt_base msaa`, medido com cada draw no seu
próprio passe.

### Linhas de log (a cada janela de 5 s)

```
<prefixo>perf fps=… frames=… max_frame_ms=… cp_wait=…ms/f gpu_ms avg=… max=… >16.7=N >20=N
    | outros=…ms desenho=…ms/Np transfer=…ms/Np resolve=…ms/Np texturas=…ms/Np swap=…ms/Np draws=N
    | pior: … | resolves=R/f (X Mpx, atalho=…, sem_memoria=…) WxH:n … | cargas=…
<prefixo>fins de passe N/f | <causa>:<linha> X/f | …
<prefixo>perfil por draw: N draws, X ms (custo fixo por passe Y ms) | PS <hash> Xms/Nd | …
<prefixo>rt_direct: N resolves eliminados, M restauros ignorados (F frames)
```

O prefixo por omissão é `dbz3: ` (`--prefix` para outro). O nome do GPU vem da linha do SDK
`Vulkan device '<nome>': API …`. Cada categoria de GPU é a soma do tempo de GPU (timestamps) dos
passes atribuídos a ela; o `/Np` é o número desses passes por frame.

## Limitações conhecidas

- A captura vê registos, draws, resolves e memória — **não** vê uploads, barreiras nem os passes
  extras que o runtime cria. O modelo de passes da captura é o mínimo; os fins de passe reais
  vêm do `perf`.
- Vértices só são lidos em draws com ≤ 6 vértices e formatos float de 32 bits (o suficiente
  para retângulos de tela cheia). MRT (`RB_COLOR1..3`) não é considerado.
- Os padrões e os nomes dos interruptores foram validados num só jogo (DBZ3). Os hashes do
  Clear do XDK devem repetir-se em jogos com a mesma versão do D3D, mas isso ainda não foi
  confirmado.

## Roadmap

- Gerar automaticamente os hooks do renderizador nativo / interruptores a partir do mapa do
  `d3dmap` e dos padrões encontrados.
- Relatório HTML com a linha do tempo navegável.
- Biblioteca de padrões crescendo por jogo; próximos alvos: **Dragon Ball Raging Blast** e os
  jogos de **Naruto** do Xbox 360.
- Custos por fim de passe medidos para mais GPUs (Adreno 7xx/8xx, Mali G610/G710).

---

## English summary

**OptXbox** is a stdlib-only Python 3 CLI that speeds up the GPU *optimization* phase of
Android ports of statically-recompiled Xbox 360 games (ReXGlue SDK, Xenia-derived GPU
emulation over Vulkan). It turns the manual loop *capture → read frame timeline → recognize
pattern → write a switch → measure* into a few commands with deterministic Markdown/JSON output
that pastes cleanly into a conversation with an AI coding assistant.

- `timeline` — per-frame render passes, resolves (source, size, destination, readers), swap.
- `analyze` — detects XDK D3D patterns that break render passes on tiler GPUs: (A) `Clear()` as a
  half-width 4x MSAA rect, (B) depth restored as color, (C) color copy + identity restore
  (verified from decoded vertex data, not just the shader hash), (D) resolves with no reader;
  plus EDRAM aliasing, resolve stats, heavy full-screen shaders, known effects and bloom chains.
  Ranks "what to try" with the DBZ3 switch names.
- `perf` / `compare` — summarize and diff the runtime's 5-second perf lines (fps, GPU ms per
  category, pass ends per frame by cause).
- `cvars` — emits a commented `cvars.txt` snippet; switch names come from a JSON profile
  (default: DBZ3).
- `shaders`, `d3dmap`, `profile` — ucode extraction (optional `xdisasm`), static D3D function
  map of ReXGlue-generated code, profile template.

Results that motivated it (DBZ3-Android): Snapdragon 865 from ~37 fps to a locked 60;
Mali-G57 from 13 to 22–24 fps — mostly by cutting render-pass breaks. The game build must
implement the instrumentation contract above (capture format + log lines); the DBZ3-Android
patches to ReXGlue SDK v0.10 are the reference implementation.

License: MIT, © 2026 dfdx047.
