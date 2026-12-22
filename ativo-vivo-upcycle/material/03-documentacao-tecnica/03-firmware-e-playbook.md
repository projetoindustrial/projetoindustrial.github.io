# Ativo Vivo Upcycle — desenho do firmware e do playbook

> **Atualização (2026-12-22):** o módulo de palma/aplauso (banca como fonte de sinal) foi removido do escopo por decisão do autor; os trechos sobre ele neste documento são históricos.

**Status:** arquitetura de firmware e lógica de decisão de referência.  
**Data:** 2026-12-19  
**Escopo:** ECU aberta, ESP32 original, celular/Phyphox, servidor/telão, controle de videogame e playbook de diagnóstico/ajuste.

> O firmware não deve fingir que é uma IA mágica. Ele mede, compara com linha de base, mostra evidências, declara confiança, recomenda uma ação e registra se a ação funcionou.

## 1. Princípios de desenho

1. **Segurança física fora do software.** E-stop, guarda intertravada e contator não dependem de ESP32, ECU, Bluetooth ou Wi-Fi.
2. **ECU mede o mundo automotivo.** CKP, ECT, IAT, TPS, MAP, knock e relés.
3. **ESP32 integra a bancada.** Ventoinha, célula de carga, pressão diferencial, corrente, damper, controle, rede, registro e playbook.
4. **Celular mede vibração e som.** Phyphox faz acelerômetro, microfone e FFT; o resultado entra como evidência, não como verdade absoluta.
5. **Servidor/telão explica.** Histórico, calculadoras, espectro, fluxograma vivo e comparação saudável × defeito.
6. **Toda leitura tem qualidade.** Valor sem timestamp, validade e estado de calibração não entra no diagnóstico.
7. **Falha de rede não para a medição local.** Sem servidor, ESP32 continua registrando e mostrando estado básico.
8. **Falha de sensor não vira diagnóstico de rolamento.** O playbook primeiro separa defeito do ativo e defeito da instrumentação.

## 2. Plataforma recomendada

### ESP32

- **ESP32 original**, para Bluetooth Classic do controle e CAN TWAI.
- Arduino-ESP32 com Bluepad32 para o primeiro protótipo, usando tarefas FreeRTOS.
- Alternativa posterior: ESP-IDF com Arduino como componente, mantendo os mesmos módulos.
- Versões de core, bibliotecas e firmware registradas em cada ensaio.

Bluepad32 usa callbacks de conexão/desconexão e atualização periódica do estado do controle. O firmware deve tratar desconexão como evento normal: comandos manuais voltam a neutro e nenhuma função crítica depende do controle.

### ECU

Configuração lógica:

- trigger CKP 12-1 ou 12 dentes com referência;
- ECT como temperatura do cartucho;
- IAT como temperatura do ar;
- TPS como posição do damper;
- MAP como pressão absoluta/barométrica;
- knock se a placa tiver entrada condicionada;
- saídas para lâmpada, relé auxiliar e habilitação não crítica;
- transmissão CAN dos valores calibrados;
- limites de rotação e temperatura como camada adicional, nunca como única proteção.

Se for rusEFI e houver Lua, a ECU pode executar regras simples de limite e estado. O playbook completo fica no ESP32/servidor para poder evoluir sem regravar a ECU a cada ajuste de diagnóstico.

## 3. Arquitetura de módulos do ESP32

```text
firmware/
  board_config.h          pinos, limites e variantes de hardware
  main.cpp                partida e criação das tarefas
  safety_monitor.*        permissivos, trips de software e estado seguro
  state_machine.*         modos e transições da bancada
  can_ecu.*               recepção/transmissão CAN e heartbeat
  sensors_local.*         ADC, HX711, pressão, corrente e knock envelope
  fan_control.*           PWM, tacômetro e PI de rotação da ventoinha
  damper_control.*        servo/atuador, TPS e detecção de travamento
  gamepad_input.*         Bluepad32, mapeamento e timeout
  feature_engine.*        RMS, pico, crista, tendências e normalização
  playbook.*              hipóteses, evidências, confiança e ações
  telemetry.*             MQTT/WebSocket/HTTP local
  logger.*                CSV/JSONL, eventos e metadados
  calibration.*           assistente, coeficientes e NVS
  config_store.*          configuração versionada com CRC
  ota_guard.*             atualização somente em estado seguro
```

