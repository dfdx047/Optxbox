# Lições dos logs de campo (Zandatsu, novembro de 2026)

[English](../en/FIELD_LOG_LESSONS.md) · **Português (Brasil)**

O que 61 pacotes de logs de celulares de jogadores ensinaram, escrito para os outros ports reaproveitarem. Cada seção
diz o que foi medido e o que ainda é inferência.

## 1. Crash em chefe avançado: código que o codegen nunca viu

**Sintoma:** `UNREGISTERED indirect call target=0x824410D8` numa luta de chefe, em todas as GPUs e drivers.

**Causa:** thunks curtos cujas únicas referências são pares `lis`/`addi` que montam uma tabela no código. O
`fptr_scan` só acha ponteiros guardados em dados, então o codegen não os registrou. O crash espera o jogo passar por
esse caminho, o que pode levar muitas horas.

**Técnica:** não esperar relatos. Varrer a imagem: todo buraco entre funções recompiladas em `.text` que decodifica como
código entra no arquivo de overrides. No Metal Gear Rising isso achou 335 funções, incluindo as duas do crash. O projeto
upstream corrigiu os mesmos dois endereços por conta própria, o que confirma o diagnóstico.

**Limite:** a varredura prova que os alvos estão registrados, não que o chefe roda. Chegar ao chefe exige um save desse
ponto.

## 2. Driver Qualcomm de fábrica: menos de 8 descriptor sets

**Sintoma:** SIGSEGV dentro de `vkCreatePipelineLayout` (falha `0x100000019`) em Adreno 7xx Gen 3 e 8xx com o driver de
fábrica.

**Causa:** o driver informa `maxBoundDescriptorSets = 7`, e o renderizador abria exceção para Adreno porque o Turnip
informa 4 e funciona com 8. A exceção tem de olhar o `driverID`, não o vendor.

**Regra:** decidir particularidades de driver por `VkPhysicalDeviceDriverProperties::driverID`. No Adreno, o vendor ID não
diz qual driver está carregado.

## 3. Imagem cortada num retângulo nas Mali mais novas

**Sintoma:** em GPUs da classe Mali-G710/G720 a imagem final é recortada em pixels de tela a partir da origem: 1024x720 a
720p, 768x768 a 540p, cerca de 1534x1077 a 1080p. O HUD está certo e a escala também. A largura é igual ao tamanho do alvo de
sombra nessa resolução.

**Situação: inferência.** A correção repete viewport e scissor dentro de cada passe de render, porque o passe só abre no
primeiro draw e o estado foi gravado antes. Não havia aparelho afetado: precisa do teste de um jogador. A Mali-G57 não
reproduz.

## 4. Troca automática de layout: usar o modo do jogo, não as bandeiras

**Sintoma:** os controles na tela trocavam sozinhos entre menu e combate: mediana de 11 s entre trocas, até 179 numa
sessão.

**Causa:** a bandeira de estado (`0x01000111`) desliga durante o jogo normal, 357 vezes nos logs. Histerese em cima de um
sinal ruidoso só atrasa o ruído.

**Técnica:**

1. Registrar o estado cru sempre que muda e coletar dos jogadores.
2. Repetir os logs na máquina de estados antiga e na nova, offline, antes de ir ao aparelho.
3. Percorrer o jogo à mão ou por script e anotar cada modo. No MGR: 0 título, 1 em jogo, 3 pausa, outros são menus, 8 e 9
   são transições curtas.
4. Usar um único sinal grosso, com tempo de estabilidade por classe (em jogo 1 s, menu 0,5 s, título 3 s) e permanência
   mínima de 2 s. Modo desconhecido mantém o layout atual. A escolha manual vale até o jogo mudar de classe.

**Resultado no Cube:** 23 trocas: uma ao entrar no jogo e duas em cada um dos 11 ciclos de pausa, e nenhuma em 4 ciclos de Codec.

## 5. Vibração que nunca para

**Sintoma:** "fica vibrando sem parar sem nada acontecer".

**Causa, medida com `dumpsys vibrator_manager`:** o jogo deixa as rampas num valor baixo diferente de zero (0,35, 0,15). Um
motor do 360 quase não gira nesse nível, mas o motor de um celular ou portátil se sente o tempo todo. O SDL reenvia o último
valor a cada 2 s com duração de 5 s, então nunca acaba. O histórico do vibrador do Android mostra direto: a mesma amplitude
substituída a cada 2,0 s.

**Correção:** cada valor novo vibra no máximo 1 s, e valor repetido não arma de novo. Fazer no SDK (`SetDeviceVibration`, que
cobre todo controle) e no tratador do Android.

**Dica de teste:** uma regra como `vibration = false` esconde esse tipo de bug. Rode uma passada com ela ligada.

## 6. Blade Mode por toque (ou qualquer mira com gatilho segurado)

Segurar um gatilho, mover com o polegar esquerdo e mirar com o direito é difícil no vidro. O que funcionou:

- O gatilho vira alternância (toque entra, toque sai), mantendo "segurar" como opção.
- Com ele ligado, a metade direita da tela é zona de deslize. O analógico segue a direção do deslize e a origem acompanha o
  dedo a um raio fixo, então mudar de direção muda o ângulo na hora, sem voltar ao ponto inicial.
- Botões sem sentido no modo somem; os de ataque rápido ficam.
- Qualquer troca de layout ou menu solta a alternância, senão o gatilho fica preso.

## 7. Mapeador de controle externo sem mexer no SDL

Traduzir na camada Android: um aparelho com mapeamento salvo manda os eventos para o controle virtual, e eles são consumidos
antes do SDL. Um aparelho sem mapeamento não é tocado, então o caminho padrão não corre risco.

