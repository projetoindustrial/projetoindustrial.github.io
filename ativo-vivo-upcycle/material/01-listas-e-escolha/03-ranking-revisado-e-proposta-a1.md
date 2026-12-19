# Ranking revisado e proposta mínima A1

**Projeto integrador — Técnico em Petroquímica (SENAI)**
19/12/2026

## Correção de critério

As listas anteriores ordenaram por viabilidade, novidade, impacto visual e portfólio. Faltaram três critérios de execução:

1. **Tolerância à falha** — se a bancada der problema, ainda sai dado publicável?
2. **Dependência de equipamento** — o item crítico existe no laboratório ou vira gargalo?
3. **Risco de confusão** — o efeito observado pode vir de outra causa e derrubar a conclusão?

E uma regra de escopo: **um fenômeno, uma verdade independente, uma decisão, um dataset**. Camada de carreira, PWA, `llms.txt`, playbook atualizado e publicação entram depois, se sobrar tempo. Não são o plano A.

## Auditoria da reflexão recebida

### O que está certo

- **A1 degrada com elegância.** Vazamento, bolha, obstrução e deriva na linha de impulso são o próprio fenômeno. Execução imperfeita ainda gera erro assinado, atraso e divergência de tendência.
- **A2 pune inexperiência.** Com PI mal implementado, oscilação pode vir de má sintonia e não do tempo morto. Sem separar as causas, a conclusão fica confundida.
- **Escopo estava empilhado.** Combinação de ativos é boa como mapa, ruim como plano de semestre.
- **Método vale mais que brilho.** Dado limpo, incerteza declarada e decisão defensável defendem melhor que originalidade com dado confundido.
- **C11 é sleeper real.** Erro por emissividade aparece em toda medição, tem efeito visual e termina em protocolo de inspeção.

### O que precisa de ajuste

- **A8 não é incondicionalmente robusto.** Ele depende de fonte de CO₂, vedação e sensor NDIR em mais de um ponto. Se o sensor não existir no SENAI, A8 tem o mesmo tipo de gargalo que C11 tem com a câmera térmica.
- **B10 não é dado garantido na parte acústica.** A curva hidráulica da bomba sai; já provar que o som antecipa a queda de altura exige controlar ruído, ganho automático do microfone, entrada de ar e vibração. B10 só fica robusto se a tese principal for hidráulica e o som entrar como sinal secundário.
- **C2 é forte, mas não é trivial.** Decaimento de pressão é sensível a temperatura; torque residual depende de atrito e calibração da chave. Ainda assim, cada ciclo produz dado e a decisão é clara.
- **A2 pode ser desarriscado.** Antes da malha fechada, medir o tempo morto em malha aberta com degrau de concentração. Depois, comparar PI fixo e documentado, dosagem pausada e controle sem analisador. Assim, má sintonia deixa de ser explicação alternativa escondida.
- **A12 não estava “fora” na lista original.** Estava em sétimo no ranking. A crítica de dependência de participantes é válida e derruba A12, mas o registro correto é rebaixamento, não exclusão prévia.
- **Novidade não deve ser zerada.** O pedido original era fugir do “mais do mesmo”. O equilíbrio é: novidade suficiente para não ser genérico, método forte o bastante para sobreviver à banca.

## Ranking revisado, condicional ao inventário do laboratório

### Pódio sem depender de equipamento raro

1. **A1 — O nível sobe enquanto o tanque esvazia**
   Melhor tolerância à falha, narrativa forte, decisão clara: quando desconfiar da tendência indicada e como testar a linha de impulso.

2. **C2 — O parafuso que mente**
   Torque, carga residual e vedação separados por medição. Dado a cada ciclo térmico, integração de mecânica, materiais, metrologia e segurança.

3. **B10 reformulado — Cavitação: primeiro a hidráulica, depois o som**
   Tese principal: altura/vazão × condição de sucção. Som como candidato a alerta precoce, sem prometer antecipação antes de medir.

### Se o equipamento existir, muda o pódio

- **Se houver câmera térmica:** **C11** disputa o segundo lugar com C2 e pode passar A8.
- **Se houver sensor NDIR de CO₂ e vaso vedável:** **A8** volta ao segundo lugar.
- **Se houver bancada de controle/PLC e domínio de PI:** **A2** volta ao pódio, mas só com etapa prévia de malha aberta para medir tempo morto.

### Rebaixados

- **A12** — dependência de participantes e variabilidade humana difícil de controlar em semestre.
- **B9 e D5** — montagem e regime estável mais difíceis; risco alto de gastar o semestre fazendo a bancada “entrar no fenômeno”.
- **A10, B13 e D3** — pressão, vapor e óleo quente exigem mais cuidado de segurança e aprovação; não são proibidos, mas não são escopo mínimo.

---

# Proposta de uma página — A1 com escopo mínimo deliberado

## Título

**O nível sobe enquanto o tanque esvazia: erro de tendência por defeito em linha de impulso de medição de nível por pressão diferencial**

## Problema

Em planta petroquímica, nível por pressão diferencial depende da integridade das linhas de impulso. Bolha, obstrução parcial, vazamento lento ou aquecimento da perna de referência podem produzir erro de magnitude, atraso e, no limite, tendência indicada contrária à variação real. O operador pode receber uma tela coerente e errada.

## Pergunta

Quais defeitos de linha de impulso produzem apenas erro de magnitude, quais produzem atraso relevante de alarme e quais conseguem inverter o sinal da tendência indicada durante a drenagem?

## Hipótese de trabalho

