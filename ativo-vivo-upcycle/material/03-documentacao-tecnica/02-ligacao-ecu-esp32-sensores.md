# Ativo Vivo Upcycle — ligação ECU, ESP32 e sensores

> **Atualização (2026-12-22):** o módulo de palma/aplauso (banca como fonte de sinal) foi removido do escopo por decisão do autor; os trechos sobre ele neste documento são históricos.

**Status:** arquitetura elétrica e de sinais de referência.  
**Data:** 2026-12-19  
**Limite:** os pinos físicos da ECU e do ESP32 só podem ser fechados depois de identificar placa, revisão, firmware, sensores, motor e ventoinha. Este documento define funções, domínios de tensão, condicionamento e ordem segura de energização; não substitui o manual da placa nem o projeto elétrico do laboratório.

## 1. Divisão de trabalho

A ligação fica defensável quando cada controlador faz o que sabe fazer melhor:

| Bloco | Função principal | Não deve fazer |
|---|---|---|
| ECU aberta Speeduino/rusEFI | frente automotiva: CKP, ECT/CLT, IAT, TPS, MAP, knock quando a placa suporta, relés e limites | alimentar ESP32, ventoinha ou celular pela referência de 5 V |
| ESP32 original | integração, controle de videogame, ventoinha Antminer, célula de carga, pressão diferencial, playbook, rede e registro | receber 5 V ou 12 V direto em GPIO; comandar motor sem cadeia de segurança |
| Controladora Antminer | servidor local, histórico, dashboard e telão, se o modelo permitir | ficar no caminho crítico de parada ou controle |
| Roteador | rede local isolada entre ESP32, celular, servidor e telão | expor a bancada à internet |
| Celular/Phyphox | acelerômetro, microfone, FFT, palma e aplauso | substituir calibração dos sensores fixos |
| Cadeia de segurança física | E-stop, guarda intertravada, contator/relé de segurança e limites | depender de Bluetooth, Wi-Fi, ECU ou ESP32 |

### Escolha da ECU

- **rusEFI** é preferível se a lógica personalizada tiver que morar dentro da ECU, porque algumas placas oferecem entradas analógicas/digitais, knock, CAN e Lua. A disponibilidade exata depende da placa.
- **Speeduino** é suficiente se a ECU for a frente automotiva e o ESP32 executar playbook, integração e lógica da bancada.
- ECU original Bosch/GM continua sendo alternativa de autenticidade, mas a lógica tende a ficar presa a mapas de motor. Nesse caso, ESP32 assume ainda mais funções e a ECU vira aquisição/telemetria.

Não comprar placa só pelo nome do firmware. Confirmar:

1. entradas analógicas livres;
2. entrada CKP Hall e/ou VR;
3. entrada knock real, se for requisito;
4. CAN com transceptor na placa;
5. saídas de baixa corrente e relé;
6. referência de 5 V e massa de sensor;
7. documentação de pinagem da revisão exata;
8. forma de registrar ou transmitir os valores ao ESP32.

## 2. Arquitetura de sinais

```text
                         ┌──────────────────────────────┐
                         │ Telão / servidor Antminer     │
                         │ histórico, calculadoras       │
                         └──────────────▲───────────────┘
                                        │ Ethernet/Wi-Fi local
┌────────────────┐   ┌────────────────┐ │ ┌────────────────────┐
│ Celular/Phyphox│──▶│ Roteador local │◀┴─│ ESP32 original      │
│ FFT/acelerômetro│  │ isolado        │   │ playbook/integração │
└────────────────┘   └────────────────┘   └──────┬───────┬─────┘
                                                 │       │
                                      CAN 500 kbit/s     │ PWM/tacômetro
                                                 │       ├─ ventoinha Antminer
┌────────────────────────────────────────────────▼──┐    ├─ célula de carga/HX711
│ ECU aberta Speeduino/rusEFI                       │    ├─ pressão diferencial
│ CKP · ECT · IAT · TPS · MAP · knock · relés       │    ├─ corrente isolada
└───────▲────────▲────────▲────────▲────────▲───────┘    └─ controle Bluetooth
        │        │        │        │        │
      eixo    cartucho  duto    damper   duto
      CKP      ECT     IAT/MAP    TPS     knock

E-stop + guarda intertravada ── cadeia física ── contator do motor
```

O ESP32 não precisa ler novamente todos os sensores automotivos. A ECU lê, calibra e transmite valores por CAN. Isso evita ligar duas entradas analógicas ao mesmo sensor, criar dois pull-ups ou misturar massas de referência.

