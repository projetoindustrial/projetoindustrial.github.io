# Auditoria — Ativo Vivo Upcycle (v4, 2026-12-20)

Estado final do conceito v1.0. A v1, a v2 e a v3 ficam nesta pasta como histórico (redundantes).

## Verificações automáticas desta data
- Manifesto SHA-256 da pasta `material/`: 65 arquivos conferem. Havia uma linha `./motor` sem arquivo correspondente (resto do ambiente de trabalho); o manifesto foi regenerado a partir do estado real do repositório.
- Nenhuma string de token nos arquivos da pasta (70 arquivos).
- Todos os JSON são válidos.
- Fatores do rolamento na página x `geometria-6305.json`: idênticos nas três variantes (SNR 6305ZZ, SNR 6305N, NSK).
- Referências a arquivos entre documentos: 7 citações sem arquivo na pasta; são `data/families.json`, `catalog.json` e `mapa-dos-sites.html` (arquivos da raiz do site, citados como contexto, fora do escopo) e dois fragmentos `_2.json` e `_3.json` (nomes abreviados de resultados da S2).

## Fechado
Geometria única do 6305 e fontes dos fatores (S1); fontes da pasta 08 e registro de atribuições; sensibilidade e matriz de confusão sintéticas com IC (S2, S3); página com variantes, painel de detecção e acessibilidade (S4); comparação de sensores por folha de dados (S5); roteiro e pacote (S6).

## Aberto
- Teste da página em navegador real e com leitor de tela (só foi testada em DOM simulado).
- Texto das normas não consultado; descrição do que cada repositório faz não reconferida.
- Parte dos datasheets do MPU-6050 e do ADXL345 só em cópias de terceiros; ruído do MPU-6050, preço e disponibilidade dos sensores não verificados.
- Taxa do acelerômetro do celular não verificada.
- Parâmetros da simulação sem fonte (ressonância, amortecimento, ruído, escala de severidade); taxas acima de 10 kHz não testadas.
- Site mantido separado da home e dos pontos de verificação do ecossistema, por decisão do autor.