Cada módulo expõe estruturas pequenas e testáveis. Nenhum módulo de rede escreve direto em saída física; comandos passam pela máquina de estados e pelo monitor de segurança.

## 4. Tarefas, períodos e prioridades

| Tarefa | Núcleo sugerido | Período/evento | Prioridade relativa | Responsabilidade |
|---|---:|---:|---:|---|
| Bluetooth/Bluepad32 | 0 | evento | sistema | controle de videogame |
| Wi-Fi/MQTT | 0 | evento | sistema | rede local |
| `safety_monitor` | 1 | 10 ms | alta | permissivos, trips de software, heartbeat |
| `can_rx` | 1 | evento | alta | decodificar ECU e marcar qualidade |
| `actuator_task` | 1 | 20 ms | média-alta | ventoinha, damper, lâmpadas e relés não críticos |
| `sensor_task` | 1 | 10–20 ms | média | ADC local, filtros e qualidade |
| `hx711_task` | 1 | evento | média | célula de carga sem bloquear o restante |
| `gamepad_task` | 1 | 20 ms | média | traduzir controle em intenções |
| `feature_engine` | 1 | 100 ms | média | janelas, tendências e normalização |
| `playbook_task` | 1 | 200 ms | média-baixa | hipóteses, alarmes e recomendações |
| `telemetry_task` | 0/1 | 100 ms | baixa | MQTT/WebSocket para telão |
| `logger_task` | 1 | fila | baixa | gravar sem travar aquisição |
| `housekeeping` | 1 | 1 s | baixa | watchdog, memória, NVS e saúde |

Regras:

- interrupção só registra timestamp, contador ou acorda tarefa;
- nenhuma tarefa espera rede segurando mutex de sensor;
- filas têm tamanho finito e contador de descarte;
- toda tarefa periódica alimenta watchdog apenas depois de concluir seu ciclo;
- se logger atrasar, telemetria pode descartar quadro; aquisição e segurança não esperam disco.

O HX711 pode operar a 10 ou 80 amostras/s conforme o pino RATE. Para a alavanca, 80 SPS com mediana e publicação a 10 Hz dá resposta boa; 10 SPS também serve se o módulo já estiver configurado assim, desde que o playbook saiba a taxa real.

## 5. Modelo de dados

Toda grandeza importante carrega valor, unidade, tempo e qualidade:

```cpp
struct Sample {
  uint32_t t_ms;
  float value;
  uint8_t quality;      // OK, STALE, INVALID, UNCALIBRATED, SIMULATED
  uint8_t source;       // ECU, ESP32, PHONE, SERVER, MANUAL
};
```

Estado consolidado da bancada:

```cpp
struct BenchState {
  uint32_t t_ms;
  BenchMode mode;
  BenchPhase phase;
  float shaft_rpm;
  float load_n;
  float bearing_temp_c;
  float air_temp_c;
  float map_kpa;
  float diff_pressure_pa;
  float motor_current_a;
  float fan_rpm;
  float fan_pwm_pct;
  float damper_pct;
  float knock_rms;
  float knock_peak;
  uint32_t fault_bits;
  uint32_t quality_bits;
};
```

Qualidade mínima:

- `OK`: dentro da faixa e atualizado;
- `STALE`: sem atualização além do prazo;
- `INVALID`: fora de faixa, curto, aberto ou impossível;
- `UNCALIBRATED`: leitura existe, mas coeficiente não foi confirmado;
- `SIMULATED`: valor de demonstração, nunca misturado ao ensaio real sem marca.

## 6. Máquina de estados

```text
BOOT
  ↓
SELF_TEST ──falha──▶ FAULT_LATCHED
  ↓ ok
SAFE_IDLE
  ├─▶ CALIBRATION
  ├─▶ READY ─▶ ARMED ─▶ RUNNING ─▶ COOLDOWN ─▶ COMPLETE
  │                         │
  │                         ├─▶ PAUSED
  │                         └─▶ DEGRADED
  └─▶ MAINTENANCE

Qualquer estado ──E-stop/guarda──▶ SAFETY_STOP_LATCHED
```

