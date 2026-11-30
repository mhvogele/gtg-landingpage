# GTG – temporäre Website · Arbeitsstand 30.11.2026

## Dateien
- `index.html` – Startseite: Hero („Website under construction“), FAQ, Kontakt, Footer
- `imprint.html`, `privacy.html` – Impressum und Datenschutzerklärung (englisch, `noindex`)
- `gtg.css`, `gtg.js` – gemeinsames Styling und Skript (Header, Einblendungen, FAQ)
- `fonts/` – Figtree lokal eingebunden (keine Verbindung zu Google Fonts → keine Drittanbieter, keine Cookies)
- `img/` – Hero-Motiv, FAQ-Hintergrund, og:image, Favicon (GTG-Logo)
- `partials/` – SVG-Logo und Footer, werden per Build in alle Seiten eingesetzt
- `standalone/` – alle drei Seiten als Einzeldateien mit eingebettetem CSS, JS, Schrift und Bildern
- `tools/build.py` – nach jeder Änderung ausführen: `python3 tools/build.py`
- `tools/platzhalterbilder.py` – erzeugt Hero-Motiv und FAQ-Hintergrund neu
- `tools/gtg-logo-symbol.svg` – GTG-Logo als Vektor (aus der Logokonzeption)

## Live stellen
Hochladen: `index.html`, `imprint.html`, `privacy.html`, `gtg.css`, `gtg.js`, `fonts/`, `img/`.

## Design
Nach GTG-Screendesign: Figtree, GTG-Gelb #efe70e, Schwarz/Weiß, max. 1440 px Inhaltsbreite. Kein Menü, nur das Logo im Header.

## Offene Punkte
1. **Impressum:** gelb markierte Felder ergänzen – Registergericht + HRA-Nr., Komplementär-GmbH (Name, Sitz, HRB), Geschäftsführer, USt-IdNr., Verantwortlicher nach § 18 MStV. Satz zur Verbraucherschlichtung bestätigen.
2. **Datenschutz:** Hosting-Anbieter, Speicherdauer der Logfiles, Datenschutzbeauftragter (falls bestellt) ergänzen. Rechtliche Prüfung empfohlen.
3. Rechtstexte sind auf Englisch (Kundenwunsch); ggf. zusätzlich deutsche Fassung prüfen lassen.
4. Hero-Motiv und FAQ-Hintergrund sind generierte Motive – bei Bedarf durch finales Bild ersetzen (gleicher Dateiname).
5. Domain: canonical/og:url auf https://www.gtg.eu/ gesetzt.
