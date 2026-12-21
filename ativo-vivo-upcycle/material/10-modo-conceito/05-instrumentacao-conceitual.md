# Instrumentação conceitual — comparação de sensores (S5, 2026-12-20)

Modo conceito: não há compra nem ensaio. Esta página compara, por folha de dados, os sensores citados no projeto e liga o resultado à simulação sintética (`03-simulacao-sensibilidade.md` e `04-simulacao-confusao.md`). Preço e disponibilidade não foram verificados. As fontes estão em `../../FONTES-E-ATRIBUICOES.md` e `../08-melhorias-completas/09-referencias.md`; cópias de datasheet hospedadas por terceiros estão marcadas.

## 1. Valores das folhas de dados
| Parâmetro | MPU-6050 (acelerômetro) | ADXL345 | IIS3DWB |
|---|---|---|---|
| Fabricante | InvenSense (TDK) | Analog Devices | STMicroelectronics |
| Escalas | ±2, ±4, ±8, ±16 g | ±2, ±4, ±8, ±16 g | ±2, ±4, ±8, ±16 g |
| Sensibilidade | 16.384 / 8.192 / 4.096 / 2.048 LSB/g (S1) | 256 LSB/g (típ.), 3,9 mg/LSB em resolução total (S3) | 0,061 / 0,122 / 0,244 / 0,488 mg/LSB (S5) |
| Taxa de saída (ODR) | 1 kHz (S2) | 0,1 a 3.200 Hz (S3) | 26,667 kHz (S5) |
| Banda do sinal | 260 Hz, filtro digital desligado (S2) | metade da ODR, ou seja, 1,6 kHz a 3.200 Hz (S3) | de CC a 6 kHz, ponto de -3 dB entre 5 e 6,3 kHz (S5) |
| Ruído | não verificado | 0,75 LSB rms (X, Y) e 1,1 LSB rms (Z) a ODR de 100 Hz, típico (S3) | 75 µg/√Hz (X, Y) e 110 µg/√Hz (Z), 3 eixos, 100 Hz a 6,3 kHz, típico (S5) |
| Resolução | ADC de 16 bits (S1) | até 13 bits em ±16 g (S3) | saída de 16 bits (S5) |
| Alimentação | VDD 2,375 a 3,46 V (S2) | VS 2,0 a 3,6 V; E/S de 1,7 V a VS (S3) | 2,1 a 3,6 V (S5) |
| Interface | I²C até 400 kHz (S2) | SPI de 3 ou 4 fios e I²C (S3) | SPI até 10 MHz; I²C só em modo de um eixo e não recomendada (S5) |
| FIFO | 1.024 bytes (S1) | 32 níveis (S3) | 3 KB (S5) |
| Faixa de temperatura | -40 a +85 °C (listagem da RS Components; folha não conferida) | -40 a +85 °C (S3) | -40 a +105 °C (S5) |
| Situação do produto | fim de linha; a TDK recomenda o ICM-42670-P como substituto (S4) | em produção (S3) | situação não verificada |

Celular com Phyphox: sem folha de dados do aparelho; a taxa e a banda do acelerômetro variam por modelo e sistema e não foram verificadas. Nenhuma taxa é assumida.

