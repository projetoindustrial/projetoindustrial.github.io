#!/usr/bin/env python3
"""Gera home v2, páginas de família e qual-ferramenta a partir de data/families.json e data/metricas.json.

Somente biblioteca padrão. Idempotente: o cabeçalho e o rodapé de cada página são reaproveitados do próprio
arquivo existente (tudo antes de <main ...> e depois de </main>); só o conteúdo de <main> é gerado.

Uso:  python3 tools/build_nav.py --root .          (executar na raiz do repositório da home)
Saída: index.html, qual-ferramenta.html, familias/<id>/index.html, shell/nav.json, shell/v1/*, sitemap-raiz.xml
"""
import argparse, datetime, hashlib, html, json, pathlib, re, sys

BASE_URL = "https://projetoindustrial.github.io/"
E = html.escape


def fmt(n):
    return f"{n:,}".replace(",", ".")


def load(root, name):
    return json.loads((root / "data" / name).read_text(encoding="utf-8"))


def fill(text, met):
    """Troca {m:id} pelo valor formatado da métrica; erro se a métrica não existir."""
    def r(m):
        if m.group(1) not in met:
            raise SystemExit(f"métrica inexistente no texto: {m.group(1)}")
        return fmt(met[m.group(1)]["valor"])
    return re.sub(r"\{m:([a-z0-9_]+)\}", r, text)


def split_page(src):
    i = src.find("<main")
    j = src.find("</main>")
    if i < 0 or j < 0:
        raise SystemExit("página-modelo sem <main>…</main>")
    return src[:i], src[i:src.find(">", i) + 1], src[j + len("</main>"):]


def prefix_paths(frag, depth):
    if depth == 0:
        return frag
    pre = "../" * depth
    def r(m):
        attr, val = m.group(1), m.group(2)
        if val.startswith(("http:", "https:", "//", "#", "mailto:", "data:", "/")):
            return m.group(0)
        return f'{attr}="{pre}{val}"'
    return re.sub(r'\b(href|src)="([^"]*)"', r, frag)


def set_meta(head, title, desc, url):
    head = re.sub(r"<title>.*?</title>", f"<title>{E(title, quote=False)}</title>", head, flags=re.S)
    head = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + E(desc) + m.group(2), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + E(title) + m.group(2), head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + E(desc) + m.group(2), head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), head)
    if 'property="og:description"' not in head and desc:
        head = head.replace("</head>", f'  <meta property="og:description" content="{E(desc)}">\n</head>')
    return head


def drop_jsonld(head):
    return re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)


def icon_svg(path_data, size=24):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + path_data + "</svg>")



def nav_model(fam):
    """Modelo único do menu: usado no shell/nav.json e na sidebar estática."""
    familias = sorted(fam["familias"], key=lambda f: f["ordem"])
    grupos = []
    for f in familias:
        its = [{"id": i["id"], "label": i["nome"], "url": i["url"], "icon": i["icone"]}
               for i in fam["itens"] if i["familia"] == f["id"] and i["tipo"] == "ferramenta"]
        its.insert(0, {"id": "familia-" + f["id"], "label": "Visão geral", "url": f"familias/{f['id']}/",
                       "icon": fam["menu"]["icone_visao_geral"]})
        for x in fam["menu"]["grupos_extras"]:
            if x.get("familia") == f["id"]:
                its += [{"id": e["id"], "label": e["label"], "url": e["href"].lstrip("/"), "icon": e["icon"]} for e in x["items"]]
        grupos.append({"id": f["id"], "label": f["titulo"], "items": its})
    return grupos


def shell_nav_json(fam):
    m = fam["menu"]
    def it(x):
        return {"id": x["id"], "label": x["label"], "href": "/" + x["url"], "icon": x["icon"]}
    groups = [{"label": g["label"], "items": [it(x) for x in g["items"]]} for g in nav_model(fam)] + [g for g in m["grupos_extras"] if not g.get("familia")]
    por_id = {i["id"]: i for i in fam["itens"]}
    rel = {i["id"]: [{"para": r["para"], "label": por_id[r["id"]]["nome"], "href": "/" + por_id[r["id"]]["url"]} for r in i["relacionados"]]
           for i in fam["itens"] if i.get("relacionados")}
    return json.dumps({"version": 2, "logo": m["logo"], "items": [m["inicio"]] + m.get("extra_itens", []), "groups": groups, "relacionados": rel}, ensure_ascii=False, indent=1) + "\n"


