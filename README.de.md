# Anschreiben Generator

🌍 [English](README.md) | [Deutsch](README.de.md) | [Türkçe](README.tr.md)

Ein Tool zur automatischen Generierung von professionellen, exakt nach **DIN 5008** formatierten Anschreiben für den deutschen Arbeitsmarkt (Ausbildungsplätze, Praktika oder generelle Bewerbungen). Das Tool nutzt flexibles HTML/CSS und Playwright für den perfekten PDF-Export.

## DIN 5008 Konformität

Dieser Generator setzt folgende DIN 5008 Standards strikt um:

- **Form A** (27 mm Kopfabstand) und **Form B** (45 mm Kopfabstand — Standard) über die Einstellung `din_form`.
- **Einheitliche Schriftgröße 11 pt** für alle Elemente (Absender, Empfänger, Datum, Text). Minimum: **10 pt**.
- **Linksbündiger Text** (Flattersatz) — Blocksatz ist nicht DIN-5008-konform.
- **Fettdruck nur beim Betreff.** Keine Fettschrift oder Großbuchstaben bei Namen/Adressen.
- **Hierarchische Abstände** über Leerzeilen-Logik (em-Einheiten), nicht über feste Millimeter-Abstände.
- **Automatische Einzelseiten-Anpassung** via JavaScript-Schriftverkleinerung (Untergrenze: 10 pt).

### Wortanzahl-Grenzen (Einzelseite)

| Wörter | Schriftgröße | Bewertung |
|---|---|---|
| 250 | 11 pt (keine Skalierung) | ⭐ Ideal |
| 300 | 10,5 pt | ✔ Gut |
| 350 | 10 pt (Minimum) | ⚠ Maximum |
| 400+ | Überlauf | ❌ Passt nicht |

## Einrichtung & Nutzung

**Wichtig:** Das Projekt verwendet `.example`-Dateien, damit persönliche Daten niemals von Git erfasst werden.

### 1. Konfigurationsdatei erstellen
```bash
cp config.example.json config.json
```
Öffne `config.json` und trage deine Daten ein:
- **`sender`**: Name, Adresse, Telefon, E-Mail und optional GitHub/LinkedIn.
- **`recipient`**: Firmenname, Ansprechpartner und Adresse. Großschreibung nur am Wortanfang (nicht KOMPLETT GROß).
- **`date`**: Alphanumerisches Datumsformat (z. B. "15. Mai 2026").
- **`anlagen`**: Liste der Anlagen (z. B. Lebenslauf, Zeugnisse).
- **`font`**: Schriftfamilie und -größe (Standard: 11 pt).
- **`settings.din_form`**: `"A"` (27 mm oben) oder `"B"` (45 mm oben, Standard).
- **`settings.force_single_page`**: `true` um Text automatisch auf eine Seite anzupassen.

### 2. Motivationstext erstellen
```bash
cp motivation.example.txt motivation.txt
```
Schreibe deinen Text mit folgenden Tags:
- **`BETREFF:`** Betreff (wird fett dargestellt — das einzige fettgedruckte Element).
- **`ANREDE:`** Begrüßung (z. B. "Sehr geehrte Damen und Herren,").
- **`TEXT:`** Hauptteil — Leerzeilen erzeugen neue Absätze.
- **`GRUSS:`** Schlussformel (z. B. "Mit freundlichen Grüßen,").

### 3. Unterschrift hinzufügen
- Speichere als **`unterschrift.png`**, **`.jpg`** oder **`.jpeg`** im Projektordner.
- **Pro-Feature:** Weißer Hintergrund wird automatisch via `mix-blend-mode: multiply` transparent.

### 4. PDF generieren
Voraussetzung: Playwright (`pip install playwright && playwright install chromium`):
```bash
python3 generate_anschreiben.py
```
Eigene Eingabedateien:
```bash
python3 generate_anschreiben.py --config firmax_config.json --motivation firmax_motivation.txt
```

Ein perfektes PDF (z. B. `Bewerbung_Anschreiben_Max_Mustermann.pdf`) wird im Projektordner erstellt.
