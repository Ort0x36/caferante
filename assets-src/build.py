"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de caferante-brasilia/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://caferante.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Logo: o vetor original da Caferante, tirado do Canva do cardápio deles (logo-canva-original.svg)
# e otimizado por otimizar_logo.py (1 casa decimal, caminhos unidos por cor). Nada recortado do Instagram.
# As quatro tintas viram <path id> uma vez só em <defs>; topo, abertura e rodapé usam <use> (QUALIDADE: logo repetido incha o HTML).
VB = "0 0 231.08 110.8"
_src = (HERE / "logo-caferante.svg").read_text(encoding="utf-8")
CAMADAS = re.findall(r'<path class="lg-(\w)" style="([^"]+)" d="([^"]+)"/>', _src)
assert len(CAMADAS) == 4, "esperava 4 camadas no logo"
DEFS = '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>' + "".join(
    f'<path id="lg-{c}" style="{st}" d="{d}"/>' for c, st, d in CAMADAS) + "</defs></svg>"
MARCA = f'<svg viewBox="{VB}" aria-hidden="true">' + "".join(f'<use href="#lg-{c}"/>' for c, _, _ in CAMADAS) + "</svg>"
I = {
 "LOGO_DEFS": DEFS,
 "MARCA": MARCA,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
 "SETA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 # estrela de oito pontas do letreiro e do cardápio
 "ESTRELA": '<svg viewBox="0 0 40 40" aria-hidden="true"><g stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M20 3v34M3 20h34M8 8l24 24M32 8L8 32"/></g><circle cx="20" cy="20" r="3.4" fill="currentColor"/></svg>',
 # o símbolo ")•(" que fica ao lado do letreiro na fachada e no cardápio
 "SOL": '<svg viewBox="0 0 40 40" aria-hidden="true" fill="currentColor"><path d="M6 13a14 9 0 0 0 28 0h-4.5a9.5 5.6 0 0 1-19 0z"/><path d="M6 27a14 9 0 0 1 28 0h-4.5a9.5 5.6 0 0 0-19 0z"/><path d="M9 14.5a9 9 0 0 1 0 11 7 7 0 0 0 0-11z"/><path d="M31 14.5a9 9 0 0 0 0 11 7 7 0 0 1 0-11z"/><circle cx="20" cy="20" r="3.2"/></svg>',
 "XICARA": '<svg viewBox="0 0 48 24" aria-hidden="true"><path d="M8 9h24v5a9 9 0 0 1-9 9h-6a9 9 0 0 1-9-9z" fill="#D62026"/><path d="M32 11h3a4 4 0 0 1 0 8h-3.5" fill="none" stroke="#D62026" stroke-width="2.4"/><path d="M15 6c-1.5-1.7 1.5-2.6 0-4.4M21 6c-1.5-1.7 1.5-2.6 0-4.4M27 6c-1.5-1.7 1.5-2.6 0-4.4" fill="none" stroke="#105A8F" stroke-width="1.6" stroke-linecap="round"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")

# arquivos soltos (favicon e logo) com as formas por extenso, sem <use>
solto = "".join(f'<path style="{st}" d="{d}"/>' for c, st, d in CAMADAS)
(SITE_DIR / "logo.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}">{solto}</svg>', encoding="utf-8")
sol = I["SOL"].replace('<svg viewBox="0 0 40 40" aria-hidden="true" fill="currentColor">', '').replace('</svg>', '')
(SITE_DIR / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="10" fill="#D62026"/>'
    '<g fill="#FBF0E4" transform="translate(4 4) scale(.8)">' + sol + "</g></svg>", encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
