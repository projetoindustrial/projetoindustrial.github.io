# A1 sem esperar o inventário — versão com manômetro em U

**Projeto integrador — Técnico em Petroquímica (SENAI)**
Preparado em 19/12/2026, a partir da proposta A1 de escopo mínimo já entregue.

## A correção de rota

A proposta anterior deixou o pódio refém de sete respostas de inventário. Para a A1 isso é exagero: **a pergunta científica não exige transmissor**. Exige uma pressão diferencial legível, uma verdade independente e defeitos controlados na linha de impulso. Um manômetro em U transparente entrega a pressão diferencial; régua e vídeo entregam a verdade; seringa, pinça e aquecimento controlado entregam os defeitos.

O inventário do SENAI continua útil — ele decide C11, A8 e A2. Mas ele **não bloqueia a A1**. Se houver transmissor, usa-se; se não houver, a bancada abaixo responde à mesma pergunta.

Um fenômeno, uma verdade independente, uma decisão, um dataset. Nada além disso.

## Por que a inversão pode acontecer (mecanismo, não promessa)

Com perna de referência molhada (*wet leg*) de altura fixa:

```
ΔP = ρ_tanque · g · h_real − ρ_referência · g · H_referência
```

O nível indicado é calculado supondo ρ_referência constante. Se a perna de referência aquece durante a drenagem, ρ_referência cai, o termo subtraído diminui e **ΔP sobe enquanto h_real cai**. Se essa subida for mais rápida que a queda devida à drenagem, a tendência indicada inverte. Bolha que se expande ou migra, e vazamento lento na perna de referência, agem na mesma direção: alteram a pressão de referência durante a medição.

Se nas condições testadas não houver inversão, o resultado válido continua sendo o mapa de fronteira: erro máximo, atraso de alarme e quão perto da inversão cada defeito chegou. Isso já estava na proposta; aqui só fica executável sem transmissor.

## Bancada mínima (sem transmissor)

- Tanque/recipiente transparente com escala vertical fixada (régua ou fita métrica colada), drenagem por válvula ou torneira na base, nível inicial repetível marcado na escala.
- Tomada de pressão na base do tanque ligada por mangueira transparente à perna de alta pressão do manômetro em U.
- Perna de referência molhada: reservatório pequeno em altura fixa, ligado à perna de baixa pressão, com trecho transparente onde dê para injetar bolha com seringa e aquecer de forma controlada.
- Manômetro em U: mangueira transparente em U sobre placa com escala em cm, água (com corante alimentar, se ajudar a leitura) como fluido manométrico.
- Verdade independente: vídeo do celular enquadrando escala do tanque e manômetro ao mesmo tempo — um único relógio para os dois, sem problema de sincronização. Balança sob o recipiente de drenagem, se houver, como segunda verdade.
- Defeitos controlados: seringa graduada para bolha medida (ex.: 2 mL e 5 mL), pinça ou registro para obstrução parcial, e aquecimento controlado do trecho da perna de referência dentro das regras do laboratório.
- Cronômetro do próprio vídeo. Sem aplicativo novo, sem aquisição eletrônica.

## Condições experimentais (as mesmas da proposta)

1. Linha limpa e cheia — referência e calibração.
2. Bolha pequena na perna de referência.
3. Bolha maior na perna de referência.
4. Obstrução parcial da linha de impulso.
5. Aquecimento controlado da perna de referência durante a drenagem.
6. Repetição da condição mais crítica.

Mínimo de três drenagens por condição, mesmo nível inicial e mesma abertura de drenagem, salvo variação declarada na folha de coleta.

## Calibração (antes de qualquer defeito)

Com a linha limpa, registrar pares (nível real na escala × leitura do manômetro) em pelo menos cinco níveis, subindo e descendo. Ajustar a reta nível_indicado = a + b · leitura_manômetro e guardar a, b e o resíduo máximo. **Todos os erros depois disso são medidos contra essa reta** — é ela que transforma leitura de manômetro em "o que o operador veria na tela".

## Coleta

Usar `folha-coleta-a1.csv` (nesta pasta): uma linha por instante lido do vídeo, com condição, repetição, tempo, nível real e leitura do manômetro. Ler em intervalos regulares (ex.: a cada 5 s) e também no cruzamento do limiar de nível baixo escolhido.

## Análise pronta

`analisar_a1.py` (nesta pasta) lê a folha preenchida, aplica a calibração informada e devolve, por condição e repetição:

- erro assinado máximo e médio (indicado − real, em cm);
- atraso de alarme: tempo entre o cruzamento real e o indicado do limiar de nível baixo;
- tempo de tendência invertida: segundos em que o nível indicado sobe enquanto o real cai;
- gráfico nível real × indicado ao longo do tempo, por condição (PNG).

Uso: `python3 analisar_a1.py folha-coleta-a1.csv --a <a> --b <b> --limiar-cm <limiar>`

O arquivo `exemplo-sintetico.csv` serve **só para testar o script** — são números inventados para conferir se a conta roda, não são resultado de bancada e não devem entrar no relatório.

## Decisão operacional esperada (inalterada)

Tabela final: defeito × erro máximo × atraso de alarme × inversão sim/não × conduta recomendada. É ela que a banca avalia; o manômetro em U é só o meio mais barato de chegar nela.

## Segurança e limites (inalterados)

- Água como fluido; sem hidrocarboneto, sem pressão de processo, sem gás inflamável.
- Aquecimento apenas controlado e dentro das regras do laboratório.
- Resultado didático de bancada: mecanismo e decisão extrapolam qualitativamente para planta; valor absoluto de erro, não.
- Incerteza declarada: resolução da escala, resolução da leitura do menisco e intervalo entre leituras do vídeo.

## O que o inventário ainda decide

Só os concorrentes: câmera térmica promove C11, NDIR de CO₂ com vaso vedável promove A8, bancada de controle com domínio de PI promove A2. A A1 roda com ou sem eles. Se o SENAI tiver transmissor diferencial, a mesma bancada ganha registro contínuo e a folha de coleta continua igual — muda a fonte da leitura, não o método.