### Estados

| Estado | Significado | Saídas permitidas |
|---|---|---|
| `BOOT` | partida e leitura de configuração | tudo desligado |
| `SELF_TEST` | CAN, sensores, memória, relés e relógio | apenas testes não perigosos |
| `SAFE_IDLE` | bancada parada e conhecida | ventoinha baixa, damper, rede |
| `CALIBRATION` | ajuste de sensores | atuadores limitados, motor principal bloqueado por procedimento |
| `READY` | permissivos satisfeitos | aguardando comando |
| `ARMED` | operador confirmou ensaio | pronto para partida pelo procedimento físico |
| `RUNNING` | eixo girando ou fluxo em ensaio | controle e aquisição completos |
| `PAUSED` | pausa controlada | manter registro, reduzir atuadores |
| `DEGRADED` | sensor/rede falhou, mas bancada pode parar com segurança | limitar e avisar |
| `COOLDOWN` | parada e estabilização térmica | ventoinha de resfriamento se apropriado |
| `COMPLETE` | ensaio encerrado e arquivo fechado | exportar dados |
| `FAULT_LATCHED` | falha que exige reconhecimento | saídas não críticas em estado seguro |
| `SAFETY_STOP_LATCHED` | E-stop ou guarda atuou | religamento só pelo procedimento físico |

### Modos de operação

- `MANUAL`: operador comanda ventoinha e damper; playbook apenas observa.
- `GUIDED_DEMO`: roteiro passo a passo para apresentação.
- `BASELINE`: captura linha de base com cartucho saudável confirmado.
- `BLIND_TEST`: identidade do cartucho oculta até a previsão ser travada.
- `AIRFLOW`: foco em ventoinha, damper, ΔP e obstáculos.
- `MAINTENANCE`: calibração, testes de saída e diagnóstico de sensores.

## 7. Permissivos e trips de software

### Permissivos para armar

- guarda fechada indicada por contato auxiliar;
- E-stop liberado indicado por contato auxiliar;
- ECU respondendo por CAN;
- CKP plausível;
- carga abaixo do limite;
- temperatura do cartucho abaixo do limite;
- nenhum sensor crítico inválido;
- configuração e calibração carregadas;
- arquivo de ensaio aberto ou registro local disponível.

Controle de videogame, celular e servidor são opcionais. A bancada não pode ficar refém deles.

### Trips de software

Valores iniciais para bancada didática, a ajustar após comissionamento:

| Condição | Ação do firmware |
|---|---|
| rotação acima de 1.950 rpm por mais de 200 ms | solicitar parada, lâmpada vermelha, evento travado |
| carga acima de 260 N | alarmar, impedir aumento e solicitar alívio |
| temperatura do cartucho acima do limite configurado | reduzir ensaio e solicitar parada |
| subida térmica rápida fora da linha de base | degradar, recomendar inspeção |
| CAN da ECU ausente por mais de 500 ms em corrida | degradar e solicitar parada controlada |
| ventoinha comandada sem tacômetro | desligar comando, marcar falha de atuador |
| damper comandado sem movimento no TPS | parar servo e marcar travamento |
| knock/envelope acima do limite duro | solicitar redução de carga/rotação |
| heartbeat do ESP32 ausente na ECU/servidor | saídas não críticas em estado seguro |

Esses trips são camada adicional. A proteção real continua física.

## 8. Protocolo CAN ECU ↔ ESP32

Velocidade inicial: **500 kbit/s**. Quadros clássicos de até 8 bytes, little-endian, com contador de sequência quando couber.

| ID | Direção | Taxa | Conteúdo |
|---:|---|---:|---|
| `0x100` | ECU → ESP32 | 50 Hz | RPM, estado CKP, tensão 12 V, sequência |
| `0x101` | ECU → ESP32 | 10 Hz | temperatura cartucho, IAT, MAP |
| `0x102` | ECU → ESP32 | 20 Hz | TPS damper, entradas digitais, falhas |
| `0x103` | ECU → ESP32 | 20–50 Hz | knock envelope, contagem de impactos, estado ECU |
| `0x180` | ESP32 → ECU | 10 Hz/evento | modo, pedido de lâmpada/relé, limite solicitado |
| `0x181` | ESP32 → ECU | 5 Hz | heartbeat, fase da bancada, falha principal |
| `0x1F0` | qualquer | evento | diagnóstico, versão e calibração |

