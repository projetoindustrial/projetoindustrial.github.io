# Instrumentação conceitual — comparação de sensores (S5, 2026-12-20)

Modo conceito: não há compra nem ensaio. Esta página compara, por folha de dados, os sensores citados no projeto e liga o resultado à simulação sintética (`03-simulacao-sensibilidade.md` e `04-simulacao-confusao.md`). Preço e disponibilidade não foram verificados. As fontes estão em `../../FONTES-E-ATRIBUICOES.md` e `../08-melhorias-completas/09-referencias.md`; cópias de datasheet hospedadas por terceiros estão marcadas.

## 1. Valores das folhas de dados
| Parâmetro | MPU-6050 (acelerômetro) | ADXL345 | IIS3DWB |
|---|---|---|---|
| Fabricante | InvenSense (TDK) | Analog Devices | STMicroelectronics |
| Escalas | ±2, ±4, ±8, ±16 g | ±2, ±4, ±8, ±16 g | ±2, ±4, ±8, ±16 g |
| Sensibilidade | 16.384 / 8.192 / 4.096 / 2.048 LSB/g (S1) | 256 LSB/g (típ.), 3,9 mg/LSB em resolução total (S3) | 0,061 / 0,122 / 0,244 / 0,488 mg/LSB (S5) |
| Taxa de saída (ODR) | 1 kHz (S2) | 0,1 a 3.200 Hz (S3) | 26,667 kHz (S5) |
| Banda do sinal | filtro passa-baixa programável de 5 a 260 Hz; 260 Hz é o máximo (S2, S6) | metade da ODR, ou seja, 1,6 kHz a 3.200 Hz (S3) | de CC a 6 kHz, ponto de -3 dB entre 5 e 6,3 kHz (S5) |
| Ruído | 400 µg/√Hz, típico (600 µg/√Hz no eixo Z na Rev. 2.0) (S6) | 0,75 LSB rms (X, Y) e 1,1 LSB rms (Z) a ODR de 100 Hz, típico (S3) | 75 µg/√Hz (X, Y) e 110 µg/√Hz (Z), 3 eixos, 100 Hz a 6,3 kHz, típico (S5) |
| Resolução | ADC de 16 bits (S1) | até 13 bits em ±16 g (S3) | saída de 16 bits (S5) |
| Alimentação | VDD 2,375 a 3,46 V (S2) | VS 2,0 a 3,6 V; E/S de 1,7 V a VS (S3) | 2,1 a 3,6 V (S5) |
| Interface | I²C até 400 kHz (S2) | SPI de 3 ou 4 fios (até 5 MHz) e I²C (S3, S7) | SPI até 10 MHz; I²C só em modo de um eixo e não recomendada (S5) |
| FIFO | 1.024 bytes (S1) | 32 níveis (S3) | 3 KB (S5) |
| Faixa de temperatura | -40 a +85 °C (listagem da RS Components; folha não conferida) | -40 a +85 °C (S3) | -40 a +105 °C (S5) |
| Situação do produto | Obsolete na página do fabricante; substituto indicado ICM-42670-P, sem garantia de intercambialidade (S4) | em produção (S3) | ativo na loja da ST e na DigiKey, 2026-12-21 (via relatório externo) |
| Taxa x barramento (fabricante) | - | 1,6 e 3,2 kHz só com SPI a partir de 2 MHz; 800 Hz só com comunicação a partir de 400 kHz; com I²C de 400 kHz o máximo é 800 Hz (S7) | SPI até 10 MHz |