**Mapeamento automático:** começar pelo que o aparelho informa (`hasKeys`, faixas de movimento) e aplicar a linha Android do
GameControllerDB do SDL se vendor e product baterem (bytes 4-5 e 8-9 do GUID, little-endian). Os índices de botão nessas
linhas são valores de `SDL_GamepadButton`. Os índices de eixo seguem a ordem do `RangeComparator` do SDL, então é preciso
reproduzir essa ordenação.

**Testar sem ninguém:** o shell do adb está no grupo `input`, então `sendevent` no `/dev/input/eventN` real exercita o
caminho do controle físico. Mande os eixos em rampa (vários valores): o SDL toma o primeiro valor de um eixo como ponto zero, então um
único `sendevent` para um valor fixo não move nada, e isso parece um bug do jogo. Um analógico real envia dezenas de valores por segundo
e não sofre disso.

## 8. Áudio: o que os logs provam e o que não provam

A telemetria de vazamento de vozes (contextos XMA alocados e liberados) mostrou que a correção da cauda da onda funciona: as
vozes voltam ao piso mesmo depois de duas horas. Ela não mostra uma voz muda nem um evento de som que falhou. Por isso vale
manter dois registros mesmo com o trace desligado: eventos e bancos de som que falharam (com limite de taxa) e a contagem de
xruns do driver (`AAudioStream_getXRunCount`). Estalos com 0 underruns no stream do jogo só se diagnosticam com o segundo.

A latência calculada do caminho no Zandatsu é de cerca de 170-240 ms do envio ao alto-falante: fila 43 ms, buffer do mixer do
SDL 40 ms, AudioTrack 82-148 ms. Isso não explica relatos de áudio chegando antes da imagem.

**Medição de fila (Cube, luta, 2 corridas por valor):** `audio_maxqframes` 8 → 4 corta a fila de 42,7 para 21,3 ms. Os underruns
ficaram em 34/30 com 8, 38/34 com 6 e 27/29 com 4, todos em segundos sem som: 0 underruns nos cerca de 1.170 segundos com som.
A reprodução ficou sem falhas na janela medida. A qualidade de ouvido não foi avaliada.

## 9. Thread presa herda o núcleo: tudo que ela cria nasce preso

**Sintoma:** a thread principal fica presa ao núcleo mais rápido para ganhar desempenho. No perfil do jogo, ela aparece dormindo
97% do tempo, e os workers disputam um núcleo com os outros livres.

**Causa:** no Linux, uma thread nova herda a máscara de afinidade de quem a criou. Fixar a principal cedo faz tudo que ela cria
depois nascer no mesmo núcleo. No Metal Gear Rising, no Retroid Pocket 5: 4 workers do Havok e 2 threads do jogo no CPU 4,
junto da principal. Uma delas ficava 51% do tempo na fila desse núcleo, contra 36% rodando.

**Como achar, sem root:**

- `/proc/<pid>/task/*/status` (`Cpus_allowed_list`) lista quem está preso. Qualquer thread que você não fixou de propósito é
  suspeita.
- `/proc/<pid>/task/*/schedstat` dá o tempo em CPU e o tempo na fila. Tire duas leituras com alguns segundos de intervalo.
- `simpleperf record --trace-offcpu` num APK debuggable mostra onde cada thread dorme. A pilha sobe pelo código recompilado.

**Correção:** um laço que varre `/proc/self/task` a cada segundo e solta quem tem exatamente a máscara herdada. Ele também pega
threads do driver e `std::thread`, que não passam pelo SDK. As threads fixadas de propósito ficam de fora.

**Resultado, luta a 480p com clock limitado:** RP5 de 33,5 para 35,1 fps; Cube de 35,8 para 36,4 fps. Diferenças desse tamanho
estão perto do ruído entre corridas. Soltar também para "só núcleos pequenos" piorou o Cube (30,7 fps): não restrinja os filhos
aos pequenos.

**Limite:** o ganho é pequeno porque nenhuma thread está saturada. A fila alta nessas threads também inclui trocas muito
frequentes (4 a 7 mil por segundo), então leia `schedstat` junto com o número de trocas, não isolado.

## 10. Hang da GPU que o kgsl recupera: gravar o anel de dentro do jogo

Pedir o anel de comandos por arquivo, para o jogo atender no frame seguinte, falha quando o próprio jogo fecha ao ver o hang. A
ferramenta também lia `dmesg -w`, que relê hangs antigos ao abrir. O que funciona:

- O vigia que lê o `faultcount` do kgsl grava o anel antes de fechar o jogo.
- A ferramenta do PC segue o `faultcount`, não o `dmesg`, e copia o snapshot na hora.

As tabelas do Mesa (`adreno_pm4.xml`, `a6xx.xml`) não estão no repositório: baixe-as e aponte `MESA_XML` para a pasta.

**Contorno medido (RP5, perfil SD480+, Turnip):** um marcador de buffer no início do pipeline a cada draw eliminou o hang: 0 em 6
corridas de 5 minutos, contra 9 em 14 sem ele. O custo na luta foi de 36,5 para 35,4 fps e de 13,9 para 17,0 ms de GPU. O marcador
esvazia caches e muda o ritmo da GPU, então isso contorna o hang e não explica a causa. Os dois hangs mapeados caíram em lugares
diferentes (um no passe de partículas de 256x256), o que afasta um único shader culpado.

**Política:** não ligue para todo mundo se o custo atrapalhar a meta de quadros. Ligue só depois do primeiro hang naquele driver e
avise o jogador, usando o mesmo vigia que já detecta o hang.
