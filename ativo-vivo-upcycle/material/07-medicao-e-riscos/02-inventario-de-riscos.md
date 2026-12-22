# Inventário de riscos — Ativo Vivo Upcycle

> **Atualização (2026-12-22):** o módulo de palma/aplauso (banca como fonte de sinal) foi removido do escopo por decisão do autor; os trechos sobre ele neste documento são históricos.

**Data:** 2026-12-19  
**Status:** inventário inicial para apreciação de risco. Não é laudo, não declara conformidade e não substitui responsável técnico/SENAI.

## Método simples

- **Severidade S:** 1 leve, 2 moderada, 3 grave, 4 muito grave.
- **Probabilidade P:** 1 rara, 2 possível, 3 provável, 4 quase certa sem controle.
- **Risco inicial R = S × P.** Serve para priorizar, não para fingir precisão.
- Risco residual só pode ser preenchido depois de controle implantado e testado.
- Cada configuração/módulo acionado exige revisão do inventário.

## Inventário

| ID | Config./fase | Perigo | Causa provável | Consequência | S | P | R | Normas/referências | Controles previstos | Ação pendente |
|---|---|---|---|---|---:|---:|---:|---|---|---|
| R01 | Núcleo/operação | Eixo, correia e polias expostos | Guarda aberta/removida, abertura grande | Corte, esmagamento, arrastamento | 4 | 3 | 12 | NR-12, ISO 12100, ISO 14120, ISO 13857 | Guarda fixa/móvel intertravada, distâncias, E-stop | Projetar/testar guarda e aberturas |
| R02 | Núcleo/troca cartucho | Partida inesperada | Retorno energia, reset ESP32, fechamento guarda, Bluetooth | Lesão nas mãos | 4 | 2 | 8 | NR-12, ISO 14118, NR-10 | Bloqueio, comando manual de partida, sem religamento automático | Definir lógica e procedimento LOTO simples |
| R03 | Núcleo/parada | Eixo continua girando após E-stop | Inércia, sem freio | Acesso antes da parada | 3 | 3 | 9 | NR-12, ISO 13850 | Medir tempo de parada, trava temporizada ou procedimento | Medir parada real por rotação/carga |
| R04 | Núcleo/elétrica | Choque elétrico | Motor/fonte/painel sem aterramento, fio exposto | Choque, queimadura, morte | 4 | 2 | 8 | NR-10, NBR 5410, IEC 60204-1 | Aterramento, fusível, DR, caixa, prensa-cabos, isolamento | Esquema elétrico e verificação |
| R05 | Núcleo/elétrica | Curto/incêndio | Fonte subdimensionada, cabo fino, conector ruim | Incêndio, dano, fumaça | 4 | 2 | 8 | NR-10, NR-23, IEC 60204-1 | Fusíveis por ramo, bitola, fonte dimensionada, ventilação | Calcular correntes reais |
| R06 | Núcleo/motor | Sobrevelocidade | Motor universal sem carga/tacômetro, controle falho | Ruptura, projeção, ruído | 4 | 3 | 12 | NR-12, ISO 12100 | Limite rotação, tacômetro, guarda, batente mecânico | Identificar motor/controlador |
| R07 | Núcleo/mecânica | Projeção de massa de desbalanceamento | Parafuso/massa solta em rotação | Impacto, perfuração | 4 | 2 | 8 | NR-12, ISO 14120 | Fixação positiva, guarda resistente, inspeção | Projetar disco/massas e torque |
| R08 | Núcleo/carga | Mola/alavanca libera energia | Troca cartucho sob carga, mola sem contenção | Esmagamento, chicote | 3 | 3 | 9 | NR-12, ISO 12100, ISO 14118 | Trava alavanca, batente 250 N, contenção mola | Detalhar trava e procedimento |
| R09 | Núcleo/cartucho | Rolamento defeituoso trava/quebra | Defeito severo, graxa errada, carga alta | Projeção fragmentos, parada brusca | 3 | 2 | 6 | NR-12, ISO 12100 | Defeito contido, guarda, limite carga/temperatura | Critério de defeito e descarte |
| R10 | Núcleo/térmico | Superfície quente | Cartucho/motor aquecido | Queimadura | 2 | 3 | 6 | NR-12, NR-26 | Sinalização, medição temperatura, espera resfriar | Limite térmico e etiqueta |
| R11 | Núcleo/ruído | Ruído motor/defeito/ventoinha | Alta rotação, defeito, fan Antminer | Perda auditiva, comunicação ruim | 3 | 3 | 9 | NR-09, NR-15, NR-17, NR-06 | Medir dB(A), distância, proteção auditiva | Medir ruído por configuração |
| R12 | Núcleo/vibração | Vibração transmitida à mesa/operador | Desbalanceamento, base leve | Desconforto, afrouxamento, erro medição | 2 | 3 | 6 | NR-09, NR-15, NR-17 | Base rígida, pés, fixação, inspeção torque | Testar base e afrouxamento |
| R13 | Núcleo/ergonomia | Postura/alcance ruim | Cartucho longe, base baixa/alta, telão mal posicionado | Dor, erro operacional | 2 | 3 | 6 | NR-17 | Altura, alcance, leitura, comandos acessíveis | Maquete ergonômica |
| R14 | Transporte | Queda/esmagamento | Bancada pesada, sem alças, centro massa alto | Lesão, dano | 3 | 2 | 6 | NR-11, NR-17 | Alças, rodízios com trava, peso/CM registrados | Pesar e definir transporte |
| R15 | Montagem | Corte/perfuração | Chapa, tubo, policarbonato, rebarba | Corte | 2 | 3 | 6 | NR-06, NR-12 | Rebarbar, EPI, ferramenta adequada | Procedimento oficina |
| R16 | Solda/usinagem | Queimadura, projeção, fumo | Processo SENAI/oficina | Lesão, exposição | 3 | 2 | 6 | NR-06, NR-09, NR-12, NR-23 | EPI, ventilação, autorização oficina | Confirmar processos permitidos |
| R17 | Química | Graxa/óleo/solvente | Limpeza, excesso graxa, vazamento | Dermatite, escorregamento, incêndio | 2 | 3 | 6 | NR-09, NR-20, NR-25, NR-26 | FISPQ, luva troca/limpeza, contenção, descarte | Definir produtos e resíduos |
| R18 | Ambiente | Resíduo contaminado | Rolamento/graxa/pano/poeira metálica | Contaminação, descarte errado | 2 | 3 | 6 | NR-25 | Coletor identificado, fluxo descarte | Combinar descarte laboratório |
| R19 | Software | Comando indevido | Bug, reconexão, joystick, rede | Partida/ajuste inesperado | 4 | 2 | 8 | NR-12, ISO 13849, ISO 14118 | Safety físico independente, deadman, timeout, sem religar | Testes falha/reconexão |
| R20 | Joystick | Operador confunde HMI com segurança | Botão parece E-stop/start | Atraso parada, partida indevida | 3 | 3 | 9 | NR-12, NR-17, NR-26 | Etiqueta, treinamento, E-stop físico dominante | Mapear e sinalizar |
| R21 | ECU | Sensor 5 V/12 V ligado errado | Pinagem desconhecida, massa sensor errada | Queima, leitura falsa, curto | 3 | 3 | 9 | NR-10, IEC 60204-1 | Pinagem confirmada, fusível, bancada corrente limitada | Só ativar módulo com ficha completa |
| R22 | Ventoinha | Corte/sucção/ruído | Fan potente sem grade | Corte, objeto sugado, ruído | 3 | 3 | 9 | NR-12, NR-15 | Grades entrada/saída, fonte fusível, fixação | Medir fan e projetar grades |
| R23 | Duto | Névoa/fumaça inadequada | Produto irritante/inflamável, resíduo | Irritação, alarme incêndio | 3 | 2 | 6 | NR-09, NR-23 | Produto aprovado, ventilação, alternativa tufts | Aprovar visualização |
| R24 | Fluidização B5 | Poeira de sólido | Partículas finas, vazamento coluna | Inalação, sujeira, escorregamento | 2 | 3 | 6 | NR-09, NR-06, NR-25 | Sólido seguro, filtro, contenção | Escolher sólido e limpeza |
| R25 | Cavitação B10 | Vazamento/pressão água | Mangueira solta, bomba, tanque | Choque por água, escorregamento | 3 | 2 | 6 | NR-10, NR-12, NR-13 se pressão | Separar elétrica, contenção, alívio | Só módulo com APR própria |
| R26 | Gás A7/A8 | CO₂ acumulado/ambiente | Câmara vazando, ventilação ruim | Mal-estar, leitura falsa | 3 | 2 | 6 | NR-09, NR-26 | Ventilação, sensor ambiente, limite CO₂ | Só módulo com sensor no pior ponto |
| R27 | Pressão A10 | Pulso pressão/ruptura linha | PSV/linha mal dimensionada | Projeção, ruído | 4 | 1 | 4 | NR-13, NR-12 | Alívio, material compatível, distância | Não ativar sem projeto pressão |
| R28 | Medição | Diagnóstico falso | Sensor solto, celular mal fixado, baseline ruim | Decisão errada, falsa conclusão | 2 | 4 | 8 | ISO 13373, metrologia | Berço repetível, calibração, qualidade dado | Protocolo repetibilidade |
| R29 | Dados/pessoas | Voz/imagem/aplauso identificável | Gravação banca/participantes | Privacidade/LGPD | 2 | 2 | 4 | LGPD, NR-17 | Consentimento, anonimizar, descartar bruto | Regra antes de gravar |
| R30 | Apresentação | Público perto demais | Banca/curiosidade, cabo no chão | Tropeço, acesso zona perigo | 3 | 3 | 9 | NR-12, NR-17, NR-26 | Barreira/distância, cabos roteados, operador único | Layout apresentação |
| R31 | Manutenção | Intervenção sem bloqueio | Ajuste correia/sensor com energia | Choque/partida | 4 | 2 | 8 | NR-10, NR-12, ISO 14118 | LOTO, checklist, autorização | Procedimento manutenção |
| R32 | Incêndio | Material combustível + faísca | Escova motor, graxa, papel, fonte | Incêndio | 4 | 1 | 4 | NR-23, NR-10 | Limpeza, extintor local, distância combustíveis | Plano emergência laboratório |
| R33 | EMC | Interferência em sensor/comando | Motor escovado, PWM, Bluetooth/Wi-Fi | Leitura falsa, comando instável | 2 | 4 | 8 | IEC 61000, IEC 60204-1 | Separar cabos, blindagem, filtros, qualidade dado | Teste interferência |
| R34 | Bateria | Celular/controle bateria danificada | Queda, calor, carregamento | Incêndio/queimadura | 3 | 1 | 3 | NR-23 | Inspeção, não carregar na bancada quente | Regra uso/carregamento |
| R35 | Acessibilidade | Comando/telão inacessível | Altura, contraste, força, letra pequena | Exclusão, erro | 2 | 2 | 4 | NR-17, NBR 9050 ref. | Contraste, alcance, alternativas comando | Teste usabilidade |

