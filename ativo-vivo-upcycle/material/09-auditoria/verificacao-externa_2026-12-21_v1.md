# Verificação — Ativo Vivo Upcycle (conceito/simulação)

Data da verificação: 2026-12-21, aprox. 04:43–04:55 America/Sao_Paulo (cada linha traz seu acesso).
Regras aplicadas: só web pública; sem login; sem baixar/executar arquivos ou código; citações literais ≤15 palavras;
valores com unidade; NÃO ENCONTRADO/NÃO TESTADO quando não achado/testado; original do fabricante separado de cópia de terceiros.
Página: https://projetoindustrial.github.io/ativo-vivo-upcycle/
Material lido: llms.txt, sitemap.xml, FONTES-E-ATRIBUICOES.md,
material/08-melhorias-completas/09-referencias.md, material/10-modo-conceito/03-simulacao-sensibilidade.md,
04-simulacao-confusao.md, 05-instrumentacao-conceitual.md, material/09-auditoria/auditoria_2026-12-20_v4.md
(todos acessados 2026-12-21 ~04:43 -03 via URLs fornecidas na tarefa).

## Parte A — Página publicada

Navegador real, sem login/download, 2026-12-21 04:43–04:52 -03, URL
https://projetoindustrial.github.io/ativo-vivo-upcycle/ em todas as linhas.
Nota de processo: uma primeira leitura do navegador divergiu na nota do 6305N, nos hrefs e nas linhas da
tabela recolhível; reconfirmações independentes (04:49–04:52 -03, com clique nos links) corrigiram esses
itens e são as que valem abaixo. A leitura descartada não é contada como erro da página.

| ID | Resposta (com unidade) | Evidência (URL exata + data/hora) | Original ou cópia | Confiança | Observação |
|---|---|---|---|---|---|
| A1 | Console/rede: NÃO TESTADO (ferramenta sem DevTools); nenhum erro visível na tela; requisições externas: NÃO ENCONTRADO/NÃO TESTADO, sem prova de ausência | Página acima — 04:43–04:46 -03 | Observação direta | Alta quanto ao limite | Não afirmo "nenhuma requisição externa". |
| A2 | Desktop (captura 1920×959 px-fonte): sem rolagem horizontal, sem corte lateral, tabela com 5 colunas visível. Viewport estreito (captura 886×1920 px-fonte, largura CSS não informada): 1 coluna, sem rolagem horizontal da página; cabeçalho da última coluna da tabela cortado ("10 kHz envelop"). Celular ~390 px exatos: NÃO TESTADO | Página acima — 04:44–04:46 e 04:50–04:52 -03 | Observação direta | Média-alta desktop; média estreito | Captura ≠ viewport CSS medido. Botões de variante/sensor selecionados pouco distinguíveis sem foco (observação visual). |
| A3-ZZ | Defeito pista externa, 1.200 rpm, NTN-SNR 6305ZZ: BPFO prevista 51,5 Hz. Nota: 7 esferas; fatores BPFO 2,574, BPFI 4,426, giro 1,758, FTF 0,368 (× rotação) | Página acima — 04:44 e 04:49–04:50 -03 | Observação direta após clique | Alta | Confere ≈51,5 Hz esperado. |
| A3-N | NTN-SNR 6305N: BPFO prevista 50,8 Hz. Nota: 7 esferas; BPFO 2,542, BPFI 4,458, giro 1,690, FTF 0,363; link "página do produto 6305N" → https://eshop.ntn-snr.com/en/product/6305N-SNR/6305N (clicado, ficha carregou sem login, título de produto 6305N SNR) | Página acima — 04:49–04:52 -03; destino clicado 04:51–04:52 -03 | Observação direta | Alta | Confere ≈50,8 Hz e fatores do FONTES. Soma 7,000 ⇒ z=7. |
| A3-NSK | NSK (Dp estimado): BPFO prevista 61,0 Hz. Nota: 8 esferas, esfera 10,319 mm, Dp 43,5 mm estimado, fatores calculados BPFO 3,051, BPFI 4,949, giro 1,989, FTF 0,381; link folha NSK https://www.oss.nsk.com/6305c2-apn.html | Página acima — 04:44 e 04:49–04:50 -03 | Observação direta | Alta | Confere ≈61,0 Hz; estimado rotulado na nota. |
| A4 | Forte, 1 kHz bruto: 600 rpm 70% (DIVERGE de ≈69% esperado, +1 p.p.; tabela do documento também 70%, texto 69%), 1.200 rpm 92%, 1.800 rpm 98%. Forte, 10 kHz: 100% nas três rotações (dentro de 99,8–100%). Fraca testada: 600 rpm 10 kHz 100%, 1 kHz 52%; 1.200 rpm 1 kHz 60%; 1.800 rpm 1 kHz 71% | Página acima — 04:44–04:45 -03 | Observação direta após cliques | Alta | Fraca 10 kHz a 1.200/1.800 rpm: NÃO TESTADO no clique (documento: 100%). |
| A4-tabela | Recolhível abre. Título: pista externa por ressonância e sensor (1.200 rpm, severidade 5, amortecimento 1 ms). Colunas Ressonância / 1 kHz bruto / 5 kHz bruto / 5 kHz envelope / 10 kHz envelope. Linhas: 1.000 Hz 100/100/100/100%; 2.000 Hz 99/99/100/100%; 3.000 Hz 70/68/88/100%; 4.500 Hz 28/33/não observável/100%; 6.000 Hz 5/11/não observável/19% (IC 95% exibidos na página) | Página acima — 04:50, reconfirmado 04:52 -03 | Observação direta | Alta | Confere com tabela A=5 de 03-simulacao-sensibilidade.md. Corte de cabeçalho só no viewport estreito (A2). |
| A5 | Tab percorreu trecho inicial (cenários → sliders → variante 6305ZZ) com foco visível; Enter acionou pista externa; Espaço acionou desalinhamento sem rolar. Estado pressed mudou no snapshot (aria-pressed literal NÃO observável). Grupos no snapshot: cenários, variante 6305, rotação, severidade, sensor; regiões status p/ sliders; espectro como imagem com nome dinâmico (ex. espectro 0–250 Hz, BPFO dominante) | Página acima — 04:43–04:46 -03 | Tela + inferido do snapshot (separado) | Alta trecho; média aria | Tabulação até o fim e leitor de tela: NÃO TESTADO. |
| A6 | Modo claro legível, contraste não medido. Modo escuro: NÃO TESTADO (sem alternância na página nem controle de prefers-color-scheme) | Página acima — 04:43–04:46 -03 | Observação direta | Média | Sem afirmação de conformidade de contraste. |
| A7-página | Links clicados e destinos finais: matriz de confusão → https://github.com/projetoindustrial/projetoindustrial.github.io/blob/main/ativo-vivo-upcycle/material/10-modo-conceito/04-simulacao-confusao.md ; sensibilidade → .../03-simulacao-sensibilidade.md ; material → https://github.com/projetoindustrial/projetoindustrial.github.io/tree/main/ativo-vivo-upcycle/material ; fontes → https://github.com/projetoindustrial/projetoindustrial.github.io/blob/main/ativo-vivo-upcycle/FONTES-E-ATRIBUICOES.md (todos 04:50–04:51 -03, carregaram) | URLs finais acima | Observação direta (clique) | Alta | Demais links em A7 abaixo. |

