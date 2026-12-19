# Projetos integradores — Técnico em Petroquímica (SENAI)

**48 ideias geradas a partir dos repositórios e sites do Projeto Industrial**
Data: 19/12/2026

## Base usada

- 21 repositórios públicos de `projetoindustrial` no GitHub, com leitura de README/`llms.txt`.
- Lista de sites do GitHub Pages em `data/families.json`: 20 itens publicados.
- Satélites fora da lista transversal: Central de Estudos/Simulados e Levantamento de Literatura de Rotas.
- RECIPOL/valorização de resíduos ficou fora, porque o projeto foi encerrado como pesquisa e não será implementado.

## Regra anti “mais do mesmo”

Nenhuma ideia abaixo é outro site, catálogo, simulador, quiz, dashboard genérico, biodiesel, filtro de água, IoT de temperatura/umidade ou maquete de refinaria.

O padrão que eu extraí dos seus repos e apliquei em todas:

1. **Fenômeno físico real** de planta petroquímica, em bancada segura e barata.
2. **Uma “verdade independente”** para confrontar a indicação: balança, titulação, sensor rápido, posição real, concentração no pior ponto, massa recuperada.
3. **Uma decisão operacional** no fim: limpar ou não, trocar ou não, alarmar onde, apertar como, operar em que janela.
4. **Evidência publicável no seu estilo**: dados abertos em CSV/JSONL, fonte e limite de cada número, `llms.txt`, PWA offline quando fizer sentido, e atualização de um Playbook de Ativo com o que foi medido — não só com literatura.
5. **Camada de carreira**: mapear a competência demonstrada usando IndústriaEDU/Vagas-perfis e a trilha de estudo no Catálogo de Cursos, sem transformar isso no projeto em si.

Fórmula de inovação usada: **fenômeno pouco explorado × medição honesta × decisão × evidência**.

---

## Ranking inicial — as 10 que eu defenderia primeiro

Critérios: viabilidade em bancada SENAI, novidade frente a TCC técnico comum, impacto visual na apresentação e valor de portfólio para operação/instrumentação/manutenção.

1. **O nível sobe enquanto o tanque esvazia** — erro de linha de impulso que inverte a tendência. Barato, visual e ninguém faz.
2. **O analisador que controla o passado** — atraso de amostragem transforma controle em oscilação. Muito petroquímico, muito demonstrável.
3. **A válvula com memória** — stiction/histerese separando defeito mecânico de má sintonia de PID.
4. **Inertização aprovada na saída, reprovada no fundo** — ponto morto continua contaminado enquanto a amostra oficial diz “seguro”.
5. **A armadilha de orvalho** — corrosão sob isolamento medida pelo tempo molhado, não só pela ferrugem final.
6. **O parafuso que mente** — torque ≠ carga residual ≠ vedação depois de ciclos térmicos.
7. **Chuva de alarmes, operador cego** — mede erro humano e tempo de resposta, não faz painel bonito.
8. **Fluidização pulsada contra canalização** — mesmo ar médio, dinâmica diferente; liga FCC/sólidos a controle.
9. **Flooding controlado pela molhabilidade do recheio** — mesma geometria, química de superfície diferente.
10. **Pellet fugitivo** — a vassoura como mecanismo de perda ambiental; simples, atual e mensurável.

---

# A. Medição que mente, controle e segurança de processo

### A1. O nível sobe enquanto o tanque esvazia
- **Pergunta:** uma linha de impulso defeituosa pode inverter o sinal da variação de nível?
- **Bancada:** tanque transparente drenando a vazão constante; medição por pressão diferencial, régua visual e balança como referência. Bolhas de 0, 2 e 5 mL, obstrução parcial capilar e aquecimento da perna de referência.
- **Truque:** não medir só erro estático; procurar a condição em que o operador recebe a tendência contrária à realidade.
- **Decisão/métrica:** erro assinado máximo, tempo de indicação invertida e atraso do alarme de nível baixo.
- **DNA:** Playbooks de Ativo + Caderno.

### A2. O analisador que controla o passado
- **Pergunta:** a partir de que atraso de amostragem controlar pela análise é pior do que não fechar a malha?
- **Bancada:** tanque de mistura com condutividade/corante, bomba de amostra e linhas de 1, 5 e 10 m; sensor no tanque, sensor no fim da linha e estratégia de pausar a dosagem durante o tempo morto.
- **Truque:** mesmo controlador PI, provando o ponto em que ele passa a amplificar o distúrbio.
- **Decisão/métrica:** sobressinal, erro integral, consumo de reagente e período de oscilação × tempo morto.
- **DNA:** Planta Virtual + Caderno.

