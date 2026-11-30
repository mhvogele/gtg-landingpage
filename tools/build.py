"""Build für die GTG-Website.

1. Fügt in alle Seiten ein:
   - gemeinsame Bausteine aus partials/ (<!--SPRITE--> … <!--/SPRITE-->, <!--FOOTER--> … <!--/FOOTER-->)
   - gtg.css minifiziert als <style> (<!--CSS--> … <!--/CSS-->) – kein Render-Blocking durch eine extra Anfrage
2. Erzeugt in standalone/ eigenständige Einzeldateien (CSS, JS, Schrift, Bilder eingebettet)
   zum Versenden/Präsentieren.

Bearbeitet werden immer gtg.css, gtg.js, partials/ und die Seiten selbst.
Aufruf: python3 tools/build.py
"""
import base64
import mimetypes
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "imprint.html", "privacy.html"]
PARTS = {"SPRITE": "partials/sprite.html", "FOOTER": "partials/footer.html"}
MIME = {".webp": "image/webp", ".woff2": "font/woff2", ".svg": "image/svg+xml"}


def minify_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    css = re.sub(r":\s+", ":", css)
    # Leerzeichen in Media Queries wiederherstellen ("and(" ist ungültig)
    css = re.sub(r"\band\(", "and (", css)
    return css.replace(";}", "}").strip()


def replace_block(html, key, content):
    block = f"<!--{key}-->{content}<!--/{key}-->"
    pat = re.compile(rf"<!--{key}-->.*?<!--/{key}-->|<!--{key}-->", re.S)
    return pat.sub(lambda _: block, html, count=1)


def build_page(html):
    for key, path in PARTS.items():
        html = replace_block(html, key, "\n" + (ROOT / path).read_text().strip() + "\n")
    css = minify_css((ROOT / "gtg.css").read_text())
    return replace_block(html, "CSS", f"<style>{css}</style>")


def data_uri(rel):
    p = ROOT / rel
    mime = MIME.get(p.suffix) or mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def standalone(html):
    js = (ROOT / "gtg.js").read_text()
    html = html.replace('<script src="gtg.js" defer></script>', f"<script>\n{js}\n</script>")
    html = re.sub(r'<link rel="preload"[^>]*>\n?', "", html)
    # srcset: nur die größte Variante einbetten
    def one_src(m):
        largest = m.group(2).split(",")[-1].strip().split(" ")[0]
        return f'src="{largest}"'
    html = re.sub(r'src="([^"]+)" srcset="([^"]+)" sizes="[^"]+"', one_src, html)
    html = re.sub(r'url\((fonts/[^)]+)\)', lambda m: f"url({data_uri(m.group(1))})", html)
    html = re.sub(r'(src|href)="(img/[^"]+)"', lambda m: f'{m.group(1)}="{data_uri(m.group(2))}"', html)
    return html


out = ROOT / "standalone"
out.mkdir(exist_ok=True)
for name in PAGES:
    src = ROOT / name
    html = build_page(src.read_text())
    src.write_text(html)
    (out / name).write_text(standalone(html))
    print(f"{name}: {len(html.encode()) // 1024} KB · standalone/{name}: {(out / name).stat().st_size // 1024} KB")
