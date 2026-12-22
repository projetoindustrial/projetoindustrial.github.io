# Ficha de medição das peças reais — Ativo Vivo Upcycle

> **Atualização (2026-12-22):** o módulo de palma/aplauso (banca como fonte de sinal) foi removido do escopo por decisão do autor; os trechos sobre ele neste documento são históricos.

**Data de criação:** 2026-12-19  
**Objetivo:** sair do hardware imaginado. Antes de comprar, cortar, furar ou ligar, identificar e medir o que existe, o que falta e o que só entra como módulo.

## Regras de preenchimento

- Não preencher por memória. Medir, fotografar etiqueta e registrar instrumento usado.
- Campo desconhecido fica **NÃO MEDIDO** ou **NÃO IDENTIFICADO**, nunca chute.
- Foto mínima por peça: etiqueta, vista geral, conectores, eixo/furos de fixação e escala/régua ao lado.
- Peça reaproveitada sem modelo, tensão, corrente e estado não entra no caminho crítico.
- Cada peça recebe decisão: **USAR NO MVP**, **USAR COMO MÓDULO**, **COMPRAR/SUBSTITUIR**, **DESCARTAR DO PROJETO** ou **AGUARDAR MEDIÇÃO**.

## 1. Resumo de presença

| Item | Existe? | Modelo identificado? | Funciona? | Decisão | Observação |
|---|---|---|---|---|---|
| Motor de máquina de lavar |  |  |  |  |  |
| Controlador/inversor do motor |  |  |  |  |  |
| Correia e polias reaproveitadas |  |  |  |  |  |
| UCP205 apoios |  |  |  |  |  |
| Rolamentos 6305 |  |  |  |  |  |
| ESP32 |  |  |  |  |  |
| Celular para Phyphox |  |  |  |  |  |
| Célula de carga/dinamômetro |  |  |  |  |  |
| Sensor de rotação CKP/Hall/óptico |  |  |  |  |  |
| Sensor de temperatura |  |  |  |  |  |
| Sensor de corrente/potência |  |  |  |  |  |
| ECU aberta | não | não | não | módulo futuro | Usuário informou que não tem ECU; precisa ser fácil de reprogramar. |
| Sensores automotivos |  |  |  |  |  |
| Ventoinha Antminer |  |  |  |  |  |
| Controladora Antminer |  |  |  |  |  |
| Controle de videogame/joystick |  |  |  |  |  |
| Módulo Bluetooth avulso |  |  |  |  |  |
| Leitor ECU Bluetooth |  |  |  |  |  |
| Roteador Wi-Fi |  |  |  |  |  |
| Fontes 12 V / 5 V / 3,3 V |  |  |  |  |  |
| E-stop, contator, chave de guarda |  |  |  |  |  |
| Material da base/guarda |  |  |  |  |  |

## 2. Motor de máquina de lavar — item crítico do MVP

| Campo | Medição/registro |
|---|---|
| Fabricante/modelo/código |  |
| Máquina de origem, se souber |  |
| Tipo: universal escovado / indução monofásico / BLDC-PMSM direct drive / outro |  |
| Tensão nominal |  |
| Corrente nominal / potência |  |
| Frequência |  |
| Rotação nominal |  |
| Capacitor: valor, tensão, estado |  |
| Tacômetro/Hall: tipo, fios, conector |  |
| Controlador original existe? modelo |  |
| Chicote original existe? estado |  |
| Diâmetro do eixo |  |
| Comprimento útil do eixo |  |
| Chaveta/rosca/estria no eixo |  |
| Dimensões do corpo L × A × P |  |
| Furos/pés de fixação: distância e diâmetro |  |
| Altura do centro do eixo até base dos pés |  |
| Sentido de rotação e se reversível |  |
| Escovas: acesso, comprimento, estado |  |
| Rolamentos do motor: ruído/folga |  |
| Isolação carcaça/enrolamento medida? instrumento |  |
| Continuidade/aterramento da carcaça |  |
| Peso |  |
| Fotos | etiqueta, eixo, pés, conectores, escovas |
| Decisão |  |

**Portões de decisão:**

