# Quais ideias das duas listas a bancada upcycle viabiliza?

**Data:** 2026-12-19  
**Pergunta:** das ideias iniciais das duas listas, quais esta bancada viabilizaria, mesmo com adaptações?

## Resposta curta

A bancada não viabiliza “tudo”. Ela viabiliza muito bem as ideias que compartilham um destes três núcleos:

1. **máquina rotativa real** — eixo, rolamento, carga, desalinhamento, lubrificação, vibração, som, temperatura e corrente;
2. **escoamento de ar instrumentado** — ventoinha, duto, damper, obstáculo, ΔP, vazão estimada/medida, Reynolds e visualização;
3. **instrumentação + decisão** — ECU/ESP32, sensores automotivos, Phyphox/FFT, registro, linha de base, alarmes, playbook, modo cego e gêmeo virtual.

Quando a ideia precisa de outro fenômeno físico central — corrosão, polímero fundido, separação líquido-líquido, torque de flange, silo, amina, parafina — a bancada vira só plataforma de aquisição. Isso pode ajudar, mas não é a mesma coisa que viabilizar a ideia.

## Classificação usada

- **Direta:** a bancada atual já contém o fenômeno e a cadeia de medição principal.
- **Adaptação pequena:** entra um módulo encaixável, sensor ou cartucho, sem trocar o coração da bancada.
- **Adaptação maior:** precisa trocar o módulo físico principal; reaproveita eletrônica, registro, playbook e parte da estrutura.
- **Não honesta como “viabilizada”:** só reaproveita aquisição/telão; o experimento real seria outro.

## Lista 1 — 48 ideias

### Diretas ou quase diretas

| Ideia | Como a bancada viabiliza | Adaptação |
|---|---|---|
| **A3 — A válvula com memória** | Damper do duto com TPS vira válvula com atrito/histerese; ESP32 comanda posição, TPS mede posição real, ΔP/vazão mostram ciclo-limite. | Freio ajustável no eixo do damper e malha PI de posição/vazão. |
| **A5 — Totalizador fantasma** | Pulsos do tacômetro da ventoinha/eixo, vibração e ruído podem gerar contagem sem escoamento real; comparar totalizado × referência independente. | Referência de vazão/volume e injeção controlada de vibração/ruído. |
| **A12 — Chuva de alarmes, operador cego** | A bancada já tem processo real, alarmes, playbook, telão e controle de videogame; dá para medir tempo de resposta e erro humano sob carga de alarmes. | Roteiro de distúrbios e participantes; racionalização de alarmes ligável/desligável. |
| **C6 — Autópsia do óleo** | Na versão rolamento: graxa/óleo novo, degradado e contaminado; temperatura, vibração, torque/corrente e inspeção da amostra. | Cartuchos com lubrificante controlado e testes simples da amostra. Não substitui análise laboratorial completa. |
| **D2 — Placa de orifício danificada** | Cassetes de obstáculo no duto com orifício íntegro, arredondado, obstruído e desalinhado; ΔP × vazão de referência. | Medição independente de vazão e placas intercambiáveis. Em ar, não prova medição fiscal em líquido, mas mede o erro geométrico. |
| **D5 — Surge de compressor sem compressor industrial** | Ventoinha + plenum + damper pode mapear instabilidade/stall de ventilador, precursor de pressão e custo de reciclo/bypass. | Volume pulmão, bypass/reciclo e medição de pressão/vazão. Chamar de surge/stall de ventilador, sem fingir compressor industrial. |

### Adaptação pequena: módulo encaixável

