# Como Usar o OptXbox

[English](../en/TOOL.md) · **Português (Brasil)**

Este guia explica como usar o OptXbox num port: o que o port precisa oferecer, como funciona uma rodada
de testes do aparelho até o resumo, e como conduzir o ciclo de otimização com os comandos de análise. O
OptXbox é uma ferramenta de linha de comando em Python 3, sem dependências; ele lê os logs e as
capturas de frame que o runtime do port escreve e os transforma em relatórios curtos e determinísticos.

## Sumário

1. [O que é](#1-o-que-é)
2. [Instalação](#2-instalação)
3. [O que o port precisa ter](#3-o-que-o-port-precisa-ter)
4. [Uma rodada de testes](#4-uma-rodada-de-testes)
5. [Como ler o resumo](#5-como-ler-o-resumo)
6. [O ciclo de otimização](#6-o-ciclo-de-otimização)
7. [Referência de comandos](#7-referência-de-comandos)
8. [Ordem de trabalho num port novo](#8-ordem-de-trabalho-num-port-novo)
9. [Limitações](#9-limitações)

---

## 1. O que é

O OptXbox faz em segundos o que no DBZ3 foi feito à mão em mais de 50 rodadas de logs: lê os logs e as
capturas de frame, encontra os padrões conhecidos que custam tempo de GPU e diz o que ligar, por ordem
de ganho esperado.

No DBZ3 (Budokai 3 HD) o resultado foi Snapdragon 865 de ~37 para 60 fps e Mali-G57 de 13 para
22–24 fps, quase tudo cortando **fins de passe** em GPUs tiler (cada fim de passe grava e recarrega a
cor e a profundidade inteiras de 1280x720).

A ferramenta **não substitui os logs**: os logs são a medição. Ela transforma um zip de logs num resumo
curto, para não ser preciso anexar zips nem ler tudo à mão. A saída é Markdown (para ler, ou colar numa
conversa com um assistente de IA) ou JSON (para scripts), e a mesma entrada sempre gera o mesmo
relatório.

---

## 2. Instalação

No PC, uma vez:

```
cd ~ && git clone https://github.com/dfdx047/Optxbox.git
```

Para atualizar depois:

```
cd ~/Optxbox && git pull
```

Rode com `python3 -m optxbox …` de dentro da pasta (não é preciso instalar), ou instale o comando
`optxbox` com `pip install -e .`. Requer Python 3.8 ou mais recente. Ferramenta externa opcional: o
desmontador de ucode `xdisasm` (feito a partir do `shader.cpp` + `translator_disasm.cpp` do SDK; uso
`xdisasm s <arquivo.bin>`) para o comando `shaders`.

---

## 3. O que o port precisa ter

O OptXbox não fala com o jogo: lê o que o runtime escreve. A implementação de referência é o conjunto de
patches ao ReXGlue SDK v0.10 do Dragon Fury e do Dragon Burst, mais os launchers deles. Um port novo
baseado no mesmo SDK reaproveita esses patches quase sem mudanças.

| O quê | Para quê | Referência |
|---|---|---|
| Linha `perf` a cada 5 s (fps, GPU ms por categoria, passes, resolves, draws) | desempenho por aparelho | patches 0016/0017/0018/0022 do DBZ3 |
| Linha `fins de passe N/f` com a causa de cada fim de passe | o que parte os passes | DBZ3 0033/0043 |
| Captura `.dfc` de dois frames (registradores, draws, resolves, shaders, memória) | ver o frame e os padrões | DBZ3 0027 ("Capturar 2 frames" no jogo) |
| Tempo de GPU por draw na captura (`.dfc.timing.txt`) | que shaders pesam | DBZ3 0034 |
| Linha `rt_direct:` (resolves eliminados, restauros ignorados) | confirmar a eliminação | DBZ3 0032 |
| Botão **Exportar logs** → zip em `Download/` | levar tudo para o PC | `data/LogExporter.kt` |

Os formatos de tudo isso, e os diagnósticos extras de que o renderizador nativo precisa, estão em
[DIAGNOSTICO.md](DIAGNOSTICO.md).

Estrutura do zip (o comando `report` procura estes nomes):

```
<App>-logs-AAAAMMDD-HHMMSS.zip
├── aparelho.txt              modelo, Android, SoC, driver ativo
├── cvars.txt                 overrides manuais (pode estar vazio)
├── logcat.txt                logcat do app (formato threadtime)
└── logs/
    ├── <app>_last.log        log da sessão
    └── capture/*.dfc (+ .dfc.timing.txt)
```

As linhas do runtime usam o prefixo `dbz3: `. Num port novo, ou se mantém o prefixo, ou se passa
`--prefix "<novo>: "` aos comandos. O nome do zip no aparelho é definido com `--adb-pattern`; o padrão é
`DragonFury-logs-*.zip`, então para o Dragon Burst use `--adb-pattern "DragonBurst-logs-*.zip"`.

---

## 4. Uma rodada de testes

### 4.1 No aparelho

1. Instale o build novo.
2. Jogue a cena de referência (DBZ3: uma luta de 30–40 s; num port novo, a cena mais pesada e um menu)
   com o **Diagnóstico de desempenho** ligado.
3. Se for a primeira rodada do jogo, ou se algo mudou muito: no menu do jogo, **Capturar 2 frames**
   durante a cena pesada.
4. **Exportar logs**.

### 4.2 No PC (aparelhos ligados por USB)

```
cd ~/Optxbox && python3 -m optxbox report --adb
```

O comando:

- puxa por adb o zip mais recente de cada aparelho ligado para `optxbox-logs/<serial>/`;
- resume cada aparelho em algumas dezenas de linhas;
- compara com a rodada anterior guardada na mesma pasta (✓ melhorou, ✗ piorou).

Para o Dragon Burst:

```
python3 -m optxbox report --adb --adb-pattern "DragonBurst-logs-*.zip"
```

### 4.3 Para o assistente

Cole o texto do `report` na conversa, com uma frase sobre o que se viu na tela (travou, piscou, ficou
preto, controles…). Envie os zips completos só quando for pedido, normalmente quando o resumo não
explica um problema visual ou um crash.

### 4.4 Variações

| Necessidade | Comando |
|---|---|
| Zips já no PC | `python3 -m optxbox report zip1.zip zip2.zip` |
| Comparar com uma rodada escolhida | `python3 -m optxbox report novo.zip --previous antigo.zip` |
| Só um aparelho | `python3 -m optxbox report --adb --serial 611e0fa0` |
| Mais rápido, sem analisar capturas | `--no-capture` |
| Port com outro prefixo ou nome de zip | `--prefix "rb2: " --adb-pattern "RB2-logs-*.zip"` |

---

## 5. Como ler o resumo

Por aparelho, o resumo mostra:

- aparelho, SoC, GPU e versão do Vulkan, driver, `cvars.txt` em uso;
- **lutas** e **menus** separados (janelas com ≥ 200 draws por frame contam como cena pesada;
  `--fight-draws N` muda isso): fps (média e p5), GPU ms por frame (média e p95), draws, resolves e fins
  de passe por frame;
- tempo de GPU por categoria: desenho, transfer, resolve, texturas, swap;
- as causas dos fins de passe (upload, barreira de imagem por destino, mudança de render target);
- eliminação de resolves e restauros (`rt_direct`);
- erros e avisos únicos do log (agrupados, com contagem), linhas raras do runtime e erros E/F do
  logcat;
- se o zip tiver captura: draws, resolves, passes e trocas de render target por frame, e os padrões
  encontrados com a chave de cada um.

Como ler as categorias:

| Categoria | O que é | O que costuma resolver |
|---|---|---|
| `desenho` | passes de render com draws, incluindo carga/gravação dos tiles em cada passe | menos passes (padrões A, B, C, uploads antes do passe), shaders especializados |
| `resolve` | cópias EDRAM → memória/textura **e** a quebra de passe e o esvaziamento da GPU que cada uma força | eliminar resolves (C, D); resolve direto na textura |
| `transfer` | cópias entre configurações de render target que compartilham EDRAM | render targets diretos; clear a 1x (A) |
| `texturas` | upload/untile de texturas, incluindo as relidas depois de um resolve | resolve direto na textura |
| `swap` | apresentação (presenter, escala, FSR) | efeito do presenter mais barato |
| `outros` | o resto (barreiras soltas, compute fora de passe) | — |

---

## 6. O ciclo de otimização

```
capturar → ler a linha do tempo → reconhecer padrão → escrever/ligar chave → medir
  (app)      optxbox timeline       optxbox analyze      optxbox cvars         optxbox perf / compare
```

### 6.1 Antes de começar

- O port roda e tem as correções do port base
  ([GUIA_DE_PORT.md, Fase 1](GUIA_DE_PORT.md#6-fase-1-port-base): std140, `fopen("a+")`, swapchain RGBA,
  threads, cache de pipelines lida). Sem isso os números não querem dizer nada.
- A imagem está certa ([GUIA_DE_PORT.md, Fase 3](GUIA_DE_PORT.md#8-fase-3-depurar-imagem-errada-ou-preta)).
- O runtime implementa a instrumentação (seção 3).
- Uma cena fixa para medir (DBZ3: a mesma luta com os mesmos lutadores) e sempre o mesmo aparelho.
  Menus e lutas têm custos diferentes: filtre com `--min-draws` / `--max-draws`.

### 6.2 Passo 1: linha de base

```
optxbox perf logs/base.log --min-draws 200 -o perf/base.md
```

Leia, em ordem:

1. **gpu ms/frame** contra o orçamento (16,7 ms para 60 fps, 33,3 ms para 30). Se a GPU está bem abaixo
   do orçamento e o fps não, o problema não é a GPU (CPU, vsync, espera do CP: `cp_wait`).
2. **Categorias** (tabela da seção 5). O sufixo `/Np` é o número de passes daquela categoria por frame.
3. **Fins de passe por frame** e as **causas**.

### 6.3 Passo 2: capturar e ler o frame

No app, **Capturar 2 frames** na cena escolhida (com o tempo por draw ligado, se possível).

```
optxbox timeline capture/20261014-002630.dfc --frame 0 -o perf/timeline.md
optxbox timeline capture/20261014-002630.dfc --frame 0 --draws
```

O que procurar: quantas configurações de render target e trocas entre elas; a cadeia de resolves (que
alvo vai para que textura, de que tamanho, quem lê); passes de 1 ou 2 draws (quase sempre cópias, clears
ou restauros); passes de tela cheia caros.

### 6.4 Passo 3: analisar

```
optxbox analyze capture/X.dfc --device mali -o perf/analysis.md
optxbox analyze capture/X.dfc --device mali --json -o perf/analysis.json
```

A tabela "O que tentar" ordena os achados por ms estimados. Para colar numa conversa o Markdown basta;
o JSON é para scripts e para o `cvars`.

### 6.5 Passo 4: ligar uma chave

```
optxbox cvars --from-analysis perf/analysis.json -o perf/cvars-sugerido.txt
```

Copie **uma** linha de cada vez para o `cvars.txt` do app (`nome = valor`, `#` comenta). Se o padrão é
novo, a chave ainda não existe: escreva-a no runtime (patch ao SDK) seguindo o [PADROES.md](PADROES.md),
com uma linha de log de diagnóstico que diga quantas vezes ela disparou.

### 6.6 Passo 5: medir

```
optxbox compare logs/base.log logs/com-chave.log --min-draws 200
```

Olhe o gpu ms, o fps p5 (a cauda de baixo), a categoria que o achado deveria mexer e os fins de passe por
causa. **Valide visualmente** (e com o autoteste do render, ver
[DIAGNOSTICO.md](DIAGNOSTICO.md#6-autoteste-do-render-no-jogo)): no DBZ3, o `dbz3_skip_msaa_prepass`
(0040) deu tela preta e um restauro detectado só pelo hash apagava os especiais.

Se uma chave não mostra ganho, veja se outra causa está partindo o mesmo passe antes de descartá-la. No
DBZ3, `dbz3_hoist_uploads` e a transição antecipada das texturas resolvidas, cada um sozinho, não
mostravam ganho; só os dois juntos levaram o Mali de 73 para ~33 fins de passe por frame e o desenho de
52 para 29 ms.

Repita a partir do passo 2 até a maior causa de fim de passe deixar de ser evitável. Depois disso, siga
com o renderizador nativo ([RENDER_NATIVO.md](RENDER_NATIVO.md)).

---

## 7. Referência de comandos

| Comando | O que faz |
|---|---|
| `optxbox report [zips…] [--adb] [--previous zip]` | resumo curto dos zips do Exportar logs (um por aparelho), comparado com a rodada anterior |
| `optxbox timeline <captura.dfc> [--frame N] [--draws]` | linha do tempo por frame: passes por configuração de render target, resolves (origem, tamanho, destino, leitores), swap |
| `optxbox analyze <captura.dfc> [--device mali\|adreno6xx\|generic] [--json]` | padrões A–D, aliasing de EDRAM, resolves por tamanho, passes de tela cheia, shaders por draws, candidatos a pós-processamento, lista ordenada "o que tentar" |
| `optxbox perf <log> [--min-draws N] [--max-draws N] [--device NOME]` | média/p50/p95 de fps, GPU ms e cada categoria, fins de passe e causas, resolves por tamanho |
| `optxbox compare <logA> <logB> [filtros]` | diferença B − A das mesmas métricas, marcando melhor/pior |
| `optxbox cvars (--from-analysis a.json \| <captura.dfc>) [--include-optional] [--min-ms X]` | bloco de `cvars.txt` comentado; chaves que mudam a imagem saem comentadas |
| `optxbox shaders <captura.dfc> --dump PASTA [--disasm xdisasm]` | extrai o ucode de cada shader (`vs_<hash>.bin` / `ps_<hash>.bin`) e desmonta se existir `xdisasm` |
| `optxbox d3dmap --generated <generated/> [--sdk SDK] [--anchor sub_X]` | mapa estático das funções D3D do XDK no código gerado pelo ReXGlue (cópia incluída do `tools/d3d_map.py` do DBZ3) |
| `optxbox profile` | imprime o perfil padrão (DBZ3) em JSON, para adaptar a outro jogo com `--profile` |

Opções comuns: `--json`, `-o/--out ARQUIVO`, `--profile perfil.json`. `timeline` e `analyze` leem
`<captura>.timing.txt` automaticamente se ele existir (`--timing` para outro caminho).

### 7.1 Perfis de jogo

Os nomes das chaves e os hashes de shaders conhecidos vêm de um perfil JSON. O padrão é o do DBZ3. Para
outro jogo:

```
optxbox profile > meujogo.json
# editar nomes e hashes
optxbox analyze captura.dfc --profile meujogo.json
```

O perfil padrão só lista os shaders do `Clear()` do DBZ3; o Burst Limit usa outro par
(VS `0A6D1DD7767FDF27`, PS `2E372EA28CC404B7`, ver
[PADROES.md](PADROES.md#a-clear-do-xdk-como-retângulo-4x-msaa-de-meia-largura-a_clear_msaa)). Sem um hash
que bata, a detecção usa a forma do draw.

### 7.2 Como ler as estimativas

"ms/f est." = fins de passe poupados × custo de um fim de passe no aparelho (`--device`), escalado pela
área do alvo. É uma heurística para **ordenar** os achados, não uma previsão: subestima as
transferências 4x → 1x (o padrão A deu ~8 ms/f de ganho real no Mali contra ~1 ms/f estimado) e os
achados não somam. "ms/f captura" soma o tempo por draw da captura, em que cada draw roda no seu próprio
passe (inflacionado). A medida que vale é sempre o `compare` antes/depois.

---

## 8. Ordem de trabalho num port novo

1. Port base funcionando ([GUIA_DE_PORT.md](GUIA_DE_PORT.md), Fases 0–3) com a instrumentação da
   seção 3.
2. **Rodada 1:** cena pesada e menu, com captura, nos aparelhos de teste (Dragon Fury e Dragon Burst:
   Retroid Pocket 5 / Snapdragon 865 e RG Cube / Mali-G57). `report --adb`, colar na conversa.
3. Ligar de uma vez as correções dos padrões encontrados (são patches e cvars já escritos).
4. **Rodadas seguintes:** sem captura, só `report --adb` para confirmar; capturar de novo quando
   aparecer algo que os padrões conhecidos não explicam.
5. O que for novo nesse jogo vira padrão novo na ferramenta (perfil + detecção + documento).

---

## 9. Limitações

- A captura não vê uploads, barreiras nem os passes extras que o runtime cria: os fins de passe reais
  vêm da linha `fins de passe` do log. O modelo de passes da captura é o mínimo.
- Os ms estimados servem para ordenar; os números reais costumam ser maiores (o padrão A estimava ~1 ms
  e deu ~8 ms no Mali).
- Os vértices só são lidos em draws pequenos (≤ 6 vértices, formatos float de 32 bits), o bastante para
  retângulos de tela cheia. MRT (`RB_COLOR1..3`) não é considerado.
- Os padrões e os nomes das chaves foram validados no DBZ3 e valeram também no Burst Limit. Os padrões E
  e F do renderizador nativo estão documentados, mas ainda não são detectados pelo `analyze`.
- O `report` não lê o relatório do autoteste (`autoteste.txt`); abra-o a partir do zip.