Fontes: S1 = resumo de terceiros da folha do MPU-6050 (https://github.com/tuhde/Periph/wiki/MPU-6050); S2 = InvenSense PS-MPU-6000A-00 Rev 3.3 (cópia: https://datasheetq.com/pdf-html/140215/Unspecified/7page/MPU6050.html?lang=en e https://zh.datasheetq.com/pdf-html/140215/Unspecified/13page/MPU6000.html?lang=zh); S3 = Analog Devices, ADXL345 (https://www.analog.com/en/mems-and-sensors/imems-accelerometers/adxl345/products/product.html; cópia da especificação: https://wcm-cce.cldnet.analog.com/media/en/pcn/ADI_PCN_10_0327_Rev_A_ADXL345_Rev.%20B.doc; Rev. E: https://people.ece.ubc.ca/edc/7660.jan2018/ADXL345.pdf); S4 = TDK InvenSense, página do MPU-6050 (https://invensense.tdk.com/?p=559); S5 = STMicroelectronics, DS12569 Rev 8, lido no original (https://www.st.com/resource/en/datasheet/iis3dwb.pdf).

## 2. Cálculos próprios (aritmética sobre os valores da tabela e dos fatores do 6305ZZ)
- **Frequências de interesse contra a banda do MPU-6050 (260 Hz):** a 1.800 rpm, BPFI = 4,426 x 30 = 132,8 Hz e 2 x BPFI = 265,6 Hz, já acima de 260 Hz. A 2.400 rpm (máximo do controle da página), BPFI = 177,0 Hz e 2 x BPFI = 354 Hz. BPFO a 1.800 rpm = 77,2 Hz, com 3 x BPFO = 231,7 Hz, ainda dentro da banda.
- **Fluxo de dados (3 eixos, 2 bytes por eixo, sem sobrecarga de protocolo):** MPU-6050, 1 kHz: 6 kB/s (cerca de 0,05 Mbit/s). ADXL345, 3,2 kHz: 19,2 kB/s (cerca de 0,15 Mbit/s). IIS3DWB, 26,667 kHz: 160 kB/s (cerca de 1,28 Mbit/s), bem abaixo do clock máximo de SPI de 10 MHz do sensor. A capacidade do ESP32 para ler e processar esses fluxos não foi verificada.
- **Nyquist e ressonância assumida de 3 kHz:** o ADXL345 em ODR de 3,2 kHz tem Nyquist de 1,6 kHz, abaixo de 3 kHz; o IIS3DWB tem banda de 6 kHz, acima de 3 kHz. A frequência de ressonância do próprio IIS3DWB é de cerca de 7 kHz, e a fixação mecânica altera a resposta real.

## 3. Ligação com a simulação (dados sintéticos; premissas sem fonte)
- Defeito severo em rotação moderada ou alta: o espectro bruto de 1 kHz resolve 1x, 2x, BPFO e BPFI (S2 e S3: acerto de 92% a 1.200 rpm e de 98% a 1.800 rpm com defeito forte). O MPU-6050 está nessa classe, com a ressalva da banda de 260 Hz para 2 x BPFI em rotação alta.
- Defeito fraco ou rotação baixa: o espectro bruto de 1 kHz falha (acerto de 52% a 71% com defeito fraco). A detecção robusta no modelo veio do envelope com taxa de 10 kHz e ressonância até 3 kHz.
- Esse caso pede banda larga. Pelas folhas de dados, só o IIS3DWB cobre 3 kHz. A cobertura do ADXL345 em ODR de 3,2 kHz (Nyquist de 1,6 kHz) não foi simulada; seria extrapolação.

## 4. Recomendação (conceitual, sem compra)
1. **Núcleo do conceito (defeito severo, rotação moderada ou alta):** acelerômetro de baixo custo com taxa de saída de 1 a 3,2 kHz. O ADXL345 é preferível ao MPU-6050, que está em fim de linha e tem banda de 260 Hz.
2. **Detecção precoce com envelope:** sensor de banda larga como o IIS3DWB, com taxa de saída de 26,667 kHz e SPI.
3. **Celular:** não assumir taxa; verificar no aparelho antes de usá-lo como instrumento.
4. Preço, disponibilidade e módulos prontos para ESP32 não foram verificados.

## Limites
- Valores de folha de dados são típicos, salvo quando indicado; alguns mínimos e máximos são de caracterização, não garantidos em produção (ST).
- Parte das fontes do MPU-6050 e do ADXL345 é de cópias hospedadas por terceiros; para uso formal, consultar a folha atual do fabricante.
- A ligação com a simulação depende das premissas do modelo (ressonância de 3 kHz, ruído branco, sensor idealizado).
