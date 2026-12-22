# Ativo Vivo Upcycle — ECU, mineradora, máquina de lavar e rolamento real

> **Atualização (2026-12-22):** o módulo de palma/aplauso (banca como fonte de sinal) foi removido do escopo por decisão do autor; os trechos sobre ele neste documento são históricos.

**Status:** conceito livre para desenvolvimento; nenhum tema foi fechado.  
**Data:** 2026-12-19

## A ideia em uma frase

Construir uma bancada física de ativo industrial a partir de peças reaproveitadas — ECU programável, sensores automotivos, motor de máquina de lavar, ventoinha e controladora de mineradora de Bitcoin, ESP32, celular e roteador — capaz de **medir, calcular, diagnosticar e recomendar um ajuste em tempo real**, com a bancada real na mesa e seu gêmeo virtual no telão.

Não é uma maquete com dashboard. É um ativo que gira, esquenta, vibra, faz ruído, move ar e pode ser diagnosticado.

## Pergunta científica que mantém o projeto honesto

A plataforma pode ser ampla, mas o experimento central precisa ser estreito:

> **Qual canal detecta um defeito de rolamento mais cedo e com menos falso alarme: ouvido humano, temperatura, corrente do motor, acelerômetro do celular, microfone ou sensor de detonação automotivo?**

- **Fenômeno:** defeito de rolamento gera impactos periódicos, vibração, ruído, aquecimento e variação de carga.
- **Verdade independente:** cartucho de rolamento conhecido, rotação medida por tacômetro e frequências características calculadas pela geometria.
- **Decisão:** playbook recomenda reduzir carga, reduzir rotação, alinhar, lubrificar, inspecionar ou substituir.
- **Dataset:** repetições com rolamento saudável e defeituoso, em velocidades e cargas controladas.

O módulo de fluxo de ar é o segundo ato demonstrativo. Ele não precisa carregar a tese principal.

## Arquitetura

```text
                         ┌──────────────────────────────┐
                         │ Telão / gêmeo virtual         │
                         │ fluxograma vivo, calculadoras │
                         │ FFT, tendências e playbook    │
                         └──────────────▲───────────────┘
                                        │ rede local
┌────────────────┐   ┌────────────────┐ │ ┌────────────────────┐
│ Celular/Phyphox│──▶│ Roteador local │◀┴─│ Controladora       │
│ acelerômetro   │   │ isolado        │   │ Antminer/servidor  │
│ microfone/FFT  │   └───────▲────────┘   └────────────────────┘
└────────────────┘           │
                             │
                        ┌────┴─────┐       ┌──────────────────┐
                        │ ESP32    │◀─────▶│ Controle de      │
                        │ reflexos │       │ videogame        │
                        └────┬─────┘       └──────────────────┘
                             │ PWM/tacômetro, eventos, relógio
              ┌──────────────┴──────────────┐
              │                             │
       Ventoinha Antminer            ECU programável
       duto de fluxo                 sensores automotivos
                                            │
                    ┌───────────────────────┼───────────────────────┐
                    │                       │                       │
              rotação/CKP             temperatura             MAP/TPS/knock
                    │                       │                       │
                    └─────────────── bancada física ───────────────┘
                                      │
                         motor de máquina de lavar
                                      │
                         eixo + rolamento intercambiável
                                      │
                         carga, desalinhamento e freio
```

## Papel de cada peça

### ECU programável

A ECU é o sistema nervoso automotivo:

- lê rotação por sensor Hall ou indutivo;
- lê temperatura por ECT/IAT;
- lê pressão por MAP;
- lê posição de alavanca, damper ou carga por TPS;
- recebe sensor de detonação como canal piezoelétrico de impacto;
- comanda relés de ventoinha, lâmpada de advertência e habilitação;
- aplica limites, temporizações e estados seguros;
- registra falhas de sensor fora da faixa.

#### Escolha recomendada

Para lógica realmente programável, a melhor rota não é uma ECU original fechada de carro. É uma **ECU aberta compatível com Speeduino ou rusEFI**, montada em carcaça automotiva reaproveitada, com conector, chicote, relés e sensores de carro.

Motivo: ECU original “fácil de reprogramar” normalmente significa fácil de alterar mapas de injeção e ignição. Isso não é o mesmo que escrever lógica nova para rolamento, ventoinha, alarmes e playbook.

Alternativas:

1. **Speeduino/rusEFI:** melhor para entradas, saídas programáveis, controle de ventoinha e modificação de firmware.
2. **Bosch ME7.5:** ECU automotiva autêntica, bem documentada pela comunidade e recuperável por bootmode, mas a lógica continua sendo a de um motor a combustão.
3. **GM P01/P59:** muito documentada para leitura e escrita, mas também orientada a mapas e dependente de interface e definições corretas.

A pegada upcycle não precisa fingir que a placa nasceu num carro. Ela vem do conjunto: carcaça, chicote, sensores, relés, motor, ventoinha, controladora de mineradora, rolamentos retirados de serviço e estrutura reaproveitada. O cérebro aberto é a concessão necessária para o projeto ser programável de verdade.

