# Memorial de cotas, tolerâncias e medições — desenho cotado Rev. A

**Data:** 2026-12-19  
**Unidade:** mm, salvo indicação contrária  
**Status:** referência de fabricação assistida; confirmar peças reais antes de cortar, furar ou usinar.

## 1. Sistema de coordenadas

Origem no canto frontal esquerdo da base.

- X: esquerda → direita, 0 a 1.150;
- Y: frente do operador → trás, 0 a 650;
- Z: piso/base inferior → cima, envelope até 680.

## 2. Cotas principais do conjunto

| Elemento | Cota/coordenada |
|---|---|
| Base | 1.150 × 650 |
| Altura total de envelope | 680 |
| Face superior da placa mecânica | Z=180 |
| Centro do eixo do motor | X da polia=360; Y=150; Z=285 |
| Centro do eixo principal | Y=390; Z=285 |
| Polia do motor | Ø60; centro X=360, Y=150 |
| Polia conduzida | Ø160 × 30 de largura; centro X=360, Y=390 |
| Distância entre centros das polias | 240 em Y |
| Relação de transmissão | 60/160 = 0,375 |
| Correia | comprimento aproximado 836; confirmar perfil e polias reais |
| Apoio UCP205 nº 1 | centro X=560, Y=390, Z=285 |
| Apoio UCP205 nº 2 | centro X=800, Y=390, Z=285 |
| Vão entre apoios | 240 |
| Disco de desbalanceamento | Ø120 × 16; centro X=680; furos em r=40 |
| Rolamento de teste 6305 | centro X=960, Y=390, Z=285 |
| Balanço apoio 2 → rolamento teste | 160 |
| Extremidade direita do eixo | X=1.010 |
| Duto | X=220–1.080; Y=445–595; Z=425–575 |
| Seção nominal do duto | 150 × 150 |

## 3. Eixo principal

Comprimento total: **700**, de X=310 a X=1.010.

| Trecho/elemento | Posição global X | Posição local desde a ponta esquerda | Dimensão |
|---|---:|---:|---|
| Extremidade esquerda | 310 | 0 | — |
| Centro da polia conduzida | 360 | 50 | polia Ø160 × 30 |
| Centro do apoio 1 | 560 | 250 | UCP205 |
| Centro do disco | 680 | 370 | Ø120 × 16 |
| Centro do apoio 2 | 800 | 490 | UCP205 |
| Início do munhão final | 935 | 625 | transição Ø25 → Ø20 |
| Centro do rolamento teste | 960 | 650 | 6305 |
| Extremidade direita | 1.010 | 700 | retenção axial |

Geometria:

- trecho principal Ø25 de X=310 a X=935;
- munhão final Ø20 × 75 de X=935 a X=1.010;
- chaveta da polia indicada como 8 × 7 × 28, a confirmar com polia e processo;
- centros de usinagem preservados;
- batimento radial alvo no munhão menor que 0,05;
- batimento da polia menor que 0,10;
- cantos quebrados e assentos sem rebarba;
- marca angular no eixo, bucha e cartucho.

Assentos Ø25 dos insertos UC205 devem ser fechados conforme o inserto real e recomendação do fabricante. Não usinar por hábito sem medir o inserto comprado.

## 4. Mancais UCP205 e pedestais

Dimensões nominais de catálogo usadas no desenho:

| Grandeza UCP205 | Valor nominal |
|---|---:|
| Furo do inserto | Ø25 |
| Altura da base ao centro | 36,5 |
| Comprimento da base | 140 na direção Y |
| Largura da carcaça | 38 na direção X |
| Distância entre furos | 105 na direção Y |
| Furo/rasgo | Ø13 |
| Parafuso | M10 |
| Altura total aproximada | 70 |

Orientação: eixo ao longo de X; base do UCP205 alongada em Y; furos em Y=337,5 e Y=442,5 para centro em Y=390.

Pedestal de referência:

- 70 em X × 170 em Y × 68,5 em Z;
- placa mecânica em Z=180;
- topo do pedestal em Z=248,5;
- centro do eixo em Z=248,5 + 36,5 = 285;
- calços finos de aço para nivelamento;
- sem borracha macia sob os mancais.