Exemplo de empacotamento `0x100`:

| Byte | Campo |
|---:|---|
| 0–1 | RPM × 1, uint16 |
| 2 | estado CKP e qualidade |
| 3 | tensão 12 V × 10 |
| 4 | sequência |
| 5 | falhas ECU |
| 6–7 | reservado/CRC de aplicação opcional |

Regras:

- valor inválido usa código sentinela documentado, não zero disfarçado;
- receptor marca `STALE` após três períodos sem quadro;
- comando repetido deve ser idempotente;
- nenhuma mensagem CAN religa motor após E-stop;
- versão do protocolo entra no arquivo do ensaio.

Com cerca de 150 quadros/s, a utilização aproximada fica abaixo de 4% de um barramento de 500 kbit/s. Há folga; o gargalo será qualidade de sinal, não largura de banda.

## 9. Aquisição local e filtros

### ADC do ESP32

Canais locais:

- pressão diferencial;
- corrente isolada;
- posição auxiliar;
- envelope knock.

Processamento:

1. amostrar bruto a 100 Hz;
2. rejeitar fora de faixa;
3. mediana curta para picos isolados;
4. filtro exponencial com constante configurável;
5. calcular média, RMS, pico e taxa de variação em janela de 1 s;
6. publicar estado a 10 Hz e eventos quando houver mudança relevante.

Não filtrar até apagar o fenômeno. Guardar bruto ou estatística suficiente para auditar o filtro.

### Célula de carga

- zero apenas com carga liberada e estado parado;
- mediana de 5 leituras;
- detecção de saturação e fio aberto;
- calibração por massas/força conhecida;
- histerese subida/descida registrada;
- alarme se carga mudar sem comando durante ensaio estável.

### Ventoinha

Controle em cascata simples:

```text
RPM desejada → feedforward PWM + PI → PWM 25 kHz → ventoinha
                     ↑                         │
                     └──── tacômetro ◀─────────┘
```

- rampa de PWM para não disparar corrente e ruído;
- anti-windup do integrador;
- timeout de tacômetro;
- configuração de lógica PWM invertida;
- pulsos por volta calibrados;
- limite de PWM por modo de operação.

### Damper

- comando de posição com rampa;
- TPS como realimentação;
- zona morta pequena para não caçar posição;
- detecção de travamento por erro persistente;
- batentes de software antes dos batentes mecânicos.

## 10. Celular, Phyphox e espectro

O celular pode entregar três níveis de dado:

1. **Resumo ao vivo:** RMS, pico, frequência dominante.
2. **Características por janela:** energia em BPFO, BPFI, BSF, FTF, 1× e 2×.
3. **Arquivo bruto:** acelerômetro e áudio exportados para análise posterior.

Para o rolamento 6305 de referência:

| Rotação | FTF | BPFO | BSF | BPFI |
|---:|---:|---:|---:|---:|
| 600 rpm | 3,7 Hz | 25,7 Hz | 17,6 Hz | 44,3 Hz |
| 900 rpm | 5,5 Hz | 38,6 Hz | 26,4 Hz | 66,4 Hz |
| 1.200 rpm | 7,4 Hz | 51,5 Hz | 35,2 Hz | 88,5 Hz |
| 1.500 rpm | 9,2 Hz | 64,4 Hz | 44,0 Hz | 110,6 Hz |
| 1.800 rpm | 11,0 Hz | 77,2 Hz | 52,8 Hz | 132,8 Hz |

Janela de FFT:

- acelerômetro a 400 Hz com 2.048 pontos: 5,12 s e resolução aproximada de 0,195 Hz;
- envelope a 500 Hz com 2.048 pontos: 4,10 s e resolução aproximada de 0,244 Hz;
- microfone a 48 kHz com 16.384 pontos: 0,34 s e resolução aproximada de 2,93 Hz.

Para defeito de rolamento, janela longa e estável vale mais que espectro bonito mudando a cada instante. O playbook deve saber rotação, carga, posição do celular e duração da janela antes de pontuar evidência.

### Sincronização

