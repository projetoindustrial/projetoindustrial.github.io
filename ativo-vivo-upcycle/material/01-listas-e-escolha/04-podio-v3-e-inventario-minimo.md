# Pódio v3 e inventário com especificação mínima

**Projeto integrador — Técnico em Petroquímica (SENAI)**
19/12/2026

## Correção aceita: B10 reformulado deixa de ser B10

A tese original de B10 é o confronto **limiar acústico × limiar hidráulico** na cavitação. Rebaixar o som a “sinal secundário” transforma o projeto em curva de bomba/NPSH, que é genérico e viola a regra anti “mais do mesmo”.

Portanto:

- **B10 sai do pódio incondicional.**
- B10 só volta se houver como controlar a parte acústica: microfone sem ganho automático ou acelerômetro, posição fixa, ruído de fundo registrado, entrada de ar controlada e medição hidráulica simultânea.
- Sem isso, B10 não ocupa terceiro lugar “pela metade”.

## Ajuste sobre A13

A13 é mais honesta que B10 reformulado, mas também é condicional.

- Cada fechamento produz pico de pressão mensurável.
- A decisão é operacional: perfil de fechamento 80% rápido + 20% lento contra fechamento único/lento.
- A equação de Joukowsky é **previsão do modelo**, não “verdade independente”. A verdade independente é o pico medido por transdutor rápido; Joukowsky entra como confronto teórico.
- Sem transdutor rápido e aquisição compatível, A13 não sustenta a tese, porque o pico pode passar entre amostras.

## Pódio v3

### Sem equipamento raro

1. **A1 — O nível sobe enquanto o tanque esvazia**
   Manômetro em U transparente resolve a leitura diferencial na ordem de 1–2 cm de coluna d'água. Inventário melhora, não viabiliza.

2. **C2 — O parafuso que mente**
   Continua forte, mas com especificação: chave de torque em faixa adequada, pelo menos dois tipos de gaxeta, medição de pressão com resolução e controle de temperatura suficientes para separar vazamento de deriva térmica.

3. **B5 — Fluidização pulsada contra canalização**
   Ocupa o terceiro lugar incondicional no lugar de B10. Coluna transparente, soprador, sólido seguro e pulso por solenoide/temporizador ou válvula manual ritmada com registro. Se pulsar não melhorar, o mapa de canalização, ΔP e mistura ainda é resultado. Integra fluidização, sólidos, controle e sinais sem depender de sensor raro.

### Condicionais que podem furar o pódio

- **C11 — A câmera térmica mente**: entra se houver câmera com emissividade ajustável ou pelo menos registrável, termopar de referência no mesmo ponto e acesso repetido durante o projeto.
- **A8 — Inertização aprovada na saída, reprovada no fundo**: entra se houver NDIR de CO₂ com faixa/resposta adequadas, fonte controlada e vaso com vedação comprovada por teste de vazamento.
- **A2 — O analisador que controla o passado**: entra se houver bancada de controle/PLC, sensor de concentração/condutividade com resposta conhecida, dosagem repetível e tempo para medir tempo morto em malha aberta antes de fechar PI.
- **A13 — Golpe de aríete e perfil de fechamento**: entra se houver transdutor de pressão rápido, aquisição com taxa compatível, válvula com fechamento repetível e linha com pressão nominal segura para o pico esperado.
- **B10 — Cavitação ouvida**: só volta na forma original, com acústica controlada. Reformulado, está fora.

## Inventário com critério de resposta

Pergunta útil não é “há sensor?”. É “há sensor com especificação mínima para resolver o efeito?”.

### A1 — já resolvido sem inventário, mas registrar se houver melhoria

- Resolver **1–2 cm de coluna d'água**, aproximadamente **100–200 Pa**.
- Faixa suficiente para a altura do tanque de bancada, sem saturar no nível inicial.
- Leitura visual em U, transmissor DP de baixa faixa ou dois sensores absolutos de baixa faixa subtraídos.
- Escala do tanque com resolução de milímetros e registro sincronizado por vídeo ou planilha.
- Critério: se só houver manômetro em U, A1 continua plano A.

### C2 — parafuso, flange e gaxeta