## Riscos que bloqueiam energizar o MVP

Antes de girar com público ou coletar dado sério, estes itens precisam estar fechados e testados:

- R01 guarda/distâncias;
- R02 partida inesperada;
- R03 tempo de parada;
- R04/R05 elétrica e incêndio;
- R06 sobrevelocidade do motor;
- R07 projeção de massa;
- R08 energia da mola/alavanca;
- R19 software não comandar segurança;
- R30 distância do público e cabos;
- R31 manutenção com bloqueio.

## Plano de ação inicial

| Prioridade | Ação | Evidência de conclusão |
|---|---|---|
| 1 | Preencher ficha de medição das peças reais | Fotos, medidas e decisões por peça |
| 2 | Identificar motor/controlador e limite de rotação | Etiqueta, tipo, tensão/corrente, controle e teste sem carga protegido |
| 3 | Desenhar esquema elétrico do MVP | Diagrama, fusíveis, aterramento, E-stop/contator/intertravamento |
| 4 | Projetar guarda e distâncias | Desenho, material, abertura, chave, teste burla |
| 5 | Medir tempo de parada e ruído | Registro por rotação/carga/configuração |
| 6 | Definir procedimento troca cartucho/LOTO | Checklist assinado/testado |
| 7 | Calibrar rotação, carga, temperatura e corrente | Referência, erro e incerteza declarada |
| 8 | Testar falhas: sensor solto, ESP32 reset, Bluetooth cai, energia volta | Registro de teste sem partida indevida |
| 9 | Layout apresentação e ergonomia | Foto/maquete, alcance, distância público, cabos |
| 10 | Revisar inventário por módulo antes de ativar | Nova linha/assinatura para cada configuração |