- palma inicial como impulso comum;
- LED de sincronização acionado pelo ESP32;
- evento `SYNC_CLAP` no registro;
- exportação do Phyphox alinhada ao evento;
- palmas finais contadas como demonstração, não como diagnóstico.

## 11. Linha de base

O playbook compara o presente com a bancada saudável nas mesmas condições.

### Células de linha de base

Chave de comparação:

```text
cartucho saudável + rotação + carga + posição do celular + estado do duto
```

Para cada célula, guardar:

- mediana e dispersão de temperatura;
- corrente do motor;
- knock RMS/pico;
- vibração RMS e crista;
- energia em 1×, 2×, BPFO, BPFI, BSF e FTF;
- ruído acústico por banda;
- pressão diferencial e rotação da ventoinha;
- número de repetições e data.

### Regras

- linha de base só é criada com cartucho saudável confirmado;
- nova linha de base não apaga a anterior;
- mudança de celular, suporte, sensor ou graxa exige nova versão;
- comparação fora da célula mais próxima reduz confiança;
- tendência dentro do ensaio vale tanto quanto valor absoluto.

## 12. Motor de evidências do playbook

O playbook avalia hipóteses concorrentes:

- saudável;
- defeito de pista externa;
- defeito de pista interna;
- defeito de elemento rolante/gaiola;
- desbalanceamento;
- desalinhamento ou pé manco;
- folga/montagem frouxa;
- lubrificação deficiente ou contaminação;
- obstrução do duto/filtro;
- ventoinha degradada;
- sensor ou aquisição defeituosa.

### Pontuação transparente

Cada evidência soma ou subtrai pontos. Exemplo de escala:

| Evidência | Pontos |
|---|---:|
| pico próximo de BPFO/BPFI dentro da tolerância | +3 |
| harmônicos da mesma família | +2 |
| bandas laterais coerentes | +2 |
| repetição em três janelas | +2 |
| aumento com carga na zona esperada | +1 |
| temperatura acima da linha de base | +1 |
| corrente acima da linha de base | +1 |
| pico explicado por 1×/2× | −3 para defeito de pista |
| sensor inválido ou celular fora de posição | −4 e bloqueio de conclusão |
| evidência desaparece ao repetir sem mudar nada | −2 |

Conversão didática de pontos em confiança exibida:

| Pontos líquidos | Confiança aproximada |
|---:|---:|
| 0 | 5% |
| 2 | 12% |
| 4 | 27% |
| 6 | 50% |
| 8 | 73% |
| 10 | 88% |
| 12 | 95% |

A porcentagem é apresentação da força da evidência, não probabilidade estatística calibrada, até existirem ensaios cegos suficientes para calibrá-la.

### Saída obrigatória do playbook

Toda recomendação mostra:

```text
Hipótese principal:
Confiança:
Evidências a favor:
Evidências contra:
O que falta medir:
Ação recomendada:
Risco se continuar:
Critério para considerar resolvido:
```

Isso impede o telão de virar oráculo.

## 13. Regras de diagnóstico

### Pista externa

Evidências típicas:

- energia em BPFO e harmônicos;
- impactos repetidos no envelope;
- resposta muda quando o defeito entra/sai da zona de carga;
- temperatura e corrente podem subir depois.

Ação:

1. reduzir carga e rotação;
2. confirmar repetição;
3. inspecionar cartucho;
4. substituir rolamento;
5. repetir linha de base curta.

### Pista interna

Evidências típicas:

- energia em BPFI;
- bandas laterais separadas por 1× rotação;
- modulação conforme o defeito atravessa a zona de carga.

Ação semelhante à pista externa, com atenção a montagem e interferência do anel interno.

### Elemento rolante/gaiola

Evidências típicas:

- BSF, 2×BSF ou FTF;
- modulação por frequência de gaiola;
- sinal menos estável que pista externa/interna.

Ação: repetir com janela maior, inspecionar gaiola e contaminação, não concluir por um pico isolado.

### Desbalanceamento

Evidências típicas:

- 1× dominante;
- fase estável;
- amplitude cresce fortemente com rotação;
- pouca energia nas famílias BPFO/BPFI.

