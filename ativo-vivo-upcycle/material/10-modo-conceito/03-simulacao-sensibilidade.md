# Simulação sintética — sensibilidade (S2, v2, 2026-12-20)

**Dados 100% sintéticos.** Amplia `01-simulacao-deteccao-sintetica.md` (v1). Premissas do modelo (ressonância, amortecimento, ruído branco, escala de A) são hipóteses sem fonte. Fatores do rolamento: `03-documentacao-tecnica/geometria-6305.json` (SNR 6305ZZ padrão; NSK com Dp estimado).

## O que mudou em relação à v1
- Intervalos de confiança de 95% (Wilson) em todas as células, com 100 ensaios por condição.
- Três tipos de defeito (pista externa, pista interna, esfera), três rotações (600, 1.200 e 1.800 rpm), cinco ressonâncias (1.000 a 6.000 Hz), três amortecimentos (0,5, 1 e 2 ms) e as duas variantes de rolamento.
- Parâmetros diferentes da v1: taxa interna 20 kHz (v1: 40 kHz), 3 s por ensaio (v1: 5 s) e outra semente. Como o ruído é branco com variância fixa, **a escala de A não é comparável entre a v1 e a v2**; compare só as tendências.
- Leitura: detecção = fração dos ensaios com defeito acima do limiar fixado em 5% de falso alarme. "n/o" = ressonância fora da banda observável com essa taxa.

## 1. Tipo de defeito x rotação (ressonância 3 kHz, amortecimento 1 ms)
| rpm | Defeito | 1 kHz bruto, A=2 | 1 kHz bruto, A=5 | 10 kHz envelope, A=2 | 10 kHz envelope, A=5 |
|---:|---|---|---|---|---|
| 600 | pista externa (BPFO) | 0.04 (0.02-0.10) | 0.21 (0.14-0.30) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 600 | pista interna (BPFI) | 0.13 (0.08-0.21) | 0.59 (0.49-0.68) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 600 | esfera (2 x giro) | 0.16 (0.10-0.24) | 0.54 (0.44-0.63) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 1200 | pista externa (BPFO) | 0.14 (0.09-0.22) | 0.76 (0.67-0.83) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 1200 | pista interna (BPFI) | 0.23 (0.16-0.32) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 1200 | esfera (2 x giro) | 0.28 (0.20-0.37) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 1800 | pista externa (BPFO) | 0.20 (0.13-0.29) | 0.97 (0.92-0.99) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 1800 | pista interna (BPFI) | 0.63 (0.53-0.72) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 1800 | esfera (2 x giro) | 0.40 (0.31-0.50) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |

## 2. Ressonância (BPFO, 1.200 rpm, amortecimento 1 ms)
Severidade A = 2:

| Ressonância | 1 kHz bruto | 5 kHz bruto | 5 kHz envelope | 10 kHz envelope |
|---:|---|---|---|---|
| 1000 Hz | 0.98 (0.93-0.99) | 0.93 (0.86-0.97) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 2000 Hz | 0.32 (0.24-0.42) | 0.28 (0.20-0.37) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 3000 Hz | 0.18 (0.12-0.27) | 0.18 (0.12-0.27) | 0.09 (0.05-0.16) | 1.00 (0.96-1.00) |
| 4500 Hz | 0.11 (0.06-0.19) | 0.06 (0.03-0.12) | n/o | 0.20 (0.13-0.29) |
| 6000 Hz | 0.04 (0.02-0.10) | 0.06 (0.03-0.12) | n/o | 0.06 (0.03-0.12) |

Severidade A = 5:

| Ressonância | 1 kHz bruto | 5 kHz bruto | 5 kHz envelope | 10 kHz envelope |
|---:|---|---|---|---|
| 1000 Hz | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 2000 Hz | 0.99 (0.95-1.00) | 0.99 (0.95-1.00) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 3000 Hz | 0.70 (0.60-0.78) | 0.68 (0.58-0.76) | 0.88 (0.80-0.93) | 1.00 (0.96-1.00) |
| 4500 Hz | 0.28 (0.20-0.37) | 0.33 (0.25-0.43) | n/o | 1.00 (0.96-1.00) |
| 6000 Hz | 0.05 (0.02-0.11) | 0.11 (0.06-0.19) | n/o | 0.19 (0.13-0.28) |