### A3. A válvula com memória
- **Pergunta:** quanto atrito transforma um controlador bem sintonizado em gerador de ciclo-limite?
- **Bancada:** malha de vazão de água com válvula proporcional e freio ajustável no eixo; potenciômetro mede posição real, PI manda o comando. Testar atrito, ganho e pequeno *dither*.
- **Truque:** desenhar o laço de histerese comando × posição e separar defeito mecânico de má sintonia.
- **Decisão/métrica:** amplitude/período do ciclo-limite, tempo travada e redução com *dither* ou malha interna de posição.
- **DNA:** Playbooks de Ativo + Bancada de Rolamentos.

### A4. O termopoço mede a si mesmo
- **Pergunta:** um sensor aprovado na calibração pode estar sistematicamente errado no processo?
- **Bancada:** degrau de temperatura com escoamento controlado; termopar nu, termopoço fino, termopoço espesso, profundidades diferentes e luva simulando incrustação.
- **Truque:** ligar o atraso do sensor a um aquecedor controlado e mostrar o sobressinal causado por instrumento “calibrado”.
- **Decisão/métrica:** constante de tempo, erro estacionário por condução e sobressinal por montagem.
- **DNA:** Manutenção + Caderno.

### A5. Totalizador fantasma
- **Pergunta:** quanta vazão um medidor inventa quando a vazão verdadeira é zero?
- **Bancada:** circuito de água com turbina ou placa de orifício, bomba pulsante, microbolhas e vibração; balança/proveta como verdade; variar amortecimento do transmissor.
- **Truque:** medir o volume fantasma e o preço do filtro digital: quanto ele atrasa a detecção de variação real.
- **Decisão/métrica:** litros fantasma em 10 min, erro com bolhas e atraso ao degrau por amortecimento.
- **DNA:** Bancada de Rolamentos, convertendo assinatura de falha em fenômeno físico.

### A6. pH calibrado, amostra mentirosa
- **Pergunta:** por que um eletrodo passa nos tampões e falha na neutralização?
- **Bancada:** ácido/base diluídos em laboratório; eletrodo limpo × filme fino de óleo, baixa condutividade, compensação de temperatura ligada/desligada; titulação como referência.
- **Truque:** o objeto é a divergência entre calibração aprovada e desempenho no processo.
- **Decisão/métrica:** erro frente à titulação, tempo de resposta, volume excedente dosado e cruzamentos do ponto neutro.
- **DNA:** ID Polímero + Laboratórios Virtuais.

### A7. Detector no lugar certo, nuvem no lugar errado
- **Pergunta:** o detector alarma antes que a zona mais perigosa atinja concentração crítica?
- **Bancada:** câmara transparente fechada, sem ocupação, liberação controlada de CO₂ como gás pesado, obstáculos, ponto baixo e ventilação ligável; sensores em alturas/posições diferentes.
- **Truque:** avaliar a geometria completa — fonte, estratificação, obstáculo, ventilação e posição — não a sensibilidade isolada.
- **Decisão/métrica:** tempo até alarme, concentração máxima não detectada e diferença entre arranjos.
- **DNA:** Radar de Inovação + Editor de Fluxograma.

### A8. Inertização aprovada na saída, reprovada no fundo
- **Pergunta:** quantos volumes de purga limpam o ponto morto, e não apenas a saída?
- **Bancada:** vaso transparente com defletor e ramal morto, CO₂ como traçador purgado com ar; varredura contínua × ciclos de pressão/alívio × posições de entrada/saída.
- **Truque:** o ponto oficial de amostragem declara o vaso seguro enquanto o ramal morto segue contaminado.
- **Decisão/métrica:** volumes de purga até o limiar no pior ponto e razão ramal morto/saída.
- **DNA:** Editor de Fluxograma + Caderno.