## Parte B1–B3 — Rolamentos 6305

Frequências a 60 rpm (fr = 1 Hz), salvo indicação.

| ID | Resposta (com unidade) | Evidência (URL exata + data/hora) | Original ou cópia | Confiança | Observação |
|---|---|---|---|---|---|
| B1a | NTN-SNR/SNR 6305ZZ: BPFO 2,574 Hz; BPFI 4,426 Hz; BSF 3,515 Hz; BRF/giro 1,758 Hz; FTF 0,368 Hz | https://docs.rs-online.com/56a1/A700000014914301.pdf — 2026-12-21 ~04:44 -03 | Cópia RS de ficha NTN Europe/SNR | Alta | Confirma o projeto. Mesma combinação na página original do SNR 6305 aberto: https://eshop.ntn-snr.com/en/product/6305-SNR/6305 — ~04:50 -03. Página original separada do 6305ZZ com esses campos: NÃO ENCONTRADO indexada. |
| B1b | 6305ZZ: d 25 mm, D 62 mm, B 17 mm; d1 = 34 mm; D1 = 53,2 mm | https://docs.rs-online.com/56a1/A700000014914301.pdf — 2026-12-21 ~04:44 -03 | Cópia RS | Alta | d1 = diâmetro externo do anel interno; D1 = diâmetro interno do anel externo. Não são Dp nem pistas. |
| B1c | NTN-SNR/SNR 6305N: BPFO 2,542 Hz; BPFI 4,458 Hz; BSF 3,38 Hz; BRF/giro 1,69 Hz; FTF 0,363 Hz | https://docs.rs-online.com/8cdc/A700000014892560.pdf — 2026-12-21 ~04:48 -03 | Cópia RS | Alta | Confirma o projeto. A página original https://eshop.ntn-snr.com/en/product/6305N-SNR/6305N não pôde ser lida nesta sessão; não usada como evidência de conteúdo. |
| B1d | 6305N: d 25 mm, D 62 mm, B 17 mm; d1 = 33,6 mm; D1 = 52,6 mm | https://docs.rs-online.com/8cdc/A700000014892560.pdf — 2026-12-21 ~04:48 -03 | Cópia RS | Alta | Mesmas definições de B1b. |
| B1e | Nº de esferas SNR 6305ZZ/6305N: NÃO ENCONTRADO como campo publicado; CÁLCULO z = 7 esferas nos dois | Fichas B1a/B1c — 2026-12-21 ~04:44–04:48 -03 | Cópia; cálculo | Alta (cálculo) | 2,574+4,426 = 7,000 Hz; 2,542+4,458 = 7,000 Hz; BPFO+BPFI = z·fr. Inferência, não campo impresso. |
| B1f | BSF da NTN-SNR é o dobro do giro/BRF, dentro do arredondamento | Fichas B1a/B1c — 2026-12-21 ~04:44–04:48 -03 | Cópia; cálculo | Alta | ZZ: 2×1,758 = 3,516 Hz vs BSF 3,515 Hz (dif. −0,001 Hz). N: 2×1,69 = 3,38 Hz = BSF. |
| B2a | NSK 6305C2: d 25 mm, D 62 mm, B 17 mm; z = 8 esferas; Dw = 10,319 mm | https://www.oss.nsk.com/6305c2-apn.html — 2026-12-21 ~04:44 -03 | Original NSK | Alta | Confirma z e Dw do projeto. |
| B2b | NSK 6305 Dp: NÃO ENCONTRADO | https://www.oss.nsk.com/6305c2-apn.html e busca em páginas NSK 6305 — 2026-12-21 ~04:44–04:50 -03 | Original consultado | Alta (ausência na ficha) | 43,5 mm permanece estimativa do projeto, não dado NSK. |
| B2c | NSK 6305 frequências características publicadas: NÃO ENCONTRADO | https://www.oss.nsk.com/6305c2-apn.html; buscas NSK+6305+BPFO — 2026-12-21 ~04:44–04:52 -03 | Original consultado | Média | Não prova inexistência em ferramenta restrita/não indexada. |
| B2d | CÁLCULO com Dp estimado 43,5 mm, Dw 10,319 mm, z 8: BPFO 3,051 Hz, BPFI 4,949 Hz, FTF 0,381 Hz, giro 1,989 Hz, dobro 3,978 Hz a 60 rpm | Dados B2a + Dp do enunciado — cálculo 2026-12-21 | Cálculo, não fonte NSK | Alta aritmética; baixa como especificação | Soma 8,000 Hz. A 1.200 rpm BPFO = 61,02 Hz ≈ 61,0 Hz esperado. |
| B3-SKF | SKF 6305 aberto: 25×62×17 mm; d1 ≈36,6 mm; D2 ≈52,7 mm. z, Dw, Dp, fatores: NÃO ENCONTRADO na página original | https://www.skf.com/rs/products/rolling-bearings/ball-bearings/deep-groove-ball-bearings/productid-6305 — 2026-12-21 ~04:47 -03 | Original SKF | Alta (conteúdo indexado) | d1/D2 SKF ≠ d1/D1 SNR. Terceiro atribui ao SKF fatores idênticos aos FAG 6305-C-2Z (https://wertek.ai/engineering/vibration/bearing-frequencies/ — ~04:52 -03, confiança baixa): DIVERGE em atribuição, não confirmado no original. |
| B3-FAG | FAG/Schaeffler 6305-C aberto: 25×62×17 mm; D1 ≈51,55 mm, D2 ≈53,8 mm, d1 ≈35,45 mm, d2 ≈34,12 mm; z/Dw/Dp NÃO ENCONTRADO nessa ficha. Fatores 6305-2Z/6305-C-2Z: BPFFO 2,5747, BPFFI 4,4253, BSFF/giro 1,7591, RPFFB/dobro 3,5182, FTFF int. 0,3678, ext. 0,6322 (adimensionais/rev; a 60 rpm iguais em Hz). 6305-H-2Z: 2,5740 / 4,4260 / 1,7575 / 3,5151 / 0,3677 | https://medias.schaeffler.my/en/product/rotary/rolling-and-plain-bearings/ball-bearings/deep-groove-ball-bearings/6305-c%3ev/p/1753600 — ~04:49 -03; https://bearinx.schaeffler.com/catalogue/api/v1/CatalogBearing/product/basicfrequencies/pdf/ce47618715b44694993464669f663718/En_US/comma — ~04:50 -03; https://bearinx.schaeffler.com/catalogue/api/v1/CatalogBearing/product/basicfrequencies/pdf/cf3a80e0bd1b4fbe8cc0ee634b40af29/En_US/comma — ~04:50 -03 | Original Schaeffler | Alta | Soma 7,0000 ⇒ CÁLCULO z=7. Na Schaeffler BSFF = giro simples, RPFFB = dobro — oposto ao BSF da NTN-SNR. |
| B3-NTN | NTN Corp. AC-6305 e AC-6305ZZ: 25,000×62,000×17,000 mm; z/Dw/Dp/fatores NÃO ENCONTRADO no Bearing Finder. NTN marca NTN 6305LLUC3/5K: FTF 0,372 Hz, BSF 3,659 Hz, BPFO 2,606 Hz, BPFI 4,394 Hz a 60 rpm. 6305ZZ/2AS: 0,37 / 3,66 / 2,61 / 4,39 Hz | https://bearingfinder.ntnamericas.com/item/deep-groove-ball-bearings/ac-bearings/ac-6305 e .../ac-6305zz — ~04:48 -03; https://shop.idm-france.com/img/cms/EN_NTN_6305LLUC3_5K.pdf — ~04:51 -03; https://downloads.kuhfussonline.com/SNR/PDF_Technical_Datasheets/EN-USC/Ball%20bearings/Radial%20ball%20bearings/Single%20row%20deep%20groove%20ball%20bearings/EN-USC-NTN-6305ZZ_2AS.pdf — ~04:51 -03 | Original NTN Americas; cópias de terceiros das fichas NTN | Alta / Média | DIVERGE do SNR 6305ZZ: BPFO 2,606 vs 2,574 Hz; BPFI 4,394 vs 4,426 Hz. Soma 7,000 Hz ⇒ z=7 cálculo. Mesma designação ZZ, geometria diferente entre marcas. |
| B3-Koyo | JTEKT/Koyo 6305 2RS: 25×62×17 mm, Cr 25,7 kN, C0r 11,3 kN; z/Dw/Dp/fatores NÃO ENCONTRADO. 6305 aberto: calculadora original de frequência de passagem existe, valores numéricos NÃO ENCONTRADO nesta consulta | https://www.jtekt.co.jp/products/bearing/en/p/detail/print.php?pno=6305%202RS — ~04:49 -03; https://koyo.jtekt.co.jp/en/calculation/passing_frequancy/?pno=6305 — ~04:49 -03 | Original JTEKT/Koyo | Alta / Média | Existência da calculadora não autoriza inventar fatores. |

