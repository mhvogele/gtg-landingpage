"""Erzeugt responsive Bildvarianten (srcset) aus den Masterbildern in img/master/.

Für jedes Motiv entstehen img/<name>-<breite>.webp in den unten definierten Breiten.
Neues/finales Bild: Master in img/master/ ersetzen (gleicher Name), dann
    python3 tools/bildgroessen.py && python3 tools/build.py
img/master/ wird nicht hochgeladen (nur für die Erzeugung).
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MASTER = ROOT / "img" / "master"
OUT = ROOT / "img"

# Motiv -> (Breiten, WebP-Qualität)
SIZES = {
    "gtg-hero-automotive-glazing": ((800, 1280, 1920), 78),
    "gtg-automotive-gummiloesungen": ((480, 760, 1000), 74),
    "gtg-glazing-fenster-fassaden-dichtungen": ((480, 760, 1000), 66),
    "gtg-industrial-komponenten": ((480, 760, 1000), 74),
    "gtg-standort-gundelfingen-luftbild": ((640, 1000, 1600), 74),
    "gtg-dichtungsprofil-schwung": ((960, 1920), 70),
}

for name, (widths, q) in SIZES.items():
    src = next(MASTER.glob(name + ".*"))
    im = Image.open(src).convert("RGB")
    for w in widths:
        w2 = min(w, im.width)
        h2 = round(im.height * w2 / im.width)
        out = OUT / f"{name}-{w}.webp"
        im.resize((w2, h2), Image.LANCZOS).save(out, "WEBP", quality=q, method=6)
        print(f"{out.name:52} {w2}x{h2}  {out.stat().st_size // 1024} KB")
