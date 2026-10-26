# Renut nos Dragon Ball: o que o Zandatsu ensinou e o plano

**Português (Brasil)** · [English](../en/RENUT_DBZ.md)

Documento único para o **Dragon Fury** (Budokai 1 e 3, HD Collection) e o **Dragon Burst** (Burst Limit). Cole-o
(ou aponte para ele) no Claude Code de cada port. Junta o que deu certo e errado no Zandatsu (Metal Gear Rising),
de 22 a 26/10/2026, e o plano para levar o renderizador nativo (Renut) e o resto para os dois jogos.

Guia técnico do Renut: [RENDERIZADOR_D3D.md](RENDERIZADOR_D3D.md). Método de trabalho: [ROTEIRO.md](ROTEIRO.md)
("Como trabalhar"). SDK único: [../../sdk/README.md](../../sdk/README.md).

## 1. Resultados do Zandatsu (para calibrar expectativas)

| Aparelho | GPU / driver | Configuração | Resultado |
|---|---|---|---|
| Retroid Pocket 5 | Adreno 650 / Turnip | Renut 720p, luta | ~59 fps, GPU 9–11 ms (Xenia: 45,9 fps, GPU 17,5 ms) |
| Retroid Pocket 5 | Adreno 650 / Turnip | Renut 1080p | 47 fps no padrão, até 55,6 com as opções novas |
| RP5 limitado a Snapdragon 480+ | `device-profile.sh limit sd480p` | Renut | 33,7 → 42,4 fps depois de otimizar |
| AYN Thor | Adreno 740 / Turnip | Renut 1080p + FSR | 60 fps |
| AYN Odin 3 | Adreno 830 | Renut 1440p + FSR | 60 fps |
| RG Cube | Mali-G57 / driver do sistema | Renut (BC por compute) | 36–40 fps (Xenia: 33–35) |
| Galaxy S26 (Xclipse 960) | driver Samsung | Xenia 720p (Renut não foi oferecido) | 43–57 fps, GPU ~14 ms |

O Renut ganha sobretudo na GPU: o caminho emulado gasta muito em resolves e cópias de EDRAM. Na CPU, o que mais
rendeu foi `cores=2` e `-Bsymbolic-functions`; ThinLTO não deu nada.

## 2. Lições (valem para os dois jogos)

### Método
- **Claude Code no terminal** com os aparelhos no adb, trabalhando sozinho: compilar, instalar, testar, ler logs.
- **Aparelhos na tomada e adb por Wi-Fi** (`adb tcpip 5555` uma vez pelo cabo; vale até reiniciar). Bateria baixa
  estrangula a GPU e invalida números; foi o que pareceu um "hang a cada 13 min" no RP5.
- **Limites em tudo:** tempo por fase, no máximo 5 min por teste de opção, 3 falhas seguidas = abandonar a
  abordagem. Sem isso o agente passa a noite inventando modos de teste.
- **Um aparelho por sessão** do Claude Code: duas sessões no mesmo aparelho estragam as medições.
- **Branch por noite/dia**, nada no main sem revisão; relatório `docs/NIGHT_*.md` / `DAY_*.md` com tabela.

### Drivers
- **No Adreno, o Turnip é obrigatório para o Renut.** O driver do sistema do RP5 tem Vulkan 1.1 e não tem
  `shaderInt64`: o jogo cai para o Xenia e o jogador acha que o port é lento. A app avisa isso em destaque.
- **O Renut é oferecido pelo que a GPU suporta**, não por marca: buffer device address, `shaderInt64`, descriptor
  indexing (8.192 texturas), texturas BC (ou a descompressão por compute), D32S8. Quando não oferece, grava o
  motivo exato no log.