Sanidade: SNR ZZ/N, FAG C-2Z e NTN LLUC3 somam 7,000 Hz (z=7); NSK publica z=8 e o cálculo com Dp estimado soma 8,000 Hz.

## Parte B4–B6 — Sensores

Acesso 2026-12-21 ~04:44 -03. Preço/estoque de páginas/crawls de busca (idade indicada), não cotação ao vivo.

| ID | Resposta (com unidade) | Evidência (URL exata + data/hora) | Original ou cópia | Confiança | Observação |
|---|---|---|---|---|---|
| B4 | MPU-6050 ruído acelerômetro 400 µg/√Hz (valor único); sensibilidade ±2/±4/±8/±16 g → 16.384/8.192/4.096/2.048 LSB/g; saída 4–1.000 Hz; LPF programável 5–260 Hz; −40 a +85 °C; VDD 2,375–3,46 V; status "Product Status Obsolete"; substituto ICM-42670-P (intercambialidade não garantida) | https://product.tdk.com/en/search/sensor/mortion-inertial/imu/info?part_no=MPU-6050 — 2026-12-21 04:44 -03 (ruído, temp., VDD, status); https://einstronic.com/wp-content/uploads/2020/10/MPU-6000-DS.pdf — 04:44 -03 (cópia Rev. 3.4: LSB/g, ODR, LPF, ruído 400 µg/√Hz a 10 Hz) | Original TDK + cópia de terceiros da folha | Alta (TDK) / Média (cópia) | Nuances: 260 Hz é máximo do LPF programável; "banda com filtro desligado = 260 Hz" não confirmado nessa folha (é mapa de registradores). Rev. 2.0 separa Z = 600 µg/√Hz (cópia: https://datasheet.datasheetarchive.com/originals/library/Datasheets-ZIHA6/DSAZIHA1000112347.pdf — busca 04:44 -03): DIVERGE entre revisões. URL do registro https://invensense.tdk.com/?p=559 hoje é página de manutenção, não serve como evidência. PDF original TDK da folha: NÃO ENCONTRADO. |
| B5 | ADXL345 ruído 0,75 LSB rms X/Y e 1,1 LSB rms Z a ODR 100 Hz; densidade 290 µg/√Hz X/Y, 430 µg/√Hz Z; SPI até 5 MHz; I²C 100/400 kHz; ODR 0,1–3.200 Hz, banda = ODR/2 (máx. 1.600 Hz); −40 a +85 °C. Fabricante recomenda ODR 1.600/3.200 Hz só com comunicação ≥2 MHz; 800 Hz só com ≥400 kHz | https://www.analog.com/en/resources/analog-dialogue/raqs/raq-issue-144.html e https://pcbsync.com/adxl345bccz/ — busca 04:44 -03; cópia Rev. G https://ro.mouser.com/datasheet/3/1500/1/ADXL345.pdf — busca 04:44 -03; recomendação via cópia https://www.scribd.com/document/724526450/ADXL345 — busca 04:44 -03 | Original Analog parcial + cópia distribuidor/terceiros | Média | PDF original analog.com não aberto nesta sessão (429 do leitor). SPI 5 MHz e densidade de ruído faltavam no registro. |
| B5-cálculo | CÁLCULO I²C 400 kHz × 3.200 Hz × 3 eixos: transação 9 bytes (escrita+registrador+leitura+6 dados) × 9 bits = 81 bits/amostra; 81×3.200 = 259.200 bit/s = 64,8% de 400.000 bit/s; 202,5 µs/transação vs período 312,5 µs. Com FIFO amortizado: 172.800 bit/s (43,2%) | Premissas declaradas; limites B5 | Cálculo, não fonte | Alta (aritmética) | Cabe no barramento no papel (ignora start/stop, stretching, latência, outro tráfego), mas contraria recomendação da folha (≥2 MHz p/ 3.200 Hz). Teto recomendado em I²C 400 kHz: ODR 800 Hz. Para 3.200 Hz, SPI. |
| B6-status | IIS3DWB status "Active" (eStore ST, IIS3DWBTR em estoque; DigiKey "Part Status Active"). Folha DS12569 Rev. 8: banda dc–6 kHz (−3 dB 5–6,3 kHz), ODR 26,667 kHz, sensibilidade 0,061/0,122/0,244/0,488 mg/LSB, ruído típ. 75 µg/√Hz X/Y e 110 Z (3 eixos; máx. 110/190; 1 eixo 60/80), SPI até 10 MHz, FIFO 3 KB, −40 a +105 °C, 2,1–3,6 V | https://estore.st.com/en/products/mems-and-sensors/accelerometers/iis3dwb.html e https://www.digikey.com/en/products/detail/stmicroelectronics/IIS3DWBTR/11591044 — busca 04:44 -03 (crawl DigiKey 22 dias); https://www.st.com/resource/en/datasheet/iis3dwb.pdf — 04:44 -03 | Original ST + distribuidor | Média (status) / Alta (folha) | Tudo igual ao registro; complementos: ruído máximo e 1 eixo. Não confundir com IIS3DWB10IS/30IS (ISPU). |
| B6-preços | IIS3DWBTR chip US$ 23,14/un. DigiKey (qtd. 1) e Mouser; STEVAL-MKI208V1K US$ 32,73/un. eStore ST; Click US$ 69,00/un. DigiKey. ADXL345BCCZ: Mouser US$ 4,98/un., DigiKey US$ 8,01/un., página Analog US$ 3,74 (quantidade não declarada). Módulo ADXL345 Brasil R$ 30,04/un. Pix (marketplace). Módulo MPU-6050 GY-521 Brasil R$ 46,00/un. Pix (genérico). Chip MPU-6050 em distribuidor autorizado: NÃO ENCONTRADO. Chip/breakout IIS3DWB no Brasil: NÃO ENCONTRADO | DigiKey/Mouser/eStore URLs na tabela-fonte da verificação — busca 2026-12-21 04:44 -03, crawls de 1–22 dias; https://www.magazinevoce.com.br/magazinepriscilaclic/modulo-acelerometro-3-eixos-adxl345-roxo/p/cajjkjbbbb/in/ardn/?seller_id=mixtou (crawl 2 dias); https://www.magazinevoce.com.br/magazinealtonsantossilva/mpu-6050-acelerometro-e-giroscopio-generica/p/jb5g51hj5k/in/ardn/?seller_id=idflux (crawl 14 dias) | Distribuidores autorizados / original / marketplace terceiro | Média | Módulo barato ≠ chip original (MPU-6050 obsoleto). Autenticidade em marketplace não verificável pela listagem. Confirmar preço/estoque antes de comprar. |