## 3. Domínios de alimentação

Separar fisicamente cinco domínios:

| Domínio | Alimenta | Regra |
|---|---|---|
| Rede elétrica / motor | motor de máquina de lavar e seu controlador | circuito próprio, proteção e contator; instalação por pessoa qualificada |
| 12 V DC de potência | ventoinha Antminer, relés, lâmpadas, roteador e controladora Antminer quando compatível | ramais com fusíveis individuais |
| 12 V DC da ECU | ECU aberta | ramal próprio, fusível conforme manual da placa |
| 5 V de referência | TPS, MAP e outros sensores automotivos de 5 V | somente sensores; nunca ESP32, relé, ventoinha ou celular |
| 3,3 V lógico | ESP32, transceptor CAN, HX711 e lógica auxiliar | regulador próprio, sem retorno de corrente de potência |

### Fonte de 12 V

A corrente da ventoinha Antminer varia muito por modelo. Antes de dimensionar, ler a etiqueta.

Orçamento inicial de bancada:

- ECU: reservar 1 A, salvo manual exigir mais;
- ventoinha: corrente da etiqueta, podendo passar de 4 A;
- relés e lâmpadas: 1 A;
- roteador: conforme etiqueta;
- controladora Antminer: conforme modelo;
- ESP32 e periféricos: 0,5 A no lado de 12 V, com conversor buck dedicado.

Uma fonte regulada de **12 V / 10 A** é um ponto de partida razoável se a ventoinha e a controladora couberem no orçamento. Se a fonte da mineradora for reaproveitada, ela entra apenas depois de teste de tensão, ripple, partida, proteção e comportamento sem carga. Fonte de mineradora pode fornecer corrente altíssima em curto; por isso cada ramal precisa de fusível próximo à distribuição.

### Fusíveis de referência

Valores finais dependem de placa, fios e cargas:

| Ramal | Ponto de partida |
|---|---:|
| ECU | fusível indicado no manual; muitas placas usam faixa de 3–5 A |
| Ventoinha | aproximadamente 1,25× a corrente nominal da etiqueta, sem exceder fio/conector |
| ESP32/buck | 2 A |
| Relés/lâmpadas | 3 A |
| Roteador | conforme fonte original |
| Controladora Antminer | conforme modelo |
| Sensor automotivo | sem fusível individual comum; proteger a referência conforme a ECU |

Fusível protege fio e conector, não apenas a carga. Não aumentar fusível para “parar de queimar” sem encontrar a causa.

### Bitolas iniciais

Para trechos curtos de bancada:

| Circuito | Bitola inicial |
|---|---:|
| Sensores analógicos | 0,35–0,50 mm² |
| CKP/knock blindado | par trançado 0,35–0,50 mm² |
| Alimentação da ECU | 1,0 mm² |
| Bobinas de relé | 0,75 mm² |
| Ventoinha até aproximadamente 3 A | 1,0–1,5 mm² |
| Ventoinha acima de 3 A | 1,5 mm² ou maior, conforme comprimento |
| Distribuição principal 12 V | 2,5 mm² |

Exemplo: ventoinha de 4,5 A, 2 m de ida e 2 m de retorno. A queda aproximada é 0,31 V em 1,0 mm², 0,21 V em 1,5 mm² e 0,12 V em 2,5 mm². Por isso fio fino “funciona” no teste e depois vira aquecimento, queda de rotação e ruído.

## 4. Massas, blindagens e ruído

### Ponto estrela

Criar uma barra de massa de potência próxima à distribuição de 12 V:

- negativo da fonte;
- massa de potência da ECU;
- retorno da ventoinha;
- retorno dos relés;
- negativo do conversor do ESP32;
- carcaça metálica e aterramento de proteção conforme projeto elétrico.

### Massa de sensor

- ECT, IAT, TPS, MAP e Hall retornam à **massa analógica/de sensor da ECU**.
- Não usar essa massa para ventoinha, relé, ESP32 ou lâmpada.
- Não ligar massa de sensor em vários pontos da estrutura.
- A referência de 5 V e a massa de sensor formam um par; medir tensão do sensor entre esses dois pontos, não entre sinal e qualquer parafuso da bancada.

### Blindagem

