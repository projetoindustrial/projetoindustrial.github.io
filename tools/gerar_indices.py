#!/usr/bin/env python3
"""Gera a lista de blocos de llms.txt, catalog.json, sitemap.xml e mapa-dos-sites.html a partir de data/families.json.
Uso: python3 tools/gerar_indices.py [--check]. Blocos novos entram no catalog.json com contagem null (desconhecida)."""
import html,json,pathlib,re,sys
R=pathlib.Path(__file__).resolve().parent.parent; B='https://projetoindustrial.github.io/'
rd=lambda f:(R/f).read_text(encoding='utf-8')
d=json.loads(rd('data/families.json')); out={}
def link(i):
    u=B+i['url']+('llms.txt' if i['url'].endswith('/') else '')
    return f"[{i['nome']}]({u})"
llms=rd('llms.txt'); a=llms.index('## Sites'); z=llms.index('## Catálogo comum')
sec='## Sites\n'+''.join(f"- {link(i)}: {i['texto_qf']}\n" for i in d['itens'])
sec+=f"\n- [Qual ferramenta usar]({B}qual-ferramenta.html): os blocos agrupados pelo que você quer fazer.\n\n## Famílias (como os sites se complementam)\n"
for f in sorted(d['familias'],key=lambda f:f['ordem']):
    sec+=f"- {f['titulo']}: {', '.join(link(i) for i in d['itens'] if i['familia']==f['id'])}. {f['descricao']}\n"
llms=llms[:a]+sec+'\n'+llms[z:]
c=json.loads(rd('catalog.json')); have={b['id'] for b in c['blocks']}
for i in d['itens']:
    if i['id'] not in have:
        c['blocks'].append({"id":i['id'],"name":i['nome'],"url":B+i['url'],"fallback_url":None,"items_url":None,"purpose":i['texto_qf'][:140],
          "status":"experimental" if i['id']=='ativo-vivo-upcycle' else "active","pwa":False,"last_verified":None,"valid_until":None,"counts":{"total":None},"datasets":[],"layers":["curated"]})
llms=re.sub(r'\d+ blocos e (\d+) datasets',lambda m:f"{len(c['blocks'])} blocos e {m[1]} datasets",llms)
out['llms.txt']=llms
if {b['id'] for b in c['blocks']}!=have:
    c['generated_at']='2026-12-23T00:00:00Z'; out['catalog.json']=json.dumps(c,ensure_ascii=False,indent=1)+'\n'
sm=rd('sitemap.xml')
for i in d['itens']:
    u=B+i['url']+'sitemap.xml'
    if i['url'].endswith('/') and u not in sm: sm=sm.replace('</sitemapindex>',f'  <sitemap><loc>{u}</loc></sitemap>\n</sitemapindex>')
out['sitemap.xml']=sm
e=lambda t:html.escape(t,quote=False)
secs=''
for n,f in enumerate(sorted(d['familias'],key=lambda f:f['ordem'])):
    lis=''.join(f'<li><a href="{B}{i["url"]}">{e(i["nome"])}</a> <span>— {e(i.get("texto_mapa") or i["texto_qf"])}</span></li>\n' for i in d['itens'] if i['familia']==f['id'])
    secs+=f'<section><h2>{chr(65+n)}. {e(f["titulo"])}</h2><ul>\n{lis}</ul></section>\n'
temas=[i for g in json.loads(rd('shell/nav.json'))['groups'] for i in g['items'] if i['href'].startswith('/tema.html?')]
secs+='<section><h2>Temas de óleo e gás</h2><ul>\n'+''.join(f'<li><a href="{B.rstrip("/")}{i["href"]}">{e(i["label"])}</a></li>\n' for i in temas)+'</ul></section>\n'
mapa=rd('mapa-dos-sites.html'); ini,fim='<!-- mapa:inicio (gerado por tools/gerar_indices.py) -->\n','<!-- mapa:fim -->'
out['mapa-dos-sites.html']=mapa[:mapa.index(ini)+len(ini)]+secs+mapa[mapa.index(fim):]
dif=[f for f,t in out.items() if rd(f)!=t]
if '--check' in sys.argv: sys.exit(f"desatualizados: {dif}" if dif else 0)
for f in dif:(R/f).write_text(out[f],encoding='utf-8')
print('gravados:',dif)
