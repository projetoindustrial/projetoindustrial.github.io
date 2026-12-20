# Memorial de cálculo — frequências características do rolamento 6305

**Versão:** 2 (2026-12-20). Substitui a v1 de 2026-12-19, que usava geometria de 6205 (Dp 38,5 mm) e tinha erro no BSF (1,784; o correto para aqueles dados era 1,731).
**Dados em arquivo:** `../03-documentacao-tecnica/geometria-6305.json` (fonte única; página e montagem devem ler dos mesmos valores).

## 1. A geometria depende do fabricante

| Variante | Esferas | Fonte |
|---|---|---|
| NTN-SNR 6305ZZ (padrão do projeto) | 7 | ficha técnica SNR 6305ZZ, https://docs.rs-online.com/56a1/A700000014914301.pdf |
| NTN-SNR 6305N (aberto) | 7 | eshop.ntn-snr.com, produto 6305N (BPFO 2,542; BPFI 4,458; giro 1,690; FTF 0,363) |
| NSK 6305 | 8, bola Ø10,319 mm | oss.nsk.com, folha do 6305 (z e Dw publicados) |

Não se pode escolher a variante sem saber qual rolamento será comprado. Registrar fabricante, sufixo (ZZ, C3 etc.) e lote na ficha de medição; mudar a variante muda a faixa onde o pico deve aparecer.

## 2. Fórmulas (rolamento radial, ângulo de contato 0; fr = rpm/60)

- BPFO = (n/2) · fr · (1 − d/Dp)
- BPFI = (n/2) · fr · (1 + d/Dp)
- Giro da esfera (BRF) = (Dp/(2d)) · fr · (1 − (d/Dp)²)
- Passagem de defeito de esfera ("BSF" nas folhas SNR) = 2 × BRF
- FTF = (1/2) · fr · (1 − d/Dp)

Atenção à nomenclatura: a SNR chama de BSF o dobro do giro da esfera. Este projeto usa "giro da esfera" para BRF e deixa explícito quando se refere à passagem de defeito de esfera.

## 3. Fatores (múltiplos de fr)

| Fator | SNR 6305ZZ (publicado) | NSK (n=8, Dp estimado) |
|---|---:|---:|
| BPFO | 2,574 | 3.051 |
| BPFI | 4,426 | 4.949 |
| Giro da esfera (BRF) | 1,758 | 1.989 |
| FTF | 0,368 | 0.381 |

A SNR 6305N publica fatores um pouco diferentes (BPFO 2,542 contra 2,574, cerca de 1,2%), dentro da tolerância de 1 a 2% da banda de busca; mesmo assim, registrar o modelo exato. O valor NSK usa Dp = 43,5 mm, que é uma estimativa ((25+62)/2). Não é dado do fabricante.

## 4. Tabela de ensaio — variante SNR (padrão)

| rpm | fr (Hz) | 1x | 2x | BPFO | BPFI | giro da esfera | FTF |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 600 | 10.0 | 10.0 | 20.0 | 25.7 | 44.3 | 17.6 | 3.7 |
| 900 | 15.0 | 15.0 | 30.0 | 38.6 | 66.4 | 26.4 | 5.5 |
| 1200 | 20.0 | 20.0 | 40.0 | 51.5 | 88.5 | 35.2 | 7.4 |
| 1500 | 25.0 | 25.0 | 50.0 | 64.3 | 110.7 | 44.0 | 9.2 |
| 1800 | 30.0 | 30.0 | 60.0 | 77.2 | 132.8 | 52.7 | 11.0 |

## 5. Tabela de ensaio — variante NSK (indicativa)

| rpm | fr (Hz) | 1x | 2x | BPFO | BPFI | giro da esfera | FTF |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 600 | 10.0 | 10.0 | 20.0 | 30.5 | 49.5 | 19.9 | 3.8 |
| 900 | 15.0 | 15.0 | 30.0 | 45.8 | 74.2 | 29.8 | 5.7 |
| 1200 | 20.0 | 20.0 | 40.0 | 61.0 | 99.0 | 39.8 | 7.6 |
| 1500 | 25.0 | 25.0 | 50.0 | 76.3 | 123.7 | 49.7 | 9.5 |
| 1800 | 30.0 | 30.0 | 60.0 | 91.5 | 148.5 | 59.7 | 11.4 |

## 6. Como usar no ensaio

1. Medir rpm real (tacômetro ou sensor de rotação) e calcular fr.
2. Marcar na FFT bandas em torno de 1x, 2x, BPFO e BPFI com tolerância de ± 1–2% ou de um bin.
3. Diagnóstico de pista externa: energia crescente em BPFO e harmônicos, na zona de carga.
4. 1x dominante sugere desbalanceamento; 2x sugere desalinhamento (regra prática, não absoluta).
5. Escorregamento e folga deslocam um pouco os picos; por isso a linha de base do rolamento sadio é obrigatória.

## 7. Resolução e taxa de amostragem

Resolução espectral: Δf = fs / N. Com fs = 1 kHz e N = 1024, Δf ≈ 0,98 Hz.

Limite: fs = 1 kHz só enxerga até 500 Hz. Isso serve para 1x, 2x, BPFO e BPFI nas rotações de ensaio, mas defeitos de pista incipientes costumam excitar ressonâncias em frequências bem mais altas, e análise de envelope exige taxa maior. Antes de prometer detecção precoce, confirmar nos datasheets do MPU6050 e do ADXL345 a taxa de saída e a banda reais, e planejar a aquisição para alguns kHz se o sensor permitir. Janela Hann/Hamming e média de 3–5 espectros por condição continuam sendo o mínimo.

## 8. Planilha de cálculo (campos)

```
fabricante, sufixo, n_bolas, Dp_mm, d_mm, alpha_deg,
rpm, fr_Hz, BPFO_Hz, BPFI_Hz, giro_esfera_Hz, FTF_Hz, 1X_Hz, 2X_Hz,
fonte_geometria, data_calculo
```

## Referências

- NTN-SNR. Ficha técnica 6305ZZ, frequências do rolamento a 60 rpm (padrão do projeto): https://docs.rs-online.com/56a1/A700000014914301.pdf
- NTN-SNR. Ficha técnica 6305N (aberto), frequências a 60 rpm. https://eshop.ntn-snr.com/en/product/6305N-SNR/6305N
- NSK. Folha de dados do 6305 (z = 8, Dw = 10,319 mm). https://www.oss.nsk.com/6305c2-apn.html
