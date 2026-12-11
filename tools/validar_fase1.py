#!/usr/bin/env python3
"""Valida families.json e metricas.json (Fase 1 do plano da home). Somente biblioteca padrão.

Uso:
  python3 tools/validar_fase1.py data [--nav shell/nav.json] [--home index.html] [--site .]
Saída: 0 = tudo ok; 1 = há erros. Com --home, também verifica o limite de menções por ferramenta
(regra da Fase 2; na home atual ela ainda falha, e isso é esperado).
"""
import json, re, sys, argparse, pathlib

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dados")
    ap.add_argument("--nav")
    ap.add_argument("--home")
    ap.add_argument("--site", help="raiz do site: valida links internos e âncoras das páginas geradas")
    ap.add_argument("--max-mencoes", type=int, default=2)
    a = ap.parse_args()
    d = pathlib.Path(a.dados)
    fam = json.loads((d / "families.json").read_text(encoding="utf-8"))
    met = json.loads((d / "metricas.json").read_text(encoding="utf-8"))
    erros, avisos = [], []

    fam_ids = {f["id"] for f in fam["familias"]}
    tar_ids = {t["id"] for t in fam["tarefas"]}
    ids = [i["id"] for i in fam["itens"]]
    if len(ids) != len(set(ids)):
        erros.append("ids de itens duplicados")
    urls = [i["url"] for i in fam["itens"]]
    if len(urls) != len(set(urls)):
        erros.append("urls duplicadas")
    for i in fam["itens"]:
        if "{m:" in (i.get("texto_qf") or "") or "{m:" in (i.get("descricao_repo") or ""):
            pass
        if i["familia"] not in fam_ids:
            erros.append(f"{i['id']}: família inexistente '{i['familia']}'")
        for t in i["tarefas"]:
            if t not in tar_ids:
                erros.append(f"{i['id']}: tarefa inexistente '{t}'")
        if i["tipo"] == "ferramenta" and not i.get("descricao_repo"):
            erros.append(f"{i['id']}: ferramenta sem descricao_repo")
    for f in fam["familias"]:
        if not any(i["familia"] == f["id"] and i["tipo"] == "ferramenta" for i in fam["itens"]):
            erros.append(f"família vazia: {f['id']}")
    for t in fam["tarefas"]:
        if not any(t["id"] in i["tarefas"] for i in fam["itens"]):
            erros.append(f"tarefa sem item: {t['id']}")
    n_ferr = sum(1 for i in fam["itens"] if i["tipo"] == "ferramenta")
    if n_ferr < 1:
        erros.append("families.json sem nenhuma ferramenta")

    mid = {m["id"]: m for m in met["metricas"]}
    if len(mid) != len(met["metricas"]):
        erros.append("ids de métricas duplicados")
    for m in met["metricas"]:
        for c in ("escopo", "data", "fonte"):
            if not m.get(c):
                erros.append(f"métrica {m['id']}: falta {c}")
        if m.get("soma_de"):
            try:
                s = sum(mid[x]["valor"] for x in m["soma_de"])
                if s != m["valor"]:
                    erros.append(f"métrica {m['id']}: soma das partes = {s}, valor = {m['valor']}")
            except KeyError as e:
                erros.append(f"métrica {m['id']}: parte inexistente {e}")
        if m.get("composicao") and sum(m["composicao"].values()) != m["valor"]:
            erros.append(f"métrica {m['id']}: composição soma {sum(m['composicao'].values())}, valor {m['valor']}")
        if "home" not in m["exibir_em"] and not m.get("motivo_nao_exibir") and m["id"] in ("cursos_d1_v19c",):
            erros.append(f"métrica {m['id']}: oculta sem motivo_nao_exibir")

    if a.nav:
        nav = json.loads(pathlib.Path(a.nav).read_text(encoding="utf-8"))
        nav_ids = {x["id"] for x in nav["items"]} | {x["id"] for g in nav.get("groups", []) for x in g["items"]}
        faltam = [i["id"] for i in fam["itens"] if i["id"] not in nav_ids]
        if faltam:
            erros.append("itens fora do shell/nav.json: " + ", ".join(faltam))

    if a.home:
        h = pathlib.Path(a.home).read_text(encoding="utf-8")
        h = re.sub(r'<nav class="sidebar-nav".*?</nav>', "", h, flags=re.S)  # menu é compartilhado, não conta
        for i in fam["itens"]:
            n = len(re.findall(r'href="' + re.escape(i["url"]) + '"', h))
            if n > a.max_mencoes:
                erros.append(f"home: {i['id']} aparece {n}x (máx {a.max_mencoes}, sem contar o menu)")

    if a.home:
        # números ocultos na home não podem aparecer no texto dela (fora da lista de atualizações recentes)
        corpo = re.sub(r"<[^>]+>", " ", re.sub(r'<section class="atualizacoes">.*?</section>', "", h, flags=re.S))
        for m in met["metricas"]:
            if "home" not in m["exibir_em"]:
                v = f"{m['valor']:,}".replace(",", ".")
                if re.search(r"(?<![\d.])" + re.escape(v) + r"(?![\d.])", corpo):
                    erros.append(f"home: número oculto aparece no texto: {v} ({m['id']})")
        # números exibidos na home que não vêm de metricas.json
        ok = {f"{m['valor']:,}".replace(",", ".") for m in met["metricas"] if "home" in m["exibir_em"]}
        for n in set(re.findall(r"(?<![\d.])\d{1,3}(?:\.\d{3})+(?![\d.])", corpo)):
            if n not in ok:
                erros.append(f"home: número com milhar fora de metricas.json: {n}")

    if a.site:
        site = pathlib.Path(a.site)
        tool_ids = {i["id"] for i in fam["itens"] if i["tipo"] == "ferramenta"}
        ids_cache = {}
        def ids_de(path):
            if path not in ids_cache:
                ids_cache[path] = set(re.findall(r'\bid="([^"]+)"', path.read_text(encoding="utf-8")))
            return ids_cache[path]
        paginas = ([site / "index.html", site / "qual-ferramenta.html"] + sorted((site / "familias").glob("*/index.html"))
                   + [site / x for x in fam["menu"].get("paginas_com_menu", [])])
        total = 0
        for pg in paginas:
            if not pg.exists():
                erros.append(f"página gerada ausente: {pg.relative_to(site)}")
                continue
            for href in re.findall(r'href="([^"]+)"', pg.read_text(encoding="utf-8")):
                if re.match(r"(https?:|mailto:|data:|//)", href):
                    continue
                total += 1
                alvo, _, ancora = href.partition("#")
                alvo = alvo.split("?")[0]
                destino = pg if alvo == "" else (pg.parent / alvo)
                if alvo.endswith("/") or (destino.exists() and destino.is_dir()):
                    destino = destino / "index.html"
                if alvo and not destino.exists():
                    raiz = (pg.parent / alvo).resolve().relative_to(site.resolve()).parts[0] if alvo else ""
                    if raiz not in tool_ids:
                        erros.append(f"{pg.relative_to(site)}: link quebrado {href}")
                    continue
                if ancora and destino.exists() and ancora not in ids_de(destino):
                    erros.append(f"{pg.relative_to(site)}: âncora inexistente {href}")
        print(f"links internos verificados: {total}")
        # shell: alias e versão 1 idênticos
        for nome in ("nav.json", "pi-shell.js", "pi-shell.css"):
            a1, a2 = site / "shell" / nome, site / "shell" / "v1" / nome
            if nome == "nav.json" or a1.exists():
                if not a2.exists() or a1.read_bytes() != a2.read_bytes():
                    erros.append(f"shell/v1/{nome} difere de shell/{nome}")

    # sitemap: toda ferramenta com pasta própria precisa estar no índice sitemap.xml (backlog #229).
    # Só confere o índice local; o sitemap.xml de cada site mora no repositório dele.
    if a.site and (pathlib.Path(a.site) / "sitemap.xml").exists():
        indice = (pathlib.Path(a.site) / "sitemap.xml").read_text(encoding="utf-8")
        listados = set(re.findall(r"<loc>https://projetoindustrial\.github\.io/([^/<]+)/sitemap\.xml</loc>", indice))
        for i in fam["itens"]:
            u = i["url"]
            if i["tipo"] != "ferramenta" or u.startswith("http") or not u.endswith("/") or "/" in u.strip("/"):
                continue
            if u.strip("/") not in listados:
                erros.append(f"{i['id']}: sitemap.xml não lista {u}sitemap.xml (toda ferramenta com pasta própria entra no índice)")

    for x in avisos:
        print("AVISO:", x)
    for x in erros:
        print("ERRO:", x)
    print(f"{n_ferr} ferramentas, {len(fam['itens']) - n_ferr} conteúdos, {len(fam['familias'])} famílias, "
          f"{len(fam['tarefas'])} tarefas, {len(met['metricas'])} métricas — {len(erros)} erro(s)")
    return 1 if erros else 0

if __name__ == "__main__":
    sys.exit(main())
