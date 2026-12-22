# Simulação sintética — ressonâncias altas x cadeia de sensor (S7, 2026-12-22)

**Dados 100% sintéticos.** Testa o limite apontado em `07-premissas-e-literatura.md`: a literatura consultada cita ressonâncias de 9 a 33 kHz.

## Método
- Taxa interna de 200 kHz, 2 s por ensaio, 1.200 rpm, defeito de pista externa (BPFO = 2,574 x fr, NTN-SNR 6305ZZ), amortecimento 1 ms, 100 ensaios sadios e 100 com defeito por condição, limiar com 5% de falso alarme, IC de 95% (Wilson).
- Três cadeias idealizadas: (a) filtro de 260 Hz e 1 kHz, espectro bruto; (b) filtro Butterworth de 2ª ordem em 6,3 kHz e 25 kHz de amostragem (parecida com o IIS3DWB, que tem 26,667 kHz), envelope; (c) 45 kHz de banda e 100 kHz de amostragem, envelope.
- Quando a ressonância está acima da banda do sensor (cadeia b), o envelope usa a banda alta disponível, de 3,15 a 6,3 kHz.

## Resultado (fração detectada, com IC de 95%)
| Ressonância | A | Banda baixa (260 Hz, 1 kHz), espectro bruto | Banda de 6,3 kHz (25 kHz), envelope | Banda larga (45 kHz, 100 kHz), envelope |
|---:|---:|---|---|---|
| 3000 Hz | 1 | 0.20 (0.13-0.29) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 3000 Hz | 2 | 0.58 (0.48-0.67) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 3000 Hz | 5 | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 9000 Hz | 1 | 0.06 (0.03-0.12) | 0.07 (0.03-0.14) | 1.00 (0.96-1.00) |
| 9000 Hz | 2 | 0.10 (0.06-0.17) | 0.23 (0.16-0.32) | 1.00 (0.96-1.00) |
| 9000 Hz | 5 | 0.46 (0.37-0.56) | 1.00 (0.96-1.00) | 1.00 (0.96-1.00) |
| 15000 Hz | 1 | 0.01 (0.00-0.05) | 0.10 (0.06-0.17) | 1.00 (0.96-1.00) |
| 15000 Hz | 2 | 0.04 (0.02-0.10) | 0.08 (0.04-0.15) | 1.00 (0.96-1.00) |
| 15000 Hz | 5 | 0.12 (0.07-0.20) | 0.35 (0.26-0.45) | 1.00 (0.96-1.00) |
| 33000 Hz | 1 | 0.09 (0.05-0.16) | 0.04 (0.02-0.10) | 1.00 (0.96-1.00) |
| 33000 Hz | 2 | 0.08 (0.04-0.15) | 0.05 (0.02-0.11) | 1.00 (0.96-1.00) |
| 33000 Hz | 5 | 0.13 (0.08-0.21) | 0.04 (0.02-0.10) | 1.00 (0.96-1.00) |

## Leitura
1. A cadeia de 6,3 kHz detecta 100% com ressonância de 3 kHz. Em 9 kHz só detecta com severidade alta (A = 5: 100%; A = 2: 23%). Em 15 e 33 kHz falha (no máximo 35%).
2. A cadeia de banda larga detectou 100% em todas as condições; é otimista por construção (ruído branco, sensor ideal, banda do envelope centrada na ressonância conhecida).
3. O acelerômetro de banda baixa só funciona com ressonância de 3 kHz e defeito forte.
4. **Consequência:** se a ressonância excitada pelo defeito estiver acima de cerca de 9 kHz, um sensor com banda de 6 kHz não é suficiente neste modelo. A frequência de ressonância de um conjunto real só se conhece medindo.

## Limites
- A resposta real do IIS3DWB e de qualquer sensor não é um Butterworth de 2ª ordem; a fixação mecânica muda muito a banda útil.
- O vazamento de energia do impulso para fora da ressonância depende da forma do pulso do modelo; os números fora da banda (cadeias a e b) são sensíveis a isso.
- Uma rotação, um tipo de defeito, um amortecimento; a escala de A não é comparável com a das simulações anteriores (taxa interna diferente).

## Reprodução
`python3 simulacao_alta_ressonancia.py` (numpy e scipy; cerca de 3 minutos). Semente 20261222; saída `resultados_alta_ressonancia.json`.