Defeito que altera a pressão da perna de referência mais rápido que a queda da coluna do tanque pode fazer a pressão diferencial indicada subir enquanto o nível real cai. Se a inversão não ocorrer nas condições testadas, o resultado válido é o mapa de fronteira: erro máximo, atraso e condições em que a tendência quase inverte.

## Bancada mínima

- Tanque transparente com escala visual, drenagem controlada e nível inicial repetível.
- Medição de nível por pressão diferencial: transmissor, manômetro diferencial ou dois sensores de pressão, conforme inventário do laboratório.
- Linha de impulso com pontos para injetar bolha medida com seringa, restringir parcialmente e aquecer a perna de referência de forma controlada.
- Verdade independente: escala visual filmada e/ou balança registrando massa drenada.
- Registro temporal simples: planilha ou aquisição disponível no laboratório. Sem PWA, sem aplicativo novo.

## Condições experimentais

1. Linha limpa e cheia — referência.
2. Bolha pequena na perna de referência.
3. Bolha maior na perna de referência.
4. Obstrução parcial da linha.
5. Aquecimento controlado da perna de referência.
6. Repetição da condição mais crítica para verificar repetibilidade.

Cada condição com pelo menos três drenagens, mesmo nível inicial e mesma abertura de drenagem, salvo variação declarada.

## Variáveis e métricas

- Nível real por escala/massa.
- Nível indicado pela pressão diferencial após calibração em linha limpa.
- Erro assinado em centímetros.
- Atraso entre cruzamento real e indicado de um limiar de nível baixo.
- Tempo em que a derivada indicada tem sinal contrário à derivada real.
- Repetibilidade entre drenagens da mesma condição.
- Incerteza de leitura: resolução da escala, resolução do instrumento de pressão e sincronização dos registros.

## Decisão operacional esperada

Entregar um critério simples de campo:

- quando a tendência indicada deve ser considerada suspeita;
- qual teste rápido separa defeito de linha de impulso de variação real;
- qual defeito exige intervenção imediata por atrasar alarme ou inverter tendência;
- qual erro ainda é tolerável para operação assistida por outra medição.

## Por que degrada com elegância

- Se houver vazamento, ele vira condição experimental registrada.
- Se a bolha migrar, o erro e o atraso ainda são medidos.
- Se não houver inversão, publica-se a fronteira sem inversão.
- Se o transmissor for substituído por manômetro, a pergunta continua a mesma.
- Se a aquisição falhar, vídeo da escala e do manômetro ainda permite extrair séries temporais.

## Segurança e limites

- Água como fluido de bancada; sem hidrocarboneto, sem pressão de processo e sem gás inflamável.
- Aquecimento apenas controlado e dentro das regras do laboratório.
- Resultado didático de bancada: não substitui procedimento de planta, norma de instrumentação nem teste de malha em equipamento real.
- A extrapolação para planta é qualitativa: mecanismo e decisão, não valor absoluto de erro.

## Entregáveis mínimos

1. Relatório com método, calibração, condições, repetições e incerteza.
2. Um gráfico principal: nível real × nível indicado ao longo do tempo, por condição.
3. Uma tabela de decisão: defeito, erro máximo, atraso de alarme, inversão sim/não, conduta recomendada.
4. Dataset em CSV com tempo, nível real, pressão/nível indicado, condição e repetição.

Nada além disso é obrigatório. Playbook, página, PWA, camada de carreira e publicação são extensão posterior.

## Cronograma enxuto

- Semana 1: inventário do laboratório, desenho da bancada e calibração em linha limpa.
- Semana 2: montagem e teste de drenagem repetível.
- Semanas 3–4: condições experimentais e repetições.
- Semana 5: análise, gráfico principal e tabela de decisão.
- Semana 6: relatório e apresentação.

## Critério de sucesso

O projeto é bem-sucedido se responder, com dado repetido, quais defeitos só deslocam a leitura, quais atrasam o alarme e se algum inverte a tendência. Não precisa provar inversão para ser válido; precisa delimitar onde ela acontece ou não acontece.

---

# Variante condicional — C11 se houver câmera térmica

## Título

**A câmera térmica mente: erro de emissividade em inspeção de tubo, nível e isolamento molhado**

## Escopo mínimo

- Tubo com água quente e nível variável.
- Superfícies: inox polido, aço pintado, fita de emissividade conhecida e isolamento seco/molhado.
- Termopares como verdade independente.
- Variar ângulo, distância e ajuste de emissividade da câmera.
- Métricas: erro em °C por superfície, acerto/erro em nível e isolamento molhado, repetibilidade entre operadores.
- Decisão: protocolo de inspeção com correção obrigatória, superfícies proibidas para leitura direta e quando confirmar com contato.

C11 só entra se a câmera já existir no SENAI ou for emprestável por todo o período. Comprar câmera para viabilizar tema inverte a lógica de tolerância à falha.

---

# Perguntas de inventário que decidem o pódio

1. Há transmissor de pressão diferencial, manômetro diferencial ou sensores de pressão utilizáveis?
2. Há balança e tanque transparente que possam ficar montados por semanas?
3. Há câmera térmica disponível durante todo o projeto, não só em um dia?
4. Há sensor NDIR de CO₂ e vaso que vede de verdade?
5. Há bancada de controle/PLC e tempo de laboratório para sintonizar PI sem pressa?
6. Há flange, torquímetro/chave de torque e gaxetas para C2?
7. O laboratório permite deixar bancada montada ou tudo precisa ser desmontado a cada aula?

A resposta a essas sete perguntas vale mais que outro ranking abstrato. Com inventário, o pódio deixa de ser opinião e vira decisão.
