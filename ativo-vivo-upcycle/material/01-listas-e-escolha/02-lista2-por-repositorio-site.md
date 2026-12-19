# Lista 2 — cada repositório/site transformado em projeto integrador

**Técnico em Petroquímica (SENAI) — 19/12/2026**

## Aviso sobre “privados”

Na conta conectada `projetoindustrial`, a busca por repositórios privados retornou **0 acessíveis ao Muse**; o inventário visível é de **21 repositórios públicos**. Isso não prova que não existam privados fora da seleção do GitHub App. Se existirem, eles precisam ser selecionados para o Muse enxergar; sem isso, esta lista usa os 21 repos acessíveis + a lista de sites do GitHub Pages.

Unidades analisadas: **23** — 21 repos, com Recursos O&G e Carreiras e Bolsas separados do repo raiz porque são sites próprios dentro dele.

Vereditos usados:

- **FÉRTIL** — gera vários projetos integradores de verdade.
- **FRACO/CAMADA** — não sustenta sozinho um projeto técnico; serve como camada de método, competência ou avaliação.
- **INÚTIL neste recorte** — zero ideia honesta como projeto integrador petroquímico. Não é juízo de qualidade do site; é inadequação para bancada SENAI.

Códigos A1–D8 remetem à primeira lista de 48 ideias.

---

## Resumo do veredito

| Unidade | Veredito | Ideias |
|---|---:|---:|
| Caderno | FÉRTIL | 8 |
| Editor de Fluxograma | FÉRTIL | 4 |
| Planta Virtual | FÉRTIL | 4 |
| Manutenção | FÉRTIL | 4 |
| Playbooks de Ativo | FÉRTIL | 6 |
| Bancada de Rolamentos | FÉRTIL, com risco de repetição | 3 |
| ID Polímero | FÉRTIL | 5 |
| Fontes Industriais | FÉRTIL | 3 |
| Bancada Industrial/UMI | FÉRTIL | 3 |
| Radar de Inovação | FÉRTIL | 3 |
| Laboratórios Virtuais | FRACO/CAMADA | 2 |
| Simulados/Central de Estudos | FRACO/CAMADA | 1 |
| Vagas | FRACO/CAMADA | 1 |
| IndústriaEDU | FRACO/CAMADA | 1 |
| SINPAC | FRACO/CAMADA | 1 |
| Portal Projeto Industrial (raiz) | INÚTIL direto | 0 |
| Recursos O&G | INÚTIL direto | 0 |
| Carreiras e Bolsas | INÚTIL direto | 0 |
| Catálogo de Cursos Gratuitos | INÚTIL direto | 0 |
| Portal Rede Federal | INÚTIL direto | 0 |
| Eventos Industriais | INÚTIL direto | 0 |
| Simulador de Rotas | INÚTIL neste recorte | 0 |
| Levantamento de Literatura de Rotas | INÚTIL neste recorte | 0 |

---

# FÉRTEIS

## 1. Caderno — 61 módulos viram 61 hipóteses testáveis
Site/repo: `caderno` → https://projetoindustrial.github.io/caderno/

Transformação: cada módulo deixa de ser calculadora e vira previsão a ser confrontada com bancada. O projeto é o erro do modelo, não a conta.

- **Rede em loop que desbalanceia** — rede física com ramais e válvulas; comparar distribuição de vazão medida com Hardy Cross do Caderno e achar onde rugosidade/válvula real quebra o modelo. *Novo.*
- **Líquido confinado aquecido pelo sol** — trecho cheio e bloqueado, aquecimento controlado, pressão sobe sem bomba; testar alívio térmico e erro da estimativa de expansão. *Novo.*
- **Ventosa que salva o tanque do vácuo** — drenagem rápida com/sem admissão de ar; medir depressão, deformação visual de recipiente flexível seguro e tempo de equalização. *Novo.*
- **Diâmetro econômico com energia medida** — mesmo circuito com diâmetros diferentes, wattímetro na bomba e custo de ciclo de vida com premissas declaradas; o ótimo muda com preço de energia e horas/ano. *Novo.*
- **NPSH/cavitação ouvida** — B10.
- **PSV que bate os dentes** — A10.
- **Golpe de aríete e perfil de fechamento** — A13.
- **Placa de orifício danificada** — D2.

