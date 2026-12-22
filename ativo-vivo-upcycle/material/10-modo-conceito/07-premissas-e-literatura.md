# Premissas da simulação x literatura consultada (2026-12-21)

Fonte: relatório externo de verificação (`../09-auditoria/verificacao-externa_2026-12-21_v1.md`, Parte B10). Os links foram consultados pela LLM com navegação e **não foram reabertos por mim**; a terceira coluna diz o que a literatura sugere, não o que está provado para este projeto. Lista de URLs em `../../FONTES-E-ATRIBUICOES.md`, seção 6c.

| Premissa do modelo | O que a literatura consultada indica | Implicação para as conclusões |
|---|---|---|
| Ressonância de 1 a 6 kHz (3 kHz no caso base) | A SKF usa bandas de envelope de 500 Hz a 10 kHz (ENV1 a ENV3) e a ENV4 vai de 5 a 40 kHz; exemplos citam bandas de 9 a 33 kHz; a SKF recomenda filtro passa-banda em torno da ressonância do acelerômetro | O modelo cobre só a faixa baixa. Ressonâncias de 9 a 33 kHz não foram simuladas e exigiriam taxas muito maiores |
| Amortecimento de 0,5 a 2 ms | Um ajuste experimental (artigo PMC9460066) encontrou constantes de tempo de 0,77 a 2,71 ms | A faixa simulada cobre o intervalo reportado; é uma única fonte |
| Taxas de amostragem | Conjuntos públicos usam 12 a 64 kHz (CWRU 12 e 48 kHz; Paderborn 64 kHz; XJTU-SY 25,6 kHz; IMS 20 kHz); a MFPT usa 97.656 e 48.828 Hz | As taxas de 1, 5 e 10 kHz são bem abaixo da prática desses conjuntos |
| Ruído branco gaussiano | Os conjuntos reais têm ruído e interferências coloridas; não verificado em detalhe | O desempenho real tende a ser pior que o simulado |
| Envelope como método de detecção | Método clássico, usado nos exemplos consultados | Mantido |

## Leitura para o projeto
- A conclusão "o envelope com taxa de 10 kHz detecta bem" vale para ressonâncias de até cerca de 3 a 4 kHz. Para ressonâncias de 9 a 33 kHz, que a literatura consultada cita, o sensor e a taxa recomendados (IIS3DWB, banda de 6 kHz) podem não bastar.
- A banda ENV4 (5 a 40 kHz) exigiria amostragem acima de 80 kHz (cálculo próprio, Nyquist); nenhum sensor da tabela de `05-instrumentacao-conceitual.md` cobre isso.
- Os números das simulações continuam sendo do modelo; a literatura só situa as premissas.

## Atualização S7
As ressonâncias de 9, 15 e 33 kHz foram simuladas em `08-simulacao-alta-ressonancia.md`: uma cadeia de 6,3 kHz detecta mal acima de 9 kHz. As leituras acima sobre ressonâncias não simuladas ficam superadas por esse resultado.
