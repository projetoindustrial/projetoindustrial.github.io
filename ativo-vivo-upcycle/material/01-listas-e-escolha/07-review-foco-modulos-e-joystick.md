# Review do trabalho — foco em um item, módulos acionáveis e joystick

> **Atualização (2026-12-22):** o módulo de palma/aplauso (banca como fonte de sinal) foi removido do escopo por decisão do autor; os trechos sobre ele neste documento são históricos.

**Data:** 2026-12-19  
**Motivo:** revisar o material acumulado antes de continuar detalhando.  
**Correção de rumo:** focar em **um item principal** e tratar o restante como **módulos adicionais acionáveis para outras configurações**, não como partes obrigatórias da bancada.

## Veredito do review

O trabalho está forte em conceito, documentação e desenho, mas ainda mistura três coisas:

1. **o experimento principal** — rolamentos + manutenção;
2. **a plataforma upcycle** — ECU, ESP32, sensores de carro, mineradora, celular, telão e playbook;
3. **o espetáculo de apresentação** — duto, fluxo, controle de videogame, palmas/aplauso, fluxograma vivo e módulos futuros.

Sem separar isso, a banca pode enxergar uma bancada cheia de peças procurando uma pergunta. Com a separação, a leitura fica defensável:

> **Item principal:** bancada real de rolamentos para julgar sensores baratos, simulador e playbook de manutenção.  
> **Módulos:** ar/duto, ECU automotiva, joystick/HMI, servidor Antminer, fluidização, cavitação, gás/inertização e outros entram por configuração, com pergunta, verdade independente, decisão e dataset próprios.

## Item único em foco

### Configuração 0 — Núcleo rolamentos + manutenção

Esta é a única configuração que precisa funcionar para o projeto existir.

**Pergunta:** qual canal de baixo custo detecta e classifica corretamente uma condição anormal de rolamento mais cedo, com menos falso alarme, contra uma verdade independente conhecida?

**Módulos obrigatórios do núcleo:**

- base e guardas;
- motor de máquina de lavar identificado e controlado com segurança;
- correia, eixo, apoios UCP205 e cartucho 6305 intercambiável;
- carga radial manual calibrada por alavanca;
- medição de rotação;
- medição de carga;
- temperatura do cartucho;
- corrente/potência do motor;
- celular/Phyphox em berço repetível;
- ESP32 para registro, estados, alarmes e telão;
- playbook com linha de base, evidências e diagnóstico cego.

**Não obrigatórios no núcleo:**

- ECU aberta;
- sensores automotivos além dos que forem realmente usados;
- duto de ar e ventoinha Antminer;
- controle de videogame/joystick;
- controladora Antminer;
- roteador dedicado;
- aplauso monitorado;
- MQTT/OTA/servidor sofisticado.

Isso não mata a identidade upcycle. Só impede que peça reaproveitada vire dependência crítica sem função experimental clara.

## Módulos adicionais acionáveis

Cada módulo só entra quando uma configuração é ativada. Ativar módulo significa trocar/adicionar hardware, carregar perfil de firmware/playbook, declarar permissivos de segurança e usar dataset próprio.

| Configuração | Módulo acionado | Pergunta própria | O que fica desligado/fora |
|---|---|---|---|
| **0 — Núcleo** | Rolamentos + manutenção | Qual canal detecta/classifica anormalidade com menos falso alarme? | Duto, joystick, servidor Antminer e ECU não são dependências. |
| **A — Ar/duto** | Ventoinha Antminer, plenum, colmeia, damper, obstáculos, ΔP | Como obstáculo/damper altera ΔP, Reynolds, separação e instabilidade? | Ensaios principais de rolamento não rodam com duto ligado, para não contaminar vibração/som. |
| **B — ECU automotiva** | ECU aberta, CKP, ECT, IAT, TPS, MAP, knock condicionado, CAN | Sensor automotivo reaproveitado mede bem fora do carro e sob estresse? | Se ECU falhar, núcleo continua com ESP32 + celular + sensores locais. |
| **C — HMI/joystick** | Controle de videogame via Bluetooth/Bluepad32 | Operador ajusta setpoints e navega demonstração sem tocar no painel? | Joystick não é E-stop, não parte motor e não libera carga. |
| **D — Fluidização B5** | Coluna transparente com sólido no lugar de trecho do duto | Pulso fluidiza melhor que ar contínuo na mesma vazão média? | Cartucho de rolamento fora da pergunta; dataset é do leito. |
| **E — Cavitação B10** | Bomba, circuito de água e estrangulamento de sucção | Som detecta cavitação antes da queda hidráulica? | Eixo/rolamento não são o fenômeno; reaproveita FFT/microfone/corrente. |
| **F — Gás/inertização A7/A8** | Câmara, CO₂, sensores de gás/NDIR, ramal morto | Detector/purga protege o pior ponto ou só a saída oficial? | Sem sensor no pior ponto, configuração não é ativada. |
| **G — Medição de processo** | Tanque/linhas/sensores para A1/A2/A4/A5 | Indicação pode mentir mesmo com sensor calibrado? | Cada ideia pede seu módulo físico; não é só trocar tela. |