### A9. Eletricidade estática sem chama — líquido
- **Pergunta:** onde a carga é gerada: bomba, filtro, mangueira ou queda livre?
- **Bancada:** óleo de silicone/mineral por mangueiras e cartucho filtrante até recipiente metálico isolado tipo copo de Faraday, com eletrômetro simples; enchimento por cima × submerso, aterrado × isolado, com/sem trecho de relaxação.
- **Truque:** medir carga por litro e separar geração, acumulação e dissipação.
- **Decisão/métrica:** carga específica, constante de decaimento e fator de redução do enchimento submerso/aterramento.
- **DNA:** UMI/Fontes Industriais + Playbooks de Ativo.

### A10. A válvula de alívio que bate os dentes
- **Pergunta:** uma válvula correta pode deixar de proteger por causa da tubulação de entrada?
- **Bancada:** reservatório de ar certificado em baixa pressão, válvula de alívio ajustável, restrições intercambiáveis na entrada e contrapressão controlada; pressão rápida e microfone/acelerômetro registram *chatter*.
- **Truque:** testar válvula + instalação; certificado do componente não garante desempenho do conjunto.
- **Decisão/métrica:** perda de carga de entrada no início do *chatter*, frequência, pressão de reassentamento e capacidade efetiva.
- **DNA:** Caderno + Manutenção.

### A11. O SIS que vota contra si mesmo
- **Pergunta:** redundância aumenta a segurança quando todos os sensores sofrem a mesma causa de falha?
- **Bancada:** tanque com três chaves de nível alto de princípios diferentes — boia, condutividade e capacitância — desligando uma bomba de verdade; injetar travamento, revestimento, espuma e bypass temporizado; comparar 1oo1, 1oo2 e 2oo3.
- **Truque:** medir falha sob demanda e desligamento espúrio ao mesmo tempo, incluindo causa comum.
- **Decisão/métrica:** demandas perdidas, desligamentos falsos e efeito do bypass, sem reivindicar nível SIL.
- **DNA:** SINPAC + Editor de Fluxograma.

### A12. Chuva de alarmes, operador cego
- **Pergunta:** quantos alarmes adicionais tornam o operador mais lento para reconhecer o único crítico?
- **Bancada:** painel físico com lâmpadas/buzinas ligado a processo real de nível, temperatura e vazão; mesmo roteiro de distúrbios com alarmes mal racionalizados × prioridades, banda morta e atrasos ajustados; participantes alternam sem conhecer o roteiro.
- **Truque:** o resultado é a curva carga de alarmes × erro humano × tempo de resposta.
- **Decisão/métrica:** tempo para ação correta, alarmes críticos perdidos, ações erradas e alarmes/10 min.
- **DNA:** Vagas/IndústriaEDU pelas competências do operador + Radar de Inovação.

### A13. O pico que o sensor lento não viu — e o perfil de fechamento que o doma
- **Pergunta:** a tubulação pode sofrer um transiente que o registro normal mostra como seguro? E fechar 80% rápido + 20% devagar reduz o pico sem alongar demais o fechamento?
- **Bancada:** linha transparente de água, fechamento em tempos controlados e em dois estágios, bolsão de ar variável, válvula de retenção e transdutor rápido; comparar amostragem lenta/rápida e pequeno acumulador.
- **Truque:** confrontar pico real, equação de Joukowsky e pico “visto” pela aquisição; otimizar a forma da curva, não só “fechar devagar”.
- **Decisão/métrica:** pressão máxima, erro da previsão, efeito do bolsão e tempo mínimo de fechamento para ficar abaixo do limite.
- **DNA:** Caderno + Bancada de Rolamentos.

### A14. A interface que não existe
- **Pergunta:** quando óleo/água formam faixa emulsionada, qual sensor mede a interface — e qual inventa uma?
- **Bancada:** separador transparente com emulsão/espuma controlada; boia, capacitiva, condutividade e pressão diferencial comandam, em rodadas separadas, a válvula de saída; medir arraste de óleo na água.
- **Truque:** interface como zona com espessura e incerteza, não como linha; escolher o erro operacionalmente menos perigoso.
- **Decisão/métrica:** divergência entre sensores em cm, espessura da emulsão, estabilização e arraste por estratégia.
- **DNA:** Planta Virtual + Laboratórios Virtuais.

---

# B. Processo, separação, utilidades e energia