Ação: verificar massa de desbalanceamento, polia, sujeira, excentricidade e aperto. Critério de resolução: queda repetível do 1× sem criar outra família dominante.

### Desalinhamento/pé manco

Evidências típicas:

- 1× e 2× relevantes;
- mudança ao calçar ou reapertar mancal;
- temperatura de apoio e corrente acima da base;
- assinatura muda com torque dos parafusos.

Ação: parar, medir, calçar, alinhar e repetir na mesma rotação/carga.

### Folga/montagem frouxa

Evidências típicas:

- harmônicos inteiros múltiplos;
- impactos irregulares;
- marcas testemunha deslocadas;
- mudança após reapertar.

Ação: parar e corrigir montagem. Não continuar “para coletar mais dados” com peça solta.

### Lubrificação/contaminação

Evidências típicas:

- ruído amplo;
- temperatura sobe;
- envelope alto sem família limpa;
- melhora ou piora após lubrificação controlada.

Ação: reduzir carga, inspecionar graxa e partículas, padronizar quantidade e repetir.

### Obstrução do duto

Evidências típicas:

- ΔP alto para a rotação da ventoinha;
- vazão estimada baixa;
- TPS do damper não explica a perda;
- filamentos mostram separação/esteira;
- coeficiente de perda aumenta em relação ao duto limpo.

Ação: abrir damper, remover obstáculo, limpar filtro/colmeia e repetir curva ventoinha × ΔP.

### Ventoinha degradada

Evidências típicas:

- PWM alto e RPM baixa;
- tacômetro instável;
- ΔP baixo mesmo com damper aberto;
- corrente ou ruído anormais, se medidos.

Ação: inspecionar alimentação, conector, grade, sujeira e rolamento da ventoinha.

### Sensor defeituoso

Evidências típicas:

- valor travado, saltando ou fora de faixa;
- desacordo entre canais redundantes;
- mudança ao mexer no cabo;
- referência de 5 V anormal;
- CAN com perdas ou sequência quebrada.

Ação: diagnóstico do ativo fica suspenso até a instrumentação voltar a ser confiável.

## 14. Alarmes sem enchente

Cada alarme tem:

- condição;
- prioridade;
- atraso para entrar;
- histerese/deadband para sair;
- ação esperada;
- supressão por estado;
- reconhecimento do operador;
- expiração de shelving.

Exemplos:

| Alarme | Entrada | Saída | Prioridade |
|---|---|---|---|
| Temperatura alta | acima do limite por 10 s | 3 °C abaixo do limite | alta |
| Carga alta | acima de 240 N por 1 s | abaixo de 225 N | alta |
| CAN ECU perdida | 500 ms sem quadro | 2 s de quadros válidos | alta em corrida |
| ΔP alto | acima da curva esperada por 5 s | 10% abaixo | média |
| Knock alto | envelope acima do limiar por 3 janelas | 2 janelas normais | média |
| Controle desconectado | evento Bluepad32 | reconexão | baixa |
| Servidor ausente | 5 s sem heartbeat | reconexão | baixa |

Deadband e atraso evitam alarme piscando. Atraso não pode ser maior que o tempo disponível para agir; trip duro continua rápido.

## 15. Playbook de apresentação guiada

### Ato 1 — sincronizar

1. Mostrar bancada parada e sensores vivos.
2. Palma inicial.
3. LED de sincronização.
4. Telão confirma relógios e qualidade dos canais.

### Ato 2 — saudável

1. Cartucho saudável.
2. Subir rotação em degraus.
3. Aplicar carga conhecida.
4. Mostrar BPFO/BPFI previstos sem pico dominante.
5. Congelar linha de base.

### Ato 3 — defeito cego

1. Trocar cartucho com bancada parada e carga liberada.
2. Repetir mesma rotação e carga.
3. Playbook pontua hipóteses sem revelar identidade.
4. Operador trava previsão.
5. Revelar cartucho e comparar.

### Ato 4 — ajuste

1. Aplicar ação recomendada: reduzir carga, alinhar, lubrificar ou substituir.
2. Repetir condição.
3. Mostrar antes/depois.
4. Declarar resolvido, parcialmente resolvido ou não resolvido.

### Ato 5 — fluxo de ar

