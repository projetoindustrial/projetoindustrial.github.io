# Auditoria — Ativo Vivo Upcycle (v5, 2026-12-21)

Estado atual após o relatório externo de verificação (`verificacao-externa_2026-12-21_v1.md`). As versões v1 a v4 ficam como histórico (redundantes).

## Conferido por mim antes de aplicar
- Licenças e datas de commit dos 11 repositórios, pela API do GitHub e pelos arquivos de licença (uma data estava errada e foi corrigida).
- O 70% x 69% da matriz de confusão: o valor é 69,5%; texto, roteiro e HANDOFF corrigidos para 70%.
- Regra do ADXL345 (taxas de 1,6 e 3,2 kHz só com SPI a partir de 2 MHz; 800 Hz no máximo com I²C de 400 kHz) em cópia do datasheet.
- ISO 14119:2024 (edição 3) na página da ISO.
- Dimensões da Schaeffler 6305-C-2Z na página do fabricante.

## Corrigido por causa do relatório
- Número de esferas das fichas NTN-SNR, Schaeffler e NTN é calculado (BPFO + BPFI), não publicado; página, JSON e fontes agora dizem isso.
- Licenças: KISS_FFT é MIT (o motor original é BSD-3-Clause) e esp32-fft é MIT no README; phyphox-arduino é LGPL-3.0 ou posterior.
- ISO 10816 foi substituída só em parte pela ISO 20816.
- MPU-6050: ruído, filtro de 5 a 260 Hz, status Obsolete; ADXL345: limites de barramento; links quebrados trocados.
- Fabricantes diferentes publicam fatores diferentes: acrescentados Schaeffler (FAG) e NTN; a Schaeffler coincide com a tabela original da montagem; a página ganhou a variante Schaeffler.
- Botões selecionados agora têm estilo visível (não havia estilo para `aria-pressed`).
- Limite novo e importante: a literatura consultada cita ressonâncias de 9 a 33 kHz, acima do que foi simulado e acima da banda de 6 kHz do IIS3DWB (`07-premissas-e-literatura.md`).

## Aberto
- Valores da Schaeffler, da NTN, da ISO/NR e a literatura da `07` vêm do relatório externo e não foram reabertos por mim (marcados nos documentos).
- Teste da página em navegador real e com leitor de tela; o relatório externo não conseguiu rodar o console nem a árvore de acessibilidade.
- Texto das normas não consultado; descrição do que cada repositório faz não reconferida.
- Preços são indicativos; taxa do celular só como valor típico do guia do Phyphox.
- Ressonâncias acima de 6 kHz e taxas acima de 10 kHz não foram simuladas.