### B1. Incrustação reversível: limpar o trocador com CO₂
- **Pergunta:** pulso de água carbonatada dissolve CaCO₃ e recupera desempenho sem abrir o trocador?
- **Bancada:** trocador de placas transparente com cupom removível; quente a 60 °C, frio com CaCl₂ + NaHCO₃ diluídos; comparar água, CO₂ borbulhado e ácido cítrico diluído.
- **Truque:** fouling como equilíbrio carbonato controlável, não sujeira para raspar.
- **Decisão/métrica:** queda/recuperação do coeficiente global U, ΔP, massa do cupom e tempo; avançar se recuperar ≥80% do U inicial por cinco ciclos.
- **DNA:** Caderno + Playbooks de Ativo.

### B2. Desemulsificação acústica pela interface
- **Pergunta:** existe janela de potência/tempo que coalesce emulsão óleo/água sem aquecer nem reemulsificar?
- **Bancada:** frascos idênticos com emulsão padronizada; banho ultrassônico/piezo com controle de temperatura; repouso e centrifugação manual como comparação.
- **Truque:** mapear a fronteira coalescência × reemulsificação.
- **Decisão/métrica:** tempo para 90% de separação, tamanho de gota, turbidez e energia específica Wh/L.
- **DNA:** ID Polímero + Laboratórios Virtuais.

### B3. Espuma que concentra
- **Pergunta:** que vazão de ar e altura de coluna maximizam enriquecimento sem destruir recuperação?
- **Bancada:** coluna de acrílico com difusor, azul de metileno diluído e surfactante; coletar espuma colapsada e comparar colorimetricamente sob luz fixa.
- **Truque:** espuma deixa de ser defeito e vira fase separadora de altíssima área interfacial.
- **Decisão/métrica:** fator de enriquecimento, recuperação %, produção de espuma e curva enriquecimento × recuperação.
- **DNA:** Caderno + Radar de Inovação.

### B4. Flooding controlado pela molhabilidade do recheio
- **Pergunta:** mudar só a molhabilidade desloca o ponto de inundação de coluna contracorrente?
- **Bancada:** anéis cerâmicos idênticos, metade sem tratamento e metade hidrofóbicos; ar ascendente, água descendente, manômetro e pesagem do holdup.
- **Truque:** isolar química de superfície mantendo geometria e fração de vazios.
- **Decisão/métrica:** ΔP × vazão de gás, velocidade de flooding, holdup e ângulo de contato.
- **DNA:** Caderno + Editor de Fluxograma.

### B5. Fluidização pulsada contra canalização
- **Pergunta:** pulsos com a mesma vazão média fluidizam melhor sólido coesivo que ar contínuo?
- **Bancada:** coluna fechada com areia fina seca/levemente úmida; solenoide gera pulsos de 0,5–3 Hz; camadas coloridas medem mistura por imagem.
- **Truque:** dinâmica do pulso rompe canais sem simplesmente aumentar vazão e arraste.
- **Decisão/métrica:** expansão do leito, ΔP médio/desvio, tempo de mistura, canalização visual e consumo de ar.
- **DNA:** Caderno + Bancada de Rolamentos.

### B6. Secador de ar de instrumento por adsorção regenerável
- **Pergunta:** quantos ciclos a sílica suporta antes de perder capacidade útil, e qual o custo energético por kg de água removida?
- **Bancada:** ar úmido atravessa sílica indicadora sem cobalto; frente de saturação visível, umidade de saída na linha, regeneração com ar quente em ciclos.
- **Truque:** mini sistema TSA com breakthrough, regeneração e degradação cíclica medidos — não filtro descartável.
- **Decisão/métrica:** breakthrough, g água/kg sílica, energia/kg removido e perda após 10 ciclos.
- **DNA:** Caderno + UMI/Fontes + SINPAC.

### B7. Purgador transparente que se diagnostica pelo som
- **Pergunta:** falhas de purgador têm assinaturas acústicas distinguíveis antes da inspeção visual?
- **Bancada:** câmara transparente de baixa pressão com boia, água como condensado e ar como substituto seguro do vapor; simular normal, boia furada, sede suja, bypass aberto e saída obstruída.
- **Truque:** biblioteca física de falhas e diagnóstico cego pelo ciclo sonoro.
- **Decisão/métrica:** condensado drenado, perda de ar, frequência dos ciclos, espectro e acerto na classificação cega. Declarar o limite: ar não é vapor.
- **DNA:** Playbooks de Ativo + Manutenção.

