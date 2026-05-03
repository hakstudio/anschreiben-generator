# Anschreiben Generator (Cover Letter Generator)

🌍 [English](README.md) | [Deutsch](README.de.md) | [Türkçe](README.tr.md)

A tool to automatically generate professional, strictly **DIN 5008** compliant cover letters for the German job market (Ausbildung, internships, or generic job applications). The tool uses modern HTML/CSS layout and Playwright for pixel-perfect PDF conversion.

## DIN 5008 Compliance

This generator strictly enforces the following DIN 5008 standards:

- **Form A** (27mm top margin) and **Form B** (45mm top margin — default) support via `din_form` config.
- **Uniform 11pt font** across all elements (sender, recipient, date, body). Minimum allowed: **10pt**.
- **Left-aligned text** (Linksbündig/Flattersatz) — justified text is not DIN 5008 compliant.
- **Bold only on the subject line** (Betreff). No bold or ALL CAPS on names/addresses.
- **Hierarchical spacing** using empty line logic (Leerzeilen), not fixed millimetre gaps.
- **Automatic single-page fitting** via JavaScript font scaling (floor: 10pt).

### Word Count Limits (Single Page)

| Words | Font Size | Verdict |
|---|---|---|
| 250 | 11pt (no scaling) | ⭐ Ideal |
| 300 | 10.5pt | ✔ Good |
| 350 | 10pt (minimum) | ⚠ Maximum |
| 400+ | Overflows | ❌ Won't fit |

## Setup & Usage

**Important:** The project uses `.example` files so your personal information is never accidentally tracked by Git.

### 1. Create the Config File
```bash
cp config.example.json config.json
```
Open `config.json` and fill in your actual details:
- **`sender`**: Your name, address, phone, email, and optionally GitHub/LinkedIn.
- **`recipient`**: The company name, contact person, and address. Use proper case (not ALL CAPS).
- **`date`**: Alphanumeric German date format (e.g., "15. Mai 2026").
- **`anlagen`**: A list of attachments (e.g., Lebenslauf, Zeugnisse).
- **`font`**: Font family and size (default: 11pt).
- **`settings.din_form`**: `"A"` (27mm top) or `"B"` (45mm top, default).
- **`settings.force_single_page`**: `true` to auto-scale text to fit one page.

### 2. Create the Motivation Text
```bash
cp motivation.example.txt motivation.txt
```
Open `motivation.txt` and write your cover letter using these tags:
- **`BETREFF:`** Subject line (rendered bold — the only bold element).
- **`ANREDE:`** Salutation (e.g., "Sehr geehrte Damen und Herren,").
- **`TEXT:`** Main body. Blank lines create new paragraphs.
- **`GRUSS:`** Sign-off (e.g., "Mit freundlichen Grüßen,").

### 3. Add Your Signature
- Save your signature as **`unterschrift.png`**, **`.jpg`**, or **`.jpeg`** in this folder.
- **Pro Feature:** No need to remove the white background! CSS `mix-blend-mode: multiply` automatically makes white transparent.

### 4. Generate the PDF
Requires Playwright (`pip install playwright && playwright install chromium`):
```bash
python3 generate_anschreiben.py
```
Custom input files:
```bash
python3 generate_anschreiben.py --config alt_config.json --motivation alt_text.txt
```

A perfectly formatted PDF (e.g., `Bewerbung_Anschreiben_Max_Mustermann.pdf`) will be generated.