def sidebar_nav_html(fam, ativo=None):
    """<nav class="sidebar-nav"> da home e das páginas geradas (links relativos à raiz do site)."""
    m = fam["menu"]
    def a(x, label, href, icon):
        cls = "nav-item active" if x == ativo else "nav-item"
        return f'<a href="{E(href)}" class="{cls}">{icon_svg(icon, 20)}{E(label)}</a>'
    out = ['<nav class="sidebar-nav">', a("index", m["inicio"]["label"], "index.html", m["inicio"]["icon"])]
    for g in nav_model(fam):
        abre = " open" if ativo and (ativo == "familia-" + g["id"] or ativo in [x["id"] for x in g["items"]]) else ""
        out.append(f'<details class="nav-group"{abre}><summary>{E(g["label"])}</summary>')
        out += [a(x["id"], x["label"], x["url"], x["icon"]) for x in g["items"]]
        out.append("</details>")
    for g in m["grupos_extras"]:
        if g.get("familia"):
            continue  # já entrou no grupo da família (nav_model)
        abre = " open" if ativo and ativo in [x["id"] for x in g["items"]] else ""
        out.append(f'<details class="nav-group"{abre}><summary>{E(g["label"])}</summary>')
        for x in g["items"]:
            out.append(a(x["id"], x["label"], x["href"].lstrip("/"), x["icon"]))
        out.append("</details>")
    for x in m.get("extra_itens", []):
        out.append(a(x["id"], x["label"], x["href"].lstrip("/"), x["icon"]))
    out.append("</nav>")
    return "\n".join(out)


def set_sidebar(head, fam, ativo):
    return re.sub(r'<nav class="sidebar-nav">.*?</nav>', lambda _: sidebar_nav_html(fam, ativo), head, count=1, flags=re.S)


# ---------- Atualizações recentes (fonte: data/atualizacoes.json; backlog #298) ----------
ICONES_UPD = {
    "documento": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/>',
    "banco": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/>',
    "maleta": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/>',
}
UPD_NA_HOME = 5          # quantos itens aparecem na home; o feed leva todos


def carregar_atualizacoes(root):
    """Lê e valida data/atualizacoes.json. Qualquer problema vira SystemExit com a lista completa (o CI falha com mensagem útil)."""
    dados = json.loads((root / "data" / "atualizacoes.json").read_text(encoding="utf-8"))
    itens, erros = dados.get("itens", []), []
    if not itens:
        erros.append("itens vazio")
    anterior = None
    for n, i in enumerate(itens, 1):
        rot = "item %d" % n
        try:
            data = datetime.date.fromisoformat(i.get("data", ""))
        except ValueError:
            erros.append("%s: data inválida %r (use AAAA-MM-DD)" % (rot, i.get("data"))); continue
        if anterior and data > anterior:
            erros.append("%s: fora de ordem (%s é mais novo que o item anterior; ordene do mais recente ao mais antigo)" % (rot, data))
        anterior = data
        if not (i.get("titulo") or "").strip():
            erros.append("%s: título vazio" % rot)
        if i.get("icone") not in ICONES_UPD:
            erros.append("%s: icone %r desconhecido (use %s)" % (rot, i.get("icone"), ", ".join(ICONES_UPD)))
        url = i.get("url") or ""
        if not url:
            erros.append("%s: url vazia" % rot)
        elif not re.match(r"https?://", url):
            alvo = url.split("#")[0].split("?")[0]
            if alvo and not (root / alvo).exists():
                erros.append("%s: link local inexistente: %s" % (rot, alvo))
    if erros:
        raise SystemExit("data/atualizacoes.json inválido:\n  - " + "\n  - ".join(erros))
    return [dict(i, _d=datetime.date.fromisoformat(i["data"])) for i in itens]


