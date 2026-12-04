"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande (vetor da casa), frase do que é, foto real (Cafera Guarani do Instagram) no recorte de arlequim
da capa do cardápio, e dois selos verdadeiros (nota do Google e indicação do Correio)."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; SITE = HERE.parent
LOGO = (SITE / "logo.svg").read_text(encoding="utf-8").replace('<svg xmlns="http://www.w3.org/2000/svg" ', '<svg ')
ARL = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='48' height='64' viewBox='0 0 48 64'%3E%3Crect width='48' height='64' fill='%23FFC07E'/%3E%3Cpath d='M24 0L48 32L24 64L0 32Z' fill='%23D62026'/%3E%3C/svg%3E\")"
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fjalla+One&family=Libre+Franklin:wght@500;700&family=Ultra&display=block" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#FBF0E4;font-family:"Libre Franklin",sans-serif;color:#2B1712;position:relative}}
.arl{{position:absolute;right:0;top:0;bottom:0;width:470px;background:{ARL};background-size:60px 80px}}
.lua{{position:absolute;right:120px;top:50%;width:520px;height:520px;transform:translateY(-50%);border-radius:50%;background:#FBF0E4;padding:26px}}
.lua img{{width:100%;height:100%;border-radius:50%;object-fit:cover}}
.txt{{position:absolute;left:64px;top:46px;width:530px}}
.logo svg{{width:420px;height:auto}}
.eti{{font-family:"Fjalla One";font-size:30px;letter-spacing:.06em;text-transform:uppercase;color:#105A8F;margin-top:20px}}
h1{{font-family:Ultra;font-weight:400;font-size:46px;line-height:1.08;margin-top:10px}}
.selos{{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}}
.selos span{{background:#fff;border-radius:999px;padding:10px 18px;font-weight:700;font-size:21px}}
.selos span b{{color:#B3161C}}
</style></head><body>
<div class="arl"></div><div class="lua"><img src="../img/cafera-guarani-640.jpg"></div>
<div class="txt"><div class="logo">{LOGO}</div>
<p class="eti">Cafeteria latina · 203 Sul, Brasília</p>
<h1>Sopa paraguaia, chipa, empanadas e café na prensa.</h1>
<div class="selos"><span><b>4,8</b> no Google · 288 avaliações</span><span>Indicada pelo Correio</span></div>
</div></body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(700)
    pg.screenshot(path=str(SITE / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (SITE / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