### B8. Torre de resfriamento híbrida na fronteira água × energia
- **Pergunta:** quando trocar seco por evaporativo economiza água sem gastar energia demais no ventilador?
- **Bancada:** torre pequena com recheio molhado, ventilador variável e radiador seco em bypass; balança mede reposição, wattímetro mede ventilador.
- **Truque:** produto é a curva de Pareto água × energia × approach, não “uma torre que resfria”.
- **Decisão/métrica:** approach, range, L/G, litros/kWh térmico e energia do ventilador/kW rejeitado; ponto de comutação seco/úmido.
- **DNA:** Caderno + UMI/Fontes.

### B9. Severe slugging domado pelo menor estrangulamento
- **Pergunta:** qual o menor choke na base do riser que estabiliza golfadas sem ΔP excessivo?
- **Bancada:** tubo inclinado alimentando riser vertical ar/água; orifícios intercambiáveis na base e câmara coletora; registrar pressão, período e líquido arrastado.
- **Truque:** reproduzir em escala segura o dilema estabilidade × perda de carga.
- **Decisão/métrica:** amplitude/período de pressão, frequência de golfadas, massa por evento e penalidade permanente.
- **DNA:** Planta Virtual + Caderno + Editor de Fluxograma.

### B10. Cavitação ouvida antes da bomba perder desempenho
- **Pergunta:** assinatura acústica detecta cavitação incipiente antes da queda clássica de 3% na altura?
- **Bancada:** bomba 12 V em circuito fechado, estrangulamento na sucção, manômetros, vazão e gravação sonora na voluta; variar sucção e temperatura.
- **Truque:** comparar limiar acústico com limiar hidráulico.
- **Decisão/métrica:** NPSH estimado, queda de altura, nível/espectro sonoro e margem entre detecção e perda de desempenho.
- **DNA:** Bancada de Rolamentos + Playbooks de Ativo.

### B11. RTD com agitação reversa
- **Pergunta:** inverter periodicamente o agitador reduz zonas mortas com a mesma rotação média?
- **Bancada:** tanque transparente de 5 L, traçador salino/corante em pulso, agitador DC reversível, com/sem chicanas e intervalos diferentes; condutividade/cor na saída gera RTD.
- **Truque:** atacar rotação de corpo sólido pela reversão temporal, não por mais potência.
- **Decisão/métrica:** tempo médio, variância, tanques em série equivalentes, volume morto estimado e homogeneização visual.
- **DNA:** Caderno + Laboratórios Virtuais.

### B12. Hidrociclone com água de lavagem
- **Pergunta:** pequena vazão de lavagem melhora pureza do underflow sem derrubar recuperação?
- **Bancada:** hidrociclone transparente ~50 mm, areia fina + esferas de vidro coloridas, vortex finders intercambiáveis e injeção controlada de lavagem.
- **Truque:** compromisso pureza × recuperação × diluição, como em circuito real de classificação.
- **Decisão/métrica:** recuperação, pureza, split de água, ΔP, eficiência por tamanho e d50 estimado.
- **DNA:** Caderno + Vagas/Cursos pelas competências.

### B13. Condensação em gotas contra trocador maior
- **Pergunta:** revestimento hidrofóbico barato mantém condensação em gotas tempo suficiente para compensar degradação/reaplicação?
- **Bancada:** placa de cobre resfriada exposta a vapor de baixa pressão em câmara protegida; cobre limpo, silicone, cera e PTFE, com ciclos e traço de óleo contaminante.
- **Truque:** foco na vida útil da engenharia de superfície sob contaminação.
- **Decisão/métrica:** massa condensada/área/tempo, fluxo aparente, perda por ciclo e ciclos até voltar a filme.
- **DNA:** UMI/Fontes + Caderno + Manutenção.

---

# C. Materiais, integridade, manutenção, qualidade e ambiente

### C1. A armadilha de orvalho — corrosão sob isolamento
- **Pergunta:** o isolamento protege o tubo ou cria uma câmara de corrosão?
- **Bancada:** aço-carbono a 50–80 °C com lã de vidro, espuma elastomérica e capa metálica furada; ciclos de névoa salina diluída/secagem, cupons pintados e sem pintura.
- **Truque:** medir tempo molhado sob o isolamento, não só corrosão final.
- **Decisão/métrica:** perda de massa, pite e horas acima de 80% de umidade; menor tempo molhado por custo.
- **DNA:** Playbooks de Ativo + Manutenção.

