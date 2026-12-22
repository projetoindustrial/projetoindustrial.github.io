# Fontes e atribuições — Ativo Vivo Upcycle

Registro de onde vêm os dados, valores, nomes e ferramentas usados no projeto. Conferido em 2026-12-20.

## 1. Finalidade e aviso
- Este documento só registra a origem. **Não reivindica licença** sobre dados, marcas, textos, normas, códigos ou imagens de terceiros e **não declara licença** para o conteúdo do projeto.
- Valores numéricos de folhas de dados e de catálogos aparecem como referência técnica, com a origem indicada. Os direitos pertencem aos titulares. Marcas e nomes de produtos pertencem às respectivas empresas.
- Nenhum trecho de texto, imagem ou código de terceiros foi copiado; usamos valores numéricos e nomes, sempre com origem.
- Quando uma afirmação não tem fonte listada aqui, ela é premissa ou conhecimento geral e deve estar rotulada como tal (ver `material/10-modo-conceito/`).
- Cópias de datasheet hospedadas por terceiros estão marcadas. Para uso formal, consultar o original do fabricante.
- "Licença declarada" nas tabelas é informativa: é o que o titular declara; não é uma licença que o projeto concede ou reivindica.

## 2. Dados técnicos
| Dado | Valor usado | Onde aparece | Fonte | Titular |
|---|---|---|---|---|
| Rolamento 6305, dimensões | d 25 mm, D 62 mm, B 17 mm | geometria-6305.json, ficha de medição | https://www.oss.nsk.com/6305c2-apn.html e https://docs.rs-online.com/56a1/A700000014914301.pdf | NSK; NTN-SNR |
| 6305 NSK, esferas | z = 8; Dw = 10,319 mm | geometria-6305.json, memorial v2 | https://www.oss.nsk.com/6305c2-apn.html | NSK |
| 6305ZZ NTN-SNR, frequências a 60 rpm | BPFO 2,574; BPFI 4,426; BRF 1,758; FTF 0,368 Hz | geometria-6305.json, memorial v2, montagem, página, simulação | https://docs.rs-online.com/56a1/A700000014914301.pdf (cópia hospedada pela RS; original da NTN-SNR) | NTN-SNR |
| 6305N NTN-SNR, frequências a 60 rpm | BPFO 2,542; BPFI 4,458; BRF 1,690; FTF 0,363 Hz | geometria-6305.json, memorial v2 | https://eshop.ntn-snr.com/en/product/6305N-SNR/6305N | NTN-SNR |
| Schaeffler (FAG) 6305-C-2Z e 6305-2Z, frequências | BPFO 2,5747; BPFI 4,4253; giro 1,7591; FTF 0,3678 (por rotação); 6305-H-2Z: 2,5740 / 4,4260 / 1,7575 / 0,3677 | geometria-6305.json, página | https://bearinx.schaeffler.com/catalogue/api/v1/CatalogBearing/product/basicfrequencies/pdf/ce47618715b44694993464669f663718/En_US/comma e .../cf3a80e0bd1b4fbe8cc0ee634b40af29/En_US/comma (valores lidos pelo relatório externo; dimensões D1 51,55 mm e d1 35,45 mm conferidas por mim na página de produto da Schaeffler) | Schaeffler |
| NTN (marca NTN) 6305LLUC3/5K e 6305ZZ/2AS, frequências | BPFO 2,606; BPFI 4,394; BSF 3,659; FTF 0,372 (6305LLU); 2,61 / 4,39 / 3,66 / 0,37 (ZZ/2AS) | geometria-6305.json | https://shop.idm-france.com/img/cms/EN_NTN_6305LLUC3_5K.pdf e https://downloads.kuhfussonline.com/SNR/PDF_Technical_Datasheets/EN-USC/Ball%20bearings/Radial%20ball%20bearings/Single%20row%20deep%20groove%20ball%20bearings/EN-USC-NTN-6305ZZ_2AS.pdf (cópias de terceiros, via relatório externo) | NTN |
| SKF 6305: dimensões | 25 x 62 x 17 mm; d1 aprox. 36,6 mm; D2 aprox. 52,7 mm; z, Dw, Dp e fatores não publicados na página | documentação | https://www.skf.com/rs/products/rolling-bearings/ball-bearings/deep-groove-ball-bearings/productid-6305 (via relatório externo) | SKF |
| Número de esferas do 6305 NTN-SNR, FAG e NTN | 7, calculado: BPFO + BPFI = z x fr | geometria-6305.json, página | cálculo próprio sobre as fichas acima | — |
| NSK 6305, diâmetro primitivo | não publicado; 43,5 mm é estimativa do projeto ((d+D)/2) | geometria-6305.json | confirmado como ausente na ficha NSK pelo relatório externo e por mim | NSK |
| MPU-6050, acelerômetro | escalas de ±2 a ±16 g; saída de 1 kHz; filtro de 260 Hz | 06-instrumentacao, 09-referencias | PS-MPU-6000A-00 Rev 3.3 (cópia: https://zh.datasheetq.com/pdf-html/140215/Unspecified/13page/MPU6000.html?lang=zh); RM-MPU-6000A-00 Rev 4.0 (cópia: https://www.scribd.com/doc/234146773/RM-MPU-6000A) | InvenSense (TDK) |
| ADXL345 | ±2 a ±16 g; ODR até 3.200 Hz; banda = metade da ODR | 06-instrumentacao, 09-referencias | https://www.analog.com/en/mems-and-sensors/imems-accelerometers/adxl345/products/product.html ; https://ro.mouser.com/datasheet/3/1500/1/ADXL345.pdf (cópia, Rev. G) ; cópia do datasheet: https://forums.parallax.com/uploads/attachments/65797/86050.pdf | Analog Devices |
| IIS3DWB | banda de 6 kHz (-3 dB entre 5 e 6,3 kHz); ODR 26,667 kHz | 06-instrumentacao, 09-referencias | https://www.st.com/resource/en/datasheet/iis3dwb.pdf (DS12569) | STMicroelectronics |
| UCP205 e polias | dimensões nominais de referência de projeto | 01-montagem-mecanica | do próprio projeto (sem fonte externa listada); a confirmar em catálogo do fabricante | — |

### Sensores, correções e acréscimos de 2026-12-21
- MPU-6050: ruído do acelerômetro 400 µg/√Hz (típico; na Rev. 2.0 o eixo Z é 600 µg/√Hz); saída de 4 a 1.000 Hz; filtro passa-baixa programável de 5 a 260 Hz (260 Hz é o máximo programável); alimentação 2,375 a 3,46 V; -40 a +85 °C; status Obsolete na página do fabricante; substituto indicado ICM-42670-P (intercambialidade não garantida). Fontes: https://product.tdk.com/en/search/sensor/mortion-inertial/imu/info?part_no=MPU-6050 e cópia Rev. 3.4 https://einstronic.com/wp-content/uploads/2020/10/MPU-6000-DS.pdf (via relatório externo).
- ADXL345: SPI até 5 MHz; ODR de 1.600 e 3.200 Hz recomendada só com SPI a partir de 2 MHz; 800 Hz só com comunicação a partir de 400 kHz, e com I²C de 400 kHz o máximo é 800 Hz. Fontes conferidas por mim: cópia do datasheet https://elcodis.com/parts/840317/EVAL-ADXL345Z-M_p15.html (Rev. B, p. 15) e https://uk.mathworks.com/matlabcentral/answers/2132631-how-can-i-increase-the-samplerate-of-an-adxl345-accelerometer-beyond-200-hz (cita a frase do datasheet). Densidade de ruído de 290 µg/√Hz (X, Y) e 430 µg/√Hz (Z) vem do relatório externo, não reconferida.
- IIS3DWB: status ativo (loja da ST e DigiKey, 2026-12-21, via relatório externo); ruído máximo e de um eixo no datasheet.
- Phyphox: sem taxa oficial fixa; guia oficial indica, como típico e não garantido, mensurável até metade da amostragem, iPhones até 50 Hz e muitos Android até 250 Hz (https://phyphox.org/expdb/a9bc91393d87df6ddaea56fbbc9d60b723b4e7cd/instructions/rotational-frequency/, via relatório externo).
- Preços e disponibilidade: só indicativos de buscas de 2026-12-21, não cotações (ver `material/10-modo-conceito/05-instrumentacao-conceitual.md`).

### Sensores, atualização da S5 (`material/10-modo-conceito/05-instrumentacao-conceitual.md`)
| Dado | Fonte | Titular | Observação |
|---|---|---|---|
| IIS3DWB: escalas, sensibilidade, ruído, banda, ODR, alimentação, SPI, FIFO, temperatura | https://www.st.com/resource/en/datasheet/iis3dwb.pdf (DS12569 Rev 8, original) | STMicroelectronics | lido no original |
| ADXL345: sensibilidade, resolução, ruído, ODR, alimentação, interfaces, FIFO | https://www.analog.com/en/mems-and-sensors/imems-accelerometers/adxl345/products/product.html ; especificação reproduzida em https://elcodis.com/parts/840317/EVAL-ADXL345Z-M_p15.html (cópia do datasheet, Rev. B, p. 15) ; Rev. E em https://people.ece.ubc.ca/edc/7660.jan2018/ADXL345.pdf | Analog Devices | cópias hospedadas por terceiros |
| MPU-6050: alimentação, interface, banda e taxa do acelerômetro | PS-MPU-6000A-00 Rev 3.3 (cópias: https://datasheetq.com/pdf-html/140215/Unspecified/7page/MPU6050.html?lang=en ; https://zh.datasheetq.com/pdf-html/140215/Unspecified/13page/MPU6000.html?lang=zh) | InvenSense (TDK) | cópias de terceiros |
| MPU-6050: sensibilidade por escala, FIFO, ADC de 16 bits | https://github.com/tuhde/Periph/wiki/MPU-6050 (resumo de terceiros); https://www.avnet.com/shop/apac/search/MPU-6050 | terceiros | não é o original do fabricante |
| MPU-6050 em fim de linha; substituto recomendado ICM-42670-P | https://product.tdk.com/en/search/sensor/mortion-inertial/imu/info?part_no=MPU-6050 (a URL antiga invensense.tdk.com/?p=559 hoje mostra página de manutenção) | TDK InvenSense | página do fabricante |

## 3. Repositórios citados
Citados como referência de leitura. Nenhum código foi copiado. Licença conferida nos arquivos do repositório e pela API do GitHub em 2026-12-21; datas do último commit pela API.

| Repositório | Licença (arquivo conferido) | Último commit |
|---|---|---|
| https://github.com/phyphox/phyphox-arduino | LGPL-3.0 ou posterior (COPYING.LESSER; o README diz "v3.0 or later") | 2026-11-19 |
| https://github.com/HeiLaut/ble-physics-sensors | MIT | 2026-12-21 |
| https://github.com/espressif/esp-dsp | Apache-2.0 | 2026-12-09 |
| https://github.com/meerzafarnoohani/KISS_FFT | MIT (LICENSE do repositório); o LICENSE cita que o motor original KISS FFT, de Mark Borgerding, é distribuído sob BSD 3-Clause; a API do GitHub marca como "outra" | 2026-04-28 |
| https://github.com/fakufaku/esp32-fft | MIT, declarada no README (sem arquivo LICENSE) | 2019-07-26 |
| https://github.com/kosme/arduinoFFT | GPL-3.0 | 2026-12-11 |
| https://github.com/Md-Jakaria-Khalasi/TinyML-Fan-Fault-Detection | MIT (LICENSE) | 2026-05-12 |
| https://github.com/IFTAHULYUSRO/MPU6050_VIBRATIONRMS | MIT (LICENSE) | 2025-10-20 |
| https://github.com/felipenwelter/iot-predictive | MIT (LICENSE) | 2026-09-30 |
| https://github.com/nainaiurk/Edge-AI-enabled-Induction-Motor-Fault-Detection-and-Prediction | MIT (LICENSE) | 2026-06-27 |
| https://github.com/Ramin-RN7/esp32-bearing-fault-detection | MIT (LICENSE) | 2026-12-18 |

Também citados: Stick-CPlus Vibration Analyser (https://hackaday.io/project/204678-vibration-analyser, página do autor, MIT segundo a página; repositório citado: vlado83/Stick-CPlus-Vibration-Analyser, não aberto) e o tutorial "Analizador De Vibraciones Con FFT (ESP32)" (https://www.instructables.com/Analizador-De-Vibraciones-Con-FFT-ESP32, publicado em 2026-12-15, autor não encontrado). Esses dois constam do relatório externo de verificação e não foram reabertos aqui.

## 4. Normas e regulamentos
Citados por identificação e título. O texto não foi reproduzido nem consultado; a edição vigente deve ser confirmada. Titulares: Ministério do Trabalho e Emprego (NRs), ABNT, ISO e IEC.
NR-01, NR-06, NR-09, NR-10, NR-11, NR-12, NR-15, NR-17, NR-23, NR-25, NR-26; ABNT NBR ISO 12100 / ISO 12100; ISO 13849-1 e -2; ISO 13850; ISO 14118; ISO 14119; ISO 14120; ISO 13857; IEC 60204-1 (ABNT NBR IEC 60204-1); ABNT NBR 5410; IEC 60529; ISO 20816; ISO 10816 (substituída pela 20816); ISO 13373. Lista com títulos em `material/08-melhorias-completas/09-referencias.md`.

Edições vigentes nos catálogos oficiais em 2026-12-21, conforme o relatório externo de verificação (`material/09-auditoria/verificacao-externa_2026-12-21_v1.md`, Parte B9, com a URL de cada norma); a ISO 14119:2024 (edição 3) foi reconferida por mim na página da ISO. Nenhum texto de norma foi lido.
- Ministério do Trabalho e Emprego: NR-01 Port. MTE 765/2025; NR-06 Port. MTE 57/2025; NR-09 Port. MTE 105/2026; NR-10 vigente até 31/05/2027 (Port. SEPRT 915/2019), com nova redação pela Port. MTE 737/2026 a partir de 01/06/2027; NR-11 Port. MTPS 505/2016; NR-12 Port. MTE 344/2024; NR-15 Port. MTE 2.021/2025; NR-17 Port. MTE 2.141/2026; NR-23 Port. MTP 2.769/2022; NR-25 Port. MTP 3.994/2022; NR-26 Port. MTE 704/2015.
- ISO 12100:2010; ISO 13849-1:2023; ISO 13849-2:2012; ISO 13850:2015; ISO 14118:2017; ISO 14119:2024; ISO 14120:2015; ISO 13857:2019; IEC 60204-1:2016+AMD1:2021; IEC 60529:1989+AMD1:1999+AMD2:2013; ABNT NBR 5410:2004 versão corrigida 2008 (vitrine pública; página individual não aberta).
- ISO 20816, partes publicadas: -1:2026, -2:2017, -3:2026, -4:2018, -5:2018, -8:2018, -9:2020, -21:2025. ISO 13373: -1:2002, -2:2016, -3:2015, -4:2021, -5:2020, -7:2017, -9:2026, -10:2024.
- ISO 10816: as partes -1 a -5 e -21 foram substituídas pela série 20816; a 10816-6 (1995, com emenda de 2015) e a 10816-7 (2009) continuam vigentes. A substituição é parcial.

## 5. Produtos, hardware, protocolos e ferramentas citados pelo nome
Aparecem só como nome, sem reproduzir dados de folha de dados; especificações não foram verificadas. Marcas dos respectivos titulares.
Phyphox (criado no 2º Instituto de Física da RWTH Aachen, que detém o direito autoral junto com Sebastian Staacks; app Android sob GPLv3; biblioteca Arduino sob LGPL-3.0 ou posterior; fonte: https://phyphox.org e https://github.com/phyphox/phyphox-android/blob/master/LICENSE, via relatório externo; a licença da biblioteca Arduino foi conferida por mim); Antminer (Bitmain); Speeduino; rusEFI; Bluepad32; ESP32 e ESP-IDF (Espressif); Arduino IDE; HX711; SN65HVD230 (Texas Instruments); MQTT; CAN; Lua; M5StickC Plus; MPU6500.

## 6. Ferramentas usadas para gerar a simulação e os pacotes
| Ferramenta | Uso | Licença declarada pelo projeto |
|---|---|---|
| Python 3 | scripts | PSF License |
| NumPy 2.5.4 (versão no ambiente) | simulação sintética | BSD-3-Clause |
| SciPy 1.18.1 (versão no ambiente) | filtros e FFT na simulação | BSD-3-Clause |
| API do GitHub | publicação | termos do GitHub |

## 6b. Métodos estatísticos citados (S3)
Citados como referência de método; nenhum texto foi reproduzido.
- Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. Journal of the American Statistical Association, 22(158), 209-212. Uso: intervalo de confiança de proporções.
- Hanley, J. A.; Lippman-Hand, A. (1983). If nothing goes wrong, is everything all right? JAMA, 249(13), 1743-1745. Uso: regra dos três.
- Fisher, R. A. (1936). The use of multiple measurements in taxonomic problems. Annals of Eugenics, 7(2), 179-188. Uso: análise discriminante linear.

## 6c. Literatura e conjuntos de dados consultados para as premissas
Consultados pelo relatório externo (Parte B10); não reabertos aqui. Detalhes e implicações em `material/10-modo-conceito/07-premissas-e-literatura.md`.
- SKF, bandas de envelope ENV1 a ENV4 e ressonância do acelerômetro: https://cdn.skfmediahub.skf.com/api/public/0901d196806a1675/pdf_preview_medium/0901d196806a1675_pdf_preview_medium.pdf
- ICSV14, artigo p249 sobre envelope: http://www.acoustics.asn.au/conference_proceedings/ICSV14/papers/p249.pdf
- MathWorks, análise de envelope com o conjunto MFPT (PDF hospedado): https://in.mathworks.com/matlabcentral/answers/uploaded_files/429968/MFPT-Bearing-Envelope-Analysis.pdf
- Amortecimento em ajuste experimental de defeito composto: https://pmc.ncbi.nlm.nih.gov/articles/PMC9460066/
- CWRU: https://engineering.case.edu/bearingdatacenter/apparatus-and-procedures ; Paderborn: https://pdfs.semanticscholar.org/79c0/7f2be8dd894deb572070f674e514d3dd1caa.pdf ; XJTU-SY: https://pmc.ncbi.nlm.nih.gov/articles/PMC9919518/ ; IMS: https://ia802907.us.archive.org/20/items/NASA_PCoE_Bearing_Documentation/Readme%20Document%20for%20IMS%20Bearing%20Data.pdf
- Seleção de banda para envelope: https://cjme.springeropen.com/articles/10.1186/s10033-019-0322-1 (artigo) e https://iotbearings.com/envelope-analysis-bearing-diagnostics-how-it-works/ (terceiro, confiança baixa).

## 6d. Relatório de verificação externo
`material/09-auditoria/verificacao-externa_2026-12-21_v1.md`: relatório de uma LLM com navegação livre (2026-12-21), com evidência por item. Aproveitado onde indicado acima; o que foi conferido por mim está marcado.

## 6e. Teste em celular
`material/09-auditoria/teste-celular_2026-12-22_v1.md`: relatório do Muse (2026-12-22). Usado só no que bate com a página e com os dados (ver auditoria v6).

## 7. Dados sintéticos
A simulação (`material/10-modo-conceito/`) e o `exemplo-sintetico.csv` são do próprio projeto e não vêm de medição nem de fonte externa. As premissas do modelo (ressonância, amortecimento, ruído, escala de severidade) são hipóteses sem fonte e estão listadas nos limites do documento da simulação.

## 8. Elaboração
Partes do texto, dos cálculos e dos scripts foram elaboradas com apoio de assistentes de IA (Claude, da Anthropic). O conteúdo deve ser conferido nas fontes originais acima.

## 9. Páginas do próprio Projeto Industrial citadas no material
Páginas do ecossistema do autor, citadas como contexto: https://projetoindustrial.github.io/ e os sites listados em `material/` (bancada-rolamentos, caderno, catalogo-cursos-gratuitos, editor-fluxograma, eventos-industriais, fontes-industriais, id-polimero, industriaedu, laboratorios-virtuais, levantamento-literatura-rotas, manutencao, planta-virtual-site, playbooks-de-ativo, portal-rede-federal, radar-inovacao, recursos, simulador-rotas, simulados, sinpac-site, umi, vagas).

## 10. Manutenção deste registro
Toda fonte nova entra aqui no mesmo commit em que o dado entra no projeto. Nenhuma fonte é removida; se um dado sair do projeto, a linha fica marcada como "retirado".
