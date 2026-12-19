# Ativo Vivo Upcycle — desenho cotado Rev. A

**Data:** 2026-12-19  
**Formato:** A3 paisagem, 5 folhas  
**Unidade:** milímetros  
**Projeção:** 1º diedro  
**Status:** desenho de referência para fabricação assistida. **Não liberar corte/usinagem sem medir as peças reais.**

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `ativo-vivo-upcycle-desenho-cotado-A3.pdf` | PDF único com as 5 folhas para imprimir/visualizar. |
| `01-conjunto-vista-superior.svg` | Base 1.150 × 650, coordenadas X/Y, motor, correia, eixo, apoios, cartucho, alavanca e duto. |
| `02-conjunto-vistas-frontal-lateral.svg` | Alturas Z, placa em Z=180, centro do eixo em Z=285, duto Z=425–575, envelope total Z=680 e vista lateral esquemática. |
| `03-eixo-polias-apoios.svg` | Eixo de 700 mm, posições longitudinais, polia Ø160, disco Ø120, UCP205 e pedestais. |
| `04-cartucho-alavanca.svg` | Corte do cartucho 6305, bucha, carcaça 96 × 96 × 44 e alavanca 3:1. |
| `05-base-duto-guardas-corte.svg` | Base, travessas, duto, guardas e lista de corte inicial. |
| `06-memorial-de-cotas-tolerancias-e-medicoes.md` | Tabela de cotas, ajustes, inconsistências corrigidas e medições obrigatórias antes de fabricar. |
| `pdf-folhas/` | PDF individual de cada folha SVG. |
| `MANIFESTO-SHA256.txt` | Hashes dos arquivos do pacote, exceto o próprio manifesto. |

## Leitura rápida

- Origem: canto frontal esquerdo da base.
- X cresce para a direita, Y para trás e Z para cima.
- Centro do motor: Y=150, Z=285.
- Centro do eixo principal: Y=390, Z=285.
- Polia do motor Ø60 e polia conduzida Ø160, centros separados por 240 mm em Y.
- Apoios UCP205 em X=560 e X=800; vão de 240 mm.
- Rolamento de teste 6305 em X=960; balanço de 160 mm após o segundo apoio.
- Eixo total de 700 mm, de X=310 a X=1.010; munhão final Ø20 × 75 mm.
- Duto de X=220 a X=1.080, Y=445–595, Z=425–575.
- Alavanca: mola/célula em X=800, carga em X=960, pivô em X=1.040; relação geométrica 240/80 = 3,0.

## Correção registrada nesta revisão

O memorial mecânico anterior falava em comprimento útil aproximado de 700 mm para o duto transparente, mas as coordenadas X=220–1.080 com ventoinha de 38 mm, plenum de 180 mm e colmeia de 60 mm deixam **582 mm** de trecho transparente. O desenho cotado usa 582 mm para não esconder a inconsistência. Se 700 mm de trecho transparente for requisito, a base ou a implantação do duto precisa mudar.

## Antes de fabricar

Medir e registrar:

1. motor real: corpo, eixo, pés, conector, tacômetro e sentido de rotação;
2. UCP205 real: base, largura, furos, altura de centro e inserto;
3. 6305 real: fabricante, folga interna, largura e geometria;
4. ventoinha Antminer: dimensões, corrente, pinagem e lógica PWM;
5. espaço e regras de segurança do laboratório;
6. material e processo disponíveis para eixo, buchas e carcaças.

Guardas, intertravamento e E-stop devem passar pela análise de risco do SENAI/laboratório antes da operação.