## Parte B7–B8 — Phyphox e repositórios

Acesso 2026-12-21 04:44–04:45 -03.

| ID | Resposta | Evidência (URL exata + data/hora) | Original ou cópia | Confiança | Observação |
|---|---|---|---|---|---|
| B7 | Phyphox criado no 2nd Institute of Physics, RWTH Aachen University; copyright Dr. Sebastian Staacks / RWTH Aachen (2016); marcas registradas. App Android GPL versão 3 (LICENSE GPLv3; desde 1.1.0); biblioteca Arduino LGPL-3.0 ou posterior. Taxa acelerômetro: sem taxa fixa oficial em Hz; `rate` padrão 0,0 = o mais rápido possível, máximo específico do aparelho. Guia oficial: mensurável até metade da amostragem; tipicamente iPhones até 50 Hz (3.000 rpm), muitos Android até 250 Hz (15.000 rpm) — típico, não garantido | https://phyphox.org — 04:44 -03; https://github.com/phyphox/phyphox-android/blob/master/LICENSE — 04:45 -03; https://phyphox.org/docs/file-format/input/ — 04:45 -03; https://phyphox.org/expdb/a9bc91393d87df6ddaea56fbbc9d60b723b4e7cd/instructions/rotational-frequency/ — 04:45 -03 | Original | Alta | Tabela oficial por modelo: NÃO ENCONTRADO. Acelerômetro em m/s². |
| B8-phyphox-arduino | Existe; biblioteca BLE Arduino/ESP32 ↔ app phyphox. LGPL-3.0 ou posterior (COPYING/COPYING.LESSER, sem arquivo LICENSE). Último commit (data): NÃO ENCONTRADO na extração pública | https://github.com/phyphox/phyphox-arduino — 04:44 -03; .../blob/master/COPYING.LESSER — 04:45 -03 | Original | Alta | Confere, com "ou posterior". |
| B8-HeiLaut | Existe; caixas de sensores BLE < €20 com ESP32 p/ aulas, lidas no phyphox. MIT (LICENSE). Último commit: NÃO ENCONTRADO | https://github.com/HeiLaut/ble-physics-sensors e .../blob/main/LICENSE — 04:44 -03 | Original | Alta | Confere MIT. |
| B8-esp-dsp | Existe; DSP oficial Espressif p/ ESP-IDF (FFT, FIR/IIR, matriz, Kalman). Apache-2.0 (LICENSE). Último commit: NÃO ENCONTRADO | https://github.com/espressif/esp-dsp e .../blob/master/LICENSE — 04:44 -03 | Original | Alta | Confere. |
| B8-KISS_FFT | Existe (criado 2026-04-27); port Arduino/ESP32 da KISS FFT. Licença DIVERGE: registro "não identificada" → LICENSE atual MIT, motor original BSD 3-Clause reconhecido no LICENSE. Último commit: NÃO ENCONTRADO | https://github.com/meerzafarnoohani/KISS_FFT e .../blob/main/LICENSE — 04:44 -03 | Original | Alta | Corrigir registro: MIT (wrapper) + BSD-3-Clause (motor). |
| B8-esp32-fft | Existe (2017-12-05); FFT radix-2 single-precision p/ ESP32. DIVERGE parcial: sem arquivo LICENSE, mas README traz MIT completo. Último commit: NÃO ENCONTRADO (snippet terceiro "Updated Jul 26, 2019", confiança baixa) | https://github.com/fakufaku/esp32-fft — 04:44 -03 | Original | Alta (licença README) | "Nenhuma licença" está errado; "sem arquivo LICENSE" certo. |
| B8-arduinoFFT | Existe; FFT ponto flutuante Arduino v2.0. GPL-3.0 (LICENSE GPLv3). Último commit: NÃO ENCONTRADO | https://github.com/kosme/arduinoFFT e .../blob/master/LICENSE — 04:44–04:45 -03 | Original | Alta | Confere. |
| B8-5-repos | Md-Jakaria-Khalasi/TinyML-Fan-Fault-Detection; IFTAHULYUSRO/MPU6050_VIBRATIONRMS; felipenwelter/iot-predictive; nainaiurk/Edge-AI-enabled-Induction-Motor-Fault-Detection-and-Prediction; Ramin-RN7/esp32-bearing-fault-detection: existência confirmada em abertura separada (A7-38 a A7-40, carregaram 04:45 -03), mas descrição/LICENSE/último commit NÃO VERIFICADOS nesta rodada (429 numa frente; não repetido) | URLs github.com/<dono>/<repo> acima — tentativas 2026-12-21 04:44–04:45 -03 | Original (páginas) | Baixa p/ licença | Nosso MIT dos cinco não reconferido no LICENSE. Não é prova de inexistência. |
| B8-Hackaday | "Vibration analyser" / Stick-CPlus Vibration Analyser, autor v.divic/vdivic; M5 StickC Plus, FFT 1.024 pontos, MIT segundo a página | https://hackaday.io/project/204678-vibration-analyser — 04:45 -03 | Original do autor | Alta | Repo citado: vlado83/Stick-CPlus-Vibration-Analyser (não aberto). |
| B8-Instructables | "Analizador De Vibraciones Con FFT (ESP32)", 9 steps, ESP32+MPU-6050+OLED, 1.000 amostras/s, blocos 512, resolução 1,95 Hz, até 500 Hz, publicado 2026-12-15; autor NÃO ENCONTRADO | https://www.instructables.com/Analizador-De-Vibraciones-Con-FFT-ESP32 — 04:45 -03 (cache 2026-12-17) | Original Instructables | Alta título/URL | Cita ISO 10816 (ver B9: substituição parcial). |

