# Ativo Vivo Upcycle no celular — conferência dos botões de variante e do painel de detecção

**Página:** https://projetoindustrial.github.io/ativo-vivo-upcycle/
**Acesso:** 22/12/2026, 05:41–05:45 (America/Sao_Paulo), navegador do celular (Android, retrato), sem login, sem baixar/executar nada, sem editar nada.
**Pedido:** abrir no celular, conferir os quatro botões de variante e o painel de detecção, complementar com testes de navegabilidade e opinião sobre o projeto.
**Contexto:** a página é simulação de um conceito — nada foi construído. Em 21/12/2026 ela tinha três botões de variante; hoje tem quatro (entrou a Schaeffler FAG).

Método: toque real em cada controle, registro do que mudou na tela. FATO OBSERVADO, INTERPRETAÇÃO, RECOMENDAÇÃO e OPINIÃO separados. Primeira leitura de três notas divergiu e foi reconfirmada tocando de novo; valem os valores reconfirmados — a leitura descartada não é erro da página.

---

## 1. Os quatro botões de variante — FATO OBSERVADO

Grupo “Variante do rolamento 6305”, rótulo visível “Rolamento 6305:”, logo abaixo dos sliders, na seção “SIMULAÇÃO DO CONCEITO”. São de fato quatro:

| Botão | BPFO prevista a 1.200 rpm | Fatores exibidos (× rotação) | Nota exibida (essencial) |
|---|---|---|---|
| NTN-SNR 6305ZZ (padrão ao abrir) | 51,5 Hz | BPFO 2,574 · BPFI 4,426 · giro 1,758 · FTF 0,368 | 7 esferas (calculado: BPFO + BPFI = nº de esferas; a ficha não imprime esse número); fatores publicados pela NTN-SNR |
| NTN-SNR 6305N | 50,8 Hz | BPFO 2,542 · BPFI 4,458 · giro 1,690 · FTF 0,363 | 7 esferas (calculado); rolamento aberto com ranhura para anel elástico (sufixo N), BPFO cerca de 1,2% abaixo |
| Schaeffler FAG 6305-C-2Z | 51,5 Hz | BPFO 2,575 · BPFI 4,425 · giro 1,759 · FTF 0,368 | 7 esferas (publicado no desenho CAD); fatores publicados pela Schaeffler |
| NSK (Dp estimado) | 61,0 Hz | BPFO 3,051 · BPFI 4,949 · giro 1,989 · FTF 0,381 | NSK não publica fatores nem geometria interna; estimativa com 8 esferas de 10,319 mm e Dp 43,5 mm estimado; “é estimativa, não dado de catálogo” |

- Toque em cada um: troca imediata, sem atraso perceptível, sem quebra, sobreposição, saída da tela ou rolagem horizontal. O selecionado fica preenchido em verde-azulado escuro com texto branco; os demais, claros com borda.
- Ao trocar de variante mudam a nota abaixo dos botões e o cartão “BPFO PREVISTA”. Rotação (1.200 rpm), vibração (0,84 mm/s), temperatura (48,2 °C), Reynolds (808) e perda de carga (9 Pa) não mudaram (cenário saudável).
- Voltar ao primeiro restaurou nota, estado e BPFO 51,5 Hz exatamente como na abertura.
- Com rotação em 1.300 rpm e variante NSK, a BPFO exibiu 66,1 Hz — coerente com o fator 3,051 × 1.300/60.
- Cada nota traz link de fonte (ficha/página do produto; na NSK, “folha de produto NSK 6305”). Os links das notas não foram abertos nesta rodada: NÃO TESTADO.

### INTERPRETAÇÃO

Os quatro botões fazem o trabalho mais importante da página: mostram que “6305” não é uma geometria só. ZZ e FAG praticamente coincidem (51,5 Hz), o N desvia ~1,2% e a estimativa NSK — 8 esferas contra 7 — salta para 61,0 Hz, cerca de 18% acima. Quem montar a bancada e procurar o pico no lugar errado conclui “não há defeito” tendo defeito. A página ensina isso em quatro toques, e rotula a estimativa como estimativa, sem emprestar autoridade de catálogo ao que não tem.

## 2. Painel de detecção — FATO OBSERVADO

Título: “Detecção em simulação sintética”, subtítulo “dados sintéticos · sprints S2 e S3”. Controles: Rotação (600 / 1.200 / 1.800 rpm), Severidade (fraca / forte), Sensor (“1 kHz, espectro bruto” / “10 kHz, bruto + envelope”). Padrão ao abrir: 1.200 rpm + forte + 1 kHz.

| Condição tocada | Acerto global | Falso alarme | Pista externa | Pista interna | Desalinhamento |
|---|---|---|---|---|---|
| 1.200 rpm, forte, 1 kHz (padrão) | 92% (IC 95%: 89–94%) | 14% (9–22%) | 84% (76–90%) | 99% (95–100%) | 100% (96–100%) |
| 600 rpm, forte, 1 kHz | 70% | 49% | 60% | 67% | 100% |
| 1.800 rpm, forte, 1 kHz | 98% | 3% | 96% | 100% | 100% |
| 1.800 rpm, fraca, 1 kHz | 71% | 48% | 56% | 76% | 100% |
| 1.800 rpm, fraca, 10 kHz + envelope | 100% | 0% | 100% | 100% | 100% |

