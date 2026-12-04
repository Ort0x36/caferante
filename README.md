# Site da Caferante (prévia)

- **Gerar:** dentro de `site/`, `python3 assets-src/build.py` (index.html, logo.svg, favicon.svg, robots, sitemap) e `python3 assets-src/make_og.py` (og-image.jpg).
- **WhatsApp:** `WHATSAPP_NUMBER = ""` no `<script>` do fim de `assets-src/index.src.html`. Quando a casa aprovar: `"5561991268698"`.
- **Prévia:** `PREVIEW = True` no build.py (noindex).
- **Logo:** vetor original da casa, tirado do Canva do cardápio (`assets-src/logo-canva-original.svg`), otimizado por `assets-src/otimizar_logo.py` em `assets-src/logo-caferante.svg`. Entra uma vez em `<defs>` e é usado por `<use>`.
- **Cardápio e preços:** array `ITENS` no script, do cardápio digital da casa (Canva da bio), lido em 04/12/2026.
- **Horário:** `HORAS` no script (fuso America/Sao_Paulo). Teste com `?t=HH:MM&d=N` (N = dia da semana, 0 = domingo).
- **Agenda:** o cartão do lançamento do livro some depois de `data-ate="2026-12-05T21:30"`.
- **Fotos:** posts do Instagram @caferante (Cafera Guarani, prensa, omelete, empanadas, fachada sem pessoas, encontro de leitura, chef no Le Cordon Bleu). Só na prévia.
- **Fontes:** Ultra (títulos), Libre Franklin (texto), Fjalla One (etiquetas), do Google Fonts.