- CKP VR e knock: par trançado blindado.
- Blindagem aterrada em uma extremidade, preferencialmente no lado da ECU, salvo manual indicar outra coisa.
- Cabos de sensor longe de motor, correia, fonte chaveada e cabos da ventoinha.
- Cruzar cabos de potência e sinal em ângulo próximo de 90° quando o cruzamento for inevitável.
- Alívio de tração em todos os conectores sujeitos a vibração.

## 5. Sensores ligados à ECU

### 5.1 CKP — rotação e fase do eixo

Escolha preferida: **sensor Hall automotivo** lendo roda dentada de 12 dentes com uma referência de fase, por exemplo 12-1 ou 12 dentes mais um alvo índice separado.

Frequência do sinal:

| Rotação | 1 pulso/volta | 12 dentes | 36 dentes | 60 dentes |
|---:|---:|---:|---:|---:|
| 600 rpm | 10 Hz | 120 Hz | 360 Hz | 600 Hz |
| 1.200 rpm | 20 Hz | 240 Hz | 720 Hz | 1.200 Hz |
| 1.800 rpm | 30 Hz | 360 Hz | 1.080 Hz | 1.800 Hz |

Doze dentes bastam para rotação e fase sem transformar o sinal em fonte desnecessária de ruído.

Ligação lógica:

```text
ECU 5 V ou 12 V conforme sensor ── alimentação Hall
ECU massa de sensor ───────────── massa Hall
ECU entrada CKP ───────────────── sinal Hall
pull-up conforme placa/sensor ──── sinal Hall
```

Cuidados:

- Hall de coletor aberto precisa de pull-up.
- Hall push-pull pode não precisar e pode conflitar com pull-up forte.
- Confirmar se o sensor aceita 5 V, 12 V ou faixa ampla.
- Ajustar folga sensor/roda conforme folha do sensor.
- Não ligar sinal Hall de 12 V direto em entrada lógica de 3,3 V do ESP32. A ECU recebe o CKP; o ESP32 recebe RPM por CAN ou saída tacômetro condicionada.

Alternativa VR:

```text
sensor VR+ ── entrada VR+ da ECU/condicionador
sensor VR− ── entrada VR− da ECU/condicionador
blindagem ── massa no lado da ECU
```

Sensor VR é bobina geradora: amplitude cresce com rotação e folga. Ele precisa de condicionador apropriado, como o circuito da placa ou módulo tipo MAX9924/MAX9926. Não ligar VR bruto em GPIO.

### 5.2 ECT/CLT — temperatura do cartucho

Sensor NTC automotivo de dois fios:

```text
ECU entrada CLT ── fio 1 do ECT
ECU massa sensor ─ fio 2 do ECT
```

A ECU fornece pull-up interno e converte resistência em temperatura. Calibrar com a curva do sensor exato ou levantar pontos com termômetro de referência.

Não ligar o mesmo ECT simultaneamente à ECU e ao ESP32. Se houver necessidade de redundância, usar segundo sensor ou transmitir o valor por CAN.

### 5.3 IAT — temperatura do ar

Mesma ligação do ECT, na entrada IAT da ECU. Posicionar na entrada do duto, protegido de radiação do motor e sem bloquear o fluxo.

Um segundo sensor ambiente pode ficar fora do duto para separar aquecimento da sala e aquecimento do ativo.

### 5.4 TPS — posição do damper ou da alavanca

Sensor potenciométrico ou Hall de três fios:

```text
ECU 5 V referência ── alimentação TPS
ECU entrada TPS ───── sinal TPS
ECU massa sensor ──── massa TPS
```

Calibrar:

- damper fechado;
- damper aberto;
- batentes mecânicos antes dos limites elétricos;
- repetibilidade ao abrir e fechar;
- falha se sinal sair da faixa plausível.

O TPS pode medir damper do duto. Se também for necessário medir posição da alavanca de carga, usar segundo TPS em entrada analógica livre ou potenciômetro ligado ao ESP32 com divisor e calibração própria.

### 5.5 MAP — pressão absoluta e barométrica

Sensor MAP automotivo de três fios:

```text
ECU 5 V referência ── alimentação MAP
ECU entrada MAP ───── sinal MAP
ECU massa sensor ──── massa MAP
```

Uso correto na bancada:

- pressão barométrica;
- pressão absoluta média no duto;
- diagnóstico grosseiro de obstrução;
- compensação de densidade do ar.

Limite importante: MAP automotivo comum mede dezenas de kPa. A perda de carga do duto pode ser apenas dezenas ou centenas de Pa. Portanto, MAP não substitui sensor diferencial de baixa pressão.