Celular com Phyphox: sem folha de dados do aparelho; a taxa varia por modelo e sistema. O guia oficial do Phyphox indica, como típico e não garantido, iPhones até 50 Hz e muitos Android até 250 Hz de frequência mensurável (S8: https://phyphox.org/expdb/a9bc91393d87df6ddaea56fbbc9d60b723b4e7cd/instructions/rotational-frequency/, via relatório externo). Nenhuma taxa é assumida; com 50 Hz o celular não cobre o BPFI de 1.800 rpm (132,8 Hz).

Fontes: S1 = resumo de terceiros da folha do MPU-6050 (https://github.com/tuhde/Periph/wiki/MPU-6050); S2 = InvenSense PS-MPU-6000A-00 Rev 3.3 (cópia: https://datasheetq.com/pdf-html/140215/Unspecified/7page/MPU6050.html?lang=en e https://zh.datasheetq.com/pdf-html/140215/Unspecified/13page/MPU6000.html?lang=zh); S3 = Analog Devices, ADXL345 (https://www.analog.com/en/mems-and-sensors/imems-accelerometers/adxl345/products/product.html; cópia da especificação: https://elcodis.com/parts/840317/EVAL-ADXL345Z-M_p15.html (datasheet Rev. B, p. 15); Rev. E: https://people.ece.ubc.ca/edc/7660.jan2018/ADXL345.pdf); S4 = página do fabricante do MPU-6050 (https://product.tdk.com/en/search/sensor/mortion-inertial/imu/info?part_no=MPU-6050, via relatório externo; a URL antiga invensense.tdk.com/?p=559 hoje mostra manutenção); S5 = STMicroelectronics, DS12569 Rev 8, lido no original (https://www.st.com/resource/en/datasheet/iis3dwb.pdf); S6 = cópia Rev. 3.4 da folha do MPU-6050 (https://einstronic.com/wp-content/uploads/2020/10/MPU-6000-DS.pdf, via relatório externo); S7 = cópia do datasheet do ADXL345 (https://elcodis.com/parts/840317/EVAL-ADXL345Z-M_p15.html) e citação em https://uk.mathworks.com/matlabcentral/answers/2132631-how-can-i-increase-the-samplerate-of-an-adxl345-accelerometer-beyond-200-hz.

## 2. Cálculos próprios (aritmética sobre os valores da tabela e dos fatores do 6305ZZ)
- **Frequências de interesse contra a banda do MPU-6050 (260 Hz):** a 1.800 rpm, BPFI = 4,426 x 30 = 132,8 Hz e 2 x BPFI = 265,6 Hz, já acima de 260 Hz. A 2.400 rpm (máximo do controle da página), BPFI = 177,0 Hz e 2 x BPFI = 354 Hz. BPFO a 1.800 rpm = 77,2 Hz, com 3 x BPFO = 231,7 Hz, ainda dentro da banda.
- **Barramento do ADXL345:** o fabricante recomenda taxas de 1,6 e 3,2 kHz apenas com SPI a partir de 2 MHz, e o máximo com I²C de 400 kHz é 800 Hz; para ODR de 3,2 kHz usar SPI.
- **Fluxo de dados (3 eixos, 2 bytes por eixo, sem sobrecarga de protocolo):** MPU-6050, 1 kHz: 6 kB/s (cerca de 0,05 Mbit/s). ADXL345, 3,2 kHz: 19,2 kB/s (cerca de 0,15 Mbit/s). IIS3DWB, 26,667 kHz: 160 kB/s (cerca de 1,28 Mbit/s), bem abaixo do clock máximo de SPI de 10 MHz do sensor. A capacidade do ESP32 para ler e processar esses fluxos não foi verificada.
- **Nyquist e ressonância assumida de 3 kHz:** o ADXL345 em ODR de 3,2 kHz tem Nyquist de 1,6 kHz, abaixo de 3 kHz; o IIS3DWB tem banda de 6 kHz, acima de 3 kHz. A frequência de ressonância do próprio IIS3DWB é de cerca de 7 kHz, e a fixação mecânica altera a resposta real.

## 3. Ligação com a simulação (dados sintéticos; premissas sem fonte)
- Defeito severo em rotação moderada ou alta: o espectro bruto de 1 kHz resolve 1x, 2x, BPFO e BPFI (S2 e S3: acerto de 92% a 1.200 rpm e de 98% a 1.800 rpm com defeito forte). O MPU-6050 está nessa classe, com a ressalva da banda de 260 Hz para 2 x BPFI em rotação alta.
- Defeito fraco ou rotação baixa: o espectro bruto de 1 kHz falha (acerto de 52% a 71% com defeito fraco). A detecção robusta no modelo veio do envelope com taxa de 10 kHz e ressonância até 3 kHz.
- Esse caso pede banda larga. Pelas folhas de dados, só o IIS3DWB cobre 3 kHz. A cobertura do ADXL345 em ODR de 3,2 kHz (Nyquist de 1,6 kHz) não foi simulada; seria extrapolação.

## 4. Recomendação (conceitual, sem compra)
1. **Núcleo do conceito (defeito severo, rotação moderada ou alta):** acelerômetro de baixo custo com taxa de saída de 1 a 3,2 kHz (o ADXL345 em SPI; em I²C, no máximo 800 Hz). O ADXL345 é preferível ao MPU-6050, que está em fim de linha e tem banda de 260 Hz.
2. **Detecção precoce com envelope:** sensor de banda larga como o IIS3DWB, com taxa de saída de 26,667 kHz e SPI. Ressalva da literatura (`07-premissas-e-literatura.md`): os exemplos consultados usam ressonâncias de 9 a 33 kHz e bandas de envelope de 5 a 40 kHz; a banda de 6 kHz do IIS3DWB não cobre isso, e nenhum sensor da tabela cobre a banda ENV4 (que pediria amostragem acima de 80 kHz, cálculo próprio). A recomendação vale para ressonâncias de até cerca de 3 kHz; em `08-simulacao-alta-ressonancia.md`, uma cadeia de 6,3 kHz detectou mal ressonâncias de 15 e 33 kHz, e em 9 kHz só com defeito forte.
3. **Celular:** não assumir taxa; verificar no aparelho antes de usá-lo como instrumento.
4. Preços indicativos (buscas de 2026-12-21, via relatório externo, não são cotações): IIS3DWBTR US$ 23,14; placa STEVAL-MKI208V1K US$ 32,73; ADXL345BCCZ US$ 4,98 (Mouser) e US$ 8,01 (DigiKey); módulo ADXL345 R$ 30,04 e módulo genérico GY-521 (MPU-6050) R$ 46,00 em marketplaces; o chip MPU-6050 em distribuidor autorizado e o IIS3DWB no Brasil não foram encontrados. Módulos prontos para ESP32 não foram verificados.

## Limites
- Valores de folha de dados são típicos, salvo quando indicado; alguns mínimos e máximos são de caracterização, não garantidos em produção (ST).
- Parte das fontes do MPU-6050 e do ADXL345 é de cópias hospedadas por terceiros; para uso formal, consultar a folha atual do fabricante.
- A ligação com a simulação depende das premissas do modelo (ressonância de 3 kHz, ruído branco, sensor idealizado).
