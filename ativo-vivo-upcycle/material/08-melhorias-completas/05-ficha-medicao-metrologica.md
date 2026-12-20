# Ficha de medição metrológica — peças reais

> **Modo conceito (2026-12-20):** o projeto é somente conceito; não há hardware nem ensaio previsto. Este documento descreve como seria feito, não é tarefa em andamento. Ver `10-modo-conceito/00-premissas-modo-conceito.md`.

Complementa `07-medicao-e-riscos/01-ficha-de-medicao-das-pecas-reais.md` com campos orientados a tolerância, folga e rastreabilidade.

**Regra:** medir antes da primeira energização e após qualquer troca de cartucho ou intervenção no eixo.

---

## 1. Identificação

| Campo | Valor |
|---|---|
| Data | |
| Operador | |
| Instrumentos (tag / resolução / validade) | Paquímetro: ; Micrômetro: ; Relógio comparador: ; Tacômetro: |
| Temperatura ambiente (°C) | |
| Observações gerais | |

---

## 2. Rolamento 6305 (ou equivalente)

| Campo | Valor medido | Nominal / tolerância | OK? |
|---|---|---|---|
| Identificação / fabricante / código | | 6305 | |
| Diâmetro externo (mm) | | | |
| Diâmetro interno (mm) | | | |
| Largura (mm) | | | |
| Nº de esferas (contagem) | | 7 (NTN-SNR) ou 8 (NSK); varia por fabricante, ver `geometria-6305.json` | |
| Folga radial percebida (qualitativa) | | | |
| Estado das pistas (visual) | | sem pitting / com defeito conhecido | |
| Estado das esferas | | | |
| Tipo e quantidade de graxa (g) | | | |
| Foto / ID do cartucho | | | |

**Geometria para FFT:** registrar \( D_p \), \( d \), \( n \) usados no memorial de frequências.

---

## 3. Mancal / suporte (UCP205 ou equivalente)

| Campo | Valor | Tolerância / nota | OK? |
|---|---|---|---|
| Diâmetro do furo do mancal (mm) | | | |
| Folga eixo–mancal (mm) | | | |
| Aperto dos parafusos de fixação (N·m ou referência) | | | |
| Alinhamento vertical/horizontal (mm ou °) | | | |
| Estado dos parafusos / arruelas | | | |

---

## 4. Eixo e transmissão

| Campo | Valor | Nota | OK? |
|---|---|---|---|
| Diâmetro do eixo no assento do rolamento (mm) | | | |
| Comprimento útil / entre apoios (mm) | | | |
| Empeno / runout (mm) — relógio | | | |
| Polia motora Ø (mm) | | | |
| Polia movida Ø (mm) | | | |
| Tipo e estado da correia / acoplamento | | | |
| Alinhamento de polias (régua / laser) | | | |
| Tensão da correia (qualitativa ou N) | | | |

---

## 5. Motor e controlador

| Campo | Valor | Nota | OK? |
|---|---|---|---|
| Identificação do motor | | | |
| Tensão / corrente nominal | | | |
| rpm nominal / medido em vazio | | | |
| Sensor de corrente (tipo, calibração) | | | |
| Proteção térmica / limitador | | | |
| Tempo de parada medido (s) @ rpm de ensaio | | | |

---

## 6. Carga e alavanca

| Campo | Valor | Nota | OK? |
|---|---|---|---|
| Massa ou força de carga (N ou kg) | | | |
| Braço de alavanca (mm) | | | |
| Momento aplicado (N·m) | | | |
| Estado da mola / trava | | | |
| Procedimento de descarga documentado | | sim/não | |

---

## 7. Instrumentação (ESP32 / sensores)

| Canal | Sensor / modelo | Eixo / posição | Taxa amostragem | Calibração / zero | OK? |
|---|---|---|---|---|---|
| Vibração principal | | | Hz | | |
| Vibração auxiliar (Phyphox) | celular | | | | |
| Rotação | Hall / encoder | | | | |
| Temperatura cartucho | | | | | |
| Corrente motor | | | | | |
| Knock (se usado) | | | | | |

**Fixação do acelerômetro:** descrever método (parafuso, base magnética, cola) e foto.

---

## 8. Base, guarda e ergonomia

| Campo | Valor / status | OK? |
|---|---|---|
| Nivelamento da base | | |
| Fixação ao piso / bancada | | |
| Guarda instalada e inspecionada | | |
| Distâncias de segurança | | |
| Altura de operação / acesso | | |

---

## 9. Assinaturas

Medição concluída em: ____/____/________  
Operador: _________________________  
Revisão técnica: _________________________  

**Anexos:** fotos, CSV de medições, print de calibração dos sensores.

**Referências:** ver `09-referencias.md` (normas, folhas de dados e repositórios citados nesta pasta).
