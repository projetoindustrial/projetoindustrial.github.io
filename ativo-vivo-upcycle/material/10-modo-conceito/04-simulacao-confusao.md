# Plano estatístico em simulação — matriz de confusão (S3, 2026-12-20)

**Dados 100% sintéticos.** Substitui, no modo conceito, o "MVP 0.2" com poucas repetições: em vez de 3 a 5 ensaios físicos, 100 simulações de treino e 100 de teste por classe e condição. Premissas do modelo (ressonância de 3 kHz, amortecimento 1 ms, ruído branco, escalas de severidade) são hipóteses sem fonte.

## Desenho
- Classes: saudável (H), pista externa (PE, em BPFO), pista interna (PI, em BPFI) e desalinhamento (DES, aumento de 2x e 3x da rotação). Fatores: NTN-SNR 6305ZZ (`geometria-6305.json`).
- Condições: 600, 1.200 e 1.800 rpm; severidade fraca (A = 2; S = 0,5) e forte (A = 5; S = 1,5), em que A é a amplitude dos impulsos do defeito e S a amplitude do 2x adicionada no desalinhamento (escalas arbitrárias, em unidades do desvio-padrão do ruído).
- Sensores idealizados: (a) 1 kHz, só espectro bruto; (b) 10 kHz, espectro bruto mais envelope da banda de 1,8 a 4,2 kHz (centrada na ressonância assumida).
- Características: logaritmo da razão pico/mediana do espectro em 1x, 2x, 3x, BPFO e BPFI (mais BPFO e BPFI do espectro do envelope no sensor de 10 kHz).
- Classificador: análise discriminante linear com probabilidades a priori iguais, treinado com 100 simulações por classe e testado em outras 100 por classe, na mesma condição (rotação e severidade).
- Métricas: acerto global, falso alarme (H classificada como qualquer falha) e detecção por classe, com intervalo de confiança de 95% de Wilson (acerto: n = 400; falso alarme: n = 100).

## Resultado
| rpm | Severidade | Sensor | Acerto (IC 95%) | Falso alarme (IC 95%) | Detecção PE | Detecção PI | Detecção DES |
|---:|---|---|---|---|---:|---:|---:|
| 600 | fraca | 1 kHz, espectro bruto | 52% (47-57%) | 63% (53-72%) | 21% | 49% | 100% |
| 600 | fraca | 10 kHz, bruto + envelope | 100% (99-100%) | 1% (0-5%) | 100% | 100% | 100% |
| 600 | forte | 1 kHz, espectro bruto | 70% (65-74%) | 49% (39-59%) | 60% | 67% | 100% |
| 600 | forte | 10 kHz, bruto + envelope | 100% (99-100%) | 0% (0-4%) | 100% | 100% | 100% |
| 1200 | fraca | 1 kHz, espectro bruto | 60% (55-64%) | 61% (51-70%) | 39% | 60% | 100% |
| 1200 | fraca | 10 kHz, bruto + envelope | 100% (99-100%) | 0% (0-4%) | 100% | 100% | 100% |
| 1200 | forte | 1 kHz, espectro bruto | 92% (89-94%) | 14% (8-22%) | 84% | 99% | 100% |
| 1200 | forte | 10 kHz, bruto + envelope | 100% (99-100%) | 0% (0-4%) | 100% | 100% | 100% |
| 1800 | fraca | 1 kHz, espectro bruto | 71% (66-75%) | 48% (38-58%) | 56% | 76% | 100% |
| 1800 | fraca | 10 kHz, bruto + envelope | 100% (99-100%) | 0% (0-4%) | 100% | 100% | 100% |
| 1800 | forte | 1 kHz, espectro bruto | 98% (96-99%) | 3% (1-8%) | 96% | 100% | 100% |
| 1800 | forte | 10 kHz, bruto + envelope | 100% (99-100%) | 0% (0-4%) | 100% | 100% | 100% |

Matriz de confusão do sensor de 1 kHz a 1.200 rpm (100 simulações por classe), severidade fraca:

| Real \ Previsto | H | PE | PI | DES |
|---|---:|---:|---:|---:|
| H | 39 | 31 | 30 | 0 |
| PE | 34 | 39 | 27 | 0 |
| PI | 23 | 17 | 60 | 0 |
| DES | 0 | 0 | 0 | 100 |

Severidade forte:

| Real \ Previsto | H | PE | PI | DES |
|---|---:|---:|---:|---:|
| H | 86 | 13 | 1 | 0 |
| PE | 16 | 84 | 0 | 0 |
| PI | 1 | 0 | 99 | 0 |
| DES | 0 | 0 | 0 | 100 |

Nas 6 condições do sensor de 10 kHz com envelope, as matrizes ficaram praticamente diagonais: acerto de 99,8% a 100% (IC inferior de 98,6%) e falso alarme de 0 a 1%.

## Leitura
1. **Desalinhamento** foi detectado em 100% dos casos em todas as condições: no modelo ele é só um aumento de 2x e 3x, trivial de separar; não conclui nada sobre desalinhamento real.
2. **Sensor de 1 kHz, espectro bruto:** com defeito fraco o acerto fica entre 52% e 71% e o falso alarme entre 48% e 63%; o classificador confunde H, PE e PI. Com defeito forte melhora com a rotação: 70% a 600 rpm (69,5%), 92% a 1.200 rpm e 98% a 1.800 rpm.
3. **Sensor de 10 kHz com envelope:** acerto de 99,8% a 100% em todas as condições, com a ressonância conhecida e ruído branco. Esse resultado é **otimista por construção** (ver limites) e não deve ser lido como desempenho esperado em máquina real.
4. Consistente com a S2: o espectro bruto de baixa taxa só é confiável com defeito severo e rotação moderada ou alta.

## Plano estatístico proposto (para qualquer ensaio, simulado ou físico)
Proposta de projeto, sem fonte normativa; os critérios são escolhas do autor e podem ser mudados.
- **Número de ensaios:** pelo menos 100 por classe e condição. Sem nenhum erro em 100 casos, o limite superior de 95% do erro é de cerca de 3,7% (Wilson; a regra dos três dá 3%). Com 30 casos esse limite sobe para cerca de 11%; por isso 3 a 5 repetições não sustentam taxa de falso alarme.
- **Aceite sugerido:** limite inferior do IC da detecção de cada falha maior ou igual a 90% e limite superior do IC do falso alarme menor ou igual a 10%, na mesma condição em que o classificador foi treinado.
- **Separação treino/teste:** ensaios de treino e de teste independentes; relatar sempre a condição (rotação, severidade).
- **Relato:** matriz de confusão completa, acerto, falso alarme e detecção por classe, com IC; nunca só o acerto global.

## Limites (leia antes de citar)
- Ressonância conhecida (a banda do envelope é centrada exatamente nela) e ruído branco gaussiano: favorecem o sensor de 10 kHz.
- Rotação e severidade conhecidas na fase de treino e de teste; não há generalização entre condições.
- Um defeito por vez; sem defeito combinado, sem variação de carga e sem ruído coloridos ou impulsivos externos.
- O desalinhamento é modelado só por 2x e 3x; o desbalanceamento não está entre as classes.
- Sensores idealizados (filtro anti-alias ideal), sem a banda e o ruído reais de MPU6050, ADXL345 ou IIS3DWB.
- Uma única semente e uma única divisão treino/teste.

## Reprodução
`python3 simulacao_confusao.py` (numpy e scipy; cerca de 1 minuto). Semente 20261222; saída `resultados_confusao.json`.

## Referências
- Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212.
- Hanley, J. A.; Lippman-Hand, A. (1983). If nothing goes wrong, is everything all right? JAMA, 249(13), 1743-1745 (regra dos três).
- Fisher, R. A. (1936). The use of multiple measurements in taxonomic problems. Annals of Eugenics, 7(2), 179-188 (discriminante linear).