### C2. O parafuso que mente
- **Pergunta:** torque aplicado garante carga real no flange depois de ciclos térmicos?
- **Bancada:** flange pequeno com ar em baixa pressão; gaxetas de PTFE expandido, grafite e fibra; seco × lubrificado, cruzado × sequencial, aquecimento/resfriamento controlado.
- **Truque:** separar torque, carga residual e vazamento.
- **Decisão/métrica:** decaimento de pressão, torque residual e compressão da gaxeta; procedimento que veda após 10 ciclos.
- **DNA:** Caderno + Playbooks de Ativo.

### C3. Caçador de vazamentos invisíveis — LDAR honesto
- **Pergunta:** até onde um sensor barato realmente detecta vazamento tipo LDAR?
- **Bancada:** válvula/conexão liberando CO₂ em vazões conhecidas por capilares; vento de 0,5–3 m/s; sensor NDIR varia distância, altura e ângulo.
- **Truque:** mapear falsos negativos, não só “achar o vazamento”.
- **Decisão/métrica:** probabilidade de detecção por vazão/distância/vento e curva ROC; rota e distância máxima de inspeção.
- **DNA:** Radar de Inovação + Laboratórios Virtuais.

### C4. Pellet fugitivo
- **Pergunta:** a maior perda de pellet ocorre no vazamento ou durante a limpeza?
- **Bancada:** transferência de pellets PP/PE sobre piso com ralo simulado; varrição, aspiração, tela e contenção, seco e úmido.
- **Truque:** vassoura como mecanismo de dispersão ambiental.
- **Decisão/métrica:** massa recuperada, massa no ralo e tempo; método com recuperação >98% sem aumentar tempo >20%.
- **DNA:** Radar de Inovação + Planta Virtual.

### C5. DSC de pobre — memória térmica do polímero
- **Pergunta:** dá para identificar lote/contaminação pela assinatura térmica de baixo custo?
- **Bancada:** amostras cegas PE, PP, PS e misturas com aquecimento/resfriamento controlado e termopares; fusão/cristalização, contração, densidade e dureza.
- **Truque:** testar amostras adulteradas, não só polímero puro.
- **Decisão/métrica:** acerto em cegas e limite de contaminação detectável; liberar, segregar ou mandar ao FT-IR.
- **DNA:** ID Polímero + Caderno.

### C6. Autópsia do óleo
- **Pergunta:** qual teste barato percebe primeiro que o lubrificante está morrendo?
- **Bancada:** óleo novo, oxidado por aquecimento controlado e contaminado com água/partículas; viscosidade capilar, mancha em papel, partículas magnéticas em microscópio de celular e acidez simplificada.
- **Truque:** confrontar testes de oficina com degradação real e achar alarme precoce/falso.
- **Decisão/métrica:** correlação de cada teste com viscosidade/acidez; limite de troca ou filtragem.
- **DNA:** Playbooks de Ativo + Manutenção.

### C7. A face que chora — selo mecânico
- **Pergunta:** selo perfeito é o que não vaza nada?
- **Bancada:** selo simples em carcaça transparente com água; faces de carbono, cerâmica e acrílico; variar mola, desalinhamento, rotação e flush.
- **Truque:** procurar a janela ótima de microvazamento que lubrifica e resfria.
- **Decisão/métrica:** gotas/min, temperatura da face e desgaste; rejeitar excesso e operação seca/quente.
- **DNA:** Playbooks de Ativo + Laboratórios Virtuais.

### C8. Ânodo sacrificado ou desperdiçado?
- **Pergunta:** mais proteção catódica é sempre melhor?
- **Bancada:** areia úmida salina, cupons revestidos com defeitos controlados, ânodos Zn/Mg/Al em distâncias diferentes; potencial, corrente, pH no defeito e perda de massa.
- **Truque:** demonstrar subproteção e superproteção com dano ao revestimento no mesmo experimento.
- **Decisão/métrica:** faixa de potencial que protege sem descolar e consumo do ânodo por área protegida.
- **DNA:** Caderno + Manutenção.

### C9. A faísca que não vem — estática em grânulos
- **Pergunta:** aterramento ou umidade controla melhor a estática na transferência de grânulos?
- **Bancada:** grânulos seguros por PVC, aço aterrado e aço isolado, umidade ~40% e ~70%; potencial e dissipação com eletroscópio calibrado/sensor de campo.
- **Truque:** fatorial velocidade × material × umidade.
- **Decisão/métrica:** potencial máximo e meia-vida da carga; material, aterramento e velocidade segura.
- **DNA:** Radar de Inovação + Editor de Fluxograma.

