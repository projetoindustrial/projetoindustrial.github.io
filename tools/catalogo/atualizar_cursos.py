#!/usr/bin/env python3
"""Copia para o portal as contagens publicadas pelo Catálogo de cursos.

Lê dados/contagens.json e dados/cursos.jsonl do Catálogo e atualiza catalog.json,
data/metricas.json e data/families.json. Depois rode tools/build_nav.py.
"""
import collections, json, re, sys, urllib.request
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
BASE = "https://raw.githubusercontent.com/projetoindustrial/catalogo-cursos-gratuitos/main/dados/"


def baixar(nome):
    origem = sys.argv[1] if len(sys.argv) > 1 else None   # pasta local, só para teste
    if origem:
        return (Path(origem) / nome).read_text(encoding="utf-8")
    with urllib.request.urlopen(BASE + nome, timeout=60) as r:
        return r.read().decode("utf-8")


def ler(p): return open(RAIZ / p, encoding="utf-8", newline="").read()
def gravar(p, t): open(RAIZ / p, "w", encoding="utf-8", newline="").write(t)


c = json.loads(baixar("contagens.json"))
linhas = [json.loads(l) for l in baixar("cursos.jsonl").splitlines() if l.strip()]
atuais = sum(x["situacao"] == "atual" for x in linhas)
if atuais != c["ofertas_atuais"] or atuais < 1000:
    sys.exit("ERRO: contagens.json não confere com cursos.jsonl; nada foi alterado.")
hist = len(linhas) - atuais
blocos = collections.Counter(x["bloco"] for x in linhas)
br = lambda n: f"{n:,}".replace(",", ".")

s = ler("catalog.json")
a = s.index('"id": "catalogo-cursos-gratuitos"'); b = s.index('"datasets"', a); bloco = s[a:b]
for chave, valor in [("total", len(linhas)), ("historical", hist), ("atuais", atuais),
                     ("historico_pnp_2023", hist), ("trilhas", c["trilhas"])] + sorted(blocos.items()):
    bloco, n = re.subn(r'("%s": )\d+' % re.escape(chave), r"\g<1>%d" % valor, bloco, count=1)
    if n != 1:
        sys.exit(f"ERRO: campo {chave} não encontrado no catalog.json; nada foi alterado.")
gravar_catalogo = s[:a] + bloco + s[b:]

m = ler("data/metricas.json")
d, mes, ano = c["catalogo_de"].split("/")
valores = {"cursos_ofertas_atuais": atuais, "cursos_censo_pnp_2023": hist,
           "cursos_atuais_com_curso": c["cursos_com_pagina_propria"],
           "cursos_programas_referencia": c["programas_e_portais_de_referencia"],
           "cursos_registros_publicados": len(linhas)}
for mid, valor in valores.items():
    m, n = re.subn(r'("id": "%s",\s*"valor": )\d+' % mid, r"\g<1>%d" % valor, m)
    if n != 1:
        sys.exit(f"ERRO: métrica {mid} não encontrada; nada foi alterado.")
    if mid != "cursos_censo_pnp_2023":
        i = m.index('"id": "%s"' % mid); j = m.find('"id": "', i + 10); j = len(m) if j < 0 else j
        trecho = re.sub(r'("data": )"\d{4}-\d{2}-\d{2}"', r'\g<1>"%s-%s-%s"' % (ano, mes, d), m[i:j])
        trecho = re.sub(r"catálogo de \d{2}/\d{2}/\d{4}", "catálogo de " + c["catalogo_de"], trecho)
        m = m[:i] + trecho + m[j:]
m = re.sub(r"[\d.]+ cursos/módulos com curso específico, [\d.]+ programas de referência e [\d.]+ alternativas",
           f"{br(c['cursos_com_pagina_propria'])} cursos/módulos com curso específico, "
           f"{br(c['programas_e_portais_de_referencia'])} programas de referência e {br(c['alternativas_de_idioma'])} alternativas", m)

f = re.sub(r"catálogo de \d{2}/\d{2}/\d{4}", "catálogo de " + c["catalogo_de"], ler("data/families.json"))
gravar("catalog.json", gravar_catalogo); gravar("data/metricas.json", m); gravar("data/families.json", f)
print(f"cursos: {atuais} atuais, {hist} históricos, catálogo de {c['catalogo_de']}")
