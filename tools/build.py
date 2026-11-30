"""Build für die GTG-Landingpage.

1. Fügt die gemeinsamen Bausteine aus partials/ in alle Seiten ein
   (zwischen <!--SPRITE--> … <!--/SPRITE--> bzw. <!--FOOTER--> … <!--/FOOTER-->).
2. Erzeugt in standalone/ eigenständige Einzeldateien mit eingebettetem
   CSS, JavaScript und Bildern (Base64) – zum Versenden/Präsentieren.

Aufruf: python3 tools/build.py
"""
import base64
import mimetypes
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "imprint.html", "privacy.html"]
PARTS = {"SPRITE": "partials/sprite.html", "FOOTER": "partials/footer.html"}


def inject(html):
    for key, path in PARTS.items():
        block = f"<!--{key}-->\n{(ROOT / path).read_text().strip()}\n<!--/{key}-->"
        pat = re.compile(rf"<!--{key}-->(.*?<!--/{key}-->)?", re.S)
        html = pat.sub(lambda _: block, html, count=1)
    return html


def data_uri(rel):
    p = ROOT / rel
    mime = {".webp": "image/webp", ".woff2": "font/woff2"}.get(p.suffix) or mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def standalone(html):
    css = (ROOT / "gtg.css").read_text()
    css = re.sub(r"url\((fonts/[^)]+)\)", lambda m: f"url({data_uri(m.group(1))})", css)
    html = re.sub(r'<link rel="preload" href="fonts/[^>]*>\n?', "", html)
    js = (ROOT / "gtg.js").read_text()
    html = html.replace('<link rel="stylesheet" href="gtg.css">', f"<style>\n{css}\n</style>")
    html = html.replace('<script src="gtg.js" defer></script>', f"<script>\n{js}\n</script>")
    html = re.sub(r'<link rel="preload" as="image"[^>]*>\n?', "", html)
    html = re.sub(r'(src|href)="(img/[^"]+)"', lambda m: f'{m.group(1)}="{data_uri(m.group(2))}"', html)
    return html


out = ROOT / "standalone"
out.mkdir(exist_ok=True)
for name in PAGES:
    src = ROOT / name
    html = inject(src.read_text())
    src.write_text(html)
    (out / name).write_text(standalone(html))
    print(f"{name}: {len(html) // 1024} KB · standalone/{name}: {(out / name).stat().st_size // 1024} KB")