### 5.6 Knock — impacto no cartucho

Se a placa rusEFI/Speeduino escolhida tiver entrada knock condicionada:

```text
sensor knock sinal ── entrada knock da ECU
sensor knock massa/blindagem ── massa indicada no manual
```

Usar par trançado blindado, curto e longe do motor.

Se a ECU não tiver condicionamento knock:

```text
knock → proteção/limitação → amplificador de carga ou tensão
      → filtro passa-banda → retificador/envelope
      → ADC do ESP32 ou entrada analógica livre
```

Não ligar piezo direto em GPIO esperando FFT boa. O sensor de detonação é otimizado para impactos e faixas de kHz; ele é canal de envelope/impacto, enquanto celular e microfone fazem a análise espectral principal.

Taxas práticas:

- envelope knock: amostrar 500–1.000 Hz no ESP32 e extrair pico/RMS por janela;
- forma de onda até 5 kHz: amostragem prática de pelo menos 25 ksample/s;
- forma de onda até 10 kHz: pelo menos 50 ksample/s e filtro antialiasing.

O ADC comum do ESP32 pode servir ao envelope. Para forma de onda séria, usar ADC externo ou deixar essa tarefa ao celular/instrumento dedicado.

### 5.7 Interruptor de pressão de óleo e entradas digitais

Interruptor automotivo pode virar estado discreto:

- lubrificação simulada presente/ausente;
- tampa do cartucho fechada;
- presença de cassete no duto;
- nível de reservatório, se existir.

Ligação conforme entrada digital da ECU: geralmente contato para massa com pull-up interno. Confirmar se a entrada aceita 12 V, massa ou apenas nível lógico.

Guarda e E-stop não devem depender dessa entrada. Eles pertencem à cadeia física de segurança; a ECU/ESP32 apenas lê um contato auxiliar para mostrar estado no telão.

## 6. Saídas da ECU

| Saída lógica | Uso na bancada | Cuidado |
|---|---|---|
| Fan relay | habilitar relé da ventoinha ou sinalizar demanda de resfriamento | PWM fino da ventoinha fica no ESP32 |
| Fuel pump relay | relé auxiliar de habilitação | não usar como parada de segurança única |
| Warning lamp | lâmpada automotiva de alerta | corrente e polaridade da saída |
| Tach output | RPM para ESP32 ou painel | condicionar nível antes do GPIO |
| PWM idle/boost | servo, solenoide ou damper, se compatível | frequência, corrente e flyback |
| Programmable output | LED, buzzer, relé de estado | estado seguro na partida |

Saídas de ECU frequentemente são **low-side**: a carga recebe 12 V de um lado e a ECU fecha o caminho para massa. Confirmar no manual antes de ligar.

Relés:

- bobina alimentada por ramal fundido;
- diodo de roda livre ou supressor conforme relé/driver;
- contatos dimensionados para a carga;
- contatos do motor separados dos contatos de sinal;
- nenhum relé comum de placa de prototipagem como único elemento de segurança do motor.

## 7. ESP32: escolha e pinos de referência

### Variante

Preferir **ESP32 original** se o controle de videogame usar Bluetooth Classic/BR/EDR. ESP32-S3, C3, C5, C6 e H2 não oferecem Bluetooth Classic; eles ficam limitados a controles BLE compatíveis.

### Alocação lógica inicial para ESP32 original

Pinos abaixo são ponto de partida para DevKit comum. Confirmar placa exata, pinos expostos e conflitos com USB, flash e strapping.

| GPIO | Função | Observação |
|---:|---|---|
| 21 | CAN TX | para transceptor SN65HVD230 |
| 22 | CAN RX | do transceptor |
| 25 | PWM ventoinha | via buffer open-drain/MOSFET |
| 27 | tacômetro ventoinha | entrada com pull-up para 3,3 V |
| 32 | HX711 DT | célula de carga |
| 33 | HX711 SCK | célula de carga |
| 34 | pressão diferencial | ADC1, entrada somente |
| 35 | corrente isolada | ADC1, entrada somente |
| 36 | posição auxiliar/alavanca | ADC1, entrada somente |
| 39 | envelope knock | ADC1, entrada somente |
| 16 | UART RX auxiliar | servidor/ECU reserva |
| 17 | UART TX auxiliar | servidor/ECU reserva |
| 18 | SPI SCK | cartão/display opcional |
| 19 | SPI MISO | cartão/display opcional |
| 23 | SPI MOSI | cartão/display opcional |
| 13 | servo do damper | PWM, alimentação do servo separada |
| 14 | driver de relé/LED | nunca relé direto no GPIO |
| 26 | buzzer/status | via transistor se necessário |