## 2. Editor de Fluxograma — desenho que executa consequência
Site/repo: `editor-fluxograma` → https://projetoindustrial.github.io/editor-fluxograma/

Transformação: o fluxograma vira P&ID vivo ligado a uma bancada pequena; mudar o desenho muda intertravamento, alarme e consequência física.

- **HAZOP que acontece** — remover válvula de retenção, inverter sentido ou bloquear saída no editor e executar a consequência segura na bancada; medir tempo até alarme/intertravamento. *Novo.*
- **Conexão incompatível com poka-yoke** — o editor sinaliza incompatibilidade, mas ainda cria a conexão; projetar acoplamentos físicos codificados por cor/forma e testar erro de montagem com voluntários cronometrados. *Novo.*
- **Partida/parada segura com erro induzido** — sequência de válvulas em painel físico guiada pelo fluxograma; injetar passo fora de ordem e medir se o sistema detecta antes do estado perigoso simulado. *Novo.*
- **Inertização e ramal morto desenhados no grafo** — A8, usando o editor para declarar onde estão os pontos mortos antes do teste.

## 3. Planta Virtual — gêmeo que precisa confessar o erro
Site/repo: `planta-virtual-site` → https://projetoindustrial.github.io/planta-virtual-site/

Transformação: não apresentar simulação; calibrar um modelo contra bancada real e publicar onde ele erra.

- **Model mismatch como produto** — miniplanta tanque–trocador–separador; modelo prevê nível/temperatura/interface, bancada mede; entregar mapa de erro por regime operacional. *Novo.*
- **Sensor virtual sob julgamento** — estimar variável não medida por balanço/modelo e confrontar com sensor escondido de referência; decidir quando o inferencial pode controlar. *Novo.*
- **Propagação de distúrbio entre unidades** — pulso de vazão/temperatura atravessa três equipamentos; medir atraso, atenuação e amplificação por unidade. *Novo.*
- **Analisador que controla o passado** — A2.

## 4. Manutenção — fontes viram dataset físico com licença limpa
Site/repo: `manutencao` → https://projetoindustrial.github.io/manutencao/

Transformação: onde a fonte aberta é ambígua/restrita, gerar dado próprio de falha induzida, com licença e limite declarados.

- **RUL sem IA mágica** — degradar filtro, óleo ou selo até limiar conhecido; testar se tendência simples prevê a troca antes da falha e quantas horas de antecedência. *Novo.*
- **Falso alarme custa quanto?** — mesmo sinal, limiares diferentes; contar alarme falso, falha perdida e custo operacional assumido em cenário declarado. *Novo.*
- **Sensor barato contra referência** — vibração/temperatura/pressão de baixo custo × instrumento de referência em falha induzida; erro, atraso e ponto de cegueira. *Novo.*
- **Autópsia do óleo / câmera térmica mente** — C6 e C11.

## 5. Playbooks de Ativo — preencher lacuna onde falta dado aberto
Site/repo: `playbooks-de-ativo` → https://projetoindustrial.github.io/playbooks-de-ativo/

Transformação: escolher playbook com poucos dados abertos e produzir o dataset que falta, em bancada.

- **Forno: chama torta, tubo quente** — queimador de bancada seguro/substituto térmico com IR e termopares; desequilíbrio de chama, ponto quente e protocolo de inspeção. *Novo, com aprovação e limites do laboratório.*
- **Chiller: approach que denuncia fouling** — circuito de água gelada pequeno; incrustar/restringir condensador, medir approach, energia e recuperação após limpeza. *Novo.*
- **Vaso/separador: nível falso por espuma** — A14.
- **Tanque: respiro e perdas** — C10.
- **Emissões fugitivas: LDAR honesto** — C3.
- **SIS: votação e causa comum** — A11.

## 6. Bancada de Rolamentos — sintético contra real
Site/repo: `bancada-rolamentos` → https://projetoindustrial.github.io/bancada-rolamentos/

Transformação: o risco é repetir o próprio TCC/simulador. A saída é auditar o sintético com sinal real.

- **O simulador acerta o mundo real?** — gravar motor/bancada simples com desalinhamento, folga e lubrificação pobre induzidos com segurança; diagnóstico cego comparando assinatura real × sintética. *Novo.*
- **Graxa demais também falha** — rolamento em bancada com quantidades controladas de lubrificante; temperatura, torque e vibração por excesso/falta. *Novo.*
- **Desalinhamento progressivo** — acoplamento com calços medidos; vibração e temperatura por desalinhamento angular/paralelo e critério de correção. *Novo.*

