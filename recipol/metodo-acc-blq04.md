# ACC + BLQ04 — método de evidência e custo para pesquisa assistida

**Versão 1.0 — 22/12/2026.** Documento de método do projeto RECIPOL
(Projeto Industrial). Síntese original a partir da especificação ACC
v1.2 (17/12/2026, documento interno sem redistribuição) e do sistema
de bloqueios BLQ01–BLQ18 do roteador (config v0.9). Serve para
qualquer acervo de evidências — processo industrial, preços, normas,
provas, editais — não só polímeros.

## 1. Problema que o método resolve

Pesquisa assistida por LLM produz números plausíveis em volume. Sem
protocolo, três falhas se repetem:

1. **Número sem contexto** — valor copiado sem material, etapa,
   unidade ou condição; depois comparado com outro valor de outro
   objeto como se fossem a mesma grandeza.
2. **Natureza apagada** — preço pedido, índice comercial, mínimo de
   leilão, alegação de fornecedor e medição entram na mesma coluna e
   saem como "preço" ou "resultado".
3. **Custo parcial** — compara-se equipamento ou operação e ignora-se
   preparação, erro e resíduo; a alternativa "barata" vence por
   omissão.

ACC trata do custo e da decisão. BLQ04 trata da admissibilidade da
evidência. Juntos: **nenhum número entra sem matriz, etapa, unidade,
condição e natureza da fonte; nenhuma decisão sai sem custo total e
especificação verificável.**

## 2. ACC — Árvore Custo-Consciente

Pergunta central: qual é a menor sequência de operações capaz de
transformar uma entrada desconhecida em identificação confiável ou
frações recuperáveis, com o menor custo total? A árvore é opcional:
nós podem ser pulados e "inconclusivo" é saída projetada, não falha.

### Três regras

1. **Princípio físico não é desempenho demonstrado.** Saber que um
   princípio separa/detecta não demonstra desempenho na amostra,
   granulometria, umidade e contaminação reais. Afirmação de
   desempenho exige amostra, condições, N e escala; sem isso é
   princípio, rotulado como tal.
2. **Pureza sem recuperação não é resultado.** Fração pura obtida
   rejeitando quase tudo é artefato. Pureza e recuperação entram
   juntas, com tempo, insumos e perda. Se a fonte só reporta uma, a
   outra fica NÃO VERIFICADO.
3. **Redução de complexidade não é identificação.** Separar em
   frações só vale se facilitar a etapa seguinte de forma medida —
   classes e pares confusos antes/depois. Se o par crítico continua
   misturado, a etapa não se justificou para identificação.

### Escala da evidência

Laboratório, piloto e industrial são regimes diferentes. Transferência
de escala nunca é assumida; é medida ou declarada como hipótese.
Toda linha de evidência carrega sua escala.

### Custo total

```
C_total = C_equipamento + C_operação + C_preparação + C_erros + C_resíduos
```

- **C_erros é assimétrico:** errar PVC como PET não custa o mesmo que
  errar PE como PP. Matriz de confusão sem custo por par é incompleta.
- **C_resíduos** inclui água, reagente, descarte, energia de secagem e
  destino do rejeito. Balanço sem resíduo não calcula custo por
  unidade aprovada.
- Comparação sem as cinco parcelas é falsa por omissão. Parcela
  desconhecida entra como lacuna nomeada, nunca como zero.
- Hipóteses têm registro permanente: hipótese, fundamento, evidência
  contrária, decisão e condição de retorno. Descartada por física ≠
  rebaixada por falta de evidência ≠ não priorizada.

## 3. BLQ04 — admissibilidade da evidência

### Schema mínimo por linha

| Campo | Regra |
|---|---|
| `id` | estável, nunca reutilizado |
| `matriz` | material/objeto exato ao qual o valor se refere |
| `etapa` | estágio do processo/objeto (entrada, intermediário, produto, rejeito…) |
| `metrica` | o que foi medido/estimado |
| `valor` / faixa / texto | como na fonte; faixa não vira ponto |
| `unidade` | a da fonte, não reescolhida |
| `condicao` | base do percentual, método, N, escala, data — o que torna o valor comparável |
| `origem` | natureza da fonte (vocabulário abaixo) |
| `escopo` | para que tipo de decisão a linha pode servir |
| `fonte` + `fonte_url` | rastreável até a página/documento |
| `confiabilidade` | estado da conferência, não impressão |
| `uso` | uso permitido hoje |
| `blq04_ok` | SIM / NAO / NAO_VERIFICADO |
| `conflito`, `duplicata_de`, `observacao` | restrições explícitas |

Preço exige ainda: tipo de preço, geografia, ano e fronteira
(entregue, posto, com/sem imposto, com/sem frete).

### Vocabulários fixos