### Peças de mineradora de Bitcoin

- **Ventoinha Antminer:** soprador do módulo de fluxo e resfriamento da bancada.
- **Controladora Antminer:** servidor local, registrador e hospedeira do gêmeo virtual, se o modelo permitir Linux utilizável.
- **Fonte 12 V da mineradora:** alimentação de ventoinha, ECU e relés, somente após teste, fusíveis e confirmação de estabilidade.
- **Dissipadores e carcaça:** massa térmica, blindagem, suporte e linguagem visual do projeto.
- **Hashboards:** não entram no caminho crítico. Podem virar carga térmica controlada ou elemento expositivo, mas não devem fingir uma função que não têm.

Se a controladora Antminer não cooperar, um notebook ou o próprio ESP32 assume o dashboard. O projeto não pode morrer por causa dela.

### Motor de máquina de lavar

O motor toca o eixo da bancada de rolamentos por correia e polias.

Preferência prática:

1. motor universal com tacômetro e controlador original, pela faixa ampla de rotação;
2. motor de indução com polias, pela simplicidade e menor ruído elétrico;
3. motor BLDC/direct drive somente com inversor original ou controlador compatível bem documentado.

O motor precisa de guarda, fixação rígida, proteção térmica, fusível, parada física e limite de rotação. Motor universal sem carga pode disparar; motor de indução exige capacitor correto; BLDC exige eletrônica de comutação.

### Bancada de rolamentos real

- eixo apoiado em mancais;
- cartucho intercambiável com rolamento de teste;
- rolamento saudável;
- rolamento com defeito conhecido de pista externa;
- rolamento com defeito de pista interna ou elemento rolante;
- rolamento contaminado, seco ou com folga;
- carga radial ajustável por alavanca e mola;
- desalinhamento controlado;
- desbalanceamento conhecido e removível;
- guarda transparente;
- sensor de temperatura no alojamento;
- sensor de detonação aparafusado ao mancal;
- celular fixado em suporte repetível para acelerômetro e microfone.

A troca do cartucho permite teste cego: a banca vê o espectro antes de saber qual rolamento foi instalado.

### Sensores automotivos

- **CKP/Hall:** rotação e fase do eixo.
- **ECT:** temperatura do mancal.
- **IAT:** temperatura ambiente e do ar do duto.
- **MAP:** pressão no duto ou pressão ambiente.
- **TPS:** posição do damper, da alavanca de carga ou do ajuste de desalinhamento.
- **Sensor de detonação:** impactos de alta frequência no alojamento.
- **Interruptor de pressão de óleo:** intertravamento simples ou estado de lubrificação simulado.
- **Sensor de velocidade:** rotação secundária ou velocidade da correia.
- **Relés e lâmpadas automotivas:** estados visuais e carga elétrica reaproveitada.

Sensores de carro medem bem temperatura, pressão, posição e rotação. Umidade ambiente não é uma grandeza típica deles; se umidade importar, o celular ou um sensor dedicado entra sem forçar a narrativa.

### ESP32 e controle de videogame

O ESP32 cuida dos reflexos rápidos e da integração:

- PWM e tacômetro da ventoinha;
- carimbo de tempo dos eventos;
- leitura do controle de videogame;
- comandos manuais de rotação, carga e damper;
- comunicação com ECU, celular e servidor;
- registro de eventos e estados;
- watchdog e retorno a estado seguro se a comunicação cair.

O controle de videogame é interface de operação e demonstração. Não é parada de emergência.

### Celular com Phyphox

O celular vira instrumento científico portátil:

- acelerômetro fixado ao mancal;
- microfone para espectro acústico;
- FFT de vibração e som;
- barômetro e luz, quando disponíveis;
- acesso remoto pela rede local;
- exportação CSV para análise posterior.

A palma inicial tem função técnica: cria um impulso acústico comum para sincronizar celular, ESP32, ECU e registro. As palmas finais viram medidor de aplauso, com contagem de eventos, energia acústica e espectro da sala. A banca deixa de ser apenas espectadora e vira fonte de sinal.

Limites: acelerômetro de celular tem taxa e faixa limitadas; microfone pode ter ganho automático e processamento. Por isso o celular compara assinaturas relativas em posição fixa. Ele não substitui um analisador de vibração calibrado.

## Módulo de fluxo: laminar, ordenado e turbulento

A ventoinha Antminer alimenta um duto transparente com:

- plenum para acalmar o jato;
- colmeia e telas para alinhar o escoamento;
- seção de teste transparente;
- fumaça, névoa ou fios de lã para visualização;
- damper comandado por TPS ou servo;
- obstáculos intercambiáveis: flange, junta intrusiva, válvula, curva, placa de orifício e redução;
- MAP ou manômetro em U para perda de carga;
- IAT para temperatura do ar;
- cálculo de velocidade média e número de Reynolds em tempo real.

A demonstração correta não promete “fluxo laminar perfeito” em todo o duto. Ela mostra **escoamento ordenado, transição e turbulência**, e relaciona o que se vê com velocidade, Reynolds e perda de carga.