1. Ventoinha baixa, filamentos ordenados.
2. Aumentar PWM e mostrar transição/turbulência.
3. Inserir obstáculo ou fechar damper.
4. Mostrar ΔP, Reynolds e coeficiente de perda.
5. Playbook distingue obstrução de ventoinha fraca.

### Ato 6 — aplauso

1. Palmas finais.
2. Contagem, energia e espectro.
3. Fechar arquivo do ensaio.
4. Mostrar resumo: hipótese, evidência, ação e resultado.

## 16. Calculadoras ao vivo

### Rolamento

```text
fr = RPM / 60
FTF = 0,3678 × fr
BPFO = 2,5747 × fr
BSF (giro da esfera) = 1,758 × fr (NTN-SNR, 7 esferas; ver `geometria-6305.json`)
BPFI = 4,4253 × fr
```

Fatores são do 6305 de referência e devem ser trocados se o rolamento real for outro.

### Ar

Para duto de 150 × 150 mm:

```text
A = 0,0225 m²
Q = V × A
Dh = 0,15 m
Re_duto = V × Dh / ν
Re_célula = V × 0,006 / ν
Pv = 0,5 × ρ × V²
K = ΔP / Pv
```

Exemplos:

| Velocidade | Vazão | Pressão dinâmica | Re duto | Re célula 6 mm |
|---:|---:|---:|---:|---:|
| 0,5 m/s | 40 m³/h | 0,15 Pa | 4.808 | 192 |
| 1,0 m/s | 81 m³/h | 0,59 Pa | 9.615 | 385 |
| 2,0 m/s | 162 m³/h | 2,36 Pa | 19.231 | 769 |
| 3,0 m/s | 243 m³/h | 5,31 Pa | 28.846 | 1.154 |
| 5,0 m/s | 405 m³/h | 14,75 Pa | 48.077 | 1.923 |
| 8,0 m/s | 648 m³/h | 37,76 Pa | 76.923 | 3.077 |

Velocidade pode vir de anemômetro, tubo de Pitot ou curva calibrada ventoinha/damper/ΔP. Sem medição independente, o telão deve chamar o valor de **estimativa**, não vazão medida.

## 17. Rede, telemetria e telão

### MQTT local

Tópicos sugeridos:

```text
upcycle/bench/state
upcycle/bench/telemetry
upcycle/bench/features
upcycle/bench/playbook
upcycle/bench/alarm
upcycle/bench/event
upcycle/bench/cmd
upcycle/bench/status
```

Regras:

- telemetria frequente em QoS 0;
- eventos e alarmes em QoS 1 com identificador único;
- estado retido apenas para status e última configuração;
- Last Will marca ESP32 offline;
- comando exige origem, sequência e prazo de validade;
- comando velho repetido pelo broker não executa de novo.

### WebSocket/HTTP

- WebSocket para telão ao vivo;
- HTTP local para configuração e download de arquivos;
- autenticação simples na rede isolada;
- nenhuma porta aberta para internet;
- interface mostra qualidade e idade de cada dado.

## 18. Registro de ensaio

### Metadados

```json
{
  "run_id": "2026-12-19_001",
  "firmware": "esp32-upcycle 0.1.0",
  "ecu": "modelo/revisao/firmware",
  "protocol_can": 1,
  "cartridge_code": "cego-03",
  "bearing": "6305 fabricante/modelo",
  "calibration_version": 4,
  "baseline_version": 2,
  "operator": "nome",
  "notes": "condicao do ensaio"
}
```

### Série temporal

CSV a 10 Hz para estado consolidado. Aproximadamente 8 MB por hora se cada linha tiver cerca de 220 bytes. Eventos e características espectrais vão em JSONL separado.

Colunas mínimas:

```text
t_ms,mode,phase,rpm,load_n,bearing_temp_c,air_temp_c,map_kpa,
diff_pressure_pa,motor_current_a,fan_rpm,fan_pwm_pct,damper_pct,
knock_rms,knock_peak,fault_bits,quality_bits
```

### Eventos

- início/fim;
- palma de sincronização;
- troca de cartucho;
- mudança de rotação/carga;
- alarme e reconhecimento;
- recomendação do playbook;
- ação executada;
- previsão cega e revelação;
- falha de sensor/rede/controle.