## 7. ID Polímero — qualidade de lote, não só identificação
Site/repo: `id-polimero` → https://projetoindustrial.github.io/id-polimero/

Transformação: sair do “qual polímero é” para decisão de liberar/segregar lote.

- **DSC de pobre e contaminação** — C5.
- **Umidade de pellet antes da extrusão** — secagem controlada, massa, bolhas/defeitos em filme prensado simples e limite de umidade por defeito. *Novo.*
- **Melt flow de bancada** — extrusão capilar simples e segura de polímero fundido sob controle térmico rigoroso, ou substituto reológico declarado; comparar lotes e contaminação. *Novo, depende de laboratório equipado.*
- **Finos e poeira no transporte pneumático** — C9 + D7.
- **Pellet fugitivo e segregação em silo** — C4 e D7.

## 8. Fontes Industriais — proveniência como experimento
Site/repo: `fontes-industriais` → https://projetoindustrial.github.io/fontes-industriais/

Transformação: reproduzir em bancada um fenômeno de dataset aberto e mostrar o que a fonte não conta: calibração, regime, incerteza e licença.

- **Reproduzir para desconfiar** — escolher dataset aberto de processo/manutenção, repetir fenômeno em escala segura e comparar distribuição, não só média. *Novo.*
- **Licença que trava o projeto** — mapear quais dados podem virar evidência pública do TCC e quais só podem ser citados; entregar pacote de dados próprio reutilizável. *Novo, metodológico.*
- **Benchmark de sensor com fonte de referência** — variação do item de Manutenção, usando Fontes para escolher referência e declarar limite.

## 9. Bancada Industrial/UMI — ferramenta, norma e bancada na mesma cadeia
Site/repo: `umi` → https://projetoindustrial.github.io/umi/

Transformação: pegar um item do catálogo, seguir a cadeia ferramenta → norma/método → medição física → decisão.

- **Propriedade medida contra tabela** — densidade/viscosidade de misturas seguras em temperaturas diferentes; erro do modelo/tabela e efeito no cálculo de bomba/trocador do Caderno. *Novo.*
- **Norma sem bancada é opinião** — executar método simplificado de inspeção/medição e medir repetibilidade entre operadores. *Novo.*
- **Estática em líquido e grânulos** — A9 e C9.

## 10. Radar de Inovação — problema aberto com experimento que pode matar a ideia
Site/repo: `radar-inovacao` → https://projetoindustrial.github.io/radar-inovacao/

Transformação: escolher problema do radar e desenhar o teste mais barato capaz de refutar a solução em uma semana de bancada.

- **Problema sem dono** — pellet, LDAR ou alarmes: C4, C3 e A12.
- **TRL honesto** — declarar nível de maturidade antes/depois do protótipo e o que falta para sair da bancada. *Novo, camada de qualquer ideia.*
- **Experimento de morte rápida** — critério prévio de abandono: se a métrica não passar do limiar, a ideia morre e o relatório publica o resultado negativo. *Novo, método.*

---

# FRACOS/CAMADA — úteis, mas não sustentam sozinhos

## 11. Laboratórios Virtuais
Site/repo: `laboratorios-virtuais` → https://projetoindustrial.github.io/laboratorios-virtuais/

- **Virtual contra real** — executar o mesmo fenômeno em simulação de terceiro e bancada física; medir divergência e explicar por premissa do modelo. *Novo.*
- **Replicar clássico com material local** — escolher experimento virtual conhecido e reconstruir com material de laboratório SENAI, comparando custo e fidelidade. *Novo.*

Veredito: bom como validação cruzada; fraco como tema central, porque o fenômeno vem de fora.

## 12. Simulados / Central de Estudos
Site/repo: `simulados` → https://projetoindustrial.github.io/simulados/

- **Erro conceitual vira bancada** — minerar questões com maior erro, identificar a intuição errada e montar experimento que quebra essa intuição; pré/pós-teste com a turma. *Novo.*

Veredito: forte como camada de aprendizagem de qualquer projeto; sozinho, vira projeto de ensino, não de petroquímica.

## 13. Vagas
Site/repo: `vagas` → https://projetoindustrial.github.io/vagas/