### C10. O respiro do tanque
- **Pergunta:** cor, disco flutuante ou válvula P/V reduz mais perdas por respiração?
- **Bancada:** minitanques com água morna e ciclo térmico por lâmpada; branco/preto/isolado, disco flutuante e P/V simplificada; extrapolar por cálculo para pressão de vapor de hidrocarboneto.
- **Truque:** separar evaporação, expansão térmica e abertura de válvula.
- **Decisão/métrica:** massa perdida/ciclo e pressão de abertura; maior redução por real investido.
- **DNA:** Caderno + Planta Virtual.

### C11. A câmera térmica mente
- **Pergunta:** quanto do diagnóstico termográfico é temperatura — e quanto é emissividade?
- **Bancada:** tubo com água quente e níveis variáveis; inox polido, aço pintado, fita e isolamento molhado; câmera de celular × termopares em ângulos/distâncias diferentes.
- **Truque:** câmera como objeto de calibração, não oráculo.
- **Decisão/métrica:** erro em °C por superfície e acerto em nível/isolamento molhado; protocolo com correção obrigatória.
- **DNA:** Manutenção + Laboratórios Virtuais.

### C12. Trinca que nasce no pé da solda
- **Pergunta:** geometria do reforço importa mais que o material na fadiga da junta?
- **Bancada:** chapas soldadas com perfis diferentes, flexão cíclica de baixa amplitude por motor excêntrico, líquido penetrante periódico e registro do ponto de iniciação.
- **Truque:** comparar juntas visualmente “boas” que concentram tensão de formas diferentes.
- **Decisão/métrica:** ciclos até primeira trinca detectável e local; perfil com maior vida sem massa extra relevante.
- **DNA:** Playbooks de Ativo + UMI/Fontes.

### C13. A amostra que mente
- **Pergunta:** o erro está na análise ou no ponto de coleta?
- **Bancada:** tanque estratificado água salgada/corante; amostragem topo/meio/fundo antes/depois de recirculação; condutividade/cor × composição média conhecida.
- **Truque:** laboratório preciso pode liberar tanque errado.
- **Decisão/métrica:** erro % por ponto e tempo mínimo de mistura; ponto, purga e critério de representatividade.
- **DNA:** Planta Virtual + Caderno.

---

# D. Fora da curva — petroquímica específica

### D1. Pig transparente que acha a restrição
- **Pergunta:** dá para localizar uma restrição interna sem abrir a linha, só por tempo, pressão e assinatura de passagem?
- **Bancada:** tubo de acrílico com curvas e restrição intercambiável; cápsula com ímã/IMU de celular, sensores de passagem e ΔP; variar vazão e diâmetro da restrição.
- **Truque:** pigging como problema de localização e incerteza, não como cápsula passeando no tubo.
- **Decisão/métrica:** erro de localização em cm, velocidade da cápsula, ΔP e condição em que ela trava.
- **DNA:** Editor de Fluxograma + Planta Virtual + Playbook de Tubulação.

### D2. A placa de orifício danificada cobra em silêncio
- **Pergunta:** quanto erro de medição fiscal nasce de borda arredondada, incrustação ou instalação imperfeita?
- **Bancada:** placas intercambiáveis — borda viva, arredondada, com depósito simulado e desalinhada; balança como verdade, ΔP e vazão em faixa ampla.
- **Truque:** transformar defeito geométrico pequeno em erro % e em dinheiro extrapolado com premissas declaradas.
- **Decisão/métrica:** erro por condição, repetibilidade e critério de inspeção/troca da placa.
- **DNA:** Caderno — Medição Fiscal/Placa de Orifício + Fontes Industriais.

### D3. Dedo frio de parafina
- **Pergunta:** depósito cresce mais por parede fria, por baixo cisalhamento ou pela combinação dos dois?
- **Bancada:** *cold finger* resfriado imerso em óleo mineral com parafina aquecida sob controle; variar ΔT e agitação, pesar depósito e fotografar morfologia.
- **Truque:** flow assurance em escala de bancada, com mapa temperatura × cisalhamento para intervalo de pigging.
- **Decisão/métrica:** taxa de deposição g/h, espessura, temperatura de início e efeito da agitação.
- **DNA:** Caderno — Fluidos Petroquímicos + Playbook de Tubulação.