## 19. Configuração e calibração

Guardar em NVS com versão e CRC:

- pinos e variantes de hardware;
- fatores do rolamento;
- limites de rotação, carga e temperatura;
- coeficientes da célula de carga;
- zero e escala de ΔP;
- escala de corrente;
- pulsos por volta e lógica PWM da ventoinha;
- batentes do damper;
- limiares do playbook;
- rede local e identidade da bancada.

Assistente de calibração:

1. identificar sensor;
2. medir zero;
3. medir ponto conhecido;
4. repetir;
5. salvar coeficiente e incerteza;
6. registrar data e instrumento de referência;
7. impedir uso silencioso de calibração velha após troca de sensor.

## 20. Atualização de firmware

- OTA somente em `SAFE_IDLE` ou `MAINTENANCE`;
- motor parado e guarda em estado conhecido;
- imagem assinada ou, no mínimo, hash conferido;
- duas partições de aplicação e rollback;
- calibrações em NVS sobrevivem à atualização;
- nova versão só é marcada válida depois de autoteste, CAN e sensores principais;
- falha no primeiro boot retorna à versão anterior;
- versão do firmware entra em todo arquivo de ensaio.

Atualizar firmware durante apresentação ou corrida é proibido pelo próprio firmware.

## 21. Testes do firmware

### Unitários

- empacotamento CAN;
- conversão de sensores;
- filtros;
- máquina de estados;
- pontuação do playbook;
- alarmes com deadband/atraso;
- configuração e CRC.

### Simulação

Modo `SIMULATED` com gerador de cenários:

- saudável;
- pista externa;
- pista interna;
- desbalanceamento;
- desalinhamento;
- obstrução do duto;
- sensor aberto;
- CAN perdida;
- controle desconectado;
- ventoinha sem tacômetro.

Valor simulado sempre marcado na tela e no arquivo.

### Hardware-in-the-loop

- potenciômetros e resistores simulando TPS/ECT/IAT;
- gerador de pulsos para CKP e tacômetro;
- fonte variável para ΔP/corrente;
- massas conhecidas na célula de carga;
- desconexão controlada de CAN, Wi-Fi e Bluetooth;
- queda de alimentação em estado seguro.

### Aceitação

- nenhuma saída perigosa muda por reconexão de rede/controle;
- perda de servidor não perde registro local;
- perda de CAN gera estado degradado;
- previsão cega fica travada antes da revelação;
- recomendação sempre mostra evidências contra;
- arquivo permite reconstruir rotação, carga, calibração e decisão.

## 22. Roteiro de implementação

### Versão 0.1 — bancada viva

- ESP32 lê HX711, ΔP, corrente e ventoinha;
- CAN recebe RPM e temperaturas da ECU;
- telão mostra estado e calculadoras;
- registro CSV;
- controle comanda ventoinha/damper e marca evento.

### Versão 0.2 — linha de base

- células saudável por rotação/carga;
- características knock/vibração;
- alarmes com deadband/atraso;
- relatório antes/depois.

### Versão 0.3 — playbook

- hipóteses concorrentes;
- pontuação transparente;
- ação recomendada e critério de resolução;
- modo cego e matriz de confusão.

### Versão 0.4 — apresentação

- roteiro guiado;
- sincronização por palma;
- fluxo de ar com Reynolds/ΔP/K;
- aplauso final;
- exportação completa do ensaio.

### Versão 1.0 — defensável

- calibrações versionadas;
- testes automatizados;
- OTA com rollback;
- manual de operação;
- repetibilidade demonstrada em ensaios cegos.

## 23. Decisões que faltam para codificar sem retrabalho

1. Placa ECU exata e suporte real a CAN/knock.
2. ESP32 exato e controle de videogame exato.
3. Modelo da ventoinha e lógica PWM.
4. Sensor ΔP e saída elétrica.
5. Célula de carga e faixa.
6. Celular e taxa real do acelerômetro no Phyphox.
7. Servidor final: controladora Antminer, notebook ou mini-PC.
8. Limites térmicos e de vibração definidos após comissionamento.

Com essas respostas, o próximo passo é transformar este desenho em esqueleto de código compilável, com simulador de cenários antes mesmo da bancada existir.