- **Competência empregável como critério de escolha** — extrair dos perfis/vagas as competências técnicas recorrentes e usar como critério para escolher a bancada e a evidência de portfólio. *Novo, camada.*

Veredito: não gera fenômeno físico. Sem extração atual dos perfis, qualquer ranking de competência seria chute; por isso aqui é método, não conclusão.

## 14. IndústriaEDU
Site/repo: `industriaedu` → https://projetoindustrial.github.io/industriaedu/

- **Matriz CNCT/NR do projeto** — mapear quais competências e normas o projeto integrador realmente demonstra e quais lacunas precisam de curso complementar do Catálogo. *Novo, camada.*

Veredito: organiza justificativa e trilha; não é bancada.

## 15. SINPAC
Site/repo: `sinpac-site` → https://projetoindustrial.github.io/sinpac-site/

- **Anti-repetição de TCC** — levantar trabalhos similares, declarar lacuna e provar que o tema escolhido não é cópia de projeto anterior. *Novo, método.*

Veredito: útil para estado da arte; como projeto central, vira bibliometria, não petroquímica.

---

# INÚTEIS NESTE RECORTE — zero ideia honesta

## 16. Portal Projeto Industrial (repo raiz)
Site/repo: `projetoindustrial.github.io` → https://projetoindustrial.github.io/

Zero. É distribuição/integração. Serve para publicar o resultado, não para gerar bancada.

## 17. Recursos O&G
Site: https://projetoindustrial.github.io/recursos/

Zero direto. Pode contextualizar offshore/O&G, mas não fornece fenômeno, variável ou decisão de bancada SENAI.

## 18. Carreiras e Bolsas
Site: dentro do portal raiz.

Zero direto. Carreira/bolsa não é projeto integrador técnico; no máximo, destino depois do projeto.

## 19. Catálogo de Cursos Gratuitos
Site/repo: `catalogo-cursos-gratuitos` → https://projetoindustrial.github.io/catalogo-cursos-gratuitos/

Zero direto. Serve para fechar lacuna de competência do projeto escolhido, não para ser o projeto.

## 20. Portal Rede Federal
Site/repo: `portal-rede-federal` → https://projetoindustrial.github.io/portal-rede-federal/

Zero direto. Comparar instituição/curso não integra processo, instrumentação, manutenção e segurança em bancada.

## 21. Eventos Industriais
Site/repo: `eventos-industriais` → https://projetoindustrial.github.io/eventos-industriais/

Zero direto. Serve para divulgar defesa, achar palestra e banca; não gera experimento.

## 22. Simulador de Rotas
Site/repo: `simulador-rotas` → https://projetoindustrial.github.io/simulador-rotas/

Zero neste recorte. Está ligado à valorização de resíduos/RECIPOL, encerrado como pesquisa e fora de implementação. Reabrir por esta porta seria desrespeitar a decisão.

## 23. Levantamento de Literatura de Rotas
Site/repo: `levantamento-literatura-rotas` → https://projetoindustrial.github.io/levantamento-literatura-rotas/

Zero neste recorte, pelo mesmo motivo: literatura de rotas de resíduos do eixo encerrado. Como método de revisão, o SINPAC já cobre melhor.

---

# Combinações mais fortes entre ativos

1. **Caderno + Playbooks** — cálculo prevê, playbook diz onde falha, bancada decide.
2. **Editor + Planta Virtual + bancada** — desenho, modelo e físico no mesmo laço; erro de cada camada separado.
3. **Manutenção + Fontes + UMI** — dataset próprio com licença limpa onde a fonte aberta é ambígua.
4. **Radar + qualquer bancada** — problema aberto com critério de morte rápida.
5. **ID Polímero + Caderno** — qualidade de lote com decisão liberar/segregar.
6. **Bancada de Rolamentos + Manutenção** — sintético auditado por sinal real.
7. **Simulados + Vagas + IndústriaEDU + Catálogo** — camada de aprendizagem, competência e carreira sobre a bancada escolhida. Nunca o projeto sozinho.

## Leitura final

Dos 23 ativos, **10 são férteis, 5 são camada e 8 são inúteis para este fim**. O centro de gravidade não está nos catálogos de educação/carreira; está em Caderno, Playbooks, Planta/Editor, Manutenção/Fontes/UMI, ID Polímero e Radar. É deles que deve sair o tema. O resto entra para justificar, aprender, divulgar e publicar — ou não entra.
