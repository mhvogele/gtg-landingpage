# GTG – temporäre Website · Arbeitsstand 30.11.2026

## Dateien
- `index.html` – Startseite: Hero („Website under construction“), What we do (3 Geschäftsbereiche, ohne Links), FAQ, Kontakt, Footer
- `imprint.html`, `privacy.html` – Impressum und Datenschutzerklärung (englisch, `noindex`)
- `gtg.css`, `gtg.js` – gemeinsames Styling und Skript (Header, Einblendungen, FAQ)
- `fonts/` – Figtree lokal eingebunden (keine Verbindung zu Google Fonts → keine Drittanbieter, keine Cookies)
- `img/` – Luftbild Standort Gundelfingen (Kontakt-Section), Hero-Key-Visual (Auto + Fassade, Logo-Bereich geschwärzt – Logo und Tagline liegen als SVG/Text darüber), drei Geschäftsbereich-Kacheln, FAQ-Hintergrund, og:image (Key Visual mit Logo), Favicon
- `partials/` – SVG-Logo und Footer, werden per Build in alle Seiten eingesetzt
- `standalone/` – alle drei Seiten als Einzeldateien mit eingebettetem CSS, JS, Schrift und Bildern
- `tools/build.py` – nach jeder Änderung ausführen: `python3 tools/build.py`
- `tools/platzhalterbilder.py` – erzeugt Hero-Motiv und FAQ-Hintergrund neu
- `tools/gtg-logo-symbol.svg` – GTG-Logo als Vektor (aus der Logokonzeption)

## Live stellen
Hochladen: `index.html`, `imprint.html`, `privacy.html`, `gtg.css`, `gtg.js`, `fonts/`, `img/`.

## Design
Nach GTG-Screendesign: Figtree, max. 1440 px Inhaltsbreite. Kein Menü, nur das Logo im Header (92 px, Handy 76 px; Footer 170 px).
Farben: Gelb #f0e60b · Schwarz #000000 · Grau #202020 (Fließtext, untere Footer-Leiste).

## Offene Punkte
1. **Impressum:** vollständig mit den Kundendaten (30.11.2026), ins Englische übertragen. Abschnitt „4. Datenschutz“ des alten Haftungsausschlusses verweist jetzt auf die Privacy Policy – der alte Text beschrieb Web-Statistik, die diese Seite nicht einsetzt.
2. **Datenschutz:** Hosting-Anbieter, Speicherdauer der Logfiles, Datenschutzbeauftragter (falls bestellt) ergänzen (gelb markiert). Rechtliche Prüfung empfohlen.
3. Rechtstexte sind auf Englisch (Kundenwunsch); ggf. zusätzlich deutsche Fassung prüfen lassen.
4. Kachelbilder sind die finalen Renderings (30.11.2026). Hero ist das finale Key Visual. Nur der FAQ-Hintergrund ist noch ein generiertes Motiv – bei Bedarf durch finales Bild ersetzen (gleicher Dateiname).
5. Domain: canonical/og:url auf https://www.gtg.eu/ gesetzt.