Variar o amortecimento (0,5 a 2 ms) mudou pouco o envelope a 10 kHz e o resultado bruto. Faixa de detecção com A = 5 entre os três valores: 1000 Hz / b1: 1.00 a 1.00; 1000 Hz / e10: 1.00 a 1.00; 2000 Hz / b1: 0.99 a 1.00; 2000 Hz / e10: 1.00 a 1.00; 3000 Hz / b1: 0.67 a 0.70; 3000 Hz / e10: 1.00 a 1.00; 4500 Hz / b1: 0.21 a 0.36; 4500 Hz / e10: 1.00 a 1.00; 6000 Hz / b1: 0.05 a 0.12; 6000 Hz / e10: 0.02 a 0.19.

## 3. Variante do rolamento (1.200 rpm, ressonância 3 kHz)
| Variante | Defeito | 1 kHz bruto, A=2 | 1 kHz bruto, A=5 | 10 kHz envelope, A=2 | 10 kHz envelope, A=5 |
|---|---|---|---|---|---|
| SNR 6305ZZ | BPFO | 0.02 (0.01-0.07) | 0.70 (0.60-0.78) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| SNR 6305ZZ | BPFI | 0.29 (0.21-0.39) | 0.98 (0.93-0.99) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| NSK 6305 (Dp estimado) | BPFO | 0.23 (0.16-0.32) | 0.85 (0.77-0.91) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| NSK 6305 (Dp estimado) | BPFI | 0.47 (0.38-0.57) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |

## Leitura
1. **A conclusão da v1 sobre 1 kHz era frágil.** Naquela configuração (1.200 rpm, A >= 5) o espectro bruto a 1 kHz detectava bem. Nesta v2 ele cai com a rotação baixa: a 600 rpm, com A = 5, detecta só 21% (IC 14 a 30%) para pista externa e cerca de 55 a 59% para pista interna e esfera. Com A = 2 fica abaixo de 30% na maioria dos casos, exceto a 1.800 rpm, em pista interna (63%) e esfera (40%).
2. **Envelope a 10 kHz** detectou 100% (IC 96 a 100%) em todas as combinações de defeito e rotação testadas com ressonância de 3 kHz e, para BPFO a 1.200 rpm, em ressonâncias de 1 a 3 kHz.
3. **Envelope a 5 kHz** só resolve ressonâncias até cerca de 2 kHz; em 3 kHz já falha com A = 2 (detecção de 7 a 10%) e em 4,5 kHz ou mais não é observável.
4. **Ressonância acima de cerca de 4 kHz** não foi detectada de forma confiável nem a 10 kHz (4,5 kHz: 0,11 a 0,40 com A = 2; 6 kHz: no máximo 0,19). A banda útil do envelope é limitada pelo Nyquist; cobrir esse caso exigiria taxa maior, que **não foi testada**.
5. **Variante do rolamento:** o envelope a 10 kHz não distingue SNR de NSK; o espectro bruto muda (por exemplo BPFO, A = 2: 0,02 contra 0,23). A causa não foi investigada.
6. Conclusão conceitual (dependente das premissas): análise de envelope com taxa de alguns kHz é o que dá detecção robusta em rotação baixa e defeito fraco; o espectro bruto a 1 kHz (como o MPU6050, com banda de 260 Hz) só é confiável com defeito severo e rotação moderada ou alta.

## Limites
- Ressonância, amortecimento, ruído branco e escala de A são hipóteses sem fonte; os números mudam com elas.
- Sensor idealizado (filtro anti-alias ideal); não inclui a banda e o ruído reais do MPU6050, do ADXL345 ou do IIS3DWB.
- O defeito de esfera é modelado como trem de impulsos em 2 x giro, sem modulação pela gaiola.
- Apenas um defeito por ensaio; sem desalinhamento ou desbalanceamento variável.
- Limiar de 5% de falso alarme estimado com 100 ensaios sadios por célula; IC de 95% por Wilson.

## Reprodução
`python3 simulacao_sensibilidade.py 1`, `... 2` e `... 3` (numpy e scipy; cerca de 3 minutos no total). Semente 20261221; saídas `resultados_sens_1.json`, `_2.json` e `_3.json`.
