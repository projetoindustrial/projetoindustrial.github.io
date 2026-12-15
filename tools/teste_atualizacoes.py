"""Testes sem rede das 'Atualizações recentes' geradas (backlog #298). Uso: python3 tools/teste_atualizacoes.py"""
import json, os, pathlib, subprocess, sys, tempfile, xml.etree.ElementTree as ET
sys.dont_write_bytecode = True
AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import build_nav as bn
OK = 0
def ok(c, m):
    global OK; assert c, "FALHOU: " + m; OK += 1

def raiz(itens):
    d = pathlib.Path(tempfile.mkdtemp()); (d / "data").mkdir(); (d / "pagina.html").write_text("x")
    (d / "data" / "atualizacoes.json").write_text(json.dumps({"itens": itens}), encoding="utf-8"); return d
def item(data, url="pagina.html", icone="documento", titulo="Título & teste"):
    return {"data": data, "titulo": titulo, "url": url, "icone": icone}
def erro(itens):
    try: bn.carregar_atualizacoes(raiz(itens)); return ""
    except SystemExit as e: return str(e)

itens = [item("2026-12-11"), item("2026-12-10", "https://exemplo.org/x?a=1&b=2"), item("2026-12-06", "pagina.html?t=1#ancora", "banco"),
         item("2026-11-26", icone="maleta"), item("2026-11-22"), item("2026-10-18"), item("2026-10-18", titulo="Outro")]
secao, feed = bn.montar_atualizacoes(raiz(itens))
ok(secao.count('class="update-item"') == 5, "a home mostra só as 5 mais recentes")
ok('<time datetime="2026-12-11">11/12/2026</time>' in secao, "selo de frescor = data do item mais recente")
ok("Título &amp; teste" in secao and "a=1&amp;b=2" in secao, "texto e URL escapados no HTML")
ok('href="atualizacoes.xml"' in secao, "link para o feed")
raiz_feed = ET.fromstring(feed.encode("utf-8")); ns = {"a": "http://www.w3.org/2005/Atom"}
ok(len(raiz_feed.findall("a:entry", ns)) == 7, "o feed leva todas as 7 entradas (não só as da home)")
ok(raiz_feed.find("a:updated", ns).text == "2026-12-11T00:00:00Z", "feed.updated = data mais recente")
ids = [e.find("a:id", ns).text for e in raiz_feed.findall("a:entry", ns)]
ok(len(set(ids)) == 7, "ids das entradas únicos (mesmo com datas repetidas)")
ok(all(e.find("a:link", ns).get("href").startswith("http") for e in raiz_feed.findall("a:entry", ns)), "links do feed absolutos")
ok(bn.montar_atualizacoes(raiz(itens)) == (secao, feed), "saída determinística")
# validação: cada defeito é acusado, todos de uma vez
m = erro([item("11/12/2026"), item("2026-12-10", url="nao_existe.html"), item("2026-12-12"), item("2026-12-01", icone="foguete"), item("2026-11-01", titulo=" ")])
for trecho in ("data inválida", "link local inexistente: nao_existe.html", "fora de ordem", "icone 'foguete' desconhecido", "título vazio"):
    ok(trecho in m, "validação acusa: " + trecho)
ok("itens vazio" in erro([]), "lista vazia é erro")
ok(erro(itens) == "", "dados corretos passam")
# o repositório real está em dia (a home e o feed gerados batem com data/atualizacoes.json)
r = subprocess.run([sys.executable, str(AQUI / "build_nav.py"), "--root", str(AQUI.parent), "--check"], capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
ok(r.returncode == 0, "build_nav --check no repositório real: " + (r.stdout + r.stderr)[-300:])
print("atualizações recentes: %d verificações OK" % OK)