O mesmo ar pode resfriar motor, ECU e eletrônica. Assim o módulo de fluxo deixa de ser enfeite e vira o sistema de ventilação do ativo.

## Gêmeo virtual no telão

O telão mostra quatro camadas ao mesmo tempo:

1. **Fluxograma vivo:** motor, eixo, rolamento, sensores, ECU, ESP32, ventoinha e duto mudam de cor conforme o estado.
2. **Calculadoras em tempo real:** rotação, frequências de defeito, Reynolds, perda de carga, potência estimada, temperatura e tendências.
3. **Espectro:** FFT do celular e/ou sensor de detonação, com linhas previstas de BPFO, BPFI, BSF e FTF sobrepostas.
4. **Playbook:** diagnóstico provável, evidências, confiança e ação recomendada.

Exemplo de saída do playbook:

> Pico repetido próximo de BPFO e harmônicos, temperatura ainda estável, corrente sem elevação relevante. Hipótese principal: defeito de pista externa. Ação: reduzir carga, inspecionar alojamento e programar substituição. Não concluir apenas pelo ruído.

## Frequências de defeito

Com rotação do eixo \(f_r\), número de elementos \(N\), diâmetro do elemento \(d\), diâmetro primitivo \(D\) e ângulo de contato \(\theta\):

- BPFO = \((N/2) f_r [1 - (d/D)\cos\theta]\)
- BPFI = \((N/2) f_r [1 + (d/D)\cos\theta]\)
- BSF = \((D/2d) f_r [1 - (d/D)^2\cos^2\theta]\) (giro da esfera; a ficha NTN-SNR chama de BSF o dobro desse valor)
- FTF = \((1/2) f_r [1 - (d/D)\cos\theta]\)

As linhas calculadas são previsão, não prova. A prova vem da repetição, dos harmônicos, da mudança com rotação e carga, e da comparação com o rolamento saudável.

## Roteiro de apresentação

1. **Palma de sincronização:** todos os registros recebem o mesmo marco temporal.
2. **Ativo saudável:** motor gira, espectro limpo, temperatura estável, playbook em estado normal.
3. **Troca cega do cartucho:** entra um rolamento defeituoso sem anunciar qual.
4. **Diagnóstico:** ouvido, temperatura, corrente, celular e sensor de detonação competem para detectar primeiro.
5. **Ajuste pelo playbook:** reduz carga ou rotação, corrige alinhamento ou lubrificação; o espectro responde na tela.
6. **Fluxo de ar:** damper abre, obstáculo entra, o escoamento ordenado vira turbulento; Reynolds e perda de carga acompanham.
7. **Palmas finais:** o sistema mede o aplauso e fecha o ciclo — o público também vira sinal mensurável.

## Construção em fases

### Fase 1 — núcleo que já defende o projeto

- motor, eixo, guarda e cartuchos de rolamento;
- tacômetro;
- ESP32;
- celular com Phyphox;
- dashboard simples;
- rolamento saudável contra defeituoso.

### Fase 2 — sistema nervoso automotivo

- ECU aberta Speeduino/rusEFI;
- sensores CKP, ECT, IAT, MAP, TPS e detonação;
- relés, lâmpadas e limites;
- controle de videogame.

### Fase 3 — pulmão da bancada

- ventoinha Antminer;
- duto transparente, colmeia, telas, damper e obstáculos;
- visualização de fluxo;
- Reynolds e perda de carga em tempo real.

### Fase 4 — mineradora como servidor

- controladora Antminer hospedando registro e gêmeo virtual;
- roteador local isolado;
- fluxograma vivo e playbook no telão;
- palma de sincronização e medidor de aplauso.

## Segurança e limites

- Guarda física em eixo, correia, polias e ventoinha.
- Parada de emergência física cortando potência, independente de ECU, ESP32 e controle de videogame.
- Limite mecânico e eletrônico de rotação.
- Fonte dimensionada, fusíveis e cabos compatíveis com a corrente.
- Nada de atmosfera inflamável: a bancada não é equipamento certificado para área classificada.
- Defeitos de rolamento devem ser conhecidos e contidos; nada de destruir rolamento em alta rotação para “ver o que acontece”.
- Fumaça ou névoa somente com produto adequado ao ambiente e ventilação.
- O diagnóstico é didático e comparativo, não substitui análise de vibração industrial calibrada.

## Por que isso é mais que uma pilha de sucata

Cada peça reaproveitada tem uma função que ela já sabia fazer:

- ECU lê sensores e comanda atuadores;
- motor de máquina de lavar gira com torque;
- ventoinha de mineradora move muito ar;
- controladora de mineradora computa e serve rede;
- sensores automotivos sobrevivem a ambiente severo;
- celular mede vibração e som;
- rolamento defeituoso carrega a assinatura física do problema.

A inovação não está em ligar tudo. Está em fazer peças de três mundos — carro, mineração de Bitcoin e eletrodoméstico — comportarem-se como **um único ativo industrial instrumentado**, com decisão de manutenção defensável.
