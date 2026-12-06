# Auditoria dos catálogos umi, fontes-industriais e manutencao (06/12/2026)

Base: `umi/data.json` (569 itens), `fontes-industriais/data.json` (446) e `manutencao/data.json` (157 fontes). Detalhe linha a linha em `auditoria_catalogos_20261206.csv`.

## O que foi encontrado
- **Duplicatas dentro do mesmo catálogo.** No UMI, 4 itens aparecem duas vezes com a mesma URL: COD (UMI-103 e UMI-251), Materials Project (UMI-237 e UMI-259), OQMD (UMI-238 e UMI-281) e XJTU-SY Bearing (UMI-520 e UMI-536). Na manutencao, o MaintIE tem dois ids (`src_maintie` e `src_maintie_uwa`). Outras URLs repetidas são páginas-mãe de itens diferentes (NASA, SISO Viewer/UFRGS, Zenodo) e não são duplicatas.
- **Itens para conferir à mão.** UMI-434 (GROMS) usa a URL do GAMS, o que parece erro de cadastro; UMI-343 e UMI-344 (refinery-planning-benchmark) podem ser o mesmo repositório; UMI-194 (PyJutulDarcy) e UMI-359 (JutulDarcy.jl) apontam para o mesmo repositório mas são nomes distintos.
- **URLs.** UMI: 15 itens sem URL e 7 em `http`; fontes-industriais: 3 em `http`.
- **Sobreposição entre catálogos.** 202 URLs aparecem em mais de um catálogo. Em 53 pares a licença está indefinida de um lado e definida do outro (propagação possível); em 113 pares os textos de licença diferem, na maioria só na forma de escrever (ex.: "CC BY" e "Creative Commons Attribution 4.0"), e precisam de conferência antes de qualquer sincronização.

## O que não foi alterado, e por quê
Os `data.json` não foram editados. Os ids do UMI (UMI-001 a UMI-569) são usados pela planilha de origem (v20) e por outros materiais, e remover um item muda a contagem pública (569) e quebra essas referências. A deduplicação precisa ser feita na planilha de origem e regenerar os três `data.json`; este arquivo lista o que unir.