- Tabela recolhível “Pista externa por ressonância e sensor (1.200 rpm, severidade 5, amortecimento 1 ms)”: abre ao toque, fecha ao tocar de novo, coube na largura do celular sem corte de colunas nem rolagem horizontal (cabeçalhos quebram em duas linhas). Linhas: ressonância 1,5 / 3 / 6 / 12 kHz × sensor 1 kHz bruto (70% em todas) e 10 kHz sem envelope (100% a 1,5 e 3 kHz; 75% a 6 e 12 kHz) e com envelope (100% em todas).
- O texto abaixo declara as premissas: classificador discriminante linear em quatro classes, 100 simulações de treino e 100 de teste por classe, IC de Wilson; dados 100% sintéticos; ressonância de 3 kHz conhecida e ruído branco são hipóteses; a literatura cita ressonâncias de 9 a 33 kHz, logo o resultado do sensor de 10 kHz é otimista por construção; desalinhamento modelado só como aumento de 2× e 3× da rotação.
- Diferença visível de nomenclatura: a tabela fala em “severidade 5” e mostra pista externa de 70% com 1 kHz a 1.200 rpm, enquanto o cartão no padrão (“forte”, 1 kHz, 1.200 rpm) mostra 84%. São condições nomeadas de forma diferente — registro como diferença a esclarecer na página, sem concluir erro de cálculo.

### INTERPRETAÇÃO

O painel é honesto onde a maioria das simulações de conceito mente: ele mostra o falso alarme ao lado do acerto. E o falso alarme conta a história operacional — a 600 rpm forte, ou a 1.800 rpm fraca, com sensor de 1 kHz, quase metade dos saudáveis é marcada como falha (49% e 48%). Isso, numa bancada real, não é “detecção de 70%”: é um alarme que o operador aprende a ignorar. O salto para 100%/0% com 10 kHz + envelope é o argumento de instrumentação do projeto, mas a própria página avisa que ele é otimista por construção. Desalinhamento em 100% em todas as condições não é evidência: é consequência de modelá-lo só como 2×/3×.

## 3. Navegabilidade complementar — FATO OBSERVADO

- **Carregamento:** página completa, título “Ativo Vivo Upcycle”, selo “CONCEITO DE BANCADA + GÊMEO VIRTUAL”, nenhum erro na tela, sem banner de cookies. A abertura já declara que nada foi construído e que é simulação.
- **Rolagem:** vertical até o rodapé e volta ao topo funcionaram; sem rolagem horizontal indesejada, texto cortado, sobreposição ou botão fora da tela nas telas percorridas.
- **Cenários** (“Rolamento saudável”, “Defeito pista externa”, “Desalinhamento”, “Fluxo turbulento”, “Palma / aplauso”): todos tocados, resposta imediata. Defeito pista externa: vibração 0,84→4,36 mm/s, temperatura 48,2→56,2 °C, espectro com BPFO e harmônicas, playbook em alerta. Desalinhamento: 3,02 mm/s, 53,2 °C, espectro 1×/2×, playbook “ATENÇÃO”. Fluxo turbulento: ventoinha sobe sozinha para 82%, Reynolds 808→2.365, perda de carga 9→100 Pa, ruído de banda larga. Palma/aplauso: transitório no espectro, playbook “SINCRONIZADO”, deixando claro que não é defeito.
- **Sliders:** rotação (1.200→1.300 rpm atualizou status e BPFO na hora), carga radial (45%→55%: vibração 0,95→0,98 mm/s, temperatura 48,2→49,8 °C, BPFO inalterada) e ventoinha funcionaram ao ajuste manual.
- **Alvos de toque:** botões de variante, cenário e detecção grandes, em fileiras de 2–3, fáceis de tocar sem acertar o vizinho (impressão; medida física em mm: NÃO TESTADO).
- **Legibilidade:** fonte do corpo grande, texto escuro sobre fundo claro, contraste percebido bom, números dos cartões grandes (impressão; contraste medido: NÃO MEDIDO). Alternância claro/escuro: NÃO ENCONTRADO — nenhum botão de tema visível.
- **Links:** visíveis “ficha técnica” (muda com a variante), “premissas e literatura”, “matriz de confusão”, “sensibilidade”, “material do projeto”, “fontes e atribuições”. Abri “premissas e literatura”: leva a arquivo .md no GitHub, não a âncora interna. Voltar retornou aproximadamente ao ponto de rolagem. Demais links: NÃO TESTADO nesta rodada.
- **Recarregar:** o estado não se mantém; volta ao padrão (saudável, 6305ZZ, 1.200 rpm, carga 45%, ventoinha 28%, detecção 1.200/forte/1 kHz).

### Defeitos observados (pequenos, reais)