## Parte B9 — Normas (só catálogo público)

Acesso 2026-12-21 04:44–04:55 -03. Títulos resumidos do registro conferem em sentido (resumo/tradução, sem divergência material nos exemplos NR-12/ISO 12100); edições abaixo são as vigentes no catálogo oficial nessa data.

| ID | Título oficial + edição vigente | Evidência (URL exata + acesso) | Original/cópia | Confiança | Observação |
|---|---|---|---|---|---|
| NR-01 | Disposições Gerais e Gerenciamento de Riscos Ocupacionais — Port. MTE 765/2025 (prorrogação; cap. 1.5 da Port. 1.419/2024 em vigor desde 26/05/2026) | https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/nr-1 — 04:44–04:55 -03 | Original MTE | Alta | |
| NR-06 | Equipamento de Proteção Individual - EPI (singular) — Port. MTE 57/2025 | https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/normas-regulamentadora/normas-regulamentadoras-vigentes/norma-regulamentadora-no-6-nr-6 — idem | Original | Alta | Registro traz "Equipamento" singular: confere. |
| NR-09 | Avaliação e Controle das Exposições Ocupacionais a Agentes Físicos, Químicos e Biológicos — Port. MTE 105/2026 | .../norma-regulamentadora-no-9-nr-9 (mesmo prefixo gov.br acima) — idem | Original | Alta | Alteração 2026. |
| NR-10 | Segurança em Instalações e Serviços em Eletricidade — vigente até 31/05/2027 (Port. SEPRT 915/2019); nova redação Port. MTE 737/2026, título com "Instalações Elétricas", vigência 01/06/2027 | .../norma-regulamentadora-no-10-nr-10 — idem | Original | Alta | Transição: datar a citação. |
| NR-11 | Transporte, Movimentação, Armazenagem e Manuseio de Materiais — Port. MTPS 505/2016 | .../norma-regulamentadora-no-11-nr-11 — idem | Original | Alta | |
| NR-12 | Segurança no Trabalho em Máquinas e Equipamentos — Port. MTE 344/2024 | .../norma-regulamentadora-no-12-nr-12 — idem | Original | Alta | Título exato do registro. |
| NR-15 | Atividades e Operações Insalubres — Port. MTE 2.021/2025 | .../norma-regulamentadora-no-15-nr-15 — idem | Original | Alta | |
| NR-17 | Ergonomia — Port. MTE 2.141/2026 | .../norma-regulamentadora-no-17-nr-17 — idem | Original | Alta | Alteração dez/2026. |
| NR-23 | Proteção Contra Incêndios — Port. MTP 2.769/2022 | .../norma-regulamentadora-no-23-nr-23 — idem | Original | Alta | Anexo traz singular; índice plural. |
| NR-25 | Resíduos Industriais — Port. MTP 3.994/2022 | .../norma-regulamentadora-no-25-nr-25 — idem | Original | Alta | |
| NR-26 | Sinalização de Segurança — Port. MTE 704/2015 | .../norma-regulamentadora-no-26-nr-26 — idem | Original | Alta | |
| ISO 12100 | Safety of machinery — General principles for design — Risk assessment and risk reduction — 2010 Ed.1; revisão DIS em curso | https://www.iso.org/standard/12100?browse=tc — idem | Original ISO | Alta | |
| ISO 13849-1/-2 | Safety-related parts of control systems — Part 1: 2023 Ed.4; Part 2 Validation: 2012 Ed.2 (to be revised; FDIS em curso) | https://www.iso.org/standard/73481.html ; https://www.iso.org/standard/53640.html?browse=tc — idem | Original | Alta | Citar 2015 p/ -1 divergiria. |
| ISO 13850 | Emergency stop function — Principles for design — 2015 Ed.3 | https://www.iso.org/standard/13850 — idem | Original | Alta | |
| ISO 14118 | Prevention of unexpected start-up — 2017 Ed.2, confirmada 2023 | https://www.ISO.org/standard/66460.html — idem | Original | Alta | |
| ISO 14119 | Interlocking devices associated with guards — 2024 Ed.3 | https://www.iso.org/standard/75942.html?browse=ics — idem | Original | Alta | Citar 2013 divergiria. |
| ISO 14120 | Guards — General requirements fixed/movable — 2015, to be revised | https://www.iso.org/standard/59545.html — idem | Original | Alta | |
| ISO 13857 | Safety distances upper/lower limbs — 2019, revisão CD | https://www.iso.org/standard/69569.html — idem | Original | Alta | |
| IEC 60204-1 | Electrical equipment of machines Part 1 — 2016+AMD1:2021 CSV Ed.6.1 | https://webstore.iec.ch/en/publication/71256 — idem | Original IEC | Alta | Só "2016" omite emenda. |
| ABNT NBR 5410 | Instalações elétricas de baixa tensão — 2004 Versão Corrigida:2008 | https://www.abntcatalogo.com.br/ (vitrine pública) — idem | Original ABNT | Média-alta | Página individual não aberta. |
| IEC 60529 | Degrees of protection (IP Code) — 1989+AMD1:1999+AMD2:2013 CSV Ed.2.2 | https://webstore.iec.ch/en/publication/2452 — idem | Original | Alta | Não é "edição 2013" isolada. |
| ISO 20816 | Mechanical vibration — Measurement and evaluation of machine vibration — partes publicadas: -1:2026, -2:2017, -3:2026, -4:2018, -5:2018, -8:2018, -9:2020, -21:2025; -6/-7 publicadas NÃO ENCONTRADO (-7 AWI) | https://www.iso.org/standard/89921.html ; https://www.iso.org/standard/89922.html ; https://www.iso.org/standard/84280.html ; http://www.iso.org/standard/92744.html — idem | Original | Alta | |
| ISO 13373 | Condition monitoring — Vibration condition monitoring — -1:2002, -2:2016, -3:2015, -4:2021, -5:2020, -7:2017, -9:2026, -10:2024; -6 NÃO ENCONTRADO; -8 WD Deleted | https://www.iso.org/standard/21831.html ; https://www.iso.org/standard/68128.html ; https://www.iso.org/standard/40840.html ; https://www.iso.org/standard/86668.html ; https://www.iso.org/standard/78145.html — idem | Original | Alta; média status -1 | |
| ISO 10816→20816 | Substituição PARCIAL: -1,-2,-3,-4,-5,-21 withdrawn com sucessora 20816; 10816-6:1995+Amd1:2015 e 10816-7:2009 ainda vigentes | https://www.iso.org/standard/18866.html ; https://www.iso.org/standard/51099.html ; https://www.iso.org/standard/50528.html ; https://www.iso.org/standard/1589.html ; https://www.iso.org/standard/1553.html — idem | Original | Alta | "10816 substituída pela 20816" sem ressalva: DIVERGE p/ -6/-7. |

