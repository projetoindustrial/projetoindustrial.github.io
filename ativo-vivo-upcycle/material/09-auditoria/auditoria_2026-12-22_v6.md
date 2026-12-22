# Auditoria — Ativo Vivo Upcycle (v6, 2026-12-22)

Estado atual após o teste da página em celular (`teste-celular_2026-12-22_v1.md`, feito pelo Muse em Android, retrato). As versões v1 a v5 ficam como histórico (redundantes).

## Conferido por mim antes de aplicar
- Os números do painel de detecção citados no relatório (92/14/84/99/100, 70/49/60/67/100, 98/3/96/100/100, 71/48/56/76/100 e 100/0/100/100/100) batem com os dados da simulação.
- Os quatro botões de variante, as notas e a BPFO por variante (51,5; 50,8; 51,5 e 61,0 Hz a 1.200 rpm) batem com o código.
- **Não batem com a página publicada:** os textos das notas que o relatório cita ("publicado no desenho CAD", "ranhura para anel elástico", "não dado de catálogo") não existem no código, e a tabela recolhível aparece com linhas de 1,5, 3, 6 e 12 kHz e colunas diferentes das reais (1, 2, 3, 4,5 e 6 kHz; 1 kHz bruto, 5 kHz bruto, 5 kHz envelope e 10 kHz envelope). Esses trechos do relatório não foram usados.

## Fechado
- Teste em navegador real, no celular: os controles respondem, sem quebra de layout nem rolagem horizontal.
- Cenário de palma/aplauso removido da página (botão, nó do fluxograma, espectro, texto) e do escopo; os documentos antigos têm nota de remoção.
- Slider da ventoinha dessincronizado (passo de 5, agora 1); slider de rotação ao voltar de link externo (renderiza de novo ao restaurar a página); rodapé alinhado à variante escolhida; ponte entre "severidade 5" e "forte/fraca" e diferença de métrica explicadas na tabela.

## Aberto
- "Rolamento saudável" não restaura carga e ventoinha ajustadas à mão (decisão de comportamento do autor).
- Estado e variante não vão na URL; links para premissas e literatura abrem arquivos .md no GitHub.
- Modo escuro, leitor de tela, contraste medido e demais links não foram testados no celular.
- Pendências anteriores (auditoria v5) que não dependem da página: normas, fontes vindas só do relatório externo, ressonâncias acima de 6 kHz.