A altura final do pedestal deve absorver placa, mancal e calços reais. Se o UCP205 comprado tiver altura de centro diferente, recalcular o pedestal; não forçar o eixo para a cota.

## 5. Cartucho do rolamento de teste

Rolamento nominal **6305: 25 × 62 × 17**.

### Bucha interna

| Grandeza | Cota |
|---|---:|
| Furo | Ø20, deslizante controlado sobre o munhão |
| Diâmetro externo | Ø25 |
| Comprimento total | 30 |
| Flange | Ø38 × 6 |
| Posição global da bucha | X=945,5–975,5 |
| Posição do flange | X=945,5–951,5 |
| Posição do 6305 | X=951,5–968,5 |

O desenho indica **Ø25 k5** como referência inicial para o assento do anel interno girante. Confirmar com fabricante do rolamento, material da bucha, método de montagem e necessidade de troca repetida dos cartuchos. Se k5 dificultar a preparação dos cartuchos, o ajuste deve ser revisto conscientemente, não alargado no improviso.

### Carcaça externa

| Grandeza | Cota |
|---|---:|
| Bloco bipartido | 96 em Y × 96 em Z × 44 em X |
| Posição global | X=938–982; Y=342–438; Z=237–333 |
| Furo do anel externo | Ø62 H7 inicial |
| Retenção axial | ombro/tampa dos dois lados |
| Linha de partição | horizontal em Z=285 |
| Carga | face superior plana em Z=333 |

A retenção axial não deve esmagar o rolamento nem impedir sua acomodação. Marcas testemunha em eixo, bucha, anel interno, anel externo e carcaça.

Sensores:

- knock em face plana usinada, com torque de aperto registrado;
- temperatura próxima ao anel externo, sem tocar parte girante;
- berço do celular com batentes de posição e orientação;
- cabos com alívio de tração e sem puxar o cartucho.

## 6. Alavanca de carga

Geometria fechada nesta revisão:

| Ponto | X global | Distância ao pivô |
|---|---:|---:|
| Mola/célula | 800 | 240 |
| Haste de carga sobre cartucho | 960 | 80 |
| Pivô | 1.040 | 0 |

Relação geométrica:

```text
240 / 80 = 3,0
carga no cartucho ≈ 3 × força na mola
```

Alavanca em Z=430; face superior do cartucho em Z=333; haste de carga com 97 entre alavanca e cartucho, antes de descontar assentos e articulações reais.

Forças aproximadas:

| Carga no cartucho | Força na mola |
|---:|---:|
| 50 N | 17 N |
| 100 N | 33 N |
| 150 N | 50 N |
| 200 N | 67 N |
| 250 N | 83 N |

Calibrar com célula de carga ou massas conhecidas. Atrito de guias, articulações e haste entra na calibração.

Requisitos:

- batente mecânico em 250 N;
- trava da alavanca para troca de cartucho;
- mola contida;
- liberação de carga sem mão dentro da guarda;
- cartucho flutuante em braços articulados/flexuras, não parafusado rigidamente à base.

## 7. Base e estrutura

- Quadro em tubo quadrado 40 × 40 × 2.
- Placa mecânica de 8, face superior em Z=180.
- Placa de referência aproximada: X=60–1.090, Y=60–590, ou seja, 1.030 × 530.
- Travessas sob motor, apoios e poste do pivô.
- Pés niveladores rígidos para operação.
- Rodízios, se existirem, só para transporte.
- Módulos mecanicamente separados: acionamento/eixo, duto e eletrônica.

Lista de corte inicial está na Folha 5. Ela é ponto de partida para orçamento e conferência, não ordem de corte.

## 8. Duto de ar

Implantação cotada:

| Trecho | X global | Comprimento |
|---|---:|---:|
| Ventoinha Antminer | 220–258 | 38 |
| Plenum | 258–438 | 180 |
| Colmeia | 438–498 | 60 |
| Duto transparente | 498–1.080 | 582 |
| Total | 220–1.080 | 860 |

