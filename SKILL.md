---
name: "Anschreiben Generator"
description: "Generates a strict DIN 5008 formatted German cover letter PDF from a configuration file and a text body."
---

# Skill: Anschreiben Generator

**Context:** The user applies for jobs/apprenticeships in Germany (Ausbildung, etc.) and needs cover letters (Anschreiben) that strictly comply with DIN 5008 standards. This skill allows an AI agent to use the existing generation pipeline to convert generated motivation letters into perfectly formatted, ready-to-send PDF files.

## Folder
The generator is located at:
`/Users/hak/Projects/Others/Geçmiş Projeler/Anschreiben_Generator/`

## How it Works

This generator relies on two input files:
1. A JSON configuration file containing sender, recipient, and formatting settings.
2. A plain text file with specific metadata tags for the letter content.

The output is a `Bewerbung_Anschreiben_{Sender_Name}.pdf` file in the generator directory.

---

### Step 1: Create the Input Files

If the user asks you to write an application/cover letter, generate the letter content and recipient data, then save them as temporary files (e.g., `/tmp/current_config.json` and `/tmp/current_motivation.txt`).

**Config File Structure (`--config`)**
```json
{
  "sender": {
    "name": "Max Mustermann",
    "street": "Musterstraße 123",
    "city": "12345 Musterstadt",
    "phone": "+49 152 12345678",
    "email": "max.mustermann@example.com",
    "linkedin": "linkedin.com/in/mustermann",
    "github": "github.com/mustermann"
  },
  "recipient": {
    "company": "Tech Company GmbH",
    "contact_person": "Frau Anna Schmidt",
    "street": "Innovationsallee 42",
    "city": "80807 München"
  },
  "date": "15. Mai 2026",
  "anlagen": [
    "Lebenslauf",
    "Zeugnisse",
    "Projektportfolio"
  ],
  "font": {
    "family": "\"Segoe UI\", Arial, Helvetica, sans-serif",
    "size": 11
  },
  "settings": {
    "din_form": "B",
    "force_single_page": true,
    "signature": {
      "scale": 15
    },
    "layout": {
      "debug_colors": false,
      "page_margin_top": "45mm",
      "page_margin_bottom": "20mm",
      "page_margin_left": "25mm",
      "page_margin_right": "20mm",
      "margin_top_recipient": "4.2em",
      "margin_recipient_to_date": "2.8em",
      "margin_date_to_content": "2.8em"
    }
  }
}
```

**Key Settings Reference:**

| Setting | Values | Description |
|---|---|---|
| `din_form` | `"A"` or `"B"` | Form A = 27mm top margin (more text space). Form B = 45mm top margin (envelope-window aligned). |
| `force_single_page` | `true`/`false` | When true, JavaScript dynamically reduces font size to fit everything on one page. Minimum font: **10pt**. |
| `signature.scale` | Number (%) | Scale the signature image. A raw photo at 15% usually looks right. |
| `debug_colors` | `true`/`false` | Renders colored borders on each layout block for visual debugging. |

**Motivation Text File Structure (`--motivation`)**
The file MUST use the exact string sequence headers before each block.
```text
BETREFF: Bewerbung als Software Engineer
ANREDE: Sehr geehrter Herr Mustermann,
TEXT:
First paragraph here. Each paragraph is separated by a blank line.

Here is the second paragraph.

Here is the third paragraph.

GRUSS: Mit freundlichen Grüßen,
```

*(Note: The `ANLAGEN:` tag is NOT used in the text file. Attachments are defined in the JSON config.)*

---

### Step 2: Execute Generator

Run the generator script via terminal. Use the generator folder as your working directory.

```bash
cd "/Users/hak/Projects/Others/Geçmiş Projeler/Anschreiben_Generator/"
python3 generate_anschreiben.py --config /tmp/current_config.json --motivation /tmp/current_motivation.txt
```

---

## DIN 5008 Compliance Rules (CRITICAL)

The AI agent **MUST** follow these rules when generating content for this tool:

### Word Count Limits
| Word Count | Font Size | Verdict |
|---|---|---|
| **250 words** | 11pt (no scaling) | ⭐ **Ideal** |
| **300 words** | 10.5pt | ✔ Good |
| **350 words** | 10pt (minimum floor) | ⚠ Absolute maximum |
| **400+ words** | Overflows at 10pt | ❌ Will not fit |

> **Maximum usable word count: ~350 words** (with `force_single_page: true` and `din_form: "B"`).
> If using Form A (`din_form: "A"`, 27mm top), approximately 50 more words can fit.

### Typography Rules
- **Font size:** All elements (sender, recipient, date, body text) must use a uniform 11pt. The minimum allowed is **10pt**.
- **Bold:** The **ONLY** element that should be bold is the **Betreff** (subject line). Nothing else.
- **No ALL CAPS:** Names and company names must use proper case (e.g., "Max Mustermann", NOT "MAX MUSTERMANN").
- **Text alignment:** Body text MUST be **left-aligned** (Linksbündig/Flattersatz). Never use `justify`.
- **Date format:** Alphanumeric German format (e.g., "3. Mai 2026"), not numeric.

### Spacing Rules (Leerzeilen / Empty Lines)
The spacing between document blocks uses proportional `em` units (1 empty line ≈ 1.4em):
- Sender → Recipient: 3 empty lines (4.2em)
- Recipient → Date: 2 empty lines (2.8em)
- Date → Content: 2 empty lines (2.8em)
- Betreff → Anrede: 2 empty lines (2.8em)
- Anrede → Text: 1 empty line (1.4em)
- Between paragraphs: 1 empty line (1.4em)
- Text → Closing: 1 empty line (1.4em)
- Closing → Signature: 3 empty lines (4.2em)

### Recipient Address Format
Order: Company Name, (optional: z. Hd. Herr/Frau [Name]), Street + Number, PLZ + City.
No bold, no ALL CAPS in addresses.

---

## Constraints & Important Notes

- **Signatures:** The template expects a file named `unterschrift.png`, `.jpg`, or `.jpeg` in the generator directory. White backgrounds are automatically blended via CSS `mix-blend-mode: multiply`.
- **Paths:** After generation, the resulting PDF is saved in the generator folder named based on `sender.name` (e.g., `Bewerbung_Anschreiben_Max_Mustermann.pdf`).
- **Dependencies:** Requires `playwright` (`pip install playwright && playwright install chromium`).

## Final Delivery
Inform the user that the PDF has been generated and provide the absolute path to the resulting file.
