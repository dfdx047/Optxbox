# Ciclo de autoteste sem supervisão (opcional)

[English](../en/AUTOTEST.md) · **Português (Brasil)**

Uma forma opcional de testar enquanto ninguém está na mesa: o PC com os aparelhos no USB compila
cada commit novo, leva cada aparelho até o gameplay, roda o autoteste do render no jogo para cada
variante de um plano e publica resultados enxutos num branch do git que quem está corrigindo (uma
pessoa ou uma sessão de IA) lê remotamente. Depois essa pessoa ou sessão envia uma correção e o
ciclo recomeça. Criado para o Project SwordMan em 2026-10-21; rodou o dia inteiro (rodadas 2–11).

**Não** é obrigatório: uma rodada de testes normal (Exportar logs + `optxbox report`) continua sendo
o método base ([FERRAMENTA.md](FERRAMENTA.md)).

## Sumário

1. [Peças](#1-peças)
2. [Como configurar](#2-como-configurar)
3. [O arquivo de plano](#3-o-arquivo-de-plano)
4. [O que é publicado](#4-o-que-é-publicado)
5. [Armadilhas que encontramos](#5-armadilhas-que-encontramos)
6. [Próximas melhorias (do XenDroid Plus)](#6-próximas-melhorias-do-xendroid-plus)

---

## 1. Peças

| Peça | Função |
|---|---|
| `AutoPilot` (app) | grava o caminho no controle até o gameplay uma vez por aparelho (`autoplay.seq`) e o reproduz (esperas ×1,5, 3 toques extras em A no fim, fotos dos logos/menu) |
| Broadcast de comando `com.dfdx047.swordman.CMD` | `adb shell am broadcast` para iniciar o replay + autoteste do render (`auto --ei settle N`) |
| `tools/autotest.sh` | por aparelho, em paralelo: grava o `cvars.txt` (sempre `vibration = false`), opcionalmente troca o driver Vulkan, inicia, espera o zip do autoteste do render ou um crash (logs + logcat) ou um travamento (15 min, captura de tela) |
| `tools/autoloop.sh` | consulta o `main`, compila, grava o `status.txt`, roda o plano, enxuga os resultados, envia um commit órfão para o branch `autotest-results` (últimas 6 execuções) |

## 2. Como configurar

1. Grave o caminho uma vez por aparelho: `bash tools/autotest.sh record rp5` (e `cube`).
2. Confira que o `git push` funciona a partir do PC.
3. `bash tools/autoloop.sh` e deixe rodando. Ctrl+C para. `RESULTS_REMOTE=<url>` envia os resultados
   para outro repositório (por exemplo, privado).

O ciclo roda a partir de uma cópia temporária de si mesmo (senão um `git pull` reescreveria o script
em execução), pega um `flock` para que só uma instância rode, tenta o push 3 vezes e mantém os
aparelhos acordados (`svc power stayon usb`).

## 3. O arquivo de plano

`tools/autotest-plan.txt`, uma variante por linha:

```
settle 60                                  # seconds of gameplay before the self-test
base                                       # no changes
rp5/512:env:REX_DBZ3_VK_MAX_STORAGE_BUFFER_RANGE_MB=512    # only on the device labelled rp5
cube/draw:dbz3_direct_resolve_draw=true    # cvar = value
rp5/qc:@driver=system                      # Vulkan driver of the device for this variant
rp5/r8:@driver=K11MCH1/AdrenoToolsDrivers/Turnip_v26.0.0_R8.zip   # owner/repo/text in a release asset
```

- `env:NAME=value` é uma variável de ambiente (lida antes de o driver carregar).
- `@driver=` baixa o primeiro `.zip` das releases daquele repositório cujo nome ou tag contém o
  texto (em cache em `~/.cache/swordman-drivers`), envia o `.so` e restaura o driver do app no fim
  da variante. O log diz o motivo quando nada é encontrado.
- **Nunca use `#` dentro de uma linha**: o ciclo trata como comentário (cortou `repo#26` para `repo`).

## 4. O que é publicado

`runs/<date-time>/`: `commit.txt`, `status.txt` (build ok / testes terminados), `build.log` (o final,
se o build falhou), `autotest.log` e `results/<device>-<variant>/` com os logs de texto, as primeiras
fotos do autoteste do render e os logs grandes comprimidos com gzip. Arquivos acima de 40 MB são
descartados (o GitHub recusa arquivos acima de 100 MB; o zip completo fica em `~/Downloads`).

## 5. Armadilhas que encontramos

- **Um zip de 227 MB** fez todos os pushes falharem durante uma manhã: enxugue antes de publicar.
- **`set -e` + `pipefail`**: um `[ ] &&` falso no fim de um grupo, ou um `grep -v` sem saída numa
  substituição de comando, matava o script em silêncio. Use `if`, e `|| true` nas substituições.
- **Dois ciclos ao mesmo tempo** brigavam pelos aparelhos: daí o `flock`.
- **O autoteste do render caía numa tela de transição branca** aos 30 s de gameplay, então todo
  "0.00% de diferença de imagem" não significava nada. Olhe a foto antes de confiar nos números; use 60 s.
- **Pastas temporárias nunca apagadas** encheram o `/tmp` (RAM no CachyOS) depois de umas dez
  rodadas, e os resultados começaram a chegar com arquivos vazios. Agora o `autotest.sh` apaga a sua
  pasta de trabalho, remove pastas de rodadas antigas (> 90 min) e guarda só os últimos 6 zips em
  `~/Downloads`; ele mostra o espaço livre.
- **O driver precisa ser registrado por sessão** (linha `[driver]` no log do app) — rodadas em que o
  download falhou rodaram no driver do sistema parecendo variantes do Turnip.

## 6. Próximas melhorias (do XenDroid Plus)

Ver [LICOES_EMULADORES.md §3](LICOES_EMULADORES.md#3-processo-e-ferramentas). Por ordem de valor:

1. **Chaves em tempo de execução via `setprop`** consultadas pela thread da GPU, com um marcador no
   log, e braços alternados dentro de uma sessão — elimina o relançamento por variante (o nosso
   maior custo, ~6 min).
2. **Navegação guiada pelo log** (título → menu → no jogo → cena estável) em vez do caminho gravado.
3. **Proteções de validade** em todo resultado: identidade do build, identidade do driver,
   temperatura do aparelho, cache de pipelines quente, chave confirmada no log, verificação da cena
   (foto não uniforme).
4. **Taxa de crash** por variante (N lançamentos) em vez de uma única observação.