Evitar para funções críticas os pinos de strapping e boot da placa, especialmente GPIO0, 2, 5, 12 e 15, salvo projeto consciente. Para entradas analógicas com Wi-Fi ativo, preferir ADC1.

### Níveis

- GPIO do ESP32 é 3,3 V e não deve receber 5 V.
- Sinal analógico de 0,5–4,5 V precisa de divisor ou buffer antes do ADC.
- Divisor de 20 kΩ em cima e 30 kΩ embaixo transforma 5 V em 3,0 V e consome aproximadamente 100 µA.
- Divisor não é isolação. Para corrente do motor e sinais de rede elétrica, usar sensor isolado.

## 8. Comunicação ECU ↔ ESP32

### Preferência: CAN

```text
ECU CAN_H ─────────────── CAN_H
ECU CAN_L ─────────────── CAN_L
ESP32 GPIO21 ── TXD SN65HVD230
ESP32 GPIO22 ── RXD SN65HVD230
SN65HVD230 ──── 3,3 V e massa
```

Regras:

- par trançado CAN_H/CAN_L;
- mesma velocidade em todos os nós, por exemplo 500 kbit/s;
- terminação de 120 Ω em cada extremidade física do barramento;
- não colocar terminador em todo nó;
- transceptor de 3,3 V para o ESP32, como SN65HVD230;
- massa comum de referência entre nós, sem usar blindagem como retorno de potência.

Se ECU e ESP32 forem as duas extremidades, cada lado tem um terminador de 120 Ω. Se a placa já tiver terminador interno, não duplicar.

### Mensagens sugeridas

| ID sugerido | Conteúdo | Taxa |
|---|---|---:|
| 0x100 | RPM, fase/estado CKP, tensão 12 V | 50 Hz |
| 0x101 | temperatura cartucho, IAT, MAP | 10 Hz |
| 0x102 | TPS damper, entradas digitais, falhas | 20 Hz |
| 0x103 | knock envelope/contagem, estado ECU | 20–50 Hz |
| 0x180 | comando ESP32: modo, ventoinha, damper, lâmpada | 10 Hz ou por evento |
| 0x181 | heartbeat ESP32 e estado do playbook | 5 Hz |

Cada mensagem deve carregar contador ou timestamp quando a perda de pacote importar. Heartbeat ausente deve levar saídas não críticas a estado seguro e mostrar falha no telão.

### Alternativa: UART

Se a ECU não tiver CAN acessível:

- usar serial da ECU somente se o protocolo e os níveis forem documentados;
- converter nível se necessário;
- não ligar TX de 5 V direto em RX do ESP32;
- manter CAN como caminho preferido para ambiente com motor e ventoinha.

## 9. Ventoinha Antminer

### Identificação antes de ligar

Registrar:

- modelo;
- tensão e corrente da etiqueta;
- número de fios;
- cores e conector;
- sentido do fluxo;
- existência de PWM e tacômetro;
- lógica PWM normal ou invertida;
- pulsos do tacômetro por volta.

Não confiar só na cor do fio.

### Ligação de quatro fios

```text
Fonte 12 V fundida ─────── alimentação ventoinha
Massa de potência ──────── massa ventoinha
ESP32 GPIO27 ───────────── tacômetro, com pull-up para 3,3 V
ESP32 GPIO25 ── buffer ─── PWM da ventoinha
```

Práticas:

- alimentação da ventoinha permanece em 12 V; PWM vai no fio de controle;
- frequência inicial de 25 kHz para ventoinha de quatro fios padrão, confirmando comportamento da peça;
- tacômetro comum é coletor aberto e precisa de pull-up para 3,3 V no lado do ESP32;
- muitos tacômetros geram dois pulsos por volta, mas confirmar;
- usar buffer open-drain ou MOSFET pequeno entre GPIO e PWM, porque a ventoinha pode puxar a linha para perto de 5 V;
- testar lógica invertida em rotação baixa e com grade instalada;
- se PWM desconectado fizer a ventoinha disparar, prever estado seguro por hardware ou relé de habilitação.

A 6.000 rpm com dois pulsos por volta, o tacômetro gera aproximadamente 200 Hz. O ESP32 lê isso facilmente por interrupção ou contador de pulsos.

