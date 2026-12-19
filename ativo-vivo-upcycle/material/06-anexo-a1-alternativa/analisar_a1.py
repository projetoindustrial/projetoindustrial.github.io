#!/usr/bin/env python3
"""Analisa a folha de coleta da bancada A1 (nivel por pressao diferencial).

Le o CSV de coleta, aplica a calibracao nivel_indicado = a + b * leitura
(obtida com a linha limpa) e devolve, por condicao e repeticao:
erro assinado maximo/medio, atraso de alarme no limiar de nivel baixo
e tempo de tendencia invertida. Gera um PNG com nivel real x indicado.

Uso:
    python3 analisar_a1.py folha-coleta-a1.csv --a 0 --b 2 --limiar-cm 25
"""

import argparse
import csv
import statistics
import sys
from collections import defaultdict


def ler_coleta(caminho):
    grupos = defaultdict(list)
    with open(caminho, newline="", encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            try:
                t = float(linha["tempo_s"])
                real = float(linha["nivel_real_cm"])
                leitura = float(linha["leitura_manometro_cm"])
            except (TypeError, ValueError, KeyError):
                continue  # linha ainda nao preenchida
            chave = (linha["condicao"].strip(), linha["repeticao"].strip())
            grupos[chave].append((t, real, leitura))
    for chave in grupos:
        grupos[chave].sort()
    return grupos


def cruzamento(serie, limiar):
    """Primeiro instante em que a serie cruza o limiar para baixo (interpola)."""
    for (t0, v0), (t1, v1) in zip(serie, serie[1:]):
        if v0 > limiar >= v1 and v0 != v1:
            return t0 + (t1 - t0) * (v0 - limiar) / (v0 - v1)
    return None


def analisar(grupos, a, b, limiar):
    resultados = {}
    for chave, pontos in sorted(grupos.items()):
        tempos = [p[0] for p in pontos]
        reais = [p[1] for p in pontos]
        indicados = [a + b * p[2] for p in pontos]
        erros = [ind - real for ind, real in zip(indicados, reais)]

        t_real = cruzamento(list(zip(tempos, reais)), limiar)
        t_ind = cruzamento(list(zip(tempos, indicados)), limiar)
        atraso = None
        if t_real is not None and t_ind is not None:
            atraso = t_ind - t_real
        elif t_real is not None:
            atraso = "nao alarmou"

        invertido = 0.0
        for i in range(1, len(pontos)):
            d_real = reais[i] - reais[i - 1]
            d_ind = indicados[i] - indicados[i - 1]
            if d_real < 0 and d_ind > 0:
                invertido += tempos[i] - tempos[i - 1]

        resultados[chave] = {
            "tempos": tempos, "reais": reais, "indicados": indicados,
            "erro_max": max(erros, key=abs),
            "erro_medio": statistics.mean(erros),
            "atraso_alarme_s": atraso,
            "tempo_invertido_s": invertido,
        }
    return resultados


def imprimir(resultados, limiar):
    print(f"Limiar de nivel baixo: {limiar} cm\n")
    print(f"{'condicao':<28} {'rep':<4} {'erro_max_cm':>11} {'erro_medio_cm':>13} "
          f"{'atraso_alarme_s':>15} {'invertido_s':>11}")
    for (condicao, rep), r in resultados.items():
        valor = r["atraso_alarme_s"]
        atraso = ("sem cruzamento" if valor is None
                  else valor if isinstance(valor, str)
                  else f"{valor:.1f}")
        print(f"{condicao:<28} {rep:<4} {r['erro_max']:>11.2f} "
              f"{r['erro_medio']:>13.2f} {atraso:>15} "
              f"{r['tempo_invertido_s']:>11.1f}")


def graficar(resultados, caminho_png):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nmatplotlib nao disponivel: grafico nao gerado.", file=sys.stderr)
        return
    condicoes = sorted({c for c, _ in resultados})
    fig, eixos = plt.subplots(len(condicoes), 1, squeeze=False,
                              figsize=(8, 3 * len(condicoes)))
    for eixo, condicao in zip(eixos[:, 0], condicoes):
        for (c, rep), r in sorted(resultados.items()):
            if c != condicao:
                continue
            eixo.plot(r["tempos"], r["reais"], marker="o",
                      label=f"real (rep {rep})")
            eixo.plot(r["tempos"], r["indicados"], marker="s", linestyle="--",
                      label=f"indicado (rep {rep})")
        eixo.set_title(condicao)
        eixo.set_xlabel("tempo (s)")
        eixo.set_ylabel("nivel (cm)")
        eixo.legend()
        eixo.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(caminho_png, dpi=150)
    print(f"\nGrafico salvo em {caminho_png}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="folha de coleta preenchida")
    parser.add_argument("--a", type=float, required=True,
                        help="intercepto da calibracao (linha limpa)")
    parser.add_argument("--b", type=float, required=True,
                        help="inclinacao da calibracao (linha limpa)")
    parser.add_argument("--limiar-cm", type=float, required=True,
                        help="limiar de nivel baixo para o atraso de alarme")
    parser.add_argument("--grafico", default="a1-real-x-indicado.png")
    args = parser.parse_args()

    grupos = ler_coleta(args.csv)
    if not grupos:
        sys.exit("Nenhuma linha preenchida encontrada no CSV.")
    resultados = analisar(grupos, args.a, args.b, args.limiar_cm)
    imprimir(resultados, args.limiar_cm)
    graficar(resultados, args.grafico)


if __name__ == "__main__":
    main()