## Joystick: o que estava confuso

O material anterior dizia que o ESP32 faria “comandos manuais de rotação, carga e damper” e que botões comandariam funções não críticas. Isso é insuficiente e, em parte, enganoso:

- **Damper:** existe atuador previsto, servo/motor com TPS. Joystick pode comandar posição.
- **Ventoinha:** existe PWM/tacômetro. Joystick pode comandar velocidade alvo.
- **Rotação do eixo:** ainda não existe interface definida com o controlador do motor de máquina de lavar. Joystick não controla rotação só porque está pareado ao ESP32.
- **Carga radial:** a alavanca atual é manual, com mola/parafuso. Joystick não move carga sem atuador motorizado no parafuso/alavanca.
- **Motor:** joystick não deve partir motor nem substituir E-stop/intertravamento.

Portanto, a frase correta é:

> Joystick é uma **HMI opcional** que envia intenções ao ESP32. Ele só controla fisicamente aquilo que tiver atuador, driver, feedback, limite e permissivo definidos.

## Cadeia de comando do joystick

```text
Controle de videogame
  → Bluetooth Classic/BLE
  → ESP32 + Bluepad32
  → gamepad_input traduz botões/eixos em Intent
  → máquina de estados + safety_monitor valida modo, permissivos, limites e deadman
  → actuator_task gera comando com rampa e timeout
  → driver/atuador físico
  → sensor de feedback confirma posição/rotação/carga
  → telão/playbook registra comando, resposta e erro
```

`Intent` mínima:

```text
tipo: AJUSTAR_SETPOINT | MARCAR_EVENTO | NAVEGAR_TELA | SOLICITAR_RECOMENDACAO
alvo: ROTACAO_EIXO | CARGA_RADIAL | VENTOINHA | DAMPER | TELA | PLAYBOOK
valor: absoluto ou delta, com unidade
deadman: verdadeiro somente com botão de habilitação pressionado
sequencia: número crescente
timestamp: relógio do ESP32
origem: JOYSTICK
```

Regras:

- sem deadman, eixo analógico não move atuador;
- timeout de comunicação coloca intenção em neutro;
- reconexão não pode causar salto de setpoint;
- comando é limitado por faixa, taxa de variação e estado da bancada;
- painel físico e E-stop têm prioridade absoluta;
- joystick pode **solicitar** armar demonstração, mas não energiza motor sozinho;
- toda ação do joystick entra no registro do ensaio.

## Mapeamento proposto por configuração

### Configuração 0 — núcleo rolamentos

Joystick é opcional e não move carga/rotação se não houver atuadores.

| Controle | Função no núcleo | Natureza |
|---|---|---|
| D-pad | navegar telas/condições do telão | HMI |
| A | marcar evento | registro |
| B | congelar espectro | HMI |
| X | travar previsão do diagnóstico cego | registro/playbook |
| Y | solicitar recomendação do playbook | decisão assistida |
| LB segurado + analógico esquerdo Y | ajustar **setpoint alvo** de rotação | só vira comando físico se controlador do motor aceitar referência externa |
| LB segurado + analógico direito Y | ajustar **setpoint alvo** de carga | só vira comando físico se houver atuador motorizado na alavanca/parafuso |
| Start | solicitar armar demonstração | não parte motor |

Se não houver atuador de carga/rotação, o telão deve mostrar “alvo solicitado” e o operador ajusta manualmente até a leitura real entrar na faixa. Isso é honesto e ainda útil.

### Configuração A — ar/duto

| Controle | Função |
|---|---|
| Analógico esquerdo X | posição alvo do damper, com TPS fechando malha |
| Gatilhos | velocidade alvo da ventoinha, com PWM/tacômetro |
| A/B/X/Y | evento, congelar espectro, alternar obstáculo no gêmeo, recomendação |

