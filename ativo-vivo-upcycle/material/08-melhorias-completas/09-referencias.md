# Referências — pasta 08

Registro consolidado de fontes de todo o projeto: `../../FONTES-E-ATRIBUICOES.md`.

Conferência feita em 2026-12-20. Onde a fonte é cópia hospedada por terceiros, consultar o original do fabricante antes de citar em trabalho formal.

## Nomenclatura
Neste projeto, "giro da esfera" é a frequência de rotação da esfera (BRF). A ficha NTN-SNR chama de BSF o dobro do giro (passagem de defeito de esfera). Onde o material escreve "BSF" com fator 1,758, trata-se do giro da esfera.

## Rolamento 6305
Frequências a 60 rpm, por fabricante e modelo (os números diferem; confirmar o rolamento real). O número de esferas das fichas NTN-SNR, Schaeffler e NTN é calculado (BPFO + BPFI = z).
- NTN-SNR 6305ZZ (padrão do projeto): BPFO 2,574; BPFI 4,426; giro (BRF) 1,758; FTF 0,368. https://docs.rs-online.com/56a1/A700000014914301.pdf
- NTN-SNR 6305N (aberto): 2,542; 4,458; 1,690; 0,363. https://eshop.ntn-snr.com/en/product/6305N-SNR/6305N
- Schaeffler (FAG) 6305-C-2Z: 2,5747; 4,4253; 1,7591; 0,3678 (BSFF é o giro simples; RPFFB o dobro). Bearinx: ver geometria-6305.json. Valores lidos pelo relatório externo.
- NTN (marca NTN) 6305LLUC3/5K: 2,606; 4,394; BSF 3,659; FTF 0,372. Cópias de terceiros, via relatório externo.
- NSK 6305: z = 8, Dw = 10,319 mm; Dp e fatores não publicados (Dp = 43,5 mm é estimativa do projeto). https://www.oss.nsk.com/6305c2-apn.html
- SKF 6305: dimensões; z, Dw, Dp e fatores não publicados na página. https://www.skf.com/rs/products/rolling-bearings/ball-bearings/deep-groove-ball-bearings/productid-6305

## Sensores de vibração (fontes citadas na 06)
1. InvenSense. MPU-6000/MPU-6050 Product Specification, PS-MPU-6000A-00, Rev 3.3, seção 6.2 (acelerômetro: filtro passa-baixa de 260 Hz; taxa de saída de 1.000 Hz). Cópia: https://zh.datasheetq.com/pdf-html/140215/Unspecified/13page/MPU6000.html?lang=zh (Rev 3.4: https://courses.cs.washington.edu/courses/cse466/14au/labs/l4/PS-MPU-6000A-00v3.4.pdf)
2. InvenSense. MPU-6000/MPU-6050 Register Map and Descriptions, RM-MPU-6000A-00, Rev 4.0 (a taxa de saída do acelerômetro é 1 kHz). Cópia: https://www.scribd.com/doc/234146773/RM-MPU-6000A
3. Analog Devices. ADXL345 (ODR de 0,1 a 3.200 Hz; escalas de ±2 a ±16 g). https://www.analog.com/en/mems-and-sensors/imems-accelerometers/adxl345/products/product.html e datasheet ADXL345-EP https://ro.mouser.com/datasheet/3/1500/1/ADXL345.pdf (cópia, Rev. G). A nota "banda igual à metade da ODR" está na cópia do datasheet em https://forums.parallax.com/uploads/attachments/65797/86050.pdf (arquivo de 2024). Limites de barramento: SPI até 5 MHz; ODR de 1,6 e 3,2 kHz só com SPI a partir de 2 MHz; com I²C de 400 kHz o máximo é 800 Hz (https://elcodis.com/parts/840317/EVAL-ADXL345Z-M_p15.html).
4. STMicroelectronics. IIS3DWB, DS12569 Rev 8 (banda de 6 kHz, -3 dB entre 5 e 6,3 kHz; ODR de 26,667 kHz). https://www.st.com/resource/en/datasheet/iis3dwb.pdf

## Repositórios (existência e licença conferidas pela API do GitHub em 2026-12-20)
- phyphox/phyphox-arduino: LGPL-3.0
- HeiLaut/ble-physics-sensors: MIT
- espressif/esp-dsp: Apache-2.0
- meerzafarnoohani/KISS_FFT: licença não identificada pelo GitHub (a v1 dizia MIT; a API do GitHub marca como outra licença, mas o arquivo LICENSE do repositório é MIT e cita o motor original sob BSD-3-Clause)
- fakufaku/esp32-fft: MIT, declarada no README (sem arquivo LICENSE)
- kosme/arduinoFFT: GPL-3.0
- Md-Jakaria-Khalasi/TinyML-Fan-Fault-Detection, IFTAHULYUSRO/MPU6050_VIBRATIONRMS, felipenwelter/iot-predictive, nainaiurk/Edge-AI-enabled-Induction-Motor-Fault-Detection-and-Prediction, Ramin-RN7/esp32-bearing-fault-detection: MIT
- Stick-CPlus Vibration Analyser (Hackaday) e o tutorial do Instructables: ver `FONTES-E-ATRIBUICOES.md`, seção 3. O que os repositórios fazem (descrição na 06) não foi reconferido nesta revisão.

## Normas e regulamentos
Identificação e título. O texto das normas não foi consultado nesta revisão e a edição vigente deve ser confirmada. O checklist e a matriz de riscos são modelos de projeto, não declaração de conformidade.
- NR-01 Disposições Gerais e Gerenciamento de Riscos Ocupacionais; NR-06 Equipamento de Proteção Individual; NR-09 Avaliação e Controle das Exposições Ocupacionais a Agentes Físicos, Químicos e Biológicos; NR-10 Segurança em Instalações e Serviços em Eletricidade; NR-11 Transporte, Movimentação, Armazenagem e Manuseio de Materiais; NR-12 Segurança no Trabalho em Máquinas e Equipamentos; NR-15 Atividades e Operações Insalubres; NR-17 Ergonomia; NR-23 Proteção Contra Incêndios; NR-25 Resíduos Industriais; NR-26 Sinalização de Segurança (Ministério do Trabalho e Emprego).
- ABNT NBR ISO 12100 / ISO 12100: Segurança de máquinas, princípios gerais de projeto, apreciação e redução de riscos.
- ISO 13849-1 e -2: Partes de sistemas de comando relacionadas à segurança.
- ISO 13850: Função de parada de emergência.
- ISO 14118: Prevenção de partida inesperada.
- ISO 14119: Dispositivos de intertravamento associados a proteções.
- ISO 14120: Proteções, requisitos gerais.
- ISO 13857: Distâncias de segurança.
- IEC 60204-1 (ABNT NBR IEC 60204-1): Equipamentos elétricos de máquinas, requisitos gerais.
- ABNT NBR 5410: Instalações elétricas de baixa tensão.
- IEC 60529: Graus de proteção (código IP).
- ISO 20816 (série): Medição e avaliação da vibração de máquinas. Substitui a ISO 10816 apenas em parte: as partes -1 a -5 e -21 foram substituídas; a 10816-6 e a 10816-7 continuam vigentes. Esses números aparecem em repositórios citados na 06.
- ISO 13373 (série): Monitoramento e diagnóstico de condição de máquinas, vibração.

## Edições vigentes
Edições e portarias vigentes em 2026-12-21: `FONTES-E-ATRIBUICOES.md`, seção 4.