### D4. Leito gotejante mal molhado
- **Pergunta:** o reator falha por química ou porque o líquido nunca molhou o catalisador?
- **Bancada:** coluna com recheio inerte, distribuidor bom × ruim, corante e coleta setorizada na saída; variar vazão de líquido/gás e altura.
- **Truque:** eficiência de molhamento e fluxo de parede como causa escondida de baixa conversão.
- **Decisão/métrica:** distribuição por setor, fração de parede, holdup e uniformidade mínima aceitável do distribuidor.
- **DNA:** Caderno — Coluna de Recheio + Editor de Fluxograma.

### D5. Surge de compressor sem compressor industrial
- **Pergunta:** qual sinal aparece antes do surge — e quanto reciclo anti-surge custa em energia?
- **Bancada:** soprador, volume pulmão e válvula de estrangulamento; mapa pressão × vazão, pulsação de pressão e abertura de reciclo controlada.
- **Truque:** construir a fronteira de estabilidade e precursores, não só ouvir o soprador “engasgar”.
- **Decisão/métrica:** ponto de surge, amplitude/frequência precursora, vazão mínima estável e penalidade do reciclo.
- **DNA:** Playbook de Compressor + Caderno — Compressores.

### D6. Demister que vira fonte de arraste
- **Pergunta:** a partir de que velocidade o eliminador de névoa passa a gerar o arraste que deveria evitar?
- **Bancada:** névoa de água em ar ascendente, malhas de densidades diferentes, coleta e pesagem do arraste, ΔP e observação de re-arraste.
- **Truque:** procurar a inversão de função do interno do separador.
- **Decisão/métrica:** arraste mg/m³, ΔP, velocidade de inundação/re-arraste e malha ótima por faixa.
- **DNA:** Playbook de Separador Trifásico + Caderno — Bifásico.

### D7. Silo que segrega o produto que misturou
- **Pergunta:** enchimento e descarga podem desfazer a mistura de pellets/finos?
- **Bancada:** silo transparente com pellets de cores/tamanhos diferentes; enchimento central × distribuído, descarga em funil × massa simulada, amostragem ao longo do tempo.
- **Truque:** qualidade do produto como função da história de enchimento, não só da formulação.
- **Decisão/métrica:** variação de composição por fração descarregada, segregação de finos e arranjo de enchimento mais estável.
- **DNA:** Caderno — Silo/Jenike + Pellet Fugitivo.

### D8. Espuma em amina/TEG: antiespumante também erra a dose
- **Pergunta:** subdose não controla e sobredose piora? Onde fica a janela?
- **Bancada:** coluna de borbulhamento com solução surfactante e traço de óleo como contaminante; CO₂ como gás, pH como sinal de absorção, altura de espuma e arraste coletado; doses crescentes de antiespumante seguro.
- **Truque:** tratar aditivo como variável de processo com ótimo e penalidade, não como “pinga que resolve”.
- **Decisão/métrica:** altura/estabilidade da espuma, arraste, variação de pH e dose ótima por contaminante.
- **DNA:** Caderno — Aminas + Radar de Inovação.

---

## Como escolher sem cair no genérico

Use esta triagem antes de fechar tema com o orientador:

| Critério | Pergunta de corte |
|---|---|
| Fenômeno | Existe uma variável física que muda de comportamento, inverte sinal ou tem ótimo interior? |
| Verdade independente | Consigo provar a indicação errada com balança, titulação, massa, tempo ou sensor rápido? |
| Decisão | O resultado muda uma conduta de operação/manutenção/inspeção? |
| Bancada | Cabe em fluidos seguros, baixa pressão e materiais de laboratório SENAI? |
| Evidência | Gera dataset próprio, com fonte, limite e incerteza — no padrão dos seus repos? |
| Portfólio | Um recrutador de operação/instrumentação reconhece a competência sem precisar de explicação longa? |

Se uma ideia não passar em fenômeno + verdade independente + decisão, ela volta para a gaveta.

## Próximo passo sugerido

Escolher **uma** das 10 do ranking e transformar em proposta de uma página: problema, bancada, variáveis, controles, segurança, cronograma, lista de materiais e critério de sucesso. Eu recomendo começar por **A1, A2 ou A8** — são as mais difíceis de confundir com projeto genérico e as mais fáceis de defender visualmente.
