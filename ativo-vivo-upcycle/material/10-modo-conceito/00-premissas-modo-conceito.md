# Modo conceito — premissas (2026-12-20)

**Decisão do autor (2026-12-20):** o projeto é somente conceito. Não há peças físicas nem ensaio previsto. Este documento troca as pendências de medição por premissas declaradas.

## Regra
Nada aqui é dado medido. Onde há fonte publicada, ela vem citada; onde não há, o item é genérico e o conceito não depende dele. Nenhuma pinagem, corrente ou compatibilidade é afirmada sem modelo e folha de dados.

## Pendências do HANDOFF x premissa adotada
| # | Pendência | Premissa no modo conceito |
|---|---|---|
| 1 | Motor de máquina de lavar | Genérico. Referência de projeto: eixo de ensaio de 600 a 1.800 rpm com relação de polias 0,375 (`03-documentacao-tecnica/01-montagem-mecanica.md`). Sem modelo, tensão ou corrente. |
| 2 | ECU aberta | Genérica (Speeduino ou rusEFI citados como exemplos no doc de ligação). Sem placa definida. Módulo opcional. |
| 3 | ESP32 | Genérico. Sem modelo definido. |
| 4 | Controle de videogame | Módulo opcional, fora do núcleo. |
| 5 | Ventoinha Antminer | Módulo opcional, fora do núcleo. Sem corrente ou pinagem assumidas. |
| 6 | Controladora Antminer | Módulo opcional, fora do núcleo. |
| 7 | Sensores automotivos | Apenas a categoria; sem pinagem. |
| 8 | UCP205 e 6305 | 6305: variante NTN-SNR 6305ZZ de 7 esferas (fatores publicados, `03-documentacao-tecnica/geometria-6305.json`); a variante NSK de 8 esferas fica como alternativa. UCP205: dimensões nominais da montagem. |
| 9 | Celular e taxa do Phyphox | Nenhuma taxa assumida. A simulação varre 1, 2, 5 e 10 kHz (ver `01-simulacao-deteccao-sintetica.md`). |
| 10 | Laboratório SENAI | Fora do escopo conceitual. |

| 11 | Palma/aplauso da banca | Removido do escopo por decisão do autor em 2026-12-22; a página não tem mais esse cenário. |

## O que fica adiado
- `07-medicao-e-riscos/` (fichas de medição das peças reais): só se um dia houver hardware.
- Checklist go/no-go de `08-melhorias-completas/` e protocolo experimental MVP 0.1/0.2: viram descrição de como o ensaio seria feito, não tarefas em andamento.
- O inventário de riscos continua válido como análise de projeto.

## Caminho de trabalho
Validar o conceito com dados sintéticos e documentar com clareza o que é premissa. Primeiro resultado: `01-simulacao-deteccao-sintetica.md`.