## 10. Célula de carga da alavanca

A carga radial deve ser medida, não apenas estimada pela mola.

### Ligação HX711

```text
Célula E+ ── HX711 E+
Célula E− ── HX711 E−
Célula A+ ── HX711 A+
Célula A− ── HX711 A−
HX711 VCC ── 3,3 V
HX711 GND ── massa ESP32
HX711 DT ─── GPIO32
HX711 SCK ── GPIO33
```

Cores da célula variam. Confirmar pela folha da peça.

### Calibração

1. Aquecer o conjunto por alguns minutos.
2. Liberar a carga e registrar zero.
3. Aplicar massas conhecidas ou força de referência.
4. Ajustar fator de escala.
5. Verificar subida e descida para revelar histerese e atrito das guias.
6. Repetir depois de trocar cartucho ou ajustar a alavanca.

A célula pode ficar em série com a mola ou medir reação no pivô. O importante é calibrar a força final no cartucho, incluindo atrito e geometria.

## 11. Pressão diferencial do duto

Usar transmissor de baixa pressão, por exemplo faixa de **0–500 Pa**, saída 0,5–4,5 V, 0–5 V, 0–10 V ou 4–20 mA conforme modelo.

Ligação preferida para ESP32:

```text
Tomada antes do obstáculo ── porta alta
Tomada depois do obstáculo ─ porta baixa
Saída analógica ── divisor/condicionador ── GPIO34
```

Se a saída for 0,5–4,5 V e o divisor for 0,6:

| ΔP | Saída do sensor | Entrada ESP32 |
|---:|---:|---:|
| 0 Pa | 0,5 V | 0,30 V |
| 100 Pa | 1,3 V | 0,78 V |
| 250 Pa | 2,5 V | 1,50 V |
| 500 Pa | 4,5 V | 2,70 V |

Calibrar zero com as duas portas equalizadas e conferir com manômetro em U. Mangueiras devem ser curtas, sem dobra e sem água acumulada.

## 12. Corrente do motor

A corrente é um canal de diagnóstico, mas não deve virar risco elétrico.

Opções:

- transformador de corrente split-core com saída em tensão;
- sensor Hall isolado apropriado;
- medidor de energia isolado com saída digital;
- leitura do controlador original do motor, se documentada.

Regras:

- nenhum fio da rede elétrica direto no ESP32 ou ECU;
- instalação do sensor de corrente por pessoa qualificada;
- saída analógica condicionada para 0–3,3 V;
- calibrar contra alicate amperímetro ou carga conhecida;
- registrar corrente junto com rotação e carga, porque corrente sozinha não diagnostica rolamento.

## 13. Damper, servo e TPS

Arquitetura:

```text
ESP32 GPIO13 ── sinal PWM do servo
Fonte 5–6 V separada ── alimentação do servo
Massa comum de sinal ── servo/ESP32
TPS no eixo do damper ── ECU
```

O servo não deve ser alimentado pelo pino 5 V do ESP32 nem pela referência de sensores da ECU. Usar BEC/fonte separada com corrente suficiente e capacitor local.

Se o damper for pesado ou tiver atrito, usar motor com caixa de redução e fim de curso, ou atuador automotivo apropriado. O TPS fecha a malha de posição e revela travamento.

## 14. Controle de videogame

- ESP32 original para Bluetooth Classic.
- Biblioteca tipo Bluepad32.
- Pareamento com lista de permissão quando possível.
- Perda de conexão por alguns segundos coloca comandos manuais em estado neutro.
- Botões comandam apenas funções não críticas: ventoinha, damper, troca de tela, marcação de evento e solicitação de ajuste.
- Controle não é E-stop, não substitui botão físico e não deve religar motor após falha.

Mapeamento sugerido:

| Controle | Função |
|---|---|
| Analógico esquerdo | damper |
| Gatilhos | velocidade da ventoinha |
| Botão A | marcar evento/palma |
| Botão B | congelar espectro no telão |
| Botão X | alternar saudável/defeito no gêmeo virtual |
| Botão Y | solicitar recomendação do playbook |
| Start | armar demonstração, sem energizar motor sozinho |

## 15. Celular, Phyphox e sincronização

O celular entra na rede local isolada. O Phyphox pode expor interface web e exportar dados; a forma exata de acesso deve ser testada no aparelho usado.

Fluxo de dados:

