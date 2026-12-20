# Auditoria — Ativo Vivo Upcycle (v2, 2026-12-20)

Atualiza a v1 (mantida nesta pasta como histórico; redundante no inventário).

## Correções à v1
- A página já exibia o selo "SIMULAÇÃO DO CONCEITO" e uma nota de que os valores são simulados. O achado "falta aviso de simulação" estava errado; o que faltava era citar a fonte dos fatores de frequência, agora incluída.

## Estado dos achados
| Id | Achado | Estado |
|---|---|---|
| C1 | Três geometrias diferentes do 6305 | Corrigido: fonte única `03-documentacao-tecnica/geometria-6305.json`, memorial v2, montagem e página alinhados à variante NTN-SNR (7 esferas, fatores publicados). Variante NSK (8 esferas) registrada como alternativa; Dp 43,5 mm é estimativa. |
| C1b | BSF do memorial v1 incorreto | Corrigido; nomenclatura esclarecida (giro da esfera x passagem de defeito de esfera, que é 2x). |
| C2 | Amostragem de 1 kHz insuficiente para pista incipiente | Memorial v2 registra o limite; falta validar taxa e banda reais do sensor no datasheet. |
| I1 | Poder estatístico do MVP 0.2 | Aberto. |
| I2 | Fontes ausentes na pasta 08 | Parcial: memorial v2 com referências; demais arquivos abertos. |
| I3 | Duto 700 mm x 582 mm | Corrigido na montagem (texto e lista de materiais). |
| I4 | Página sem ligação com o material | Corrigido: link para a pasta `material/` no repositório. |
| Menores | meta description, prefers-reduced-motion | Corrigidos. `h1`/`main`: a página é um widget com `h2`; decisão pendente. |

## Ainda aberto
- Confirmar fabricante, sufixo e geometria do rolamento real comprado (ficha de medição).
- Plano estatístico do MVP 0.2.
- Fontes nos demais arquivos da pasta 08.
- Verificar `sitemap.xml`, `llms.txt`, `catalog.json` e `mapa-dos-sites.html` do site.
- Revogar o token do GitHub exposto no chat.