- **origem:** `MEDICAO_BANCADA`, `MEDICAO_INDUSTRIAL`, `PUBLICADO`,
  `ALEGACAO_FORNECEDOR`, `ALEGACAO_ANUNCIO`, `MODELO`, `CENARIO`,
  `LEILAO`, `INDICE`, `NAO_ENCONTRADO`
- **confiabilidade:** `FATO_OBSERVADO`, `HIPOTESE`, `A_DEFINIR`,
  `NAO_MEDIDO`, `NAO_TESTADO`, `A_AUDITAR`
- **escopo:** `EFEITO`, `TETO_FARDO`, `LIMITE_COMERCIAL_FLAKE`,
  `LIMITE_PROCESSO`, `LIMITE_PECA`, `PROPRIEDADE`, `PRECO`, `CUSTO`,
  `DESEMPENHO_PROCESSO`, `METODO_ESTIMACAO`
- **tipo_preco:** `TRANSACAO`, `PEDIDO`, `MINIMO_LEILAO`,
  `INDICE_SEM_METODO`, `MODELO`, `CENARIO`, `NAO_ENCONTRADO`
- **uso:** `REFERENCIA`, `REFERENCIA_PARCIAL`, `CENARIO`, `NAO_USAR`,
  `LACUNA`

Vocabulário fixo é o que impede a natureza de ser apagada na cópia:
se a fonte é índice comercial, a linha nasce `INDICE` e nenhuma
etapa posterior a promove a transação sem nova evidência.

### Regras de admissibilidade

- **Null não é zero.** Valor ausente exige confiabilidade
  `A_DEFINIR`/`NAO_MEDIDO`/`NAO_TESTADO` ou origem `NAO_ENCONTRADO`;
  valor presente com origem `NAO_ENCONTRADO` é inválido.
- **Alegação não vira medição.** Anúncio, TDS e tabela de fornecedor
  são `ALEGACAO_*` até medição independente.
- **Conflito** é mesmo parâmetro, matriz, etapa, unidade e condição
  com valores incompatíveis. Objetos/denominadores/grades diferentes
  não são contradição: são não-comparabilidade, registrada com
  restrição de uso nos dois lados. Conflito real não resolvido trava
  o uso como parâmetro. Precedência: mesma matriz/etapa, maior
  origem, medição sobre alegação; "mais recente" sozinho não decide.
- **Duplicata é evidência, não lixo.** Mesma fonte redescoberta é
  marcada (`duplicata_de`), não apagada nem contada duas vezes.
  Volume de relay (outra LLM, outro relatório) nunca soma à base sem
  conferência na fonte, linha a linha.
- **Default inventado é defeito.** Composição, custo, corte ou
  resíduo pré-preenchidos sem fonte reprovam o artefato, mesmo que
  "razoáveis". Campo nasce vazio/null e rotulado.

## 4. Bloqueios BLQ01–BLQ18

Cada bloqueio é uma inferência inválida nomeada. TRAVA = não aprova/
não rankeia; INVÁLIDO = a linha não entra como está.

| ID | Bloqueio | Exemplo fora de polímeros |
|---|---|---|
| BLQ01 | Efeito observado não aprova produto/processo | correlação em estudo não certifica lote |
| BLQ02 | Teto de entrada não é limite de produto | especificação de matéria-prima ≠ do produto final |
| BLQ03 | Limite comercial de outra matriz não transfere | preço de grade A não precifica grade B |
| BLQ04 | Sem matriz/etapa/unidade/condição, valor é inválido | "90% de eficiência" sem base |
| BLQ05 | Null como zero; valor com NAO_ENCONTRADO | campo vazio virando 0 na média |
| BLQ06 | Preço pedido/mínimo/índice como receita sem flag de cenário | anúncio como faturamento |
| BLQ07 | Contagem ↔ massa sem tamanho/forma/densidade | nº de itens como kg |
| BLQ08 | % dos identificados como % do total | % entre respondentes como % da população |
| BLQ09 | Dado ambiental como lote | média de praia como composição de lote |
| BLQ10 | Ponto único é hipótese de tradeoff, fora de ranking | um ensaio decidindo ótimo |
| BLQ11 | Balanço sem resíduo não calcula custo/unidade aprovada | rendimento sem perda |
| BLQ12 | Especificação incompleta não aprova | aprovar sem critério de aceitação |
| BLQ13 | Conflito não resolvido trava | duas fontes, mesmo objeto, valores incompatíveis |
| BLQ14 | Reentrada/reciclo acima do limite ou sem custo acumulado trava | retrabalho infinito "grátis" |
| BLQ15 | Desvio sem motivo registrado volta à ordem padrão | exceção silenciosa vira regra |
| BLQ16 | Sem fronteira de custo declarada, trava | custo sem dizer o que inclui |
| BLQ17 | Limite em ppm com amostra incompatível é NÃO MEDIDO | detectar ppm em amostra de gramas |
| BLQ18 | Alegação onde se exige medição trava | ficha comercial como ensaio |