### Configurações futuras

Cada configuração redefine o mapa do joystick no perfil do módulo. Botão sem atuador vira navegação/registro, nunca promessa de controle físico.

## Achados do review

### 1. Escopo ainda grande demais para o núcleo

ECU, duto, Antminer, roteador, joystick e aplauso competem com a pergunta principal. Correção: núcleo mínimo primeiro; módulos por configuração.

### 2. Peças críticas ainda não identificadas

Motor, ECU, ESP32, controle, ventoinha, controladora, sensores, UCP205 e 6305 reais continuam pendentes. Sem isso, desenho cotado e pinagem são referência, não fabricação.

### 3. ECU pode virar complexidade sem retorno

A ECU aberta é identidade upcycle e módulo automotivo forte, mas CAN, knock, pinagem e sensores podem consumir o projeto. Correção: núcleo funciona sem ECU; ECU entra como Configuração B.

### 4. Duto contamina o ensaio de rolamento

Ventoinha gera ruído, vibração e fluxo de ar sobre sensores. Correção: duto desligado nos ensaios principais; interferência do duto vira ensaio específico.

### 5. Celular e knock não são analisador calibrado

Phyphox depende de taxa de amostragem, montagem e processamento do microfone. Knock é sensor piezoelétrico de impacto, não acelerômetro genérico. Correção: tratar como canais sob julgamento, com referência e limites.

### 6. Defeito de rolamento precisa de método repetível

Preparar pista externa/interna, graxa, contaminação e desalinhamento exige ficha, massa de graxa, marca angular, fotos e critério de descarte. Sem isso, cada cartucho vira uma história diferente.

### 7. Carga e rotação precisam de verdade medida

Relação 3:1 da alavanca não é calibração. Rotação alvo não é rotação real. Correção: célula/dinamômetro calibrado e CKP/tacômetro registrados em todo ensaio.

### 8. Firmware está desenhado grande demais para o primeiro protótipo

FreeRTOS, MQTT, OTA, CAN, playbook e telão são bons como arquitetura, mas o MVP deve ser menor: estados, registro, sensores do núcleo, linha de base, alarmes simples e exportação.

### 9. Falta lista de compras mínima e ficha de medição

O desenho existe, mas ainda não há BOM comprável com quantidades, alternativas e itens reaproveitados confirmados.

### 10. Apresentação forte, risco de espetáculo

Palma, aplauso, joystick e fluxograma vivo ajudam a banca a entender, mas não podem substituir dataset, repetição e diagnóstico cego.

## Decisões recomendadas após o review

1. **Congelar Configuração 0** como único item em foco.
2. **Rebaixar joystick, ECU, duto e Antminer a módulos** acionáveis por configuração.
3. **Não prometer controle de carga/rotação pelo joystick** até existir atuador/interface real.
4. **Criar ficha de medição das peças reais** antes de lista de compras final.
5. **Definir MVP de firmware** só do núcleo, sem MQTT/OTA no caminho crítico.
6. **Manter um único ZIP completo** atualizado com este review.

## Próximo passo mais útil

Criar a **ficha de medição das peças reais** e, com ela, fechar o que é reaproveitado, o que falta comprar e quais módulos podem ser ativados de verdade.

## Adendo — normas aplicáveis e lacunas que elas revelam

Este adendo não declara conformidade. Ele lista normas e referências que precisam entrar na apreciação de risco, no projeto, no procedimento de ensaio e na defesa. A aplicação concreta depende do laboratório do SENAI, dos responsáveis técnicos e das peças reais.

### Matriz normativa inicial

