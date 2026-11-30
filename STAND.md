# GTG – temporäre Website · Arbeitsstand 30.11.2026

## Dateien
- `index.html` – Startseite: Hero (Key Visual, „Website under construction“), What we do, FAQ, Kontakt, Footer; seitliche Schnellkontakte (Kontakt, Telefon, E-Mail)
- `imprint.html`, `privacy.html` – Impressum und Datenschutzerklärung (englisch, `noindex`)
- `gtg.css` – Quell-Stylesheet; wird per Build minifiziert **inline** in alle Seiten geschrieben
- `gtg.js` – Header, Einblendungen, FAQ
- `fonts/` – Figtree lokal (keine Google-Fonts-Verbindung, keine Cookies)
- `img/` – responsive Bildvarianten (`-<breite>.webp`), og:image, Favicon, Apple-Touch-Icon, Logo-PNG
- `img/master/` – Masterbilder (nicht hochladen) → `python3 tools/bildgroessen.py` erzeugt die Varianten
- `partials/` – SVG-Sprite (Logo, Icons) und Footer
- `robots.txt`, `sitemap.xml`, `llms.txt` – Suchmaschinen und KI-Crawler
- `.htaccess` – HTTPS, Komprimierung, Caching, Sicherheits-Header (Apache)
- `standalone/` – alle Seiten als Einzeldateien zum Versenden/Präsentieren
- `tools/build.py` – nach jeder Änderung ausführen: `python3 tools/build.py`

## Live stellen
Hochladen: `index.html`, `imprint.html`, `privacy.html`, `gtg.js`, `fonts/`, `img/` (ohne `img/master/`), `robots.txt`, `sitemap.xml`, `llms.txt`, `.htaccess`.

## Qualität (Lighthouse, 30.11.2026, lokal)
Startseite mobil + Desktop: Performance 100 · Accessibility 100 · Best Practices 100 · SEO 100 (LCP mobil 1,5 s, CLS 0).
Responsive geprüft 320–1920 px: kein horizontales Scrollen, keine Konsolenfehler.
Offen nur serverseitig: Komprimierung und Cache-Header → `.htaccess` (bei nginx sinngemäß).

## Design
Nach GTG-Screendesign: Figtree, max. 1440 px Inhaltsbreite. Kein Menü, nur das Logo im Header (92 px, Handy 76 px; Footer 170 px).
Farben: Gelb #f0e60b · Schwarz #000000 · Grau #202020 (Fließtext, untere Footer-Leiste).

## Offene Punkte
1. **Impressum:** vollständig mit den Kundendaten (30.11.2026), ins Englische übertragen. Abschnitt „4. Datenschutz“ des alten Haftungsausschlusses verweist jetzt auf die Privacy Policy – der alte Text beschrieb Web-Statistik, die diese Seite nicht einsetzt.
2. **Datenschutz:** Hosting-Anbieter, Speicherdauer der Logfiles, Datenschutzbeauftragter (falls bestellt) ergänzen (gelb markiert). Rechtliche Prüfung empfohlen.
3. Rechtstexte sind auf Englisch (Kundenwunsch); ggf. zusätzlich deutsche Fassung prüfen lassen.
4. Kachelbilder sind die finalen Renderings (30.11.2026). Hero ist das finale Key Visual. Nur der FAQ-Hintergrund ist noch ein generiertes Motiv – bei Bedarf durch finales Bild ersetzen (gleicher Dateiname).
5. Domain: canonical/og:url auf https://www.gtg.eu/ gesetzt.
