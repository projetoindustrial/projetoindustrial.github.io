# Ativo Vivo Upcycle — montagem mecânica detalhada

**Status:** projeto mecânico de referência para construção e discussão no SENAI.  
**Data:** 2026-12-19  
**Natureza:** bancada didática e experimental. Não é uma máquina certificada nem substitui análise de risco, projeto elétrico ou validação por profissional habilitado.

## 1. Decisão mecânica central

A bancada não deve ser um eixo qualquer com um rolamento defeituoso no meio. A arquitetura recomendada é:

> **Motor de máquina de lavar → correia → eixo apoiado em dois mancais saudáveis → rolamento de teste em balanço na ponta, dentro de cartucho flutuante carregado por alavanca.**

Essa escolha resolve quatro problemas:

1. o rolamento de teste pode ser trocado como cartucho;
2. a carga radial é aplicada diretamente ao anel externo;
3. o sensor fica sobre o cartucho que realmente recebe a carga;
4. os mancais de apoio podem ser diferentes do rolamento de teste, reduzindo confusão no espectro.

### Rolamento de teste de referência

- **6305:** 25 × 62 × 17 mm.
- Fatores de frequência usados como referência inicial (variante NTN-SNR 6305ZZ, 7 esferas; fonte: ficha técnica SNR 6305ZZ, https://docs.rs-online.com/56a1/A700000014914301.pdf; a 6305N aberta da mesma marca publica BPFO 2,542, cerca de 1,2% menor): FTF 0,368×, BPFO 2,574×, giro da esfera (BRF) 1,758× e BPFI 4,426× a rotação do eixo. Em outros fabricantes (ex.: NSK, 8 esferas) os fatores mudam; ver `geometria-6305.json` e o memorial `08-melhorias-completas/04-memorial-frequencias-6305.md`. A coluna "BSF" da tabela abaixo é o giro da esfera.
- Mancais de apoio: **UCP205** para eixo de 25 mm, altura de centro nominal de 36,5 mm e distância entre furos de 105 mm.
- O inserto UC205 dos apoios tem geometria diferente do 6305 de teste; isso ajuda a separar assinaturas, embora a linha de base continue obrigatória.

Frequências previstas do 6305:

| Rotação | FTF | BPFO | BSF | BPFI |
|---:|---:|---:|---:|---:|
| 600 rpm | 3,7 Hz | 25,7 Hz | 17,6 Hz | 44,3 Hz |
| 900 rpm | 5,5 Hz | 38,6 Hz | 26,4 Hz | 66,4 Hz |
| 1.200 rpm | 7,4 Hz | 51,5 Hz | 35,2 Hz | 88,5 Hz |
| 1.500 rpm | 9,2 Hz | 64,4 Hz | 44,0 Hz | 110,6 Hz |
| 1.800 rpm | 11,0 Hz | 77,2 Hz | 52,8 Hz | 132,8 Hz |

Esses fatores devem ser confirmados para o fabricante e modelo exatos do rolamento comprado. Geometria interna pode variar entre fabricantes.

## 2. Envelope geral e layout

### Dimensões de referência

- **Base:** 1.150 × 650 mm.
- **Altura total:** aproximadamente 680 mm, incluindo duto superior e prateleira de eletrônica.
- **Eixo principal:** horizontal, ao longo do comprimento da bancada.
- **Faixa de rotação do eixo:** 600 a 1.800 rpm.
- **Carga radial no rolamento de teste:** 0 a 250 N, com pontos normais de ensaio em 50, 100, 150 e 200 N.
- **Duto de ar:** seção transparente de 150 × 150 mm.

### Coordenadas de montagem

Origem no canto frontal esquerdo da base. X cresce para a direita, Y para trás e Z para cima.

| Elemento | Posição de referência |
|---|---|
| Motor de máquina de lavar | corpo entre X 90–330 mm, centro do eixo em Y 150 mm, Z 285 mm |
| Polia do motor | centro em X 360 mm, Y 150 mm, Z 285 mm |
| Polia conduzida | centro em X 360 mm, Y 390 mm, Z 285 mm |
| Mancal de apoio 1 | centro em X 560 mm, Y 390 mm, Z 285 mm |
| Mancal de apoio 2 | centro em X 800 mm, Y 390 mm, Z 285 mm |
| Rolamento de teste 6305 | centro em X 960 mm, Y 390 mm, Z 285 mm |
| Duto de ar | Y 445–595 mm, Z 425–575 mm, de X 220 a 1.080 mm |
| Zona do operador | frente da bancada, Y 0–250 mm |

Vista superior simplificada:

```text
Y=650  ┌──────────────────────────────────────────────────────────────┐
       │ duto de ar / ventoinha Antminer / obstáculos                 │
Y=445  ├──────────────────────────────────────────────────────────────┤
       │        polia conduzida   apoio 1     apoio 2    cartucho     │
Y=390  │ motor ───── correia ───── eixo ═══════════════════ 6305      │
       │                                                              │
Y=150  │ motor de máquina de lavar                                    │
       │                                                              │
Y=0    │ E-stop      controles        celular/playbook      operador  │
       └──────────────────────────────────────────────────────────────┘
         X=0        X=360          X=560       X=800       X=960  X=1150
```

O duto fica atrás e acima. A eletrônica fica em prateleira traseira ou lateral, fora do caminho da correia e do cartucho.

## 3. Estrutura e base

### Construção recomendada

- Quadro soldado em tubo quadrado **40 × 40 × 2 mm**.
- Placa superior de aço de **6 a 8 mm** sob motor, mancais e eixo.
- Travessas sob os dois mancais e sob o motor.
- Pés niveladores com apoio rígido.
- Alças laterais para transporte.
- Lastro removível na parte inferior, se a bancada ficar leve demais.
- Pintura ou tratamento anticorrosivo depois da furação e do ajuste.

Rodízios podem existir para transporte, mas a bancada deve operar apoiada nos pés niveladores. Rodízio sob mancal vira fonte de vibração e muda a linha de base.

### Rigidez e vibração

- Não colocar borracha macia sob os mancais de apoio.
- Não montar a ventoinha Antminer rigidamente no mesmo suporte do cartucho.
- Separar mecanicamente três módulos: **acionamento/eixo**, **duto de ar** e **eletrônica**.
- Usar ligação flexível entre ventoinha, plenum e duto.
- Registrar a configuração da base em cada ensaio. Trocar pé, lastro ou posição da bancada muda a resposta vibratória.

## 4. Motor de máquina de lavar

### Opção preferida: motor universal com tacômetro

É a opção mais flexível para variar rotação, desde que exista controle em malha fechada usando o tacômetro original. Motor universal sem controle adequado pode disparar sem carga e produzir muito ruído elétrico e mecânico.

Requisitos:

- identificar modelo, tensão, corrente, escovas, tacômetro e esquema antes de energizar;
- manter controlador original ou controlador apropriado com realimentação;
- limitar eletronicamente a rotação;
- montar o motor em berço rígido com trilhos de ajuste para tensionar a correia;
- prever ventilação e acesso às escovas;
- não usar dimmer comum como solução final de precisão.

### Opção simples: motor de indução

É mais silencioso eletricamente e tende a manter rotação estável. A desvantagem é a faixa estreita de velocidade. Nesse caso, usar polias escalonadas ou trocar pares de polias para obter pontos discretos de ensaio.

### Opção condicional: BLDC/direct drive

Só vale com inversor original ou controlador compatível e bem documentado. Sem isso, o projeto vira arqueologia de eletrônica de potência.

### Berço do motor

- Duas chapas laterais de 6 mm ou perfil dobrado.
- Trilhos ou rasgos para deslocamento de ±25 mm na direção de tensionamento.
- Parafusos de ajuste fino com contraporca.
- Marcas de posição para repetir a tensão da correia.
- Ponto de aterramento mecânico e elétrico definido no projeto elétrico.

## 5. Transmissão por correia

### Relação de referência

- Polia do motor: **Ø60 mm**.
- Polia conduzida: **Ø160 mm**.
- Relação: **0,375**.
- Distância entre centros: **240 mm**.
- Comprimento aproximado da correia: **836 mm**.
- Ângulo de abraçamento na polia menor: aproximadamente **156°**.

Com essa relação:

| Motor | Eixo do rolamento |
|---:|---:|
| 1.600 rpm | 600 rpm |
| 2.400 rpm | 900 rpm |
| 3.200 rpm | 1.200 rpm |
| 4.000 rpm | 1.500 rpm |
| 4.800 rpm | 1.800 rpm |

### Tipo de correia

Preferência: **correia poli-V**, por ser mais silenciosa e produzir menos vibração que uma correia em V comum mal alinhada.

Alternativas:

- correia em V perfil A, simples e fácil de encontrar;
- correia dentada, precisa, mas pode introduzir assinatura de engrenamento dos dentes;
- correia original da máquina de lavar, somente se polias, relação e estado forem adequados.

### Alinhamento

- Faces das polias alinhadas com régua de precisão ou laser.
- Erro lateral alvo: menor que 1 mm.
- Tensão repetível por marca no trilho do motor ou medição de deflexão.
- Não tensionar até “parar de vibrar”: tensão excessiva carrega os mancais e cria um defeito que não é do rolamento de teste.
- Registrar posição do motor e tipo de correia em cada ensaio.

## 6. Eixo principal

### Geometria recomendada

Eixo escalonado de aço, comprimento aproximado de **700 mm**:

- trecho principal: **Ø25 mm**;
- assento da polia: Ø25 mm com chaveta;
- assentos dos UCP205: Ø25 mm;
- ombro de transição próximo ao rolamento de teste;
- munhão final: **Ø20 × 75 mm** para receber a bucha do cartucho;
- extremidade roscada ou furo roscado para arruela e parafuso de retenção;
- centros de usinagem preservados para verificação entre pontas.

Posições ao longo do eixo:

| Elemento | Centro aproximado |
|---|---:|
| Polia conduzida | X 360 mm |
| Apoio UCP205 nº 1 | X 560 mm |
| Apoio UCP205 nº 2 | X 800 mm |
| Rolamento de teste | X 960 mm |
| Extremidade do eixo | X 1.010 mm |

Distâncias importantes:

- vão entre apoios: **240 mm**;
- balanço do apoio 2 até o rolamento de teste: **160 mm**;
- balanço da polia até o apoio 1: **200 mm**.

### Verificação simplificada de carga

Para carga vertical de 250 N no rolamento de teste:

- momento no apoio 2: aproximadamente **40 N·m**;
- tensão de flexão estimada no eixo de 25 mm: **26 MPa**;
- deflexão estimada no ponto de carga: **0,22 mm**;
- reação no apoio 2: aproximadamente **417 N**;
- reação no apoio 1: aproximadamente **-167 N**, ou seja, tendência de alívio/levantamento do lado oposto.

Consequências práticas:

- os mancais precisam estar bem parafusados;
- a placa superior não pode flexionar;
- 250 N é limite de projeto da bancada, não ponto normal de operação;
- ensaios principais devem ficar entre 50 e 200 N;
- batente mecânico deve impedir carga maior por erro de ajuste.

### Qualidade do eixo

- Batimento radial alvo no munhão de teste: **menor que 0,05 mm**.
- Batimento da polia: menor que 0,10 mm.
- Cantos quebrados, sem rebarbas nos assentos.
- Marcas de referência angular no eixo, na bucha e no cartucho.
- Não usar eixo torto “porque é sucata”: ele cria 1× rotação e contamina todo o diagnóstico.

## 7. Mancais de apoio

### Escolha

Dois **UCP205** novos ou em estado comprovadamente bom.

Motivos:

- montagem simples;
- altura de centro padronizada;
- inserto UC205 diferente do 6305 de teste;
- fácil substituição;
- boa disponibilidade.

### Montagem

- Elevar os mancais sobre blocos usinados ou chapas empilhadas e parafusadas até o centro do eixo ficar em Z 285 mm.
- Com a face superior da placa mecânica em aproximadamente Z 180 mm e o UCP205 tendo altura de centro de 36,5 mm, cada pedestal deve ter aproximadamente **68,5 mm**. A altura exata deve ser fechada depois de medir placa, mancal e calços reais.
- Usar calços finos de aço para nivelamento, não papelão ou borracha.
- Apertar em cruz, verificar giro livre e medir batimento depois do aperto.
- Travar os parafusos de fixação do inserto conforme o fabricante.
- Fazer marca testemunha entre eixo, inserto e carcaça.

### Soft foot e desalinhamento controlado

Para demonstrar defeito de instalação:

- calço de 0,2 mm sob um pé;
- calço de 0,5 mm sob um pé;
- deslocamento lateral pequeno com parafuso de ajuste;
- remoção deliberada de um calço, criando “pé manco”.

Cada condição deve ter nome, espessura e posição registrados. Desalinhamento sem medição vira apenas bagunça mecânica.

## 8. Cartucho intercambiável do rolamento de teste

Este é o coração mecânico do projeto.

### Conceito

Cada condição de ensaio vira um cartucho completo:

- rolamento 6305 saudável;
- rolamento com defeito de pista externa;
- rolamento com defeito de pista interna;
- rolamento seco ou contaminado;
- rolamento com folga ou montagem frouxa controlada.

O cartucho desliza sobre o munhão final do eixo, é travado axialmente e recebe carga por cima. A troca não exige desmontar apoios, polia ou motor.

### Bucha interna

- Furo: **Ø20 mm**, para deslizar sobre o munhão final.
- Diâmetro externo: **Ø25 mm**, assento do anel interno do 6305.
- Comprimento: aproximadamente 30 mm.
- Flange: **Ø38 × 6 mm**.
- Rasgo longitudinal e parafuso de aperto, ou chaveta de 6 mm, para impedir rotação relativa.
- Marca angular alinhada com a marca do eixo.

A bucha permite preparar cada rolamento fora da bancada e repetir a montagem.

### Carcaça externa do cartucho

- Bloco bipartido de aço ou alumínio.
- Furo para o anel externo: **Ø62 mm**, tolerância inicial H7.
- Largura útil: aproximadamente 44 mm.
- Ombro de retenção de um lado.
- Tampa ou anel de retenção do outro.
- Tampa superior com superfície plana para aplicação da carga.
- Pino antirrotação ou braços-guia laterais.
- Ponto roscado para sensor de detonação.
- Furo ou boss para sensor de temperatura próximo ao anel externo.
- Suporte repetível para o celular.

### Ajustes e retenção

Regra geral: o anel que gira em relação à direção da carga tende a precisar de ajuste firme para não girar no assento; o anel estacionário pode ter ajuste mais livre.

Na bancada:

- anel interno: ajuste firme ou transição controlada sobre a bucha, com retenção axial;
- anel externo: ajuste H7 ou transição leve na carcaça, com retenção axial;
- bucha sobre o munhão: deslizante para troca, mas travada por aperto/chaveta durante o ensaio;
- marcas testemunha em eixo, bucha, anel interno, anel externo e carcaça.

Se alguma marca se mover, o ensaio não é válido como defeito puro de rolamento. Ele virou também defeito de montagem.

### Orientação do defeito

Para defeito de pista externa:

- marcar a posição angular do defeito;
- montar inicialmente com o defeito na zona de carga;
- repetir com o defeito fora da zona de carga;
- comparar amplitude e clareza do BPFO.

Isso ensina uma lição importante: defeito existe, mas nem sempre está onde a carga o excita.

## 9. Sistema de carga radial

### Arquitetura

Carga vertical aplicada por alavanca:

- pivô em poste rígido atrás ou acima do cartucho;
- braço com relação aproximada de **3:1**;
- haste de compressão com assento esférico sobre o cartucho;
- mola calibrada e parafuso de ajuste;
- célula de carga, dinamômetro ou balança de mola em série;
- batente mecânico em 250 N;
- trava para impedir queda da alavanca durante troca de cartucho.

Com relação 3:1:

| Força na mola | Carga aproximada no rolamento |
|---:|---:|
| 17 N | 50 N |
| 33 N | 100 N |
| 50 N | 150 N |
| 67 N | 200 N |
| 83 N | 250 N |

A relação real deve ser calibrada com massas conhecidas ou célula de carga. Não confiar apenas na geometria da alavanca.

### Guias do cartucho

O cartucho não deve ser parafusado rigidamente à base. Se for, parte da carga desvia pela estrutura e o rolamento não recebe a força indicada.

Soluções:

- dois braços horizontais articulados ligando cartucho e estrutura;
- lâminas flexíveis laterais;
- guias lineares de baixo atrito, com correção do atrito na calibração.

Preferência: braços articulados ou flexuras, porque permitem pequeno deslocamento vertical sem atrito relevante e impedem rotação do cartucho.

### Segurança da carga

- Mola contida em tubo ou com cabo de retenção.
- Parafuso de ajuste com batente.
- Alavanca travada durante troca de cartucho.
- Nenhuma massa suspensa solta sobre o operador.
- Liberação rápida da carga sem colocar a mão dentro da guarda.

## 10. Disco de desbalanceamento e defeitos mecânicos auxiliares

Entre os apoios, montar um disco removível:

- diâmetro aproximado de 120 mm;
- furos em raio de 40 mm;
- massas aparafusadas de 5, 10 e 20 g;
- parafusos travados e contidos pela guarda;
- marca angular da massa.

Força aproximada de desbalanceamento:

| Massa | Raio | Rotação | Força |
|---:|---:|---:|---:|
| 5 g | 40 mm | 1.200 rpm | 3,2 N |
| 10 g | 40 mm | 1.200 rpm | 6,3 N |
| 10 g | 40 mm | 1.800 rpm | 14,2 N |
| 20 g | 40 mm | 1.800 rpm | 28,4 N |

Começar com 5 g. Desbalanceamento grande demais mascara o rolamento e pode danificar apoios, correia e sensores.

Outros defeitos auxiliares:

- correia frouxa;
- polia com batimento conhecido;
- pé manco de mancal;
- desalinhamento angular pequeno;
- lubrificação insuficiente;
- contaminação controlada.

Cada defeito deve entrar um por vez. A bancada precisa ensinar diagnóstico, não produzir um espectro impossível de interpretar.

## 11. Preparação dos rolamentos defeituosos

### Fontes aceitáveis

1. Rolamentos retirados de serviço com dano documentado.
2. Rolamentos novos com defeito introduzido por processo controlado no SENAI.
3. Rolamentos secos, contaminados ou com folga, preparados de forma repetível.

### Cuidados

- Fotografar o defeito antes da montagem.
- Medir e registrar posição e tamanho aproximado.
- Limpar partículas soltas.
- Padronizar quantidade e tipo de graxa.
- Não usar esmerilhadeira de forma improvisada em rolamento montado sem controle de calor e contaminação.
- Não destruir o rolamento em alta rotação para “ver até onde aguenta”.
- Guardar cada cartucho em caixa identificada, com ficha própria.

### Lubrificação

Para comparação justa:

- mesmo tipo de graxa;
- mesma massa de graxa, pesada;
- mesmo procedimento de distribuição;
- mesmo tempo de amaciamento;
- temperatura ambiente registrada.

Rolamento aberto facilita inspeção e contaminação controlada, mas exige guarda eficiente para conter graxa e partículas. Rolamento vedado 2RS é mais limpo, porém dificulta preparar defeitos e padronizar lubrificação.

## 12. Módulo de fluxo de ar

### Ventoinha

Ventoinhas Antminer comuns têm formato aproximado de **120 × 120 × 38 mm**, alimentação de 12 V e versões de quatro fios com PWM e tacômetro. Corrente e rotação variam muito por modelo; a etiqueta da peça real manda no dimensionamento.

Montagem:

- suporte com coxins para reduzir transmissão de vibração;
- grade de proteção dos dois lados;
- conector acessível e identificado;
- fusível próprio;
- nenhuma alimentação pelo ESP32, ECU ou porta USB.

### Plenum e colmeia

- Plenum de aproximadamente 180 mm de comprimento.
- Transição suave da saída da ventoinha para a seção de 150 × 150 mm.
- Colmeia com células de aproximadamente 6 mm e comprimento de 60 mm.
- Duas telas finas após a colmeia.
- Junta flexível entre ventoinha/plenum e duto transparente.

### Seção de teste

- Tubo ou caixa transparente de policarbonato/acrílico de 4 mm.
- Comprimento do trecho transparente: 582 mm nesta implantação (ventoinha, plenum e colmeia ocupam o restante; ver `04-desenho-cotado/05-base-duto-guardas-corte.svg`).
- Cassetes removíveis para obstáculos:
  - flange;
  - junta intrusiva;
  - placa de orifício;
  - válvula borboleta;
  - curva ou redução.
- Damper com eixo externo e sensor TPS.
- Tomadas de pressão antes e depois do obstáculo.
- Sensor IAT na entrada.
- Fios de lã, grade de filamentos ou névoa adequada para visualização.
- Iluminação lateral por fita LED fora do fluxo principal.

### Leitura física honesta

Em duto de 150 mm, mesmo velocidade média baixa pode produzir Reynolds alto quando calculado pelo diâmetro hidráulico do duto. Por isso a demonstração deve falar em:

- escoamento ordenado;
- transição;
- escoamento turbulento;
- separação e esteira atrás do obstáculo.

Também é útil calcular o Reynolds da célula da colmeia. Para célula de 6 mm:

| Velocidade média | Vazão aproximada | Reynolds da célula |
|---:|---:|---:|
| 0,5 m/s | 40 m³/h | 192 |
| 1,0 m/s | 81 m³/h | 385 |
| 2,0 m/s | 162 m³/h | 769 |
| 3,0 m/s | 243 m³/h | 1.154 |
| 5,0 m/s | 405 m³/h | 1.923 |
| 8,0 m/s | 648 m³/h | 3.077 |

A imagem dos filamentos, a perda de carga e o cálculo precisam contar a mesma história.

## 13. Sensores: montagem mecânica

### Rotação do eixo

Opções:

- sensor Hall automotivo lendo roda dentada de 12 dentes com uma falha de referência;
- sensor indutivo com alvo metálico;
- sensor óptico reflexivo com marca no eixo.

Requisitos:

- suporte rígido e ajustável;
- folga sensor/alvo medida com calibre;
- cabo afastado da correia;
- marca de fase para relacionar vibração e posição angular.

### Temperatura

- Sensor ECT ou termopar em boss do cartucho.
- Ponta próxima ao anel externo, sem tocar partes girantes.
- Pasta térmica e aperto repetível.
- Sensor ambiente separado para compensação.

### Sensor de detonação

- Superfície plana usinada no cartucho.
- Prisioneiro ou parafuso central conforme o sensor.
- Torque de aperto registrado.
- Cabo curto, blindado quando necessário e com alívio de tração.

### Celular com Phyphox

- Berço rígido preso ao cartucho ou a suporte solidário ao cartucho.
- Batentes mecânicos para repetir posição e orientação.
- Marca de orientação do celular.
- Massa do celular e do suporte registrada.
- Cabo com folga controlada para não puxar o cartucho.

Celular solto com fita adesiva muda de posição a cada ensaio e destrói a repetibilidade.

### Pressão e posição no duto

- MAP ou manômetro em U ligado às tomadas de pressão.
- Mangueiras curtas, sem dobras e sem pontos baixos com condensado.
- TPS acoplado ao eixo do damper com folga mínima.
- Batentes mecânicos de damper aberto/fechado.

## 14. Guardas e segurança mecânica

A bancada deve nascer com proteção, não recebê-la no fim como enfeite.

### Proteções mínimas

- Guarda fixa ou móvel intertravada sobre correia e polias.
- Guarda transparente sobre eixo, disco de desbalanceamento e cartucho.
- Proteção nas extremidades do eixo.
- Grade dos dois lados da ventoinha.
- Parada de emergência física acessível ao operador.
- Intertravamento da porta principal: abriu, o acionamento perigoso para; fechar a porta não deve religar sozinho.
- Limite mecânico e eletrônico de rotação.
- Batente de carga em 250 N.
- Travas para alavanca e mola durante manutenção.

A NR-12 trata proteções fixas, proteções móveis e dispositivos de segurança interligados como parte do sistema de segurança da máquina. A aplicação concreta à bancada deve passar por análise de risco do SENAI e dos responsáveis pelo laboratório.

### Regras de operação

- Troca de cartucho somente com motor desligado, eixo parado e carga liberada.
- Nenhum ajuste de correia, sensor ou massa de desbalanceamento com eixo girando.
- Roupa solta, cordões e cabelos afastados.
- Proteção auditiva quando a ventoinha estiver em alta rotação.
- Primeira partida de cada configuração em rotação baixa, com guarda fechada.
- Parar imediatamente se houver ruído de impacto, aquecimento rápido, cheiro, fumaça, afrouxamento ou vibração crescente.

## 15. Lista mecânica de materiais

| Item | Especificação de referência | Qtd. | Origem provável |
|---|---|---:|---|
| Tubo quadrado | 40 × 40 × 2 mm | conforme corte | compra |
| Placa de aço | 6–8 mm | 1 conjunto | compra/usinagem |
| Motor | máquina de lavar, identificado, com tacômetro se universal | 1 | reaproveitado |
| Polia do motor | Ø60 mm, furo conforme eixo | 1 | compra/usinagem |
| Polia conduzida | Ø160 mm, furo Ø25 mm | 1 | compra/usinagem |
| Correia | poli-V ou perfil A, comprimento próximo de 836 mm | 1 | compra |
| Eixo | escalonado Ø25/Ø20 mm, comprimento aprox. 700 mm | 1 | usinagem |
| Mancais de apoio | UCP205 | 2 | compra |
| Rolamentos de teste | 6305, condições diferentes | 4–6 | compra/reaproveitado |
| Buchas de cartucho | furo Ø20, externo Ø25, flange Ø38 | 4–6 | usinagem |
| Carcaças de cartucho | furo Ø62 mm, bipartidas | 4–6 | usinagem |
| Alavanca de carga | relação aprox. 3:1 | 1 | fabricação |
| Mola calibrada | faixa compatível com 0–90 N no lado da mola | 1 | compra |
| Célula/dinamômetro | 0–300 N ou faixa equivalente | 1 | compra |
| Disco de desbalanceamento | Ø120 mm, furos em r40 mm | 1 | usinagem |
| Massas de desbalanceamento | 5, 10 e 20 g | 1 jogo | fabricação |
| Ventoinha Antminer | aprox. 120 × 120 × 38 mm, etiqueta confirmada | 1 | reaproveitada |
| Colmeia | células aprox. 6 mm, comprimento 60 mm | 1 | compra/fabricação |
| Duto transparente | 150 × 150 mm, trecho transparente de 582 mm | 1 | fabricação |
| Obstáculos do duto | flange, junta, orifício, damper | 1 jogo | fabricação |
| Guarda transparente | policarbonato, estrutura metálica | 1 conjunto | fabricação |
| Parafusos, calços, chavetas | M6–M12, calços de aço | 1 jogo | compra |

## 16. Sequência de montagem

### Etapa 1 — estrutura

1. Cortar e soldar o quadro.
2. Verificar esquadro e torção.
3. Fixar placa superior.
4. Instalar pés niveladores.
5. Marcar linhas de centro do eixo, motor e duto.

### Etapa 2 — eixo e apoios

1. Usinar eixo e buchas.
2. Montar polia e disco de desbalanceamento sem massas.
3. Posicionar UCP205 sobre blocos.
4. Alinhar eixo com relógio comparador.
5. Calçar apoios até reduzir batimento e esforço de giro.
6. Apertar fixações e repetir medição.

### Etapa 3 — motor e correia

1. Montar berço deslizante do motor.
2. Instalar polias.
3. Alinhar faces.
4. Instalar correia.
5. Tensionar pelo trilho e marcar posição.
6. Girar manualmente e procurar contato, ruído ou ponto duro.

### Etapa 4 — cartucho e carga

1. Montar rolamento saudável na bucha e carcaça.
2. Deslizar cartucho sobre o munhão final.
3. Travar axialmente e apertar bucha.
4. Instalar braços-guia.
5. Montar alavanca, mola e medidor de força.
6. Calibrar carga com massas conhecidas.
7. Ajustar batente de 250 N.

### Etapa 5 — duto

1. Montar ventoinha com coxins e grades.
2. Instalar plenum, colmeia e telas.
3. Fixar duto transparente em suportes independentes.
4. Instalar cassetes de obstáculos e damper.
5. Ligar tomadas de pressão e sensores.
6. Testar vazamentos e vibração transmitida à base.

### Etapa 6 — guardas e sensores

1. Instalar guarda da correia.
2. Instalar guarda transparente do eixo/cartucho.
3. Montar sensor de rotação, temperatura, knock e berço do celular.
4. Passar cabos por canaleta, longe de partes móveis.
5. Testar parada de emergência e intertravamento.

## 17. Comissionamento mecânico

Antes de qualquer defeito, a bancada precisa provar que sabe ser saudável.

### Verificações sem energia

- eixo gira manualmente sem ponto duro;
- cartucho não encosta na guarda;
- alavanca não cai sobre o cartucho;
- correia não raspa;
- parafusos e massas estão travados;
- marcas testemunha alinhadas;
- duto não transmite vibração óbvia ao cartucho.

### Primeira partida

1. Rolamento saudável.
2. Carga de 50 N.
3. Rotação de 600 rpm.
4. Guarda fechada.
5. Observar ruído, temperatura, vibração e corrente.
6. Subir para 900, 1.200, 1.500 e 1.800 rpm em degraus.
7. Repetir com 100, 150 e 200 N.
8. Registrar linha de base completa.

### Critérios de aceitação iniciais

- Sem contato mecânico indevido.
- Sem afrouxamento após o ensaio.
- Temperatura estabiliza em cada condição.
- Espectro saudável repetível entre montagens do mesmo cartucho.
- BPFO/BPFI do rolamento saudável não dominam o espectro.
- Troca de cartucho não exige desmontar apoios ou correia.
- Carga indicada confere com calibração dentro da tolerância definida no protocolo.

## 18. Matriz mínima de ensaios

| Condição | Rotações | Cargas | Objetivo |
|---|---|---|---|
| Saudável | 600, 900, 1.200, 1.500, 1.800 rpm | 50, 100, 150, 200 N | linha de base |
| Pista externa | 900, 1.200, 1.500 rpm | 50, 100, 200 N | BPFO e harmônicos |
| Pista interna | 900, 1.200, 1.500 rpm | 50, 100, 200 N | BPFI e bandas laterais |
| Seco/contaminado | 900, 1.200 rpm | 50, 100 N | ruído amplo e temperatura |
| Desbalanceamento | 900, 1.200, 1.500 rpm | 100 N | assinatura 1× |
| Pé manco/desalinhamento | 900, 1.200 rpm | 100 N | 1×/2× e resposta ao calço |
| Fluxo ordenado | ventoinha baixa/média | sem obstáculo | filamentos e perda de carga |
| Fluxo turbulento | ventoinha alta | obstáculo/damper | separação, esteira e ΔP |

Cada condição deve ter pelo menos três repetições. Sem repetição, não há como separar defeito de acidente de montagem.

## 19. O que pode ser upcycle e o que não deve ser improvisado

### Bom upcycle

- motor de máquina de lavar identificado e testado;
- ventoinha e controladora Antminer;
- carcaça, chicote, relés e sensores automotivos;
- rolamentos retirados de serviço com histórico;
- estrutura metálica reaproveitada, se estiver íntegra;
- dissipadores e chapas de mineradora como suportes e blindagens.

### Não improvisar

- eixo torto ou com assento danificado;
- mancais de apoio defeituosos;
- guarda frágil ou removível sem ferramenta/intertravamento;
- mola de carga sem contenção;
- massa de desbalanceamento presa só com fita ou cola;
- polia trincada;
- correia ressecada;
- celular solto sobre o cartucho;
- motor universal sem controle e sem limite de rotação.

A pegada upcycle fica mais forte quando as peças reaproveitadas fazem o trabalho para o qual nasceram. A precisão vem da arquitetura, da calibração e da repetibilidade.

## 20. Decisões que dependem da peça real

Antes de cortar metal, confirmar:

1. tipo, modelo, tensão, corrente e tacômetro do motor;
2. diâmetro e comprimento do eixo do motor;
3. modelo, corrente, pinagem e sentido da ventoinha Antminer;
4. fabricante exato dos rolamentos 6305 e UCP205;
5. disponibilidade de torno, fresa e solda no SENAI;
6. espaço real de bancada e transporte;
7. exigências do laboratório para guarda, intertravamento e parada de emergência.

Com essas respostas, o próximo passo natural é transformar este memorial em desenho cotado: vista superior, vista lateral, corte do cartucho, lista de corte e lista de compras.
