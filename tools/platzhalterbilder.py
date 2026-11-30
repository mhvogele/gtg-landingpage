"""Erzeugt die vorläufigen Bildmotive für die GTG-Landingpage.

Die finalen Fotos/Renderings ersetzen diese Dateien 1:1 (gleicher Dateiname,
gleiches Seitenverhältnis). Aufruf: python3 tools/platzhalterbilder.py
"""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "img"
OUT.mkdir(exist_ok=True)
YEL = (239, 231, 14)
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


def canvas(w, h, ss=2):
    return Image.new("RGB", (w * ss, h * ss), (0, 0, 0)), ss


def glow(img, cx, cy, r, color=(60, 60, 60)):
    w, h = img.size
    y, x = np.mgrid[0:h, 0:w]
    d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r
    g = np.clip(1 - d, 0, 1) ** 2
    arr = np.asarray(img).astype(np.float32)
    arr += g[..., None] * np.array(color, np.float32)
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


def finish(img, ss, blur=0):
    if blur:
        img = img.filter(ImageFilter.GaussianBlur(blur))
    return img.resize((img.width // ss, img.height // ss), Image.LANCZOS)


def facade(w, h, tint=(255, 255, 255), bg=None, accent=False):
    """Fassade in Froschperspektive als Drahtgitter (Glazing)."""
    img, ss = canvas(w, h)
    W, H = img.size
    if bg:
        img = Image.new("RGB", (W, H), bg)
    img = glow(img, W * .62, H * .1, W * .5, (45, 45, 45))
    d = ImageDraw.Draw(img)
    vx, vy = W * .62, -H * .15
    base_l, base_r = -W * .1, W * 1.3
    for i in range(46):
        t = i / 45
        bx = base_l + (base_r - base_l) * t
        d.line([(bx, H * 1.05), (vx, vy)], fill=tint + (0,) if False else tint, width=ss)
    for j in range(1, 34):
        s = (j / 33) ** 1.9
        yy = vy + (H * 1.05 - vy) * s
        xl = vx + (base_l - vx) * s
        xr = vx + (base_r - vx) * s
        d.line([(xl, yy), (xr, yy)], fill=tuple(int(c * .7) for c in tint), width=ss)
    if accent:
        d.line([(0, H * .35), (W * .55, H * .62)], fill=YEL, width=ss * 2)
    return finish(img, ss, .6)


def plexus(w, h, n=70, accent=False):
    """Punkt-Linien-Netz (Industrial)."""
    img, ss = canvas(w, h)
    W, H = img.size
    img = glow(img, W * .5, H * .5, W * .6, (35, 35, 35))
    d = ImageDraw.Draw(img)
    pts = [(random.uniform(0, W), random.uniform(0, H)) for _ in range(n)]
    for i, p in enumerate(pts):
        for q in pts[i + 1:]:
            dist = math.dist(p, q)
            if dist < W * .2:
                c = int(150 * (1 - dist / (W * .2)))
                d.line([p, q], fill=(c, c, c), width=ss)
    for p in pts:
        d.ellipse([p[0] - 2 * ss, p[1] - 2 * ss, p[0] + 2 * ss, p[1] + 2 * ss], fill=(220, 220, 220))
    # stilisierte Anlage als Drahtgitter-Quader
    for k in range(5):
        x0, y0 = W * (.18 + k * .13), H * (.42 + k * .03)
        bw, bh = W * .11, H * (.12 + .04 * (k % 2))
        off = W * .03
        box = [(x0, y0), (x0 + bw, y0), (x0 + bw, y0 + bh), (x0, y0 + bh)]
        top = [(x + off, y - off) for x, y in box]
        col = YEL if (accent and k == 2) else (235, 235, 235)
        d.line(box + [box[0]], fill=col, width=ss * 2)
        d.line(top + [top[0]], fill=col, width=ss)
        for a, b in zip(box, top):
            d.line([a, b], fill=col, width=ss)
    return finish(img, ss, .5)


def vehicle(w, h, accent=True):
    """Fahrzeug-Silhouette als Drahtgitter (Automotive)."""
    img, ss = canvas(w, h)
    W, H = img.size
    img = glow(img, W * .5, H * .62, W * .55, (55, 55, 55))
    d = ImageDraw.Draw(img)
    cx, cy, L = W * .5, H * .62, W * .78
    # Karosserie als Kurvenzug
    prof = [(-.5, .02), (-.47, -.06), (-.3, -.1), (-.14, -.22), (.1, -.24), (.26, -.12), (.47, -.08), (.5, .0), (.47, .05), (-.48, .05)]
    for k in range(9):
        sc = 1 - k * .012
        dy = k * H * .006
        pts = [(cx + x * L * sc, cy + y * L * sc + dy) for x, y in prof]
        col = (230, 230, 230) if k in (0, 8) else (110, 110, 110)
        d.line(pts + [pts[0]], fill=col, width=ss * (2 if k in (0, 8) else 1))
    for i in range(14):
        x = cx + (-.48 + i * .072) * L
        d.line([(x, cy - .2 * L * math.sin(math.pi * (i / 13))), (x, cy + .05 * L)], fill=(90, 90, 90), width=ss)
    for wx in (-.31, .3):
        r = L * .085
        x, y = cx + wx * L, cy + .05 * L
        for rr in (r, r * .75, r * .4):
            d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=(230, 230, 230), width=ss * 2)
    if accent:
        d.line([(cx - .3 * L, cy - .1 * L), (cx - .14 * L, cy - .22 * L), (cx + .1 * L, cy - .24 * L), (cx + .26 * L, cy - .12 * L)], fill=YEL, width=ss * 3)
        d.line([(0, cy - .18 * L), (cx - .3 * L, cy - .1 * L)], fill=YEL, width=ss)
    # Bodenreflexion
    d.ellipse([cx - .5 * L, cy + .06 * L, cx + .5 * L, cy + .11 * L], outline=(70, 70, 70), width=ss)
    return finish(img, ss, .5)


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


def glass(w, h):
    """Grüne Glasfassade mit Baumkrone (Innovation)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    g = np.stack([20 + 40 * x / w, 70 + 90 * (x / w) + 30 * (1 - y / h), 55 + 60 * x / w], -1)
    img = Image.fromarray(g.clip(0, 255).astype(np.uint8))
    img = glow(img, w * .78, h * .12, w * .35, (90, 120, 40))
    ss = 1
    d = ImageDraw.Draw(img)
    vx, vy = w * .7, -h * 2
    for i in range(40):
        bx = -w * .4 + i * w * .05
        d.line([(bx, h), (vx + (bx - vx) * .2, vy)], fill=(15, 45, 35), width=3)
    for j in range(16):
        yy = h * (j / 15) ** 1.4
        d.line([(0, yy), (w * .62, yy - h * .05)], fill=(15, 50, 38), width=2)
    for j in range(12):
        yy = h * .55 + j * h * .04
        d.line([(w * .62, yy), (w, yy - h * .2 + j * 6)], fill=(20, 70, 55), width=2)
    return img.filter(ImageFilter.GaussianBlur(.6))


def site(w, h, seed=5):
    """Abstrakte Standort-Draufsicht (About)."""
    rng = random.Random(seed)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    base = np.stack([70 + 30 * y / h, 105 + 30 * y / h, 60 + 10 * x / w], -1)
    img = Image.fromarray(base.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    d.polygon([(0, h * .55), (w, h * .35), (w, h * .45), (0, h * .7)], fill=(120, 120, 115))
    for _ in range(9):
        bx, by = rng.uniform(.05, .8) * w, rng.uniform(.1, .75) * h
        bw, bh = rng.uniform(.12, .28) * w, rng.uniform(.08, .18) * h
        d.rectangle([bx, by, bx + bw, by + bh], fill=(205, 205, 200))
        d.rectangle([bx, by + bh, bx + bw, by + bh + 8], fill=(150, 60, 50))
    for _ in range(40):
        tx, ty, r = rng.uniform(0, w), rng.uniform(0, h), rng.uniform(10, 26)
        d.ellipse([tx - r, ty - r, tx + r, ty + r], fill=(45, rng.randint(75, 100), 40))
    return img.filter(ImageFilter.GaussianBlur(1.2))


def tint(img, color, amount=.55):
    arr = np.asarray(img.convert("RGB")).astype(np.float32)
    lum = arr.mean(-1, keepdims=True) / 255
    col = np.array(color, np.float32)
    out = arr * (1 - amount) + (lum * col + (1 - lum) * col * .25) * amount
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


# Hero-Slider (16:9)
hero = ribs(1920, 1080)
save(hero, "gtg-gummiprofile-hero")
hero.convert("RGB").resize((1200, 630)).save(OUT / "gtg-gummiprofile-hero-og.jpg", quality=82)
save(vehicle(1920, 1080), "gtg-automotive-dichtungsloesungen-hero")
save(facade(1920, 1080), "gtg-glazing-fassade-hero")
save(glass(1920, 1080), "gtg-innovation-nachhaltige-werkstoffe")
save(site(1920, 1080), "gtg-standort-gundelfingen-luftbild")

# Geschäftsbereich-Kacheln (1:1)
save(vehicle(900, 900, accent=False), "gtg-automotive-gummiloesungen")
save(facade(900, 900), "gtg-glazing-fenster-fassaden-dichtungen")
save(plexus(900, 900), "gtg-industrial-komponenten")

# Bildstapel "One group" (3:1)
save(tint(vehicle(1200, 400, accent=False), (240, 200, 30), .6), "gtg-markt-automotive")
save(tint(facade(1200, 400), (60, 110, 200), .6), "gtg-markt-glazing")
save(tint(plexus(1200, 400, 40), (230, 150, 110), .55), "gtg-markt-industrial")
for i, s in enumerate((11, 12, 13), 1):
    save(site(1200, 400, s), f"gtg-standorte-europa-{i}")

# Dunkle Sektionshintergründe
save(swoosh(1920, 900), "gtg-dichtungsprofil-schwung", q=70)
save(swoosh(1920, 900, seed=9).transpose(Image.FLIP_LEFT_RIGHT), "gtg-dichtungsprofil-schwung-2", q=70)

# Automotive-Unterseite: Bildraster
save(vehicle(900, 900), "gtg-automotive-karosserie-dichtungen")
save(vehicle(900, 500), "gtg-automotive-tuerdichtung")
save(facade(900, 500, accent=True), "gtg-automotive-glasdichtung")
save(plexus(1500, 650, 45, accent=True), "gtg-automotive-caravan-dichtsysteme")
