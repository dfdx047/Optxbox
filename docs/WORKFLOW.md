# Fluxo de otimização

O ciclo que o DBZ3-Android fez à mão dezenas de vezes, agora em comandos:

```
capturar → ler a linha do tempo → reconhecer padrão → escrever/ligar interruptor → medir
   (app)      optxbox timeline      optxbox analyze      optxbox cvars           optxbox perf / compare
```

## 0. Antes de começar

- O port já roda e já tem a **Fase 0** do guia (std140, `fopen("a+")`, swapchain RGBA, threads,
  cache de pipelines lida). Sem isso os números não querem dizer nada.
- O runtime implementa o **contrato de instrumentação** (README): linhas `perf` e `fins de passe`
  a cada 5 s, captura `.dfc` de 2 frames, tempo por draw opcional.
- Um cenário fixo para medir (no DBZ3: a mesma luta, os mesmos lutadores) e sempre o mesmo
  aparelho. Menus e lutas têm custos diferentes: filtre com `--min-draws` / `--max-draws`.

## 1. Linha de base

```fish
optxbox perf logs/base.log --min-draws 200 -o perf/base.md
```

Leia, por ordem:
1. **gpu ms/frame** contra o orçamento (16,7 ms para 60 fps, 33,3 para 30). Se a GPU está bem
   abaixo e o fps não, o problema não é GPU (CPU, vsync, espera do CP: `cp_wait`).
2. **Categorias** (o runtime soma o tempo de GPU de cada passe pela causa):

   | categoria | o que é | o que costuma resolver |
   |---|---|---|
   | `desenho` | passes de render (draws) — inclui o custo de carregar/gravar tiles em cada passe | menos passes (A, B, C, uploads antes do passe), shaders especializados |
   | `resolve` | cópias EDRAM → memória/textura **e** a quebra de passe + esvaziar a GPU que cada uma força | eliminar resolves (C, D); resolve direto para textura |
   | `transfer` | cópias entre configurações de RT que partilham EDRAM (propriedade) | render targets diretos; clear a 1x (A) |
   | `texturas` | upload/untile de texturas, incluindo as que voltam da memória do guest depois de um resolve | resolve direto para textura |
   | `swap` | apresentação (presenter, escala, FSR) | efeito do presenter mais barato |
   | `outros` | o resto (barreiras soltas, compute fora de passe) | — |

   O sufixo `/Np` é o número de passes daquela categoria por frame.
3. **Fins de passe por frame** e as **causas** (`barreira de imagem (amostrar)`,
   `mudanca_de_render_target`, `barreira de buffer (upload)`…). Esta linha foi o diagnóstico
   que mais fez diferença no DBZ3: sem ela andou-se às cegas.

## 2. Capturar e ler o frame

No app, "Capturar 2 frames" no cenário escolhido (com tempo por draw ligado, se possível).

```fish
optxbox timeline capture/20261014-002630.dfc --frame 0 -o perf/timeline.md
optxbox timeline capture/20261014-002630.dfc --frame 0 --draws   # cada draw
```

O que procurar: quantas configurações de RT e trocas entre elas; a cadeia de resolves (qual RT
vai para qual textura, de que tamanho, quem lê); passes de 1 ou 2 draws (quase sempre cópias,
clears ou restauros); passes de tela cheia caros.

## 3. Analisar

```fish
optxbox analyze capture/X.dfc --device mali -o perf/analysis.md
optxbox analyze capture/X.dfc --device mali --json -o perf/analysis.json
```

A tabela "O que tentar" ordena os achados por ms estimados. Para colar numa conversa com o
assistente, o Markdown basta; o JSON é para scripts e para o `cvars`.

## 4. Ligar um interruptor

```fish
optxbox cvars --from-analysis perf/analysis.json -o perf/cvars-sugerido.txt
```

Copie **uma** linha de cada vez para o `cvars.txt` do app (`nome = valor`, `#` comenta; no
DBZ3, `tools/gpu-ab.sh nome cvar=valor` faz isto por adb). Se o padrão é novo, o interruptor
ainda não existe: escreva-o no runtime (patch ao SDK) seguindo a descrição em
[PATTERNS.md](PATTERNS.md), com um log de diagnóstico que diga quantas vezes disparou.

## 5. Medir

```fish
optxbox compare logs/base.log logs/com-interruptor.log --min-draws 200
```

Olhe para gpu ms, fps p5 (a cauda de baixo), a categoria que o achado devia mexer e os fins de
passe por causa. **Valide visualmente**: no DBZ3, o `dbz3_skip_msaa_prepass` (0040) deu ecrã
preto e o restauro detectado só pelo hash apagava os especiais.

Lição do DBZ3: `dbz3_hoist_uploads` e a transição antecipada das texturas resolvidas, cada um
sozinho, não mostravam ganho — partiam os mesmos passes. Só os dois juntos baixaram os fins de
passe no Mali de 73 para ~33 e o desenho de 52 para 29 ms. Se um interruptor não mostra ganho,
veja se outra causa está partindo o mesmo passe antes de o descartar.

Repita a partir do passo 2 até a maior causa de fim de passe deixar de ser evitável.

## Classes de aparelho

**Adreno 6xx com o driver Qualcomm do sistema (ex. Snapdragon 865 / Adreno 650).** Vulkan 1.1,
sem `scalarBlockLayout` (std140 estrito), no máximo 4 descriptor sets, compila mal shaders
grandes. Turnip não serviu no 650 para o DBZ3. O custo dominante acabou sendo os resolves e as
quebras de passe que eles forçam (~8 ms de "resolve" em ~20 resolves por frame). No DBZ3:
~37 fps → 60 fps travados.

**Adreno 7xx/8xx.** Turnip recente costuma resolver (RB2-Android: ~12 ms de GPU no 8 Gen 2 só
com o caminho emulado). Medir com os dois drivers.

**Mali Valhall (ex. Mali-G57).** Driver do sistema, sem BC (descompressão no CPU), sem
`vertexPipelineStoresAndAtomics` nem `fillModeNonSolid` (o SDK precisou de 0036/0037 para
arrancar). Shaders traduzidos pesam muito mais e **cada fim de passe com o ecrã tocado custa
~0,5 ms** (carregar + gravar cor e profundidade de 1280x720). É onde cortar passes rende mais:
no DBZ3, 13 → 22–24 fps. Mali Bifrost não chega aos requisitos.

## Custo de um fim de passe num tiler

Uma GPU tiler desenha o ecrã em tiles na memória on-chip. Enquanto o passe continua, cor e
profundidade ficam no chip. Um fim de passe obriga a **gravar** os tiles na memória principal e
o passe seguinte que use o mesmo alvo a **carregá-los** de volta: em 1280x720 com RGBA8 +
D24S8 são ~7,4 MB em cada sentido. Resolves, uploads de buffers, barreiras de imagem para
amostrar uma textura resolvida e trocas de RT terminam passes; a emulação do Xenia faz isso
muitas vezes por frame onde o jogo original (EDRAM) não pagava nada. Por isso, nos dois
aparelhos do DBZ3, o número de passes por frame foi a métrica que mais acompanhou o fps.