- Sem tipo/tensão/corrente/controlador identificados: **não energizar**.
- Universal escovado sem tacômetro/controle: risco de sobrevelocidade e EMI; só usar com controle e limite mecânico/elétrico.
- BLDC/PMSM sem inversor compatível: não é motor “ligar na tomada”; comprar controlador ou trocar motor.
- Eixo curto/fino demais para polia segura: redesenhar acoplamento ou substituir.

## 3. Transmissão, eixo, apoios e rolamento

| Item | Medir/registrar |
|---|---|
| Polia motora reaproveitada: diâmetro externo, furo, largura, canal |  |
| Polia movida reaproveitada: diâmetro externo, furo, largura, canal |  |
| Correia: tipo, seção, comprimento, estado |  |
| Material do eixo disponível: diâmetro, comprimento, material |  |
| UCP205: fabricante, modelo, furo, altura de centro, base, furos, parafusos |  |
| UCP205: estado do rolamento interno, graxa, vedação, trava |  |
| 6305: fabricante, modelo completo, folga C3/normal, vedação/blindagem |  |
| 6305: diâmetro interno/externo/largura medidos |  |
| 6305: geometria interna do fabricante para BPFO/BPFI/BSF/FTF |  |
| Quantidade de 6305 saudáveis |  |
| Quantidade para defeito pista externa/interna/elemento |  |
| Graxa: tipo, NLGI, massa por cartucho, balança usada |  |
| Método de defeito: ferramenta, profundidade, largura, foto macro |  |
| Desalinhamento: calços, relógio comparador, método de medição |  |
| Desbalanceamento: disco, massas, raio, fixação |  |
| Decisão |  |

## 4. Base, guarda, carga e ergonomia

| Campo | Medição/registro |
|---|---|
| Local de montagem/apresentação |  |
| Mesa/bancada do laboratório: L × P × altura |  |
| Tomadas disponíveis, tensão, aterramento, DR |  |
| Espaço para banca/público e distância segura |  |
| Porta/corredor/elevador: menor passagem |  |
| Peso máximo aceitável por pessoa/equipe |  |
| Material da base disponível |  |
| Material da guarda transparente: tipo, espessura, dimensões |  |
| Dobradiças, fechos, chave de intertravamento |  |
| Alavanca de carga: material, pivô, mola, parafuso, batente |  |
| Célula de carga: faixa, saída, HX711, calibração |  |
| Dinamômetro/balança de referência para calibrar carga |  |
| Alcance do cartucho sem inclinar tronco |  |
| Altura de leitura do telão |  |
| Iluminação e reflexo na guarda/telão |  |
| Ruído de fundo do laboratório |  |
| Decisão |  |

## 5. ESP32, celular e instrumentação do núcleo

| Item | Medir/registrar |
|---|---|
| ESP32: variante exata, placa, chip, memória, USB |  |
| ESP32: Bluetooth Classic ou só BLE |  |
| ESP32: pinos livres, ADC, CAN TWAI, alimentação |  |
| Celular: modelo, sistema, Phyphox instalado |  |
| Acelerômetro Phyphox: taxa real, faixa, ruído parado |  |
| Microfone Phyphox: taxa, ganho automático, espectro de palma |  |
| Barômetro/luz disponíveis no celular |  |
| Berço do celular: posição, orientação, batentes, repetibilidade |  |
| Sensor rotação: tipo, alvo, pulsos/rev, alimentação, saída |  |
| Temperatura: ECT/termopar/DS18B20/NTC, faixa, fixação |  |
| Corrente motor: TC/Hall/shunt, faixa, isolação, saída |  |
| Carga: célula/HX711 ou dinamômetro, faixa, resolução |  |
| Knock: modelo, rosca, cabo, condicionador |  |
| Referências independentes: tacômetro, termômetro, multímetro, balança |  |
| Decisão |  |

## 6. Módulo ECU/automotivo — fora do MVP

