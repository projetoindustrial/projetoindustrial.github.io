# Sprints — Ativo Vivo Upcycle, modo conceito (2026-12-20)

Escopo: projeto somente conceito, sem hardware. Cada sprint termina com entrega verificável e atualiza HANDOFF e manifesto. Regras que valem em todas: toda afirmação com fonte; premissa sem fonte é rotulada como premissa; simulação não é dado real.

## Status
S0 a S6 concluídas (S1: pasta 08 com fontes; S2: `03-simulacao-sensibilidade.md`; S3: `04-simulacao-confusao.md`; S4: página com seletor de variante, painel de detecção e acessibilidade; S5: `05-instrumentacao-conceitual.md`). S6: `06-roteiro-apresentacao.md`, `09-auditoria/auditoria_2026-12-20_v4.md` e pacote zip. Conceito v1.0 fechado. S7 (2026-12-22): `08-simulacao-alta-ressonancia.md`.

## S0 — Fechamento da base
- Mesclar o PR #32 (modo conceito e simulação v1).
- Acesso ao repositório pela API com o token atual, mantido só em variável de ambiente e nunca gravado em arquivo.
- Decidir o destino das branches já mescladas (apagar só com autorização).
- Aceite: `main` com `10-modo-conceito/`; manifesto conferindo.

## S1 — Fontes e consistência documental
- Fontes na pasta `08-melhorias-completas/` (hoje quase sem citações): protocolo, riscos, instrumentação, firmware, interfaces.
- Atualizar `00-LEIA_ME.md` e o índice da pasta 08 para o modo conceito (o que é premissa, o que está adiado).
- Varredura de contradições restantes entre documentos (valores, cotas, nomenclatura BSF/giro da esfera).
- Aceite: nenhum valor ou norma sem fonte na pasta 08; lista de contradições zerada; auditoria v3 curta.

## S2 — Robustez da simulação
- Análise de sensibilidade: ressonância (1 a 6 kHz), amortecimento, rotação (600 a 1.800 rpm), escorregamento.
- Mais tipos de defeito: pista interna e esfera, com os fatores do `geometria-6305.json`; variante NSK como comparação.
- Intervalos de confiança (mais ensaios ou bootstrap) nos números de detecção.
- Aceite: tabelas v2 com IC; texto dizendo em quais faixas a conclusão da v1 se mantém ou muda.

## S3 — Plano estatístico em simulação
- Substitui o "MVP 0.2" com repetições escassas por um protocolo sintético: número de ensaios, critério de aceite e matriz de confusão para H, pista externa, pista interna e desalinhamento.
- Ajustar `03-protocolo-experimental-mvp.md` para registrar que o protocolo físico fica adiado.
- Aceite: matriz de confusão sintética com falso alarme e detecção por classe, com premissas listadas.

## S4 — Widget e página
- Mostrar na página o cenário de detecção (taxa de amostragem x método x severidade) com os resultados da S2, rotulados como sintéticos.
- Seletor de variante do rolamento (SNR 7 esferas / NSK 8 esferas) lendo os mesmos valores de `geometria-6305.json`.
- Acessibilidade: landmarks (`main`), foco por teclado, contraste conferido.
- Aceite: página autocontida, sem dependência externa, com fonte citada para cada fator exibido.

## S5 — Instrumentação conceitual
- Requisitos de sensor (banda, taxa, ruído) comparados por datasheet para MPU6050, ADXL345 e celular, sem compra.
- Revisão de `06-instrumentacao-esp32-vs-phyphox.md` com essas fontes e com o resultado da simulação (quando a taxa maior compensa).
- Aceite: tabela de sensores com valor, unidade e link da folha de dados; recomendação rotulada como conceitual.

## S6 — Fechamento v1.0 do conceito
- Roteiro de apresentação e defesa do núcleo (rolamentos + manutenção).
- Pacote único `ativo-vivo-upcycle-conceito_AAAA-MM-DD_v1.zip` com manifesto SHA-256 e um documento de controle.
- Auditoria v3 (relatório enxuto, estado atual).
- Aceite: zip datado e versionado; todos os achados da auditoria fechados ou registrados como premissa.

## Ordem e dependências
S0 -> S1 -> S2 -> S3 e S4 (S4 depende dos números da S2) -> S5 -> S6.
