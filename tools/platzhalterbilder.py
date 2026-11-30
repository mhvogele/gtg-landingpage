"""Erzeugt die vorläufigen Bildmotive für die GTG-Landingpage.

Finale Motive ersetzen diese Dateien 1:1 (gleicher Dateiname,
gleiches Seitenverhältnis). Aufruf: python3 tools/platzhalterbilder.py
"""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "img"
OUT.mkdir(exist_ok=True)
YEL = (240, 230, 11)
random.seed(7)


def save(img, name, q=78):
    img = img.convert("RGB")
    img.save(OUT / f"{name}.webp", "WEBP", quality=q, method=6)
    print(name, img.size)


def vignette(w, h, strength=0.75):
    y, x = np.mgrid[0:h, 0:w]
    d = np.sqrt(((x - w * .55) / w) ** 2 + ((y - h * .45) / h) ** 2)
    return np.clip(1 - d * strength, 0, 1)


def ribs(w, h, angle=-28, seed=1):
    """Schwarze Gummiprofile, diagonal – Motiv des Hero-Screendesigns."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    a = math.radians(angle)
    u = x * math.sin(a) + y * math.cos(a)
    # unregelmäßige Profilbreiten
    edges = np.cumsum(rng.uniform(26, 120, 200)) - 400
    idx = np.searchsorted(edges, u)
    idx = np.clip(idx, 1, len(edges) - 1)
    lo, hi = edges[idx - 1], edges[idx]
    t = (u - lo) / (hi - lo)
    shape = np.clip(np.sin(np.clip(t, 0, 1) * math.pi), 0, 1) ** 1.6
    spec = np.exp(-((t - .32) ** 2) / .004) * .9
    tone = rng.uniform(.25, 1, len(edges))[idx]
    lum = (shape * .28 + spec * .55) * tone
    lum *= vignette(w, h, .9) * .9 + .1
    lum += rng.normal(0, .012, lum.shape)
    v = np.clip(lum * 255, 0, 255).astype(np.uint8)
    rgb = np.stack([v * 1.0, v * .97, v * .95], -1).clip(0, 255).astype(np.uint8)
    return Image.fromarray(rgb)


def swoosh(w, h, seed=3):
    """Große, weiche Dichtungsprofil-Schwünge für die dunklen Sektionen."""
    img = Image.new("L", (w, h), 0)
    rng = random.Random(seed)
    for k in range(5):
        layer = Image.new("L", (w, h), 0)
        d = ImageDraw.Draw(layer)
        x0 = w * (.25 + .14 * k)
        pts = []
        for i in range(60):
            t = i / 59
            x = x0 + w * .38 * math.sin(t * math.pi * .9 + k * .3)
            y = -h * .1 + h * 1.2 * t
            pts.append((x, y))
        width = int(w * rng.uniform(.03, .07))
        d.line(pts, fill=rng.randint(40, 75), width=width, joint="curve")
        layer = layer.filter(ImageFilter.GaussianBlur(width * .25))
        hl = Image.new("L", (w, h), 0)
        ImageDraw.Draw(hl).line([(x - width * .25, y) for x, y in pts], fill=rng.randint(70, 110), width=max(2, width // 8), joint="curve")
        hl = hl.filter(ImageFilter.GaussianBlur(width * .08))
        img = Image.fromarray(np.maximum(np.asarray(img), np.maximum(np.asarray(layer), np.asarray(hl))))
    return Image.merge("RGB", [img, img, img])


# Hero (16:9) + og:image
hero = ribs(1920, 1080)
save(hero, "gtg-gummiprofile-hero")
hero.convert("RGB").resize((1200, 630)).save(OUT / "gtg-gummiprofile-hero-og.jpg", quality=82)

# FAQ-Hintergrund
save(swoosh(1920, 900), "gtg-dichtungsprofil-schwung", q=70)