## Parte B10 — Premissas da simulação

Modelo: ressonância 3 kHz (varia 1–6 kHz), amortecimento 0,5/1/2 ms, ruído branco, 1 kHz bruto e 10 kHz envelope. Acesso 2026-12-21 04:44–04:46 -03.

| ID | Resposta (com unidade) | Evidência (URL exata + acesso) | Original/cópia | Confiança | Observação |
|---|---|---|---|---|---|
| B10a | Bandas SKF ENV: ENV1 5–100 Hz; ENV2 50 Hz–1 kHz; ENV3 500 Hz–10 kHz; ENV4 5–40 kHz. Ressonância do acelerômetro ≈33 kHz (sensor resonant); exemplos envelope ≈9.000 Hz (janela 8–9 kHz), kurtograma 1–24,4 kHz, janela 18–25 kHz | https://cdn.skfmediahub.skf.com/api/public/0901d196806a1675/pdf_preview_medium/0901d196806a1675_pdf_preview_medium.pdf — 04:45 -03; http://www.acoustics.asn.au/conference_proceedings/ICSV14/papers/p249.pdf — 04:45 -03; https://in.mathworks.com/matlabcentral/answers/uploaded_files/429968/MFPT-Bearing-Envelope-Analysis.pdf — 04:45 -03 | Original SKF; artigo; artigo hospedado terceiro | Alta/Média | 1–6 kHz dentro da ENV3, mas abaixo de exemplos/técnicas 9–33 kHz: modelo cobre faixa baixa. Resumos terceiros "1–10 kHz" confiança baixa, não primário. |
| B10b | ζ estruturas aço geralmente <0,2; ajuste experimental defeito composto: ressonâncias 2.000/3.500 Hz, ζ 0,0708/0,0571 e 0,0588/0,0168; τ derivado 1/(ζ2πf) = 1,12/1,39 ms e 0,77/2,71 ms | https://pmc.ncbi.nlm.nih.gov/articles/PMC9460066/ — 04:44 -03 | Artigo aberto original; τ cálculo | Alta; média τ | Um caso, não valor típico universal (NÃO ENCONTRADO). 1–2 ms dentro de 0,77–2,71 ms; 0,5 ms abaixo; >2 ms não testado. Definição wavelet pode diferir do exponencial do modelo. |
| B10c | CWRU fs 12.000 e 48.000 amostras/s, sensor/banda NÃO ENCONTRADO na página oficial. Paderborn fs 64 kHz, PCB 336C04, passa-baixas 30 kHz. XJTU-SY fs 25,6 kHz, 1,28 s/min, banda NÃO ENCONTRADO. IMS fs 20 kHz, 20.480 pontos = 1 s, PCB 353B33, banda NÃO ENCONTRADO | https://engineering.case.edu/bearingdatacenter/apparatus-and-procedures — 04:44 -03; https://pdfs.semanticscholar.org/79c0/7f2be8dd894deb572070f674e514d3dd1caa.pdf — 04:44 -03; https://pmc.ncbi.nlm.nih.gov/articles/PMC9919518/ — 04:44 -03; https://ia802907.us.archive.org/20/items/NASA_PCoE_Bearing_Documentation/Readme%20Document%20for%20IMS%20Bearing%20Data.pdf — 04:44 -03 | Original CWRU; artigo cópia; terceiros; readme cópia | Alta/Média-alta | Datasets 12–64 kHz, acima dos sensores 1/10 kHz do modelo. Nyquist 10 kHz→5 kHz não observa ressonância 6 kHz; 1 kHz→500 Hz nenhuma ≥1 kHz. |
| B10d | Envelope: passa-faixa na ressonância → demodulação Hilbert/retificação → passa-baixas → FFT envelope. Banda ótima é problema (kurtograma Antoni); seleção inadequada pode inviabilizar. Taxa mínima universal: NÃO ENCONTRADO autoritativa (terceiro afirma ≥20 kHz, baixa). Ruído real colorido/impulsivo/não estacionário; ruído branco representativo: NÃO ENCONTRADO fonte | https://iotbearings.com/envelope-analysis-bearing-diagnostics-how-it-works/ — 04:45 -03; artigo MFPT acima; https://cjme.Springeropen.com/articles/10.1186/s10033-019-0322-1 — 04:46 -03 | Terceiro/artigo | Média/Baixa | Modelo centra banda exatamente na ressonância conhecida: condição favorável. Derivável Nyquist: ENV3 até 10 kHz ⇒ fs>20 kHz; ENV4 ⇒ fs>80 kHz (cálculo). |

