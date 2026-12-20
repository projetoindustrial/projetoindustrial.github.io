# Simulação sintética de detecção — espectro bruto x envelope

> **Atualização (S2):** a leitura sobre o espectro bruto a 1 kHz foi revista em `03-simulacao-sensibilidade.md`; ela vale só para rotação moderada e defeito severo.

**Dados 100% sintéticos.** Nenhum valor aqui vem de ensaio. O objetivo é testar a lógica do conceito (taxa de amostragem e método de análise), não prever uma máquina real.

## Método
- Eixo a 1.200 rpm (fr = 20 Hz). BPFO = 2,574 x fr = 51,5 Hz (fator NTN-SNR 6305ZZ, ver `geometria-6305.json`).
- Ruído gaussiano branco, mais 1x e 2x da rotação com fase aleatória.
- Defeito de pista externa: trem de impulsos em BPFO, com 1% de escorregamento aleatório, cada impulso excitando uma ressonância amortecida (tau = 1 ms).
- Sensor idealizado: filtro anti-alias a 0,4 fs e decimação para fs = 1, 2, 5 ou 10 kHz.
- Métodos: espectro bruto (pico em BPFO +/- 2% sobre a mediana do espectro) e envelope (passa-banda em torno da ressonância, Hilbert, espectro do envelope).
- Limiar por construção: percentil 95 de 120 ensaios sadios (5% de falso alarme). Detecção = fração de 120 ensaios com defeito acima do limiar.
- A = amplitude do impulso em unidades do desvio-padrão do ruído (severidade relativa, escala arbitrária).

## Resultado (detecção com 5% de falso alarme)
| Ressonância | fs | Método | A=2 | A=5 | A=10 | A=20 |
|---|---|---|---|---|---|---|
| 1.500 Hz | 1 kHz | bruto | 0,97 | 1,00 | 1,00 | 1,00 |
| 1.500 Hz | 2 kHz | bruto | 0,94 | 1,00 | 1,00 | 1,00 |
| 1.500 Hz | 5 kHz | bruto | 0,99 | 1,00 | 1,00 | 1,00 |
| 1.500 Hz | 5 kHz | envelope | 1,00 | 1,00 | 1,00 | 1,00 |
| 1.500 Hz | 10 kHz | envelope | 1,00 | 1,00 | 1,00 | 1,00 |
| 3.000 Hz | 1 kHz | bruto | 0,48 | 0,99 | 1,00 | 1,00 |
| 3.000 Hz | 2 kHz | bruto | 0,44 | 1,00 | 1,00 | 1,00 |
| 3.000 Hz | 5 kHz | bruto | 0,39 | 0,99 | 1,00 | 1,00 |
| 3.000 Hz | 5 kHz | envelope | 0,31 | 1,00 | 1,00 | 1,00 |
| 3.000 Hz | 10 kHz | envelope | 1,00 | 1,00 | 1,00 | 1,00 |

## Leitura
- Neste modelo, 1 kHz com espectro bruto detecta bem defeitos de severidade média ou alta. A afirmação "1 kHz é insuficiente" da auditoria v1 vale só para defeito fraco com ressonância alta: com ressonância em 3 kHz e A=2, o envelope a 10 kHz detecta 100% contra 48% do espectro bruto a 1 kHz.
- Envelope a 5 kHz não resolve a ressonância de 3 kHz (a banda útil fica limitada pelo Nyquist); a 10 kHz resolve.
- Conclusão conceitual: o argumento a favor de acelerômetro dedicado com taxa de alguns kHz ou mais vale para detecção precoce, não para qualquer defeito.

## Limites (leia antes de citar)
- A frequência de ressonância, o amortecimento, o ruído branco e a escala de A são hipóteses, sem fonte. Mudar essas premissas muda os números.
- Sensor idealizado: não inclui a banda e o ruído reais de MPU6050, ADXL345 ou celular, nem a resposta mecânica da bancada.
- Uma única rotação (1.200 rpm) e um único tipo de defeito (pista externa).
- 120 ensaios por condição; sem intervalo de confiança calculado.

## Reprodução
`python3 simulacao_deteccao_sintetica.py` (numpy e scipy; cerca de 2,5 minutos). Semente fixa 20261220; saída em `resultados.json`.