| Tema | Norma/referência | O que ela obriga a pensar na bancada | Lacuna atual |
|---|---|---|---|
| Gestão de riscos | **NR-01 / GRO / PGR** | Inventário de riscos, plano de ação, responsáveis, treinamento e revisão quando mudar configuração. | Ainda não há inventário de riscos por configuração nem plano de ação. |
| Exposições ocupacionais | **NR-09** | Avaliar/controlar agentes físicos, químicos e biológicos: ruído, vibração, calor, graxa/óleo, poeira de desgaste e produtos de limpeza. | Não medimos ruído, vibração transmitida, temperatura ambiente nem exposição a lubrificantes. |
| Eletricidade | **NR-10** | Projeto, montagem, operação e manutenção elétrica com análise de risco, procedimentos, capacitação/autorização, desenergização, bloqueio, sinalização e documentação. | Motor, fontes, ECU, ventoinha e painel ainda sem esquema elétrico fechado, prontuário simples, procedimento de bloqueio ou definição de quem pode intervir. |
| Máquinas e equipamentos | **NR-12** | Apreciação de risco, proteções fixas/móveis intertravadas, dispositivos de segurança, parada de emergência, partida, comando, manutenção, inspeção, manual e treinamento. | Guarda e intertravamento estão conceituais; falta apreciação de risco, categoria/PL da função de segurança, distâncias, validação e manual de operação. |
| Ergonomia | **NR-17** | Posto de trabalho, alcance, postura, esforço, levantamento/transporte, mobiliário, iluminação, ruído, temperatura, organização do trabalho e interface operador-máquina. | Base 1.150 × 650 × 680 ainda não foi avaliada para alcance do cartucho, troca de peças, leitura do telão, transporte, peso, pegas e postura durante ensaio/apresentação. |
| Ruído/vibração/calor | **NR-15** e anexos | Limites e caracterização de ruído contínuo/impacto, calor e vibração quando aplicável. | Ventoinha Antminer, motor universal e defeito de rolamento podem gerar ruído relevante; ainda não há medição nem critério de proteção auditiva. |
| EPI | **NR-06** | EPI adequado ao risco, com CA, treinamento, registro, higienização e substituição. | Ainda não definimos óculos, proteção auditiva, luvas para troca/limpeza e proibição de luva/roda solta perto de parte girante. |
| Incêndio | **NR-23** + legislação estadual/normas técnicas | Prevenção, rotas, extintores, materiais combustíveis, fontes de ignição e procedimento de emergência. | Graxa, poeira, motor com escovas, fontes e baterias/celular ainda não entraram em análise de incêndio. |
| Sinalização | **NR-26** | Cores, placas, advertências, identificação de comandos, riscos e produtos químicos. | Falta plano de etiquetas: E-stop, sentido de rotação, carga máxima, superfície quente, risco elétrico, graxa/óleo e configuração ativa. |
| Resíduos | **NR-25** e regras ambientais locais | Destino de graxa, óleo, rolamentos contaminados, panos, poeira metálica e eletrônicos. | Ainda não há fluxo de descarte nem ficha de resíduos do ensaio. |
| Movimentação de materiais | **NR-11** | Transporte, movimentação, armazenagem e manuseio seguro de cargas/materiais. | Peso total, centro de massa, alças, rodízios, travamento e rota de transporte ainda não foram fechados. |
| Edificações/laboratório | **NR-08** e regras do SENAI | Piso, circulação, iluminação, ventilação, saídas e condições do local. | Não sabemos bancada/mesa do laboratório, tomadas, aterramento, circulação da banca e distância segura do público. |
| Pressão | **NR-13** | Caldeiras, vasos de pressão e tubulações quando houver pressão relevante. | Núcleo não usa vaso de pressão; módulos A10/B10/gás precisam reavaliar se entram em escopo. |
| Inflamáveis | **NR-20** | Líquidos combustíveis/inflamáveis, armazenamento e manuseio. | Núcleo usa pouca graxa/óleo; módulos com solvente, óleo aquecido ou gás mudam o enquadramento. |
| Apreciação de risco de máquinas | **ABNT NBR ISO 12100** | Limites da máquina, identificação de perigos, estimativa/avaliação de risco, redução por projeto inerentemente seguro, proteção e informação para uso. | Ainda não fizemos a apreciação formal por fase: transporte, montagem, ajuste, ensaio, troca de cartucho, limpeza, manutenção, falha e descarte. |
| Comando relacionado à segurança | **ABNT NBR ISO 13849-1/-2** | Performance Level, arquitetura, diagnóstico, falha comum, validação da função de segurança. | E-stop/intertravamento ainda não têm PLr, arquitetura, componentes nem plano de validação. |
| Parada de emergência | **ABNT NBR ISO 13850** | Função, atuação, rearme, localização e comportamento após parada. | Falta definir categoria de parada, tempo de parada do eixo e se há frenagem ou apenas remoção de energia. |
| Intertravamento | **ABNT NBR ISO 14119** | Dispositivos de intertravamento associados a proteções, prevenção de burla e diagnóstico. | Chave da guarda ainda não foi especificada nem testada contra burla/falha. |
| Proteções | **ABNT NBR ISO 14120** | Requisitos de proteções fixas e móveis, materiais, fixação e visibilidade. | Policarbonato, espessura, fixação, abertura, limpeza e resistência a impacto ainda não foram calculados/testados. |
| Distâncias de segurança | **ABNT NBR ISO 13857** | Impedir alcance da zona de perigo por cima, ao redor e através de aberturas. | Aberturas para cabos, celular, alavanca e troca de cartucho ainda não foram avaliadas. |
| Partida inesperada | **ABNT NBR ISO 14118** | Prevenir partida inesperada durante manutenção/ajuste. | Falta bloqueio físico/elétrico, dissipação de energia, mola contida e procedimento de troca de cartucho. |
| Equipamento elétrico de máquinas | **ABNT NBR IEC 60204-1** | Alimentação, seccionamento, proteção contra choque, circuitos de comando, parada, condutores, identificação, documentação e verificação. | Painel, fontes, fusíveis, aterramento, cores, terminais, prensa-cabos e ensaios elétricos ainda não estão fechados. |
| Instalações elétricas de baixa tensão | **ABNT NBR 5410** | Proteção contra choque, sobrecorrente, aterramento, seccionamento, condutores e verificações da instalação. | Tomada do laboratório, DR, aterramento, bitolas e proteção ainda não foram conferidos. |
| Grau de proteção | **ABNT NBR IEC 60529** | IP de invólucros contra sólidos e líquidos. | ECU, fontes, ESP32, conectores e painel ainda sem IP definido para poeira/graxa/limpeza. |
| Compatibilidade eletromagnética | IEC 61000 / boas práticas EMC | Emissão e imunidade: motor com escovas, PWM, Bluetooth, Wi-Fi, CAN e sensores analógicos no mesmo ambiente. | Ainda não há plano de blindagem, roteamento, filtros, separação de cabos e teste de interferência. |
| Vibração de máquinas | ISO 20816 | Medição/avaliação de vibração em partes não rotativas e critérios de severidade, com limites de escopo. | Não devemos usar zona de severidade industrial como diagnóstico de rolamento nem sem instrumento/método adequados. |
| Monitoramento por vibração | ISO 13373-1/-2/-3 | Procedimento de medição, processamento, apresentação e diagnóstico por vibração. | Falta fechar pontos de medição, direção, janela, resolução, média, envelope, repetibilidade e registro de condição operacional. |
| Rolamentos | ISO 15, ISO 492 e catálogo do fabricante | Dimensões, tolerâncias, folga, ajustes e geometria interna. | Fabricante/modelo real do 6305 e UCP205 ainda não foram fechados. |
| Metrologia/calibração | ISO/IEC 17025 como referência de método; VIM | Rastreabilidade, incerteza, calibração, registro e competência de medição. | Carga, rotação, temperatura, corrente e ΔP ainda sem cadeia de calibração e incerteza declarada. |
| Software/dados | Boas práticas de versionamento; LGPD quando houver pessoas | Versão de firmware, dataset, consentimento para voz/imagem/aplauso, retenção e anonimização. | Palma/aplauso e teste com participantes precisam consentimento e regra de descarte se houver gravação identificável. |
| Acessibilidade/usabilidade | NR-17, ABNT NBR 9050 como referência quando aplicável | Alcance, leitura, contraste, comandos, esforço e participação de pessoas com limitações. | Telão, joystick, botões e troca de cartucho ainda não foram avaliados para acessibilidade. |

