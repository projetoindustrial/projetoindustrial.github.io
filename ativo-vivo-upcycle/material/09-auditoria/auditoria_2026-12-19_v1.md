# Auditoria — Ativo Vivo Upcycle (v1, 2026-12-19)

Escopo: página publicada (`ativo-vivo-upcycle/index.html`) e pacote `material/` (47 arquivos, PR #29, commit e301b03).
Método: recálculo em Python, comparação entre documentos, verificação de SHA-256, leitura do HTML. Nada foi testado em hardware nem aberto em navegador (rede do ambiente bloqueada).

## 1. Achados críticos

### C1 — Três conjuntos diferentes de frequências do rolamento
| Origem | n | Dp (mm) | d (mm) | BPFO× | BPFI× | BSF× | FTF× |
|---|---|---|---|---|---|---|---|
| `03-documentacao-tecnica/01-montagem-mecanica.md` | 7 | 43,5 | 11,5 | 2,575 | 4,425 | 1,759 | 0,368 |
| `08-melhorias-completas/04-memorial-frequencias-6305.md` | 8 | 38,5 | 10,319 | 2,928 | 5,072 | **1,784 (errado; correto 1,731)** | 0,366 |
| Página publicada (widget) | 9 | 39 | 7,94 | 3,584 | 5,416 | 2,354 | 0,398 |

- Montagem: coerente entre si (BPFO + BPFI = n; Dp ≈ (25+62)/2, ou seja, geometria de 6305).
- Memorial: Dp 38,5 mm é a geometria de um 6205 ((25+52)/2), não de um 6305; além disso o BSF tem erro aritmético, e a tabela de ensaio herda o erro (17,8 Hz a 600 rpm; o correto para esses dados é 17,3 Hz).
- Página: usa geometria tipo 6205 (n=9, 39/7,94). A 1.200 rpm mostra BPFO ≈ 71,7 Hz; a montagem prevê 51,5 Hz.
- Consequência: a pergunta central do projeto depende de "verdade independente" (frequências do 6305 real), e hoje o material se contradiz.
- Limite desta auditoria: não verifiquei o número de esferas do 6305 em datasheet. Varia por fabricante; só o rolamento real ou o catálogo do fabricante decide.

### C2 — Premissa de amostragem insuficiente para diagnóstico de pista
- O memorial recomenda amostragem ≥ 1 kHz (Nyquist 500 Hz). Defeitos de pista excitam ressonâncias de banda mais alta, e a análise de envelope costuma exigir taxas de alguns kHz.
- Confirmar nos datasheets a taxa e a banda reais do MPU6050 e do ADXL345 antes de prometer detecção precoce.

## 2. Achados importantes

- **I1 — Poder estatístico do MVP 0.2.** Três a cinco repetições por condição não sustentam "taxa de falso alarme" nem comparação entre canais. Definir o número de ensaios, o intervalo de confiança e o critério de aceite antes de coletar.
- **I2 — Regra de fontes (inviolável) não cumprida na pasta 08.** Quase sem citações: memorial (0), firmware (0), índice (0), protocolo (1). Fórmulas de rolamento, normas e valores típicos precisam de fonte.
- **I3 — Duto: 582 mm x 700 mm.** O HANDOFF e o SVG 05 corrigem para 582 mm; `01-montagem-mecanica.md` ainda cita 700 mm (linhas ~462 e ~594, lista de materiais). Conferir se são o duto e corrigir.
- **I4 — Página sem ligação com o material.** O `index.html` não aponta para `material/`; quem chega à página não encontra o desenho cotado, os riscos nem o HANDOFF.

## 3. Achados menores (página publicada)

- Sem `<meta name="description">`, sem Open Graph e sem canonical.
- Sem `<h1>`, `<main>` e `<nav>` (landmarks); só 10 atributos `aria-*`.
- Sem `prefers-reduced-motion` (há animação).
- Apenas 2 menções a "simulado" no código; a página precisa de um aviso visível de que os valores são simulados (regra do HANDOFF) e de uma seção de fontes.
- Positivo: `lang="pt-BR"`, viewport, `prefers-color-scheme`, sem dependências externas (autocontida).

## 4. O que está bem

- Manifesto SHA-256: 46 entradas, todas conferem; nenhum arquivo fora do manifesto.
- Nenhuma string parecida com token nos 47 arquivos publicados.
- Relação de polias 0,375 e a tabela de rpm do motor estão corretas (4.800 rpm no motor para 1.800 rpm no eixo; correia a ≈ 15,1 m/s).
- Separação núcleo x módulos opcionais e regras "simulação não é dado real" bem definidas.
- Dos documentos lidos, o de montagem é o mais consistente.

## 5. Possibilidades de melhoria (ordem de prioridade)

1. **Fonte única da geometria do rolamento:** um `geometria-6305.json` (n, Dp, d, ângulo, fabricante, fonte, data) usado pela página, pelo memorial e pela montagem; corrigir o BSF e a tabela do memorial.
2. Confirmar a geometria no datasheet do fabricante do rolamento comprado (ou medir) e recalcular tudo.
3. Definir o plano estatístico do MVP 0.2 (número de ensaios, IC, critérios de aceite).
4. Especificar a taxa de amostragem e a análise de envelope; validar o sensor escolhido contra o datasheet.
5. Acrescentar fontes à pasta 08 e uma seção "Referências" na página.
6. Página: aviso de simulação visível, `h1`/`main`, meta description, reduced-motion, link para `material/`.
7. Corrigir o 700 mm do duto onde for o duto e regenerar o manifesto (incluindo este relatório).
8. Não verificado: se `sitemap.xml`, `llms.txt`, `catalog.json` e `mapa-dos-sites.html` do site já listam a nova página e o `material/`.

## 6. Segurança operacional

- O token do GitHub foi colado no chat; revogar e gerar outro.
- Branch `ativo-vivo-material-2026-12-19` ainda existe (PR já mesclado).