| Item | Medir/registrar |
|---|---|
| ECU aberta candidata: Speeduino/rusEFI/outra, placa e revisão |  |
| Firmware, software de configuração, CAN, knock, entradas analógicas |  |
| Carcaça automotiva reaproveitada: dimensões, vedação, conectores |  |
| Chicote/conectores automotivos disponíveis |  |
| CKP: Hall/VR, pinagem, alvo dentado |  |
| ECT/IAT: modelo, curva, rosca/conector |  |
| TPS: modelo, faixa, pinagem |  |
| MAP: modelo, faixa, pinagem |  |
| Knock: modelo, condicionamento, banda |  |
| Relés/lâmpadas automotivas |  |
| Leitor Bluetooth ECU: protocolo, Classic/BLE, app |  |
| Decisão |  |

## 7. Módulo ar/duto Antminer — fora do ensaio principal

| Item | Medir/registrar |
|---|---|
| Ventoinha: fabricante/modelo/etiqueta |  |
| Dimensões, furo, grade, sentido do fluxo |  |
| Tensão/corrente nominal e de partida |  |
| Fios: cores, pinagem, PWM, tacômetro |  |
| Lógica PWM normal/invertida, frequência aceita |  |
| Pulsos de tacômetro por revolução |  |
| Ruído percebido/medida |  |
| Material do duto transparente |  |
| Colmeia/telas disponíveis |  |
| Damper: material, eixo, servo/motor, TPS |  |
| Obstáculos intercambiáveis |  |
| ΔP: transmissor/manômetro, faixa, saída |  |
| Fumaça/névoa/tufts: produto, segurança, resíduo |  |
| Decisão |  |

## 8. Módulo HMI/joystick, rede e servidor

| Item | Medir/registrar |
|---|---|
| Controle: marca/modelo, Bluetooth Classic/BLE, bateria |  |
| Pareamento com ESP32/Bluepad32 testado? |  |
| Botões/eixos/gatilhos disponíveis |  |
| Latência e reconexão observadas |  |
| Módulo Bluetooth avulso: modelo, Classic/BLE, UART |  |
| Roteador: modelo, alimentação, firmware, rede isolada |  |
| Controladora Antminer: modelo, SoC, RAM, armazenamento, sistema |  |
| Controladora: alimentação, rede, USB, GPIO, temperatura |  |
| Notebook/mini-PC alternativo para telão |  |
| Decisão |  |

## 9. Elétrica e segurança

| Item | Medir/registrar |
|---|---|
| Tensão do laboratório e tipo de tomada |  |
| Aterramento confirmado? método |  |
| DR/disjuntor do circuito |  |
| Fontes: tensão, corrente, isolação, fusível, conector |  |
| E-stop: modelo, contatos NF, rearme, montagem |  |
| Contator/relé de segurança: bobina, contatos, categoria |  |
| Chave de guarda: modelo, contatos, atuação, burla |  |
| Cabos: bitola, isolação, prensa-cabos, identificação |  |
| Painel/caixa: material, IP, ventilação, acesso |  |
| Multímetro/ferramentas isoladas disponíveis |  |
| Procedimento de bloqueio/desenergização |  |
| Quem pode energizar/intervir |  |
| Decisão |  |

## 10. Ferramentas e processos do SENAI/laboratório

| Processo | Disponível? | Limite/observação |
|---|---|---|
| Corte de metal |  |  |
| Solda MIG/TIG/eletrodo |  |  |
| Torno |  |  |
| Fresa/furadeira de bancada |  |  |
| Impressão 3D |  |  |
| Corte laser/acrílico/policarbonato |  |  |
| Eletrônica/solda |  |  |
| Osciloscópio/fonte de bancada |  |  |
| Tacômetro/termômetro/decibelímetro |  |  |
| Relógio comparador/paquímetro/micrômetro |  |  |
| Balança de precisão |  |  |

## 11. Decisões que a ficha deve fechar

1. Motor serve para MVP ou precisa controlador/substituto?
2. ESP32 é original com Bluetooth Classic ou joystick vira BLE/outro módulo?
3. Celular/Phyphox tem taxa e montagem suficientes para o canal vibração?
4. Carga será medida por célula/HX711, dinamômetro ou outro método calibrável?
5. Quais peças são reaproveitadas de verdade e quais são compra mínima?
6. Quais módulos podem ser ativados sem comprometer núcleo, prazo e segurança?
7. O desenho cotado Rev. A muda onde por causa das peças reais?