### O que as normas mostram que ainda falta pensar

1. **Apreciação de risco por configuração.** Núcleo, duto, ECU, joystick, fluidização, cavitação e gás não têm o mesmo risco. Cada módulo acionado muda perigo, permissivo, EPI, procedimento e dataset.
2. **Energia perigosa além do motor.** Mola da alavanca, eixo em inércia, correia, ventoinha, fontes, capacitores, bateria do celular/controle e carga suspensa também armazenam energia.
3. **Tempo de parada.** Remover energia não para o eixo instantaneamente. Precisamos medir tempo até parar e decidir se guarda pode abrir antes disso.
4. **Partida inesperada.** Reconexão de Bluetooth/Wi-Fi, retorno de energia, reset do ESP32 e fechamento da guarda não podem religar a bancada.
5. **Ergonomia de troca de cartucho.** O cartucho fica em X=960, com alavanca, guarda, celular e cabos. Alcance, postura, força, visibilidade e risco de prender dedo precisam ser testados em maquete.
6. **Transporte e instalação.** Peso, centro de massa, alças, rodízios, travamento, passagem por porta, mesa do laboratório e nivelamento ainda não existem como projeto.
7. **Ruído e comunicação.** Se a ventoinha/motor fizer barulho, a banca pode não ouvir o rolamento e o operador pode precisar de proteção auditiva, mudando o canal “ouvido” do experimento.
8. **Limpeza e contaminação.** Graxa, partículas e poeira metálica afetam sensor, celular, guarda transparente, piso e descarte.
9. **Manutenção da própria bancada.** Correia, apoios, buchas, sensores, cabos, fontes e guarda precisam inspeção, vida útil e critério de troca.
10. **Competência e autorização.** Quem pode montar, energizar, ajustar, trocar cartucho e intervir no painel? Isso é procedimento e treinamento, não só desenho.
11. **Documentação de uso.** Manual curto, checklist de partida, checklist de troca de cartucho, emergência, limpeza, transporte e descarte.
12. **Validação.** Não basta desenhar E-stop/intertravamento; precisa testar falha, burla, timeout, reconexão, sensor desconectado e parada real.

