# RECIPOL — dataset v0 fundido + v0.1/v0.2/v0.3/v0.4/v0.5/v0.6 (22/12/2026)

Uma tabela, 498 linhas, esquema único. Fusão das bases que nunca se falaram direito,
sem apagar linha nenhuma e sem fingir auditoria que não houve.

## Composição

| origem_base | linhas | o que é |
|---|---:|---|
| A1-A9 | 236 | parâmetros atômicos do pacote rc13, com BLQ04 já avaliado |
| bloco08 | 154 | métricas atomizadas das 44 arestas N0–N6 do consolidado v1.40 |
| bloco08-N6 | 25 | achados de qualificação/mercado (18 + 7 anteriores) |
| buscas-L1-L9 | 45 | buscas bibliográficas de 22/12/2026, 5 por lacuna |
| costeiro-praias | 14 | estudos de praia/costa P01–P14 |
| costeiro-ecobarreiras | 24 | ecobarreiras/rios/esgoto E01–E24 |

## Rótulos honestos

- `confiabilidade`: A_AUDITAR em 389 linhas; FATO_OBSERVADO 66, HIPOTESE 37,
  A_DEFINIR 6 (herdados da base A1–A9, não reavaliados na fusão).
- `blq04_ok`: SIM 94, NAO 142 (avaliados na A1–A9), NAO_VERIFICADO 262 (todas as
  linhas novas — matriz/etapa/unidade/condição presentes no esquema, conferência
  linha a linha pendente).
- `pode_aprovar`: NAO em todas as linhas novas. Nenhuma linha deste dataset aprova
  kg de lote sozinha.
- `duplicata_de`: 12 linhas do bloco 08 marcadas como mesma fonte das buscas de
  hoje (B004 = L9 etanol, G003 = L2 IndexBox, D003 = Pin 2023). Marcadas, não
  apagadas — a duplicata é evidência do custo do arquivo enterrado.
- Nós do bloco 08 traduzidos para a numeração do roteamento (N2 bloco = lavagem,
  N5 bloco = formulação/N2 roteamento); nó original preservado em `observacao`.

## O que este dataset NÃO é

- Não é base auditada: 163 linhas seguem com BLQ04 incompleto.
- Não tem preço de transação: preços são pedido, índice sem método ou mínimo de leilão.
- Não fecha nenhuma lacuna: LAC02/03/04/05/06/10 e pré-N0 seguem abertas.
- Composição costeira é majoritariamente contagem, não massa (BLQ07).
- Não foi integrado ao simulador nem ao motor (decisão S18 respeitada para o bloco 08;
  a fusão é publicação de dado, não integração).

## Arquivos

- `dataset-v0.csv`: a tabela. Os scripts e relatórios citados abaixo não são publicados neste bloco.

## v0.1 — G-01 concluído em 22/12/2026

Conferência BLQ04 dos 10 candidatos (33 linhas) contra o registro-fonte:
32 SIM, 1 NAO (N6-13), nenhum candidato segue NAO_VERIFICADO. Dataset
v0.1: BLQ04 SIM 126, NAO 143, NAO_VERIFICADO 229; A_AUDITAR segue 389
(fontes originais não reabertas). Origem corrigida onde a fusão tinha
aplanado: D001 MODELO, G003/N6-13 INDICE. Dois NAO_USAR: B004.1
(condição etanol 23% vs 31% contestada na fonte) e N6-13 (fontes
divergentes agregadas). Detalhe em `RELATORIO_G01_blq04-candidatos_2026-12-22.md`;
trilha em `vereditos-g01.csv` + `aplicar_g01.py` (overlay sobre o v0,
que continua reproduzível pelo `fundir.py`). Restam 229 linhas
NAO_VERIFICADO e os 5 conflitos conhecidos (item 02).

## v0.2 — item 02 concluído em 22/12/2026

Os 5 conflitos conhecidos verificados nos dois lados: nenhum é
contradição numérica direta — 4 são objetos/denominadores/grades
diferentes (dose de compatibilizante, EVOH, preços UE BIR×OPIS, deck
acabado) e 1 é coincidência de valor entre leilões distintos
(Luisburgo adjudicado × Lagoa Grande mínimo). Coluna `conflito` com
identificador e restrição em 19 linhas no total. Dataset v0.2:
BLQ04 SIM 139, NAO 143, NAO_VERIFICADO 216; A_AUDITAR 389. Detalhe em
`RELATORIO_G02_conflitos_2026-12-22.md`; trilha em `vereditos-g02.csv`
+ `aplicar_g02.py`.

## v0.3 — item 03, normalização BLQ05 (22/12/2026)

O verificador do método (`60_metodo/checar_evidencia.py`) reprovou o
v0.2: placeholders de ausência (`—`, `NAO_ENCONTRADO` em campo de
valor, `sem link`) em 40 linhas. Normalizados para vazio via
`aplicar_g03.py`; linhas de lacuna com confiabilidade A_DEFINIR e
uso LACUNA. A_AUDITAR 382; BLQ04 inalterado. Nenhum valor real foi
alterado.

## v0.4 — item G-08, BLQ04 L1–L9 e costeiro (22/12/2026)
Overlay `aplicar_g08.py` sobre a v0.3, trilha em `vereditos-g08.csv`,
relatório em `RELATORIO_G08_blq04-l1l9-costeiro_2026-12-22.md`.
buscas-L1-L9: 45 linhas BLQ04 SIM. Costeiro: 38 linhas BLQ04 NAO com motivo,
uso REFERENCIA_PARCIAL. Estado: SIM 184, NAO 181, NAO_VERIFICADO 133
(bloco08 114 + bloco08-N6 19).

## v0.5 — item G-09, BLQ04 bloco08 e bloco08-N6 (22/12/2026)
Overlay `aplicar_g09.py` sobre a v0.4, trilha em `vereditos-g09.csv`,
relatório em `RELATORIO_G09_blq04-bloco08-n6_2026-12-22.md`.
bloco08: 114 SIM REFERENCIA_PARCIAL. bloco08-N6: 19 NAO com motivo.
Estado: SIM 298, NAO 200, NAO_VERIFICADO 0 — fila BLQ04 zerada.

## v0.6 — item G-10, fonte_url (22/12/2026)
Overlay `aplicar_g10.py`: 10 links explícitos preenchidos (5 DOI,
5 URL em observação), 67 marcados NÃO ENCONTRADO no registro.
Relatório em `RELATORIO_G10_fonte-url_2026-12-22.md`.

## v0.7 — sincronização A1–A9 (23/12/2026)
25 linhas A1–A9 atualizadas a partir da base rc20 (etapa, BLQ04, condição, fonte, matriz e unidade). Demais linhas sem mudança.
Estado: BLQ04 SIM 320, NAO 178; A_AUDITAR 382. O arquivo mantém o nome `dataset-v0.csv`.

## v0.8 — sincronização A1–A9 (26/12/2026)
21 linhas A1–A9 atualizadas a partir da base do `recipol` (lotes de 24/12). Demais linhas sem mudança.
Estado: BLQ04 SIM 335, NAO 163; A_AUDITAR 382.