1. ESP32 registra eventos da bancada com timestamp.
2. Celular registra acelerômetro e microfone.
3. Palma inicial cria impulso acústico comum.
4. LED de sincronização pisca no mesmo evento.
5. Arquivos CSV são alinhados pela palma e pelo timestamp.
6. Palmas finais geram contagem, energia e espectro do aplauso.

Não tentar sincronizar FFT do celular e CAN apenas pelo relógio de parede sem evento comum. A palma resolve isso de forma simples e demonstrativa.

## 16. Controladora Antminer e roteador

A controladora Antminer só entra depois de identificar:

- modelo e revisão;
- tensão e conector de alimentação;
- sistema operacional;
- portas Ethernet/USB/serial;
- forma segura de desligar;
- consumo e aquecimento;
- possibilidade de rodar servidor ou apenas firmware original.

Se ela não cooperar, notebook, mini-PC ou o próprio ESP32 hospeda a interface. O projeto não pode depender de uma placa mineradora misteriosa para funcionar.

Rede:

- roteador dedicado e isolado;
- SSID próprio da bancada;
- IPs fixos ou reserva DHCP;
- Ethernet para servidor/telão quando possível;
- Wi-Fi para celular e ESP32;
- sem encaminhamento de porta para internet;
- senha forte e firmware atualizado.

## 17. Chicote e conectores

### Organização

Separar o chicote em quatro feixes:

1. **Sensores ECU:** CKP, ECT, IAT, TPS, MAP, knock.
2. **Potência 12 V:** ventoinha, relés, lâmpadas, roteador.
3. **Dados:** CAN, Ethernet, USB, serial.
4. **Motor:** alimentação e controlador, fisicamente afastados dos sinais.

Cada fio deve ter etiqueta nas duas extremidades com função, origem e destino. Cor sozinha não é documentação.

### Conectores

- Conectores automotivos selados para sensores reaproveitados.
- Conector travado para ventoinha.
- Bornes ou conectores de potência adequados à corrente.
- Evitar jumper Dupont solto em circuito sujeito a vibração.
- Usar prensa-cabos, grommets e alívio de tração.
- Deixar laço de serviço para trocar cartucho e sensores.

## 18. Ordem segura de energização e testes

### Fase 0 — sem energia

1. Conferir pinagem da ECU, ESP32, sensores e ventoinha.
2. Medir continuidade e ausência de curto entre 12 V, 5 V, 3,3 V e massa.
3. Confirmar fusíveis e bitolas.
4. Confirmar polaridade de relés, diodos e transceptor CAN.
5. Girar eixo manualmente e verificar folgas de sensores.

### Fase 1 — fonte de bancada com limite de corrente

1. Energizar só ECU com limite baixo.
2. Medir 5 V de referência e massa de sensor.
3. Simular ECT/IAT com resistores conhecidos.
4. Simular TPS com potenciômetro.
5. Testar MAP com pressão ambiente e vácuo controlado.
6. Girar roda dentada manualmente e verificar CKP.

### Fase 2 — ESP32 e CAN

1. Energizar ESP32 por fonte própria.
2. Testar transceptor CAN e terminação.
3. Receber RPM, temperaturas, TPS e MAP.
4. Testar heartbeat e perda de comunicação.
5. Confirmar que nenhum GPIO recebe mais de 3,3 V.

### Fase 3 — atuadores sem motor principal

1. Testar relés e lâmpadas.
2. Testar ventoinha com grade, corrente medida e PWM baixo.
3. Confirmar tacômetro e lógica PWM.
4. Testar servo/damper e TPS.
5. Testar célula de carga e pressão diferencial.

### Fase 4 — motor principal

1. Guarda fechada e intertravamento testado.
2. Rolamento saudável e carga baixa.
3. Partida em rotação mínima.
4. Subir em degraus, observando corrente, temperatura, vibração e ruído.
5. Testar E-stop e abertura da guarda conforme procedimento do laboratório.
6. Só depois introduzir defeitos.

## 19. Calibrações mínimas

| Canal | Calibração |
|---|---|
| CKP | número de dentes, folga, RPM contra tacômetro óptico |
| ECT/IAT | curva do sensor, ambiente e banho morno com termômetro |
| TPS | fechado, aberto, repetibilidade e falha fora de faixa |
| MAP | pressão ambiente e ponto de vácuo/pressão conhecido |
| Knock | linha de base saudável, ganho e limiar por rotação/carga |
| Célula de carga | zero, massas conhecidas, subida/descida |
| Pressão diferencial | zero equalizado e manômetro em U |
| Ventoinha | PWM × RPM, pulsos por volta, lógica invertida ou não |
| Corrente | zero, carga conhecida e alicate de referência |
| Celular | posição fixa, orientação, taxa de amostragem e palma de sincronização |