def montar_atualizacoes(root):
    """Devolve (HTML da seção da home com selo de frescor, texto do feed Atom)."""
    itens = carregar_atualizacoes(root)
    ultima = itens[0]["_d"]
    cards = []
    for i in itens[:UPD_NA_HOME]:
        svg = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
               'stroke-linecap="round" stroke-linejoin="round">' + ICONES_UPD[i["icone"]] + "</svg>")
        cards.append(f'<a href="{E(i["url"])}" class="update-item"><div class="update-icon">{svg}</div><div class="update-content">'
                     f'<h4>{E(i["titulo"])}</h4><span class="update-date">Publicado em {i["_d"].strftime("%d/%m/%Y")}</span></div>'
                     f'<span class="update-day">{i["_d"].strftime("%d/%m")}</span></a>')
    secao = ('<section class="atualizacoes">\n        <div class="section-header">\n          <h2>Atualizações recentes</h2>\n'
             f'          <p class="update-selo">Última atualização: <time datetime="{ultima.isoformat()}">{ultima.strftime("%d/%m/%Y")}</time>'
             ' · <a href="atualizacoes.xml">Feed</a></p>\n        </div>\n\n        <div class="updates-list">\n'
             + "\n".join(cards) + "\n</div>\n</section>")
    entradas = []
    for i in itens:
        url = i["url"] if re.match(r"https?://", i["url"]) else BASE_URL + i["url"]
        uid = hashlib.sha1((i["data"] + i["titulo"]).encode("utf-8")).hexdigest()[:12]
        entradas.append(f'  <entry>\n    <title>{E(i["titulo"])}</title>\n    <link href="{E(url)}"/>\n'
                        f'    <id>tag:projetoindustrial.github.io,{i["data"]}:{uid}</id>\n    <updated>{i["data"]}T00:00:00Z</updated>\n  </entry>')
    feed = ('<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
            '  <title>Projeto Industrial: atualizações recentes</title>\n'
            f'  <link href="{BASE_URL}atualizacoes.xml" rel="self"/>\n  <link href="{BASE_URL}"/>\n'
            f'  <id>tag:projetoindustrial.github.io,2026:atualizacoes</id>\n  <updated>{ultima.isoformat()}T00:00:00Z</updated>\n'
            '  <author><name>Projeto Industrial</name></author>\n' + "\n".join(entradas) + "\n</feed>\n")
    return secao, feed