- **Mali:** sem BC. A descompressão BC1–7 por compute shader (shaders do Granite, MIT; ideia do
  [bcn_layer](https://github.com/leegao/bcn_layer)) entra **dentro do Renut**, no upload das texturas, e não como
  camada Vulkan (camadas não carregam num APK de release). Custo: memória (4–8×). Driver Arm antes do r52: dynamic
  rendering quebrado ([LICOES_EMULADORES.md §1.5](LICOES_EMULADORES.md)). O MaliSX2 só oferece Vulkan 1.1 e foi
  descartado.
- **Xclipse (Samsung/AMD):** o driver da Samsung tem Vulkan 1.4. O [RADV Xclipse](https://github.com/JimVulkan/radv-xclipse)
  importa pelo mesmo caminho dos drivers Adreno (zip com `meta.json` + `vulkan.radeon.so`), como experimental:
  cópias BC4/5/7 podem voltar convertidas e o celular pode reiniciar depois de um hang.
- **Adreno 650 a 1080p ou com FSR antigo:** hangs da GPU só no RP5; Thor e Odin 3 sem problema. Investigar por
  `dmesg` (`kgsl: GPU hang detected`) antes de mexer no jogo.
- **Escolha de driver sempre do jogador**, nunca troca silenciosa. A tela de drivers só mostra os que servem para a
  GPU (Turnip no Adreno, RADV na Xclipse).

### Distribuição (obrigatório antes de qualquer release)
- O código recompilado e os shaders traduzidos vêm do jogo: **nunca em claro no APK nem no git**.
- O Zandatsu põe o código do jogo e a cache de shaders num `libgame.so` à parte, **criptografado (AES-256-GCM) com
  chave = SHA-256 da imagem PE desencriptada da `default.xex`**. Na importação a app lê a XEX do jogador,
  confere, descriptografa para a pasta privada e faz `dlopen`. XEX errada = mensagem com o title ID esperado.
- `tools/check-clean.py` procura pedaços do jogo no APK final (com controle positivo); só se publica "LIMPO".
- Importação direto da ISO, sem extrair: a importação vira validar a XEX e descriptografar.
- Release: APK compilado no PC, `gh release create` com notas em pt/en/es; a chave de assinatura (mesmo a de
  debug) tem backup, senão as atualizações não instalam por cima.

### Opções gráficas
- Só oferecer o que o jogo **tem** e foi **medido**: no MGR, SSAO e profundidade de campo não existem no 360 e
  saíram do menu.
- Desligar um efeito nunca deixa a textura dele sem escrever: entrega uma textura neutra ou a imagem original.
  Blocos verdes e cabelo preto no MGR vieram de opção lançada sem teste.
- FSR 1 (EASU+RCAS) e CAS vivem no passe final do Renut (o apresentador do Xenia não existe nesse modo).
- Resoluções 540p a 4K; acima de 720p, marcar como experimental o que cair em 2 min de luta.
- **Primeiro arranque:** a app detecta a GPU, compara com a tabela de aparelhos testados e **sugere** um perfil;
  o jogador aceita ou escolhe à mão.

### Aparelho fraco sem comprar aparelho
- `tools/device-profile.sh` (Hidden Leaf) com o app `hlprofile` (PServerBinder, sem su) limita o RP5 a um
  Snapdragon 665/680/480+/695 (`HL_STOP_PERF=1 … limit sd480p`, `restore`). A GPU continua acima do alvo mesmo no
  mínimo: anotar a distância. Método: `claude/perfis-de-desempenho.md`.

## 3. Plano por jogo

### Dragon Fury (Budokai 1 e 3, HD Collection)
- Disco: `yah_launcher` + `yae1_xenon.xex` + `yae3_xenon.xex`, XDK 21119. **Uma importação, os dois jogos na
  launcher.**
- Mapa de hooks: [maps/dbz-budokai-hd/](../../maps/dbz-budokai-hd/) — 27 de 29 funções nos dois. Falta
  `DrawVertices` (talvez o jogo só use `DrawIndexed`); `InsertCallback` provável; `EngineSwapProgress` é do MGR e não
  se aplica. Confirmar cada endereço no código gerado (guarda de 64 bytes + FNV-32).
- Ordem: M1 → M3 do [RENDERIZADOR_D3D.md §3](RENDERIZADOR_D3D.md) no Budokai 3; depois o Budokai 1 reaproveita.

### Dragon Burst (Burst Limit)
- XDK 6683: o mapa do MGR não serve. Ponto de partida do `optxbox d3dmap`: Swap `820B64C0`, KickOff `820AE690`,
  draws `820A8538`/`820A8A20`/`820A8E10`, CreateDevice `820AEAF0`, biblioteca D3D em `820ADFB0`–`820BF280`
  ([maps/dbz-burst-limit/](../../maps/dbz-burst-limit/)).
- Fazer o mapa de hooks próprio antes do M1.

### Os dois
- O render nativo antigo (passos `dbz3_*` no caminho emulado) deixou problemas abertos: rever antes de comparar.
- Levar do Zandatsu: `libgame` criptografado, importação da ISO, primeiro arranque com sugestão, aviso do Turnip,
  tela de drivers por GPU, FSR/CAS no Renut, `check-clean.py`.

## 4. Testes obrigatórios

- **Modo de luta e modo campanha/história.** Não basta o menu de luta: entrar na campanha, jogar alguns minutos,
  passar por cutscenes e transições de cena e mapa. Foi na campanha que o render nativo antigo deixou problemas.
- **Bench repetível:** luta CPU contra CPU, mesmos personagens e cenário, 2 min; fps médio, mínimo, GPU ms.
- **Regressão antes de cada commit:** título, menus, carregar save, campanha (alguns minutos + uma cutscene),
  luta, fim de luta / game over e continuar. No Adreno (RP5) e no Mali (Cube).
- **Fotos** antes/depois em pontos fixos; foto uniforme = teste inválido.
- Travamentos da GPU contados pelo `dmesg`, não pelo fps.

## 5. Prompt para o Claude Code de cada port

```
Leia o docs/pt-BR/RENUT_DBZ.md do Optxbox e o CLAUDE.md deste repositório. Trabalhe sozinho, com as regras de
segurança de lá (branch próprio, limite por fase, 5 min por teste, 3 falhas = abandona, regressão antes de commit,
aparelhos na tomada, adb Wi-Fi com reconexão, nada no main/tags/releases).
1. Estado atual: rode o bench e a regressão (luta E campanha) no RP5 e no Cube e me dê a linha de base com fotos.
   Liste os problemas do render nativo antigo que aparecerem, sobretudo na campanha.
2. Renut, M1 a M3 do RENDERIZADOR_D3D.md, com o mapa de hooks deste jogo (maps/ do Optxbox).
3. Leve do Zandatsu: libgame criptografado + check-clean, importação da ISO, primeiro arranque com sugestão de
   perfil, aviso do Turnip obrigatório, drivers por GPU, BC por compute na Mali, FSR/CAS no passe final.
4. Relatório docs/DAY_<data>.md com a tabela de tudo.
```
