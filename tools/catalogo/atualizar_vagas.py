# -*- coding: utf-8 -*-
# atualizar_vagas.py [dados-vagas.json] [catalog.json]: copia para o catálogo os números do Painel de Vagas publicado.
# Só mexe no bloco "vagas" e no dataset ds-vagas-*. Sem mudança nos dados, não altera o arquivo. Biblioteca padrão.
import sys, re, json, urllib.request

FONTE = "https://raw.githubusercontent.com/projetoindustrial/vagas/main/dados-vagas.json"

def atualizar(s, d):
    v = d["vag"]; n = len(v)
    if n < 500 or len(d["emp"]) < 100: raise SystemExit("ERRO: dados do painel pequenos demais (%d vagas); catálogo mantido" % n)
    ult = max(str(x[6]) for x in v if x[6]); iso = "%s-%s-%s" % (ult[:4], ult[4:6], ult[6:8])
    fora = sum(x[4] == 0 for x in v); br = sum(x[4] == 2 for x in v)   # 2 Brasil, 1 local não informado, 0 fora
    a = s.index('"id": "vagas"'); b = s.index('"ds-vagas-', a); bloco = s[a:b]
    for k, val in [("total", n), ("vagas", n), ("empresas_monitoradas", len(d["emp"])), ("empresas_com_vaga", len({x[1] for x in v})),
                   ("vagas_brasil", br), ("vagas_fora_do_brasil", fora)]:
        bloco, c = re.subn(r'"%s": \d+' % k, '"%s": %d' % (k, val), bloco)
        if c != 1: raise SystemExit("ERRO: campo %s não encontrado no bloco de vagas" % k)
    bloco = re.sub(r'"last_verified": "[\d-]+"', '"last_verified": "%s"' % iso, bloco)
    s = s[:a] + bloco + s[b:]
    c = s.index('"id": "ds-vagas-'); e = s.index("}", c)
    ds = re.sub(r'"retrieved_at": "[\d-]+"', '"retrieved_at": "%s"' % iso, s[c:e])
    ds = re.sub(r'"methodology": "[^"]*"', '"methodology": "Leitura de páginas oficiais das empresas; vagas com publicação até %s/%s/%s."' % (ult[6:8], ult[4:6], ult[:4]), ds)
    return s[:c] + ds + s[e:]

if __name__ == "__main__":
    origem = sys.argv[1] if len(sys.argv) > 1 else FONTE
    alvo = sys.argv[2] if len(sys.argv) > 2 else "catalog.json"
    if origem.startswith("https://"): d = json.load(urllib.request.urlopen(origem, timeout=60))
    else: d = json.load(open(origem, encoding="utf-8"))
    antes = open(alvo, encoding="utf-8", newline="").read(); depois = atualizar(antes, d); json.loads(depois)
    if depois != antes: open(alvo, "w", encoding="utf-8", newline="").write(depois)
    print("::notice title=Catálogo de vagas::%d vagas, %d empresas; %s" % (len(d["vag"]), len(d["emp"]), "atualizado" if depois != antes else "sem mudança"))