| Ideia | Módulo que entra | O que a bancada já entrega |
|---|---|---|
| **A1 — Nível sobe enquanto tanque esvazia** | Tanque transparente, linhas de impulso e sensor DP de baixa faixa. | Registro, alarme, referência visual/balança, playbook e comparação indicação × verdade. |
| **A2 — Analisador que controla o passado** | Tanque de mistura, bomba de amostra, linhas de comprimentos diferentes e sensor de condutividade/cor. | Controle, registro de tempo morto, PI, alarmes e gêmeo virtual. |
| **A4 — Termopoço mede a si mesmo** | Termopares/ECT com montagens diferentes no cartucho ou no duto aquecido. | Degrau térmico, registro rápido, comparação sensor nu × montado e efeito no controle. |
| **A7 — Detector no lugar certo, nuvem no lugar errado** | Câmara transparente, CO₂ como traçador pesado e sensores em posições diferentes. | Ventoinha/ventilação, registro de tempo até alarme e mapa de posições. |
| **A8 — Inertização aprovada na saída, reprovada no fundo** | Vaso/câmara com ramal morto, CO₂ e sensores NDIR na saída e no ponto morto. | Purga com ar, ciclos, registro e decisão por pior ponto. Sem NDIR nos dois pontos, não testa a tese. |
| **A10 — Válvula de alívio que bate os dentes** | Reservatório de ar de baixa pressão certificado, válvula ajustável e restrições de entrada. | Pressão, microfone/acelerômetro, FFT e registro de chatter. |
| **A11 — SIS que vota contra si mesmo** | Três sensores de princípios diferentes sobre a mesma variável da bancada. | Lógica de votação, bypass temporizado, falha sob demanda e desligamento espúrio sem reivindicar SIL. |
| **B5 — Fluidização pulsada contra canalização** | Coluna transparente com sólido no lugar de um trecho do duto. | Ventoinha Antminer, PWM/pulso por ESP32, ΔP, imagem/mistura e mesma vazão média. É uma das adaptações mais naturais. |
| **B6 — Secador de ar por adsorção regenerável** | Cartucho de sílica no duto e sensor de umidade. | Ar úmido, breakthrough, regeneração com ar quente e energia medida. |
| **B8 — Torre de resfriamento híbrida** | Recheio molhado, spray, reservatório e radiador seco em bypass. | Ventoinha variável, temperatura, umidade, energia e curva água × energia. |
| **B10 — Cavitação ouvida antes da bomba perder desempenho** | Bomba 12 V, circuito de água e estrangulamento na sucção. | Microfone/knock, FFT, corrente, pressão e comparação limiar acústico × hidráulico. A cadeia acústica já nasce na bancada. |
| **C10 — Respiro do tanque** | Minitanques com ciclo térmico e válvulas P/V simplificadas. | Temperatura, pressão, massa/perda, ventilação e cálculo de extrapolação declarado. |
| **C11 — Câmera térmica mente** | Câmera térmica e superfícies com emissividades diferentes no cartucho/duto aquecido. | ECT/termopar de referência, aquecimento por atrito/carga e protocolo de correção. Sem câmera, não entra. |
| **D1 — Pig transparente** | Tubo transparente com restrição e cápsula com ímã/IMU. | Sensores de passagem, ΔP, tempo e erro de localização. Melhor em tubo dedicado que no duto quadrado. |
| **D4 — Leito gotejante mal molhado** | Coluna com recheio, distribuidor e coleta setorizada. | Ar pelo duto/ventoinha, ΔP, imagem do corante e distribuição por setor. |
| **D6 — Demister que vira fonte de arraste** | Gerador de névoa, malhas intercambiáveis e coleta de arraste. | Ventoinha, duto, ΔP, velocidade e pesagem do coletado. |

### Adaptação maior: troca o coração físico

Estas ideias podem usar ECU/ESP32, registro, telão e playbook, mas o módulo experimental principal seria outro:

- **A6 pH calibrado, amostra mentirosa** — precisa química/eletrodo/titulação.
- **A9 estática em líquido** — precisa circuito de óleo, copo de Faraday e eletrômetro.
- **A13 golpe de aríete** — precisa linha de água e transdutor rápido; a bancada ajuda no registro, não no fenômeno.
- **A14 interface óleo/água** — precisa separador e emulsão.
- **B1 incrustação reversível com CO₂** — precisa trocador e química de carbonato.
- **B2 desemulsificação acústica** — precisa emulsão e fonte acústica adequada.
- **B3 espuma que concentra** — precisa coluna de espuma e análise de concentração.
- **B4 flooding por molhabilidade** — precisa coluna contracorrente gás-líquido e recheio tratado.
- **B7 purgador transparente pelo som** — a parte acústica aproveita, mas precisa câmara de condensado/boia.
- **B9 severe slugging** — precisa riser ar/água.
- **B11 RTD com agitação reversa** — precisa tanque agitado e traçador.
- **B12 hidrociclone** — precisa hidrociclone e circuito de sólidos/líquido.
- **B13 condensação em gotas** — precisa placa resfriada e vapor controlado.
- **C1 corrosão sob isolamento** — precisa cupons, isolamento e ciclos de molhamento.
- **C2 parafuso que mente** — precisa flange, torque, junta e ciclos térmicos/pressão.
- **C3 LDAR honesto** — precisa fonte de vazamento controlada e detector apropriado.
- **C4 pellet fugitivo** — precisa pellets, varredura e balanço de massa ambiental.
- **C5 DSC de pobre** — precisa amostras de polímero e ciclo térmico controlado.
- **C7 selo mecânico** — o eixo ajuda, mas precisa selo, faces e vazamento medido.
- **C8 proteção catódica** — precisa célula eletroquímica.
- **C9 estática em grânulos** — precisa transferência de grânulos e medição de campo/carga.
- **C12 trinca no pé da solda** — o motor poderia acionar flexão cíclica, mas o corpo de prova e a inspeção são outro projeto.
- **C13 amostra que mente** — precisa tanque estratificado e amostragem.
- **D3 dedo frio de parafina** — precisa óleo/parafina e cold finger.
- **D7 silo que segrega** — precisa silo e pellets/finos.
- **D8 espuma em amina/TEG** — precisa coluna de borbulhamento e química de absorção.

## Lista 2 — por repositório/site

### Diretas

| Origem na Lista 2 | Ideia | Por que encaixa |
|---|---|---|
| **Bancada de Rolamentos** | O simulador acerta o mundo real? | É literalmente a bancada: assinatura real × sintética, diagnóstico cego, cartuchos saudáveis/defeituosos. |
| **Bancada de Rolamentos** | Graxa demais também falha | Cartuchos com massa de graxa controlada; temperatura, vibração e corrente/torque. |
| **Bancada de Rolamentos** | Desalinhamento progressivo | Calços medidos nos apoios, soft foot, vibração 1×/2×, temperatura e critério de correção. |
| **Manutenção** | Sensor barato contra referência | Celular/Phyphox, knock automotivo, ECT/IAT/MAP/TPS e ESP32 contra referência independente. |
| **Manutenção** | Falso alarme custa quanto? | Mesmo sinal real, limiares diferentes, alarme falso × falha perdida × custo declarado. |
| **Manutenção** | RUL sem IA mágica | Degradação controlada de rolamento/graxa/filtro do duto; tendência simples prevê troca antes do limiar. |
| **Planta Virtual** | Model mismatch como produto | Gêmeo virtual prevê BPFO/BPFI, temperatura, ΔP e Reynolds; bancada mede e entrega mapa de erro. |
| **Planta Virtual** | Sensor virtual sob julgamento | Estimar carga, vazão ou defeito por modelo e confrontar com sensor escondido de referência. |
| **Editor de Fluxograma** | Partida/parada segura com erro induzido | Fluxograma vivo guia sequência; erro fora de ordem é detectado antes do estado perigoso simulado. |
| **Editor de Fluxograma** | HAZOP que acontece | Bloquear damper, remover guarda simulada, inverter sensor ou fechar saída e executar consequência segura. |
| **Laboratórios Virtuais** | Virtual contra real | Bancada de Rolamentos sintética × bancada física; divergência explicada por premissa do modelo. |
| **Radar de Inovação** | TRL honesto / experimento de morte rápida | Camada de método sobre qualquer ensaio da bancada, com critério prévio de abandono. |

### Adaptação pequena