def build(root):
    fam = load(root, "families.json")
    metl = load(root, "metricas.json")
    met = {m["id"]: m for m in metl["metricas"]}
    familias = sorted(fam["familias"], key=lambda f: f["ordem"])
    tarefas = sorted(fam["tarefas"], key=lambda t: t["ordem"])
    itens = fam["itens"]
    by_id = {i["id"]: i for i in itens}
    fam_by_id = {f["id"]: f for f in familias}
    icons = {i["id"]: i["icone"] for i in itens}
    T = fam["textos"]
    H = fam["home"]
    out = {}

    def rotulo(i):
        return i.get("rotulo_qf") or i["nome"]

    def li_item(i, depth=0):
        sub = f'{E(i["subtitulo"])}. ' if i.get("subtitulo") else ""
        texto = fill(i.get("texto_qf") or i.get("descricao_repo") or "", met)
        return f'<li><a href="{E(i["url"])}">{E(rotulo(i))}</a><span>{sub}{E(texto)}</span></li>'

    # ---------- HOME ----------
    home_src = (root / "index.html").read_text(encoding="utf-8")
    head, main_open, tail = split_page(home_src)
    head = set_sidebar(head, fam, "index")
    if "atualizacoes.xml" not in head:
        head = head.replace("</head>", f'<link rel="alternate" type="application/atom+xml" href="{BASE_URL}atualizacoes.xml" title="Atualizações recentes">\n</head>', 1)
    upd, feed_atom = montar_atualizacoes(root)
    cta_svg = re.search(r'<a href="#intencoes-titulo" class="btn btn-primary">(.*?)</a>', home_src, re.S)
    cta_svg = re.search(r"<svg.*?</svg>", cta_svg.group(1), re.S).group(0) if cta_svg and "<svg" in cta_svg.group(1) else ""
    hero = H["hero"]
    p = []
    p.append('<main class="main-content" id="conteudo">')
    p.append(f'''      <section class="hero">
        <div class="hero-slides" aria-hidden="true"><span></span><span></span><span></span></div>
        <div class="hero-content">
          <h1>{E(hero["titulo"])} <span>{E(hero["destaque"])}</span></h1>
          <p>{E(hero["subtitulo"])}</p>
          <a href="#intencoes-titulo" class="btn btn-primary">{E(hero["botao"])} {cta_svg}</a>
        </div>
      </section>''')
    cards = []
    for a in H["atalhos"]:
        d = a["destino"]
        href = f'familias/{d["familia"]}/' + (f'#{d["ancora"]}' if d.get("ancora") else "")
        cards.append(f'''          <article class="intencao">
            <h3>{E(a["titulo"])}</h3>
            <p>{E(a["descricao"])}</p>
            <ul><li><a href="{href}">{E(a["botao"])} →</a></li></ul>
          </article>''')
    p.append(f'''      <section class="intencoes" aria-labelledby="intencoes-titulo">
        <h2 id="intencoes-titulo" class="intencoes-titulo">{E(H["atalhos_titulo"])}</h2>
        <div class="intencoes-grid">
{chr(10).join(cards)}
        </div>
      </section>''')
    cards = []
    for f in familias:
        nomes = "".join(f'<li>{E(i["nome"])}{" (em desenvolvimento)" if i["id"] == "sinpac-site" else ""}</li>' for i in itens if i["familia"] == f["id"] and i["tipo"] == "ferramenta")
        cards.append(f'''          <article class="intencao">
            <h3>{E(f["titulo"])}</h3>
            <p>{E(f["descricao"])}</p>
            <ul>{nomes}</ul>
            <p><a href="familias/{f["id"]}/">{E(H["familias_botao"])} →</a></p>
          </article>''')
    p.append(f'''      <section class="intencoes" aria-labelledby="familias-titulo">
        <h2 id="familias-titulo" class="intencoes-titulo">{E(H["familias_titulo"])}</h2>
        <p class="intencoes-nota">{E(H["familias_subtitulo"])}</p>
        <div class="intencoes-grid">
{chr(10).join(cards)}
        </div>
      </section>''')
    p.append(f'''      <section class="intencoes" aria-labelledby="tarefa-titulo">
        <h2 id="tarefa-titulo" class="intencoes-titulo">{E(H["tarefa_titulo"])}</h2>
        <p class="intencoes-nota"><a class="btn btn-primary" href="qual-ferramenta.html">{E(H["tarefa_botao"])} →</a></p>
      </section>''')
    dest = []
    for d in H["destaques"]:
        it = by_id[d["item"]]
        dest.append(f'<div class="destaque-card"><div class="destaque-icon">{icon_svg(icons.get(it["id"], ""))}</div>'
                    f'<div class="destaque-info"><span class="destaque-label">{E(d["rotulo"])}</span><h3>{E(fill(d["titulo"], met))}</h3>'
                    f'<p>{E(fill(d["texto"], met))}</p></div><a href="{E(it["url"])}" class="destaque-link">{E(d["link"])} →</a></div>')
    p.append('      <section class="destaques">\n' + "\n".join(dest) + "\n      </section>")
    p.append("      " + upd)
    p.append("    </main>")
    out["index.html"] = head + "\n".join(p) + tail
    out["atualizacoes.xml"] = feed_atom

    # ---------- páginas de família ----------
    qf_src = (root / "qual-ferramenta.html").read_text(encoding="utf-8")
    qhead, qmain_open, qtail = split_page(qf_src)
    def shell_page(path_rel, title, desc, main_html, depth, ativo=None):
        h = set_meta(drop_jsonld(qhead), title, desc, BASE_URL + path_rel)
        h = set_sidebar(h, fam, ativo)
        return prefix_paths(h, depth) + prefix_paths(main_html, depth) + prefix_paths(qtail, depth)

    for f in familias:
        its = [i for i in itens if i["familia"] == f["id"]]
        secs = []
        for t in tarefas:
            g = sorted((i for i in its if t["id"] in i["tarefas"]), key=lambda i: i.get("ordem_qf", 99))
            extras = [x for x in f.get("links", []) if x["tarefa"] == t["id"]]
            if not g and not extras:
                continue
            nota = f'<p class="qf-nota">{E(fill(t["nota"], met))}</p>' if t.get("nota") else ""
            secs.append(f'<section class="qf-sec" id="{t["id"]}"><h2>{E(t["titulo"])}</h2><ul class="qf-lista">'
                        + "".join(f'<li><a href="{E(x["url"])}">{E(x["rotulo"])}</a><span>{E(x["texto"])}</span></li>' for x in extras)
                        + "".join(li_item(i) for i in g) + f"</ul>{nota}</section>")
        outras = "".join(f'<li><a href="familias/{o["id"]}/">{E(o["titulo"])}</a><span>{E(o["descricao"])}</span></li>'
                         for o in familias if o["id"] != f["id"])
        secs.append(f'<section class="qf-sec" id="outras-areas"><h2>Outras áreas</h2><ul class="qf-lista">{outras}</ul>'
                    f'<p class="qf-nota"><a href="qual-ferramenta.html">{E(H["tarefa_botao"])}</a> · <a href="index.html">Início</a></p></section>')
        mainh = (f'{qmain_open}<div class="page-header"><div><p class="page-breadcrumb"><a href="index.html">Projeto Industrial</a> / '
                 f'{E(f["titulo"])}</p><h1>{E(f["titulo"])}</h1><p class="page-subtitle">{E(f["descricao"])}</p></div></div>'
                 + "".join(secs) + "</main>")
        rel = f"familias/{f['id']}/"
        out[rel + "index.html"] = shell_page(rel, f'{f["titulo"]} | Projeto Industrial', f["descricao"], mainh, 2, "familia-" + f["id"])

    # ---------- qual-ferramenta ----------
    secs = []
    for t in tarefas:
        g = sorted((i for i in itens if t["id"] in i["tarefas"]), key=lambda i: i.get("ordem_qf", 99))
        nota = f'<p class="qf-nota">{E(fill(t["nota"], met))}</p>' if t.get("nota") else ""
        secs.append(f'<section class="qf-sec"><h2>{E(t["titulo"])}</h2><ul class="qf-lista">' + "".join(li_item(i) for i in g) + f"</ul>{nota}</section>")
    por_tema = "".join(f'<li><a href="familias/{f["id"]}/">{E(f["titulo"])}</a><span>{E(f["descricao"])}</span></li>' for f in familias)
    secs.append(f'<section class="qf-sec"><h2>{E(T["qf_por_tema"])}</h2><ul class="qf-lista">{por_tema}</ul>'
                f'<p class="qf-nota">{E(fill(T["nota_numeros"], met))}</p></section>')
    bc = '<p class="page-breadcrumb"><a href="index.html">Projeto Industrial</a> / Qual ferramenta usar</p>'
    mainq = (f'{qmain_open}<div class="page-header"><div>{bc}<h1>Qual ferramenta usar</h1>'
             f'<p class="page-subtitle">{E(T["qf_subtitulo"])}</p></div></div>' + "".join(secs) + "</main>")
    qh = set_sidebar(set_meta(qhead, "Qual ferramenta usar | Projeto Industrial", T["qf_subtitulo"], BASE_URL + "qual-ferramenta.html"), fam, None)
    out["qual-ferramenta.html"] = qh + mainq + qtail

    # ---------- páginas escritas à mão que têm o menu lateral: só o menu é regenerado ----------
    todos = {x["url"]: x["id"] for x in itens}
    for g in fam["menu"]["grupos_extras"]:
        for x in g["items"]:
            todos.setdefault(x["href"].lstrip("/"), x["id"])
    for rel in fam["menu"].get("paginas_com_menu", []):
        pth = root / rel
        if not pth.exists():
            continue
        src = pth.read_text(encoding="utf-8")
        m_ativo = re.search(r'<a href="([^"]*)" class="nav-item active"', src)
        ativo = todos.get(m_ativo.group(1)) if m_ativo else None
        out[rel] = set_sidebar(src, fam, ativo)

    # ---------- shell (menu compartilhado) ----------
    nj = shell_nav_json(fam)
    out["shell/nav.json"] = nj
    out["shell/v1/nav.json"] = nj
    for nome in ("pi-shell.js", "pi-shell.css"):
        out["shell/v1/" + nome] = (root / "shell" / nome).read_text(encoding="utf-8")

    # ---------- sitemap ----------
    sm = root / "sitemap-raiz.xml"
    if sm.exists():
        s = sm.read_text(encoding="utf-8")
        add = "".join(f"<url><loc>{BASE_URL}familias/{f['id']}/</loc></url>\n" for f in familias if f"familias/{f['id']}/" not in s)
        if add:
            s = s.replace("</urlset>", add + "</urlset>")
        out["sitemap-raiz.xml"] = s
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help="não grava; sai com 1 se algum arquivo mudaria")
    a = ap.parse_args()
    root = pathlib.Path(a.root)
    out = build(root)
    changed = []
    for rel, content in out.items():
        p = root / rel
        if not p.exists() or p.read_text(encoding="utf-8") != content:
            changed.append(rel)
            if not a.check:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(content, encoding="utf-8")
    ultima = carregar_atualizacoes(root)[0]["_d"]
    idade = (datetime.date.today() - ultima).days
    if idade > 45:
        print("::warning title=Atualizações recentes desatualizadas::a última entrada de data/atualizacoes.json é de %s (%d dias)" % (ultima, idade))
    print(("MUDARIAM: " if a.check else "gravados: ") + (", ".join(changed) if changed else "nenhum (já atualizado)"))
    return 1 if (a.check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