Guardar coeficientes, data, instrumento de referência e responsável por cada calibração.

## 20. Falhas prováveis e diagnóstico

| Sintoma | Causa provável | Verificação |
|---|---|---|
| TPS, MAP e Hall mortos juntos | referência de 5 V em curto ou sobrecarregada | medir 5 V e desconectar sensores um a um |
| Temperatura impossível | curva errada, fio aberto ou massa de sensor ruim | resistência do NTC e tensão no conector |
| RPM some em baixa rotação | Hall sem pull-up, folga grande ou VR sem condicionador | osciloscópio no sinal CKP |
| RPM salta com ventoinha | ruído de potência ou massa compartilhada | separar cabos, revisar estrela de massa e blindagem |
| CAN intermitente | terminação errada, velocidade diferente ou CAN_H/CAN_L invertidos | medir resistência do barramento desligado e conferir pinagem |
| ESP32 reinicia ao ligar ventoinha | queda de 12 V/5 V ou retorno de corrente pela massa errada | medir alimentação no ESP32 durante partida |
| Tacômetro da ventoinha zerado | falta pull-up ou pulsos/volta errados | medir sinal com pull-up para 3,3 V |
| Ventoinha dispara sem comando | PWM desconectado, lógica invertida ou buffer errado | testar duty e estado seguro |
| Carga oscila | atrito das guias, célula mal montada ou cabo puxando | calibrar subida/descida e liberar cabos |
| ΔP não volta a zero | mangueira dobrada, água na linha ou zero deslocado | equalizar portas e conferir manômetro |
| Knock satura | ganho alto, torque de montagem ou vibração do motor | reduzir ganho e comparar com cartucho saudável |
| Controle Bluetooth cai | ESP32 sem Bluetooth Classic ou interferência | confirmar variante e protocolo do controle |

## 21. Lista eletrônica de materiais

| Item | Especificação | Qtd. |
|---|---|---:|
| ECU aberta | Speeduino/rusEFI com CKP, analógicas, relés e CAN documentados | 1 |
| ESP32 | original, para Bluetooth Classic e CAN TWAI | 1 |
| Transceptor CAN | SN65HVD230 ou equivalente 3,3 V | 1 |
| Fonte 12 V | regulada, corrente conforme orçamento, proteção | 1 |
| Conversor buck | 12 V para 5 V/3,3 V do ESP32, conforme placa | 1 |
| Caixa de fusíveis | ramais individuais identificados | 1 |
| Relés automotivos | bobina 12 V, contatos adequados | 3–5 |
| Sensor CKP Hall | alimentação e saída documentadas | 1 |
| Roda dentada | 12 dentes com referência | 1 |
| ECT | NTC automotivo com curva conhecida | 1 |
| IAT | NTC automotivo | 1 |
| TPS | potenciométrico ou Hall, 5 V | 1–2 |
| MAP | automotivo, faixa conhecida | 1 |
| Sensor knock | automotivo, com conector | 1 |
| Condicionador knock | entrada da ECU ou placa amplificador/envelope | 1 |
| Célula de carga | faixa compatível com 0–300 N no ponto medido | 1 |
| HX711 | módulo para célula de carga | 1 |
| Sensor ΔP | 0–500 Pa ou faixa próxima | 1 |
| Sensor de corrente | isolado, saída compatível | 1 |
| Servo/atuador damper | torque e alimentação adequados | 1 |
| Roteador | rede local isolada | 1 |
| Cabos blindados | CKP e knock | conforme |
| Conectores automotivos | selados, com terminais corretos | 1 jogo |
| E-stop e intertravamento | conforme análise de risco do laboratório | 1 conjunto |

## 22. O que falta identificar para fechar pinagem física

Antes de montar o chicote definitivo, registrar fotos e etiquetas de:

1. placa ECU pretendida e revisão;
2. ESP32 exato;
3. controle de videogame;
4. ventoinha Antminer;
5. controladora Antminer;
6. motor de máquina de lavar e controlador;
7. sensores automotivos disponíveis;
8. roteador e sua fonte.

Com esses modelos, o próximo documento deve ser a tabela pino a pino: conector, pino, fio, cor, bitola, origem, destino, tensão esperada e teste de aceitação.