Seção nominal 150 × 150; Y=445–595; Z=425–575.

Correção importante: o memorial anterior mencionava comprimento útil aproximado de 700 para o duto transparente. Com as coordenadas e trechos acima, o trecho transparente resultante é **582**. Para obter 700 de trecho transparente mantendo ventoinha, plenum e colmeia, seria preciso alongar a implantação em 118 ou redesenhar os trechos anteriores.

Detalhes:

- colmeia com células aproximadas de 6 e comprimento 60;
- duas telas finas após a colmeia;
- junta flexível entre ventoinha/plenum e duto;
- cassetes de obstáculo removíveis;
- damper com TPS e batentes;
- tomadas de pressão antes e depois do obstáculo;
- IAT na entrada;
- grade dos dois lados da ventoinha;
- parede transparente de 4; registrar medida interna real após fabricação.

## 9. Guardas e segurança

Envelope mínimo a detalhar com o laboratório:

- guarda da correia e polias;
- guarda transparente do eixo, disco e cartucho;
- proteção das extremidades do eixo;
- grades da ventoinha;
- E-stop físico acessível;
- intertravamento da porta principal;
- limite de rotação;
- batente de carga em 250 N;
- travas de alavanca/mola para manutenção.

Este desenho não declara conformidade com NR-12. A solução final depende de análise de risco, regras do SENAI e responsáveis pelo laboratório.

## 10. Tolerâncias gerais sugeridas

Para dimensões sem tolerância específica, usar como ponto de partida classe média de fabricação mecânica, compatível com o processo do laboratório. Cotas funcionais abaixo mandam sobre a tolerância geral:

| Característica | Critério inicial |
|---|---|
| Posição dos centros dos apoios | conferir alinhamento com relógio comparador após montagem |
| Altura do centro do eixo | Z=285 após calços, sem forçar o eixo |
| Batimento do munhão Ø20 | < 0,05 |
| Batimento da polia Ø160 | < 0,10 |
| Furo da carcaça do cartucho | Ø62 H7 inicial |
| Assento da bucha para 6305 | Ø25 k5 inicial, confirmar |
| Furo da bucha | Ø20 deslizante controlado, sem folga perceptível em operação |
| Paralelismo das faces do cartucho | suficiente para retenção axial sem cunhar o rolamento |
| Posição das tomadas do duto | registrar X real após fabricação |
| Carga indicada | calibrar; não confiar só na relação 3:1 |

## 11. Medições obrigatórias antes de liberar fabricação

### Motor

- fabricante/modelo;
- tensão, corrente e tipo;
- dimensões do corpo;
- diâmetro e comprimento do eixo;
- posição dos pés/furos;
- tacômetro e controlador;
- sentido de rotação;
- ventilação e acesso às escovas, se universal.

### Rolamentos e mancais

- fabricante/modelo do UCP205;
- base, largura, furos e altura de centro reais;
- fabricante/modelo do 6305;
- folga interna;
- largura real;
- geometria interna para frequências características.

### Ventoinha e duto

- dimensões reais da ventoinha;
- corrente e pinagem;
- lógica PWM e pulsos do tacômetro;
- espaço para plenum, colmeia, damper e tomadas;
- material transparente disponível e espessura real.

### Laboratório

- espaço de bancada e transporte;
- processos de corte, solda e usinagem;
- exigências de guarda, intertravamento e E-stop;
- alimentação elétrica disponível;
- nível de ruído aceitável.

## 12. Pontos de parada para conferência

1. Antes de cortar a base: conferir envelope do motor e espaço do laboratório.
2. Antes de furar pedestais: medir UCP205 real.
3. Antes de usinar eixo/buchas: medir insertos, 6305 e polias.
4. Antes de fechar a carcaça do cartucho: testar ajuste do anel externo e retenção axial.
5. Antes da primeira partida: guardas, E-stop, intertravamento, batente de carga e limite de rotação testados.
6. Antes do primeiro ensaio válido: linha de base saudável repetível e calibração de carga registrada.