## Parte B11 — FONTES-E-ATRIBUICOES.md × achados

Inventário numérico do FONTES (aberto 2026-12-21 04:43 -03 em
https://github.com/projetoindustrial/projetoindustrial.github.io/blob/main/ativo-vivo-upcycle/FONTES-E-ATRIBUICOES.md):
6305 25/62/17 mm; NSK z=8, Dw=10,319 mm; SNR 6305ZZ 2,574/4,426/1,758/0,368 Hz a 60 rpm;
6305N 2,542/4,458/1,690/0,363 Hz; MPU-6050 ±2–±16 g, 1 kHz, 260 Hz, PS Rev.3.3, RM Rev.4.0, ADC 16 bits,
substituto ICM-42670-P; ADXL345 ±2–±16 g, ODR até 3.200 Hz, banda ODR/2; IIS3DWB 6 kHz (−3 dB 5–6,3 kHz),
ODR 26,667 kHz, DS12569 Rev.8; licenças de 11 repositórios; números das normas; Python 3, NumPy 2.5.4,
SciPy 1.18.1; Wilson 1927, Hanley & Lippman-Hand 1983, Fisher 1936.

| ID | Conferência | Resultado |
|---|---|---|
| B11-rolamento | Dimensões, NSK z/Dw, SNR ZZ/N | Confirmados (B1–B2). Dp NSK 43,5 mm não está no FONTES como dado NSK e segue NÃO ENCONTRADO no original: manter rotulado estimado. BSF NTN-SNR = dobro do giro confirmado; nomenclatura varia por fabricante (Schaeffler inversa). |
| B11-MPU | Escalas, 1 kHz, 260 Hz, substituto | Confirmados com nuances B4: 260 Hz = máx. LPF programável; ruído 400 µg/√Hz (Rev.3.4/TDK; Z=600 na Rev.2.0) faltava; temp. −40/+85 °C confirmada no original TDK; URL invensense.tdk.com/?p=559 morta como evidência (manutenção). |
| B11-ADXL | ±2–±16 g, ODR 3.200 Hz, banda ODR/2 | Confirmados (cópia Rev.G + original parcial); faltavam SPI 5 MHz, densidade 290/430 µg/√Hz e recomendação ≥2 MHz p/ ODR alto (I²C 400 kHz não recomendado p/ 3.200 Hz). Links wcm-cce.cldnet.analog.com falharam sem status (A7). |
| B11-IIS3DWB | 6 kHz, ODR 26,667 kHz, DS12569 Rev.8 | Confirmados no original ST; status "Active" acrescentado; ruído máx./1 eixo faltavam. |
| B11-repos | Licenças 11 repos | DIVERGE: KISS_FFT MIT+BSD-3-Clause (não "não identificada"); esp32-fft MIT no README (não "nenhuma"); phyphox-arduino LGPL-3.0 ou posterior. Confirmados: HeiLaut MIT, esp-dsp Apache-2.0, arduinoFFT GPL-3.0. Cinco repos MIT NÃO VERIFICADOS no LICENSE nesta rodada (existência sim). Phyphox titular RWTH Aachen acrescentado (FONTES dizia "a confirmar"). |
| B11-normas | Lista NR/ISO/IEC/ABNT; "10816 substituída pela 20816" | Títulos conferem; edições vigentes em B9 (várias 2023–2026). DIVERGE parcial: 10816-6/-7 ainda vigentes. NR-10 em transição p/ 2027. |
| B11-outros | UCP205/polias sem valores; ferramentas/versões; referências estatísticas | Sem fonte externa no registro p/ UCP205 (declarado no próprio FONTES); versões de ambiente e referências bibliográficas não conferidas nesta tarefa (fora do escopo B1–B10): NÃO VERIFICADO, sem divergência afirmada. |

## A7 — Links (página, llms.txt, sitemap, FONTES)

Método: 41 URLs únicas extraídas e abertas por leitura de texto 2026-12-21 04:43–04:45 -03.
A ferramenta não expõe status HTTP numérico das que carregam: "carregou, status NÃO VERIFICADO" ≠ 200 comprovado.
Resumo: 32 carregaram (1 de cache 2024-07-22: forums.parallax.com PDF; 1 com conteúdo trocado:
invensense.tdk.com/?p=559 manutenção); 3 falharam (2× wcm-cce.cldnet.analog.com sem status HTTP;
avnet.com HTTP 400 p/ a ferramenta, possível antibot); 4 NÃO VERIFICADAS por 429 da ferramenta
(docs.rs-online.com PDF 6305ZZ, eshop.ntn-snr.com 6305N, zh.datasheetq.com MPU6000, scribd RM-MPU-6000A);
nenhum 404/5xx comprovado nesse conjunto. llms.txt aponta auditoria v2, material já tem v4.
sitemap.xml: 1 URL + data 2026-12-20. Lista completa A7-01…A7-40 com URL e hora consta do registro de trabalho;
os quebrados/candidatos são os nomeados acima. Observação de processo: leituras de href feitas pelo navegador
interativo divergiram duas vezes entre si e dos hrefs extraídos por texto (que carregaram); hrefs alegados
assets/*.svg, assets/fontes.html, github.com/projetoindustrial/ativo-vivo retornaram "not found" em leitura
posterior (~04:50 -03) e foram descartados como evidência — não contados como links quebrados da página.

## (1) Divergências e erros encontrados

1. A4 interno: 04-simulacao-confusao.md tabela 70% vs texto 69% (600 rpm forte 1 kHz); página exibe 70% (Parte A).
2. KISS_FFT e esp32-fft: licenças do FONTES erradas/incompletas (B8/B11).
3. ISO 10816→20816 é parcial (-6/-7 vigentes), não total.
4. Evidência MPU-6050: URL TDK citada virou manutenção; "260 Hz filtro desligado" é nuance não confirmada na folha de produto; ruído Z diverge entre revisões.
5. ADXL345 em I²C 400 kHz a 3.200 Hz: aritmética cabe, fabricante recomenda ≥2 MHz (SPI).
6. Links Analog CDN (2) falharam; Avnet 400 p/ ferramenta; Parallax só cache 2024; llms.txt aponta auditoria v2 (existe v4).
7. BSF significa dobro do giro na NTN-SNR e giro simples na Schaeffler; d1/D1 mudam por fabricante; 6305ZZ SNR ≠ NTN em frequências; NSK z=8 vs SNR/FAG/NTN z=7 (cálculo).
8. Premissas: ressonância 1–6 kHz cobre faixa baixa (literatura 9–33 kHz, ENV4 5–40 kHz); amortecimento 0,5 ms abaixo do τ experimental derivado; ruído branco sem fonte representativa.
9. Phyphox: sem taxa fixa; típico mensurável 50 Hz iPhone / até 250 Hz muitos Android.
10. Normas com edição recente/transição: NR-09/15/17, NR-10 (2027), ISO 13849-1:2023, 14119:2024, 20816-1/-3:2026, 13373-9:2026.

## (2) Itens NÃO ENCONTRADOS / NÃO VERIFICADOS

- Dp e frequências oficiais NSK 6305; z impresso SNR; z/Dw/Dp/fatores originais SKF, NTN Corp., Koyo; z/Dw/Dp FAG na ficha medias.
- PDF original MPU-6000/6050 em domínio TDK; PDF original ADXL345 não aberto (429); preço chip MPU-6050 autorizado; IIS3DWB chip/breakout no Brasil; faixa dos US$ 3,74 Analog.
- Último commit (data) dos repositórios; LICENSE/descrição de 5 repos; autor do Instructables; tabela Phyphox por modelo.
- ISO 13373-6, 20816-6/-7 publicadas; página individual ABNT NBR 5410; status detalhado ISO 13373-1.
- Taxa mínima universal de envelope; amortecimento típico único; banda sensor CWRU/XJTU-SY/IMS.
- Status HTTP numérico das páginas que carregaram; 4 links 429 da ferramenta.
- Console/rede, 390 px exatos, modo escuro, leitor de tela: ver limites Parte A.

## (3) Limites do navegador/ferramentas

- Navegador interativo sem console/rede/DevTools, sem redimensionar viewport de forma controlada no primeiro teste,
  sem alternar prefers-color-scheme, sem leitor de tela, sem medição numérica de contraste; aria só via snapshot.
  Leituras de href/nota do navegador divergiram e exigiram reconfirmação (ver A7/Parte A): onde divergiu, vale a
  leitura reconfirmada/extraída, e o episódio fica registrado em vez de escondido.
- Leitura de texto não expõe status HTTP nem redirects das páginas que carregam; HEAD não usado (regra de não baixar).
- 429 de ferramentas de leitura em algumas frentes; itens afetados marcados NÃO VERIFICADO, sem contorno.
- Preços/estoques de crawls de busca com idade indicada; normas só catálogo público, sem texto pago;
  PDFs lidos por extração, sem download.