- Chave de torque com faixa que cubra o aperto alvo sem trabalhar no extremo inferior da escala.
- Pelo menos **dois tipos de gaxeta** comparáveis.
- Flange e parafusos em condição repetível, com sequência de aperto registrada.
- Medição de pressão com resolução para detectar decaimento acima da deriva térmica; termômetro no conjunto.
- Aquecimento/resfriamento controlado e seguro.
- Critério: sem chave de torque adequada ou sem segundo tipo de gaxeta, C2 perde força e pode cair do pódio.

### C11 — câmera térmica

- Emissividade **ajustável** ou, no mínimo, valor fixo conhecido e registrável.
- Acesso à câmera durante todo o projeto, não empréstimo de um dia.
- Termopar ou termômetro de contato no mesmo ponto da leitura.
- Distância, ângulo e tamanho do ponto de medição registráveis.
- Superfícies com emissividades distintas e referência de alta emissividade, como fita adequada.
- Critério: câmera sem emissividade conhecida e sem referência de contato vira imagem bonita, não medição.

### A8 — inertização e ramal morto

- Sensor NDIR de CO₂ com faixa que cubra do fundo ao limiar de decisão, resolução e tempo de resposta declarados.
- Medição em pelo menos dois pontos: saída oficial e ramal morto/ponto baixo.
- Fonte de CO₂ controlada e ventilação do ambiente.
- Vaso com teste de vedação antes do experimento; vazamento do vaso não pode ser confundido com purga.
- Critério: um único sensor na saída não testa a tese. Sem medição no pior ponto, A8 sai.

### A2 — analisador e tempo morto

- Sensor de condutividade/cor/concentração com tempo de resposta medido.
- Bomba de amostragem e linhas de comprimentos diferentes, com vazão registrável.
- Dosagem repetível e controlador PI documentado, ou PLC/bancada equivalente.
- Etapa obrigatória em malha aberta: degrau de concentração para medir tempo morto antes de qualquer conclusão sobre oscilação.
- Critério: sem separar tempo morto de sintonia, A2 volta a ser projeto sortudo.

### A13 — golpe de aríete

- Transdutor de pressão com faixa acima do pico esperado e margem de segurança.
- Aquisição rápida o bastante para o período da onda na linha montada; como triagem prática, procurar **1 kHz ou mais**, salvo cálculo da linha mostrar necessidade diferente.
- Fechamento de válvula repetível e tempo de fechamento medido, não estimado.
- Linha, conexões e alívio compatíveis com o pico; bolsão de ar apenas como variável controlada.
- Critério: manômetro lento prova que o registro perde o pico, mas não mede o pico. Sem transdutor rápido, A13 fica como demonstração, não como projeto de decisão.

### B10 — só na forma original

- Microfone com ganho fixo/manual ou acelerômetro; AGC desligável/registrável.
- Posição do sensor fixa e ruído de fundo medido.
- Pressão de sucção, vazão e altura medidas ao mesmo tempo que o som.
- Controle de entrada de ar e vibração externa.
- Critério: se o som não puder ser comparado entre condições, B10 está fora.

## As quatro respostas que mais movem o pódio

1. **Câmera térmica com emissividade ajustável/registrável + termopar de referência?** Se sim, C11 fura o pódio.
2. **NDIR de CO₂ em dois pontos + vaso vedável comprovado?** Se sim, A8 fura o pódio.
3. **Bancada de controle/PLC + sensor de concentração + dosagem repetível?** Se sim, A2 fura o pódio, com malha aberta primeiro.
4. **Transdutor rápido + aquisição compatível + fechamento repetível?** Se sim, A13 fura o pódio e disputa com C2/B5.

C2 fica como pergunta de confirmação do segundo lugar: chave de torque em faixa adequada e dois tipos de gaxeta. A1 não depende dessas respostas.

## Decisão prática

- **Plano A imediato:** A1 com manômetro em U.
- **Plano B sem equipamento raro:** C2, se torque/gaxeta passarem na especificação; B5 como terceiro robusto.
- **Promoção por inventário:** C11, A8, A2 ou A13 apenas se passarem na especificação mínima acima.
- **Fora do pódio:** B10 reformulado, A12 por dependência de participantes, B9/D5 por risco de montagem/regime.
