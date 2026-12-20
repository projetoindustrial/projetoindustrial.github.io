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
| MPU-6050, acelerômetro | escalas de ±2 a ±16 g; saída de 1 kHz; filtro de 260 Hz | 06-instrumentacao, 09-referencias | PS-MPU-6000A-00 Rev 3.3 (cópia: https://zh.datasheetq.com/pdf-html/140215/Unspecified/13page/MPU6000.html?lang=zh); RM-MPU-6000A-00 Rev 4.0 (cópia: https://www.scribd.com/doc/234146773/RM-MPU-6000A) | InvenSense (TDK) |
| ADXL345 | ±2 a ±16 g; ODR até 3.200 Hz; banda = metade da ODR | 06-instrumentacao, 09-referencias | https://www.analog.com/en/mems-and-sensors/imems-accelerometers/adxl345/products/product.html ; https://wcm-cce.cldnet.analog.com/media/en/technical-documentation/data-sheets/ADXL345-EP.pdf ; cópia do datasheet: https://forums.parallax.com/uploads/attachments/65797/86050.pdf | Analog Devices |
| IIS3DWB | banda de 6 kHz (-3 dB entre 5 e 6,3 kHz); ODR 26,667 kHz | 06-instrumentacao, 09-referencias | https://www.st.com/resource/en/datasheet/iis3dwb.pdf (DS12569) | STMicroelectronics |
| UCP205 e polias | dimensões nominais de referência de projeto | 01-montagem-mecanica | do próprio projeto (sem fonte externa listada); a confirmar em catálogo do fabricante | — |

### Sensores, atualização da S5 (`material/10-modo-conceito/05-instrumentacao-conceitual.md`)
| Dado | Fonte | Titular | Observação |
|---|---|---|---|
| IIS3DWB: escalas, sensibilidade, ruído, banda, ODR, alimentação, SPI, FIFO, temperatura | https://www.st.com/resource/en/datasheet/iis3dwb.pdf (DS12569 Rev 8, original) | STMicroelectronics | lido no original |
| ADXL345: sensibilidade, resolução, ruído, ODR, alimentação, interfaces, FIFO | https://www.analog.com/en/mems-and-sensors/imems-accelerometers/adxl345/products/product.html ; especificação reproduzida em https://wcm-cce.cldnet.analog.com/media/en/pcn/ADI_PCN_10_0327_Rev_A_ADXL345_Rev.%20B.doc ; Rev. E em https://people.ece.ubc.ca/edc/7660.jan2018/ADXL345.pdf | Analog Devices | cópias hospedadas por terceiros |
| MPU-6050: alimentação, interface, banda e taxa do acelerômetro | PS-MPU-6000A-00 Rev 3.3 (cópias: https://datasheetq.com/pdf-html/140215/Unspecified/7page/MPU6050.html?lang=en ; https://zh.datasheetq.com/pdf-html/140215/Unspecified/13page/MPU6000.html?lang=zh) | InvenSense (TDK) | cópias de terceiros |
| MPU-6050: sensibilidade por escala, FIFO, ADC de 16 bits | https://github.com/tuhde/Periph/wiki/MPU-6050 (resumo de terceiros); https://www.avnet.com/shop/apac/search/MPU-6050 | terceiros | não é o original do fabricante |
| MPU-6050 em fim de linha; substituto recomendado ICM-42670-P | https://invensense.tdk.com/?p=559 | TDK InvenSense | página do fabricante |

## 3. Repositórios citados
Citados como referência de leitura. Nenhum código foi copiado. Licença conforme a API do GitHub em 2026-12-20.

| Repositório | Licença declarada |
|---|---|
| https://github.com/phyphox/phyphox-arduino | LGPL-3.0 |
| https://github.com/HeiLaut/ble-physics-sensors | MIT |
| https://github.com/espressif/esp-dsp | Apache-2.0 |
| https://github.com/meerzafarnoohani/KISS_FFT | não identificada pelo GitHub |
| https://github.com/fakufaku/esp32-fft | nenhuma declarada |
| https://github.com/kosme/arduinoFFT | GPL-3.0 |
| https://github.com/Md-Jakaria-Khalasi/TinyML-Fan-Fault-Detection | MIT |
| https://github.com/IFTAHULYUSRO/MPU6050_VIBRATIONRMS | MIT |
| https://github.com/felipenwelter/iot-predictive | MIT |
| https://github.com/nainaiurk/Edge-AI-enabled-Induction-Motor-Fault-Detection-and-Prediction | MIT |
| https://github.com/Ramin-RN7/esp32-bearing-fault-detection | MIT |

Citados só pelo nome, sem verificação: Stick-CPlus Vibration Analyser (Hackaday) e o tutorial "Analizador de Vibraciones FFT ESP32" (Instructables).

## 4. Normas e regulamentos
Citados por identificação e título. O texto não foi reproduzido nem consultado; a edição vigente deve ser confirmada. Titulares: Ministério do Trabalho e Emprego (NRs), ABNT, ISO e IEC.
NR-01, NR-06, NR-09, NR-10, NR-11, NR-12, NR-15, NR-17, NR-23, NR-25, NR-26; ABNT NBR ISO 12100 / ISO 12100; ISO 13849-1 e -2; ISO 13850; ISO 14118; ISO 14119; ISO 14120; ISO 13857; IEC 60204-1 (ABNT NBR IEC 60204-1); ABNT NBR 5410; IEC 60529; ISO 20816; ISO 10816 (substituída pela 20816); ISO 13373. Lista com títulos em `material/08-melhorias-completas/09-referencias.md`.

## 5. Produtos, hardware, protocolos e ferramentas citados pelo nome
Aparecem só como nome, sem reproduzir dados de folha de dados; especificações não foram verificadas. Marcas dos respectivos titulares.
Phyphox (aplicativo; titular a confirmar); Antminer (Bitmain); Speeduino; rusEFI; Bluepad32; ESP32 e ESP-IDF (Espressif); Arduino IDE; HX711; SN65HVD230 (Texas Instruments); MQTT; CAN; Lua; M5StickC Plus; MPU6500.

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

## 7. Dados sintéticos
A simulação (`material/10-modo-conceito/`) e o `exemplo-sintetico.csv` são do próprio projeto e não vêm de medição nem de fonte externa. As premissas do modelo (ressonância, amortecimento, ruído, escala de severidade) são hipóteses sem fonte e estão listadas nos limites do documento da simulação.

## 8. Elaboração
Partes do texto, dos cálculos e dos scripts foram elaboradas com apoio de assistentes de IA (Claude, da Anthropic). O conteúdo deve ser conferido nas fontes originais acima.

## 9. Páginas do próprio Projeto Industrial citadas no material
Páginas do ecossistema do autor, citadas como contexto: https://projetoindustrial.github.io/ e os sites listados em `material/` (bancada-rolamentos, caderno, catalogo-cursos-gratuitos, editor-fluxograma, eventos-industriais, fontes-industriais, id-polimero, industriaedu, laboratorios-virtuais, levantamento-literatura-rotas, manutencao, planta-virtual-site, playbooks-de-ativo, portal-rede-federal, radar-inovacao, recursos, simulador-rotas, simulados, sinpac-site, umi, vagas).

## 10. Manutenção deste registro
Toda fonte nova entra aqui no mesmo commit em que o dado entra no projeto. Nenhuma fonte é removida; se um dado sair do projeto, a linha fica marcada como "retirado".