## MVP do núcleo não significa “todos os equipamentos presentes”

MVP aqui é **menor versão que testa a pergunta principal com segurança e dado defensável**. Ele não exige ECU, duto, joystick, Antminer, roteador, aplauso, MQTT ou OTA. Também não significa que melhorias futuras estejam proibidas; significa que melhoria só entra se não quebrar o núcleo ou se virar módulo de outra configuração.

### MVP 0.1 — prova de bancada

Objetivo: girar com segurança, medir rotação/carga/temperatura/corrente e registrar linha de base saudável.

Presente:

- base, guardas, E-stop e intertravamento físico;
- motor identificado e controlado;
- eixo, apoios, cartucho saudável;
- carga manual calibrada;
- rotação medida;
- temperatura e corrente;
- celular em berço fixo;
- ESP32 registrando e mostrando estado básico.

Fora:

- ECU, duto, joystick, servidor Antminer, playbook sofisticado, diagnóstico cego formal.

### MVP 0.2 — experimento defensável

Objetivo: comparar condições e canais com repetição.

Adiciona:

- cartuchos defeituoso, graxa insuficiente/excessiva e desalinhamento medido;
- linha de base por rotação/carga;
- FFT e características por canal;
- alarmes simples com limiar e atraso;
- diagnóstico cego com previsão travada;
- dataset exportável com metadados.

### Versão 1.0 — apresentação/defesa

Objetivo: demonstrar sem depender de sorte.

Adiciona:

- telão/gêmeo virtual estável;
- playbook explicando evidência e ação;
- roteiro de apresentação;
- manual/checklists;
- relatório com incerteza, erros e limites;
- módulos opcionais apenas se não ameaçarem o núcleo.

### Matriz de presença dos equipamentos

| Equipamento | MVP núcleo | Módulo/melhoria | Estado atual |
|---|---|---|---|
| Motor máquina de lavar | obrigatório | — | candidato, modelo não identificado |
| Eixo/apoios/cartucho 6305 | obrigatório | cartuchos adicionais | desenho de referência |
| Carga radial calibrada | obrigatória | atuador motorizado futuro | alavanca desenhada, calibração pendente |
| ESP32 | obrigatório | — | variante a confirmar |
| Celular/Phyphox | obrigatório como canal sob julgamento | segundo celular/sensor referência | aparelho/taxa a confirmar |
| ECU aberta | não obrigatória | Configuração B automotiva | não comprada/escolhida |
| Sensores automotivos | só os usados no núcleo | pacote completo na Configuração B | modelos/pinagens pendentes |
| Ventoinha/duto Antminer | fora do ensaio principal | Configuração A ar/duto | modelo/corrente/pinagem pendentes |
| Joystick | fora do núcleo | Configuração C HMI | modelo/protocolo pendentes |
| Controladora Antminer/roteador | fora do núcleo | servidor/rede opcional | modelo/sistema pendentes |
| Câmera térmica | fora | C11/módulo térmico | não disponível confirmado |
| Bomba/coluna/câmara de gás | fora | B10/B5/A7/A8 | módulos futuros |

## Conclusão do adendo

Não, o trabalho não está “no limite” de ideias. Ele está no limite do que pode continuar sendo detalhado sem medir peças reais, sem apreciação de risco e sem decidir o MVP físico. A partir daqui, aprofundar sem ficha de medição, normas e inventário vira documentação bonita sobre hardware imaginado.

O próximo passo correto é transformar normas e MVP em **ficha de medição + inventário de riscos + lista mínima do núcleo**.
