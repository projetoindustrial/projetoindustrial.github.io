# Auditoria — Ativo Vivo Upcycle (v3, 2026-12-20)

Estado atual após a Sprint S1. A v1 e a v2 ficam nesta pasta como histórico (redundantes).

## Fechado
- Geometria do 6305: fonte única em `geometria-6305.json`; memorial v2; montagem, firmware, conceito e ficha metrológica alinhados (BSF = giro da esfera, nota na `09-referencias.md`).
- Fontes da pasta 08: arquivo `09-referencias.md` com folhas de dados dos sensores, repositórios (licenças conferidas pela API) e normas (identificação e título).
- Correção de licenças da 06: KISS_FFT (não identificada) e esp32-fft (sem licença) estavam como MIT.
- Taxa do acelerômetro do celular: afirmação sem fonte removida; nenhuma taxa é assumida.
- Banda dos sensores (MPU6050 260 Hz; ADXL345 1,6 kHz; IIS3DWB 6 kHz) ligada à simulação em 06, seção 3.5.
- LEIA_ME e índice da pasta 08 atualizados para o modo conceito.

- Fonte dos fatores corrigida: os valores 2,574/4,426/1,758/0,368 são da ficha SNR 6305ZZ (a 6305N publica 2,542/4,458/1,690/0,363); `geometria-6305.json` agora tem as duas variantes SNR e a NSK.

## Aberto
- Texto das normas não consultado; edições vigentes a confirmar.
- Descrição do que cada repositório faz (06, seção 3) não reconferida.
- Fontes de terceiros usadas como cópia de datasheet (ver `09-referencias.md`); preferir o original do fabricante.
- S2 a S6 do plano em `10-modo-conceito/02-sprints.md`.
