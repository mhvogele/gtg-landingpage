# GTG – Landingpage · Arbeitsstand 30.11.2026

## Dateien
- `index.html` – Startseite (Bilder aus `img/`, CSS `gtg.css`, JS `gtg.js`) → **diese Dateien für die Live-Website verwenden**
- `automotive.html` – Unterseite Geschäftsbereich Automotive (nach Screendesign 2)
- `partials/` – gemeinsame Bausteine: SVG-Sprite (Logo, Icons) und Footer
- `standalone/` – beide Seiten als eigenständige Einzeldateien (CSS, JS, Bilder eingebettet) zum Versenden/Präsentieren
- `img/` – Bildmotive (WebP), Favicon, og:image
- `tools/build.py` – fügt Partials ein und erzeugt `standalone/` → nach jeder Änderung ausführen: `python3 tools/build.py`
- `tools/platzhalterbilder.py` – erzeugt die vorläufigen Bildmotive
- `tools/gtg-logo-symbol.svg` – GTG-Logo als Vektor (aus „GTG_grafische_Firmenstruktur_Logokonzeption.pdf“)

## Design (verbindlich nach Screendesign – nicht abweichen)
- Schrift: Figtree (300–700), Headlines 400, Labels Versalien mit Unterstrich
- Farben: GTG-Gelb #efe70e, Schwarz, Weiß, Hellgrau #f8f8f8
- Max. Inhaltsbreite 1440 px, Seitenrand 25–70 px
- Gelbe Fortschrittslinie am unteren Rand von Hero (Slider-Fortschritt), Innovation, FAQ, One group (scrollabhängig)

## Funktionen
- Header transparent über dem Hero, beim Scrollen 50 % Schwarz + Unschärfe; Burger öffnet Vollbild-Menü
- Hero-Slider mit 5 Slides (01 / 05), Autoplay, Pause bei Hover/Fokus, Wischen auf Touch
- Seitliche Schnellkontakte (Mail, Telefon, Sprache), auf dem Handy unten rechts
- Geschäftsbereich-Kacheln: Beschreibung erscheint bei Hover (Touch: immer sichtbar)
- Key Facts zählen hoch; Innovation-Bild mit Parallax; Einblenden beim Scrollen
- Alle Animationen aus bei „Bewegung reduzieren“
- FAQ als `<details>` (ohne JS bedienbar), nur eine Antwort gleichzeitig offen
- SEO: Meta, canonical, og/Twitter, JSON-LD (Organization; FAQPage auf Automotive), Alt-Texte, Bildgrößen gesetzt
- Sprache: Seite `lang="de"`, englische Claims mit `lang="en"` ausgezeichnet

## Offene Punkte
1. **Bilder:** In `img/` liegen vorläufige, generierte Motive. Finale Renderings/Fotos (Caravan, Zug, Fassade, Fahrzeug, Standort-Luftbilder, Glasfassade) mit gleichem Dateinamen und Seitenverhältnis ersetzen, danach `python3 tools/build.py`.
2. **Links:** Unterseiten von gtg.eu (Work for us, History, Sustainability, Quality & Certifications, Locations, Network, Applications, Imprint, Data security, Terms & Conditions, Sprachversionen, Social-Media-Profile) zeigen vorerst auf https://www.gtg.eu.
3. **URLs:** canonical/og:url vorläufig https://www.gtg.eu/ und /automotive.
4. **FAQ Automotive:** Fragen/Antworten aus den gelieferten Texten formuliert – bitte fachlich freigeben.
5. Erfahrung: Key Facts „40+ Years“ vs. Footer „45 Jahre Erfahrung“ – bewusst so geliefert, ggf. vereinheitlichen.