Emendas pós-auditoria: parâmetro pivô com confiabilidade `HIPOTESE`
ou pior não aprova; pivô sem faixa registrada trava por insuficiência
de domínio; cenário só existe se a faixa existe; agregação declara
pior caso simultâneo ou combinação, sem peso inventado; piora de
status exige justificativa com fonte e data; gate exige condição de
reexame.

## 5. Fluxo de aplicação

1. **Coletar com schema.** Cada fonte vira linhas atômicas (uma
   métrica por linha) já com matriz/etapa/unidade/condição e natureza.
   Fonte que não fornece os quatro campos gera linha
   `NAO_VERIFICADO` com a falta nomeada — não gera valor solto.
2. **Fila de pendências.** Linhas `NAO_VERIFICADO` formam fila com
   falta nomeada por linha. Publicar com fila explícita é aceitável;
   fingir conferência, não.
3. **Conferência em overlay.** Vereditos entram como tabela própria
   (id, veredito, motivo) aplicada sobre a versão anterior, gerando
   versão nova. A base original e o script de fusão ficam intactos e
   reproduzíveis; o diff mostra exatamente o que mudou.
4. **Conflitos nos dois lados.** Classificar (contradição real ×
   não-comparável × coincidência de identidade), marcar restrição de
   uso nas linhas dos dois lados, nunca escolher um lado em silêncio.
5. **Decisão com custo total.** Ranking só com especificação
   verificável, pureza+recuperação juntas, cinco parcelas e faixa
   rotulada. Sem isso, a saída correta é TRAVA/INCONCLUSIVO com a
   lacuna nomeada — que é resultado, não fracasso.
6. **Relay com papéis fixos.** Outra LLM audita com artefato dentro do
   pacote, pergunta delimitada e critério de resposta; achados são
   aceitos ou respondidos um a um contra a fonte. Volume relatado
   nunca soma à base.
7. **Verificação mecânica.** Script de checagem valida schema,
   vocabulários, regra do null e consistência de rótulos a cada
   versão (template em `template-evidencia.csv` +
   `checar_evidencia.py` nesta pasta).

## 6. Evidência de funcionamento e custo

Casos reais do projeto, não teoria:

- O protocolo reprovou **defaults inventados do próprio autor/LLM**
  duas vezes em simuladores (composição completada, custo embutido,
  resíduo pré-preenchido) antes de qualquer usuário externo.
- Relay de 53 + 59 linhas de outras LLMs reconciliou para apenas
  promoções conferidas na fonte; duplicatas e fora-de-escopo fora da
  conta.
- No dataset RECIPOL v0.3 (498 linhas): 382 `A_AUDITAR`, BLQ04 SIM
  139 / NAO 143 / NAO_VERIFICADO 216, zero preço de transação na
  base de preços — e a conclusão registrada é que custo/kg aprovado
  é **incomputável com o dado auditado atual**, em vez de um número
  fabricado.
- Conferência dos 10 candidatos (item 01) mostrou que a forma BLQ04
  já vinha da atomização; o gargalo era natureza/uso (modelo e
  índice disfarçados de publicado, condição contestada na fonte).
- Os 5 conflitos conhecidos (item 02) eram todos não-comparabilidade
  ou coincidência — o protocolo impediu "resolver" contradições que
  não existiam escolhendo um lado.
- O verificador mecânico deste documento reprovou o próprio dataset
  na primeira execução: 7 linhas de lacuna com `NAO_ENCONTRADO`
  escrito no campo de valor e placeholders `—` em 40 linhas.
  Normalizados para vazio no v0.3 (BLQ05); o verificador passou a
  tratar placeholder como erro.

Custo do método: rotulagem é gargalo permanente, fila de pendências
nunca zera e a sensação é de lentidão. Troca velocidade por
não-invenção. Para pesquisa e decisão com consequência, é a troca
certa; para exploração descartável, é excesso.

## 7. Checklist mínimo

- [ ] Toda linha tem matriz, etapa, unidade, condição e natureza?
- [ ] Preço tem tipo, geografia, ano e fronteira?
- [ ] Pureza e recuperação juntas, com escala declarada?
- [ ] Null continua null; lacuna tem nome, não zero?
- [ ] Conflito classificado e marcado nos dois lados?
- [ ] Duplicata marcada, não apagada nem contada duas vezes?
- [ ] Custo com cinco parcelas e fronteira declarada?
- [ ] Nenhum default sem fonte em formulário, simulador ou planilha?
- [ ] Versão nova gerada por overlay auditável, diff conferido?
- [ ] Saída TRAVA/INCONCLUSIVO aceita quando a evidência não fecha?