| Origem | Ideia | Adaptação |
|---|---|---|
| **Caderno** | Diâmetro econômico com energia medida | Trechos de duto/obstáculos diferentes, wattímetro da ventoinha e custo de ciclo de vida declarado. |
| **Caderno** | NPSH/cavitação ouvida | B10 com bomba e circuito de água. |
| **Caderno** | Placa de orifício danificada | D2 no duto com vazão de referência. |
| **Planta Virtual** | Propagação de distúrbio entre unidades | Pulso de carga/rotação/fluxo atravessa motor → eixo → cartucho → playbook; medir atraso e amplificação. |
| **Playbooks de Ativo** | SIS, respiro de tanque, LDAR | A11/C10 com módulos; C3 só com fonte/detector adequados. |
| **Fontes Industriais** | Reproduzir para desconfiar / benchmark de sensor | Dataset próprio da bancada comparado a fonte aberta e referência declarada. |
| **UMI/Bancada Industrial** | Propriedade medida contra tabela | Densidade/viscosidade do ar por temperatura/pressão, Reynolds e ΔP confrontados com tabela/modelo. |
| **UMI/Bancada Industrial** | Norma sem bancada é opinião | Repetibilidade entre operadores na montagem do cartucho, posição do celular e leitura do playbook. |
| **Simulados/Central de Estudos** | Erro conceitual vira bancada | Questões de rolamento/fluxo/alarmes viram pré/pós-teste com a bancada real. |
| **Vagas/IndústriaEDU/SINPAC** | Competência, matriz CNCT/NR, anti-repetição | Camadas de justificativa e evidência; não são o fenômeno do projeto. |

### Não vira projeto só por estar na bancada

Portal raiz, Recursos O&G, Carreiras e Bolsas, Catálogo de Cursos, Portal Rede Federal, Eventos Industriais, Simulador de Rotas e Levantamento de Literatura de Rotas continuam fracos/inúteis como tema físico. A bancada pode usar alguns como camada de carreira, competência ou anti-repetição, mas não transforma catálogo em experimento.

## Ranking de encaixe

1. **Lista 2 — Bancada de Rolamentos: simulador × real, graxa e desalinhamento.** Encaixe total; é o núcleo científico atual.
2. **Lista 2 — Manutenção: sensor barato × referência, falso alarme e RUL.** Usa a mesma bancada e muda a pergunta.
3. **Lista 2 — Planta Virtual: model mismatch e sensor virtual.** O gêmeo virtual deixa de ser enfeite e vira objeto julgado.
4. **A12 — Chuva de alarmes.** Processo real + playbook + operador; forte, mas depende de participantes.
5. **D5 + D2 + A3 — trio do duto:** surge/stall da ventoinha, orifício danificado e damper com memória.
6. **B5 — Fluidização pulsada.** Troca um trecho do duto por coluna; ventoinha e pulso já estão na bancada.
7. **B10 — Cavitação ouvida.** Adiciona bomba; reaproveita microfone, FFT, knock e corrente.
8. **A7/A8 — detector/inertização.** Adiciona câmara e sensores de gás; ventoinha vira ventilação/purga.
9. **A1/A2/A4/A5 — medição que mente.** A plataforma de instrumentação é forte; cada um pede seu módulo de processo.
10. **C11 — Câmera térmica mente.** Só entra com câmera térmica e referência de contato.

## Leitura final

Se a pergunta é “qual ideia inicial esta bancada já nasceu para viabilizar?”, a resposta é a da **Lista 2, Bancada de Rolamentos + Manutenção**: provar se o simulador/playbook acerta o mundo real, com graxa, desalinhamento, defeito, sensor barato, falso alarme e diagnóstico cego.

Se a pergunta é “quantas ideias ela destrava com módulos?”, ela destrava um leque grande: **A3, A5, A12, C6, D2 e D5** quase diretas; **A1, A2, A4, A7, A8, A10, A11, B5, B6, B8, B10, C10, C11, D1, D4 e D6** com módulo encaixável.

O risco é transformar a bancada em canivete suíço e perder o critério que salvou o projeto: **um fenômeno, uma verdade independente, uma decisão, um dataset**. A bancada pode ser plataforma para várias ideias, mas o projeto integrador precisa escolher uma pergunta principal e tratar o resto como fase, módulo futuro ou demonstração.