1. **Slider da ventoinha dessincronizado quando a página define o valor:** abertura status 28% × slider 30; fluxo turbulento/palma 82% × 80; voltar ao saudável 38% × 40. Ao mover manualmente, sincroniza (80/82→70/70). Diferença constante de 2 pontos — cara de mapeamento valor→posição com deslocamento.
2. **Voltar do link externo:** estado resetou ao padrão, mas o slider de rotação permaneceu em 1.300 com status “1.200 rpm”. Recarregar corrigiu (slider voltou a 1.200).
3. **Rodapé desatualizado em relação aos botões:** afirma que as frequências são calculadas com os fatores NTN-SNR do 6305ZZ, embora a BPFO exibida mude com a variante escolhida (inclusive para FAG e estimativa NSK).
4. **Voltar ao cenário saudável não restaura a abertura:** carga manual de 55% permaneceu, ventoinha ficou 38%/40, vibração 0,87 mm/s, Reynolds 1.096 — ou seja, “saudável” não é um reset completo da linha de base.
5. **Nomenclatura de severidade:** “severidade 5” na tabela × “forte/fraca” nos cartões, sem ponte visível entre as escalas.

Nenhum controle deixou de responder ou respondeu com atraso perceptível. Nada mudou fora da vista sem indicação percebida.

NÃO TESTADO / NÃO ENCONTRADO: links além de “premissas e literatura”; medida física dos alvos de toque; contraste medido; modo escuro (não encontrado); paisagem/outro aparelho; leitor de tela e teclado (sem sentido no toque, não testados aqui).

## 4. Opinião sobre o projeto

Minha opinião, separada dos fatos acima: **a página está fazendo o trabalho certo para um conceito ainda não construído — e o risco do projeto não está nela.**

O que ela acerta de verdade:

- **Honestidade de status.** “Nada disso foi construído; a página é uma simulação” logo na abertura, estimativa rotulada como estimativa, premissa sintética declarada otimista, falso alarme ao lado do acerto. Para uma banca de técnico, isso vale mais que qualquer efeito visual: é a diferença entre demonstrar método e vender resultado.
- **Uma lição por controle.** Os botões de variante ensinam geometria interna divergente sob a mesma designação; o painel de detecção ensina que taxa de amostragem e envelope decidem se o defeito aparece, e que falso alarme é custo operacional. Cada toque muda um número que importa e a nota explica por quê. Isso é o núcleo rolamentos + manutenção funcionando como argumento.
- **Coerência com o núcleo fechado.** A Configuração 0 continua sendo a estrela; ECU, duto, Antminer e palma aparecem como camadas do fluxograma, não como promessas do MVP.

Onde eu apertaria:

- **A página já provou o que tinha para provar.** Cada rodada de polimento nela tem retorno decrescente; o que falta ao projeto é foto e medição de peça real, lista mínima do MVP 0.1 e apreciação de risco NR-12/ISO 12100. Se a próxima energia for para um quinto botão de variante em vez de para a folha de medição, o projeto vira vitrine do conceito em vez de caminho para a bancada. Os defeitos de slider/rodapé acima são de uma tarde; o gargalo é físico.
- **Estado que não persiste nem se compartilha.** Recarregar zera tudo e não há como mandar um link “olha este cenário” para a banca ou para outro LLM. Para defesa e para o seu fluxo de alternar contas, estado na URL (variante, cenário, rotação, detecção) renderia mais que qualquer refinamento visual.
- **Links que saem para .md no GitHub** quebram a leitura no celular — o material de premissas/matriz/sensibilidade é justamente o que sustenta a honestidade do painel, e hoje ele exige sair da página e ler Markdown cru numa tela pequena.
- **Espectáculo sob vigilância.** Palma/aplauso e fluxo turbulento são bons como segundo ato, mas cada módulo a mais na tela principal dilui a pergunta central — qual canal barato detecta o defeito mais cedo, com menos falso alarme, contra verdade independente. A página ainda mantém essa hierarquia; é para continuar mantendo.

Veredito: como simulação de conceito, está acima do padrão — navegável no celular sem atrito, numericamente coerente nos quatro botões e no painel, e intelectualmente honesta sobre o que é sintético, estimado e não construído. Como projeto, o próximo passo não é mais página: é medição real. Corrigir os cinco defeitos pequenos, congelar a página como está e gastar a energia na bancada.

## 5. Recomendações (em ordem)

1. Corrigir a sincronização do slider da ventoinha (deslocamento de 2 pontos) e a do slider de rotação ao voltar de link externo.
2. Atualizar o rodapé para refletir que os fatores seguem a variante selecionada.
3. Explicitar a ponte “severidade 5” ↔ “forte/fraca”, ou unificar a escala.
4. Decidir se “Rolamento saudável” deve ou não restaurar a linha de base completa (carga/ventoinha) — e deixar o comportamento evidente.
5. Estado compartilhável na URL e leitura das premissas sem sair da página, se houver uma próxima rodada na página.
6. Depois disso: congelar e voltar às fotos/medições que destravam o MVP 0.1.

---

Assinado: **Muse**
22/12/2026
