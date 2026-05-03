import json
import os
import re
import asyncio
import argparse
from playwright.async_api import async_playwright

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(BASE_DIR, "template.html")

def load_data(config_path, motivation_path):
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)
    
    with open(motivation_path, "r", encoding="utf-8") as f:
        text_content = f.read()

    # Parse motivation.txt
    betreff = re.search(r'BETREFF:\s*(.*)', text_content).group(1).strip()
    anrede = re.search(r'ANREDE:\s*(.*)', text_content).group(1).strip()
    gruss = re.search(r'GRUSS:\s*(.*)', text_content).group(1).strip()
    
    # Text body
    text_match = re.search(r'TEXT:\s*(.*?)(?=\nGRUSS:)', text_content, re.DOTALL)
    if text_match:
        body = text_match.group(1).strip()
    else:
        body = ""

    # Convert body paragraphs to HTML <p> tags
    paragraphs = body.split("\n\n")
    body_html = "\n".join([f"<p>{p.replace(chr(10), '<br>')}</p>" for p in paragraphs if p.strip()])

    return config, betreff, anrede, body_html, gruss

def build_anlagen_html(anlagen_list):
    if not anlagen_list:
        return ""
    html = '<div class="anlagen">\n<div class="anlagen-title">Anlagen</div>\n<ul class="anlagen-list">\n'
    for item in anlagen_list:
        html += f"  <li>{item}</li>\n"
    html += '</ul>\n</div>'
    return html

def generate_html(config, betreff, anrede, body_html, gruss, output_html_path):
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    sender = config.get("sender", {})
    recipient = config.get("recipient", {})
    font_conf = config.get("font", {"family": '"Segoe UI", Arial, Helvetica, sans-serif', "size": 11})
    anlagen_list = config.get("anlagen", [])
    settings = config.get("settings", {})
    
    # 1. Ruecksendeangabe (Entfernt bzw. unsichtbar nach User-Anfrage)
    html = html.replace("{{ RUECKSENDE_ANGABE }}", "")

    # 2. Sender Block
    s_lines = []
    if sender.get("street"): s_lines.append(sender.get("street"))
    if sender.get("city"): s_lines.append(sender.get("city")) # Removed extra <br>
    if sender.get("phone"): s_lines.append(sender.get("phone"))
    if sender.get("email"): s_lines.append(sender.get("email"))
    
    links = []
    if sender.get("github"): links.append(sender.get("github"))
    if sender.get("linkedin"): links.append(sender.get("linkedin"))
    if links:
        s_lines.append(f'<span style="font-size: 8.5pt; color: #888;">{" | ".join(links)}</span>')
        
    sender_block = "<br>\n".join(s_lines)
    html = html.replace("{{ SENDER_BLOCK }}", sender_block)
    html = html.replace("{{ SENDER_NAME }}", sender.get("name", ""))

    # 3. Recipient Block
    rec_lines = []
    if recipient.get("company"): rec_lines.append(recipient.get("company"))
    if recipient.get("contact_person"): rec_lines.append(recipient.get("contact_person"))
    if recipient.get("street"): rec_lines.append(recipient.get("street"))
    if recipient.get("city"): rec_lines.append(recipient.get("city"))
    recipient_block = "<br>\n".join(rec_lines)
    html = html.replace("{{ RECIPIENT_BLOCK }}", recipient_block)

    # 4. Global replacements
    html = html.replace("{{ FONT_FAMILY }}", font_conf.get("family", 'Arial'))
    html = html.replace("{{ FONT_SIZE }}", str(font_conf.get("size", 11)))
    html = html.replace("{{ DATE }}", config.get("date", ""))
    html = html.replace("{{ BETREFF }}", betreff)
    html = html.replace("{{ ANREDE }}", anrede)
    html = html.replace("{{ TEXT_BODY }}", body_html)
    html = html.replace("{{ GRUSS }}", gruss)
    html = html.replace("{{ ANLAGEN_BLOCK }}", build_anlagen_html(anlagen_list))
    layout = settings.get("layout", {})
    # DIN Form A (27mm top) vs Form B (45mm top) support
    din_form = settings.get("din_form", "B")
    default_top = "45mm" if din_form.upper() == "B" else "27mm"
    html = html.replace("{{ PAGE_MARGIN_TOP }}", layout.get("page_margin_top", default_top))
    html = html.replace("{{ PAGE_MARGIN_BOTTOM }}", layout.get("page_margin_bottom", "20mm"))
    html = html.replace("{{ PAGE_MARGIN_LEFT }}", layout.get("page_margin_left", "25mm"))
    html = html.replace("{{ PAGE_MARGIN_RIGHT }}", layout.get("page_margin_right", "20mm"))
    html = html.replace("{{ MARGIN_TOP_RECIPIENT }}", layout.get("margin_top_recipient", "4.2em"))
    html = html.replace("{{ MARGIN_RECIPIENT_TO_DATE }}", layout.get("margin_recipient_to_date", "2.8em"))
    html = html.replace("{{ MARGIN_DATE_TO_CONTENT }}", layout.get("margin_date_to_content", "2.8em"))

    if layout.get("debug_colors", False):
        debug_css = """
        .header { background-color: rgba(255, 0, 0, 0.2) !important; border: 1px solid red; }
        .anschriftenfeld { background-color: rgba(0, 255, 0, 0.2) !important; border: 1px solid green; }
        .datum { background-color: rgba(0, 0, 255, 0.2) !important; border: 1px solid blue; }
        .content { background-color: rgba(255, 255, 0, 0.2) !important; border: 1px dashed orange; }
        .signature-block { background-color: rgba(255, 0, 255, 0.2) !important; border: 1px solid purple; }
        """
        html = html.replace("</style>", f"{debug_css}</style>")

    # 5. Settings: Force Single Page
    extra_css = ""
    # We use python to pass the flag down so Playwright can execute JS scaling
    is_force_single = settings.get("force_single_page", False)
    if is_force_single:
        extra_css = "force-single-page"
        css_injection = """
        .force-single-page .betreff { margin-bottom: 1.5em !important; }
        .force-single-page .text-body p { margin-bottom: 1em !important; }
        .force-single-page .anlagen { margin-top: 1.5em !important; }
        .force-single-page .signature-block { margin-top: 1.5em !important; margin-bottom: 0mm !important; }
        .force-single-page .anschriftenfeld { margin-top: 2.8em !important; }
        .force-single-page .datum { margin-top: 1.5em !important; }
        .force-single-page .content { margin-top: 1.5em !important; }
        """
        html = html.replace("</style>", f"{css_injection}</style>")
    html = html.replace("{{ FORCE_SINGLE_PAGE_CLASS }}", extra_css)

    # 6. Signature Image styling
    sig_settings = settings.get("signature", {})
    sig_scale = sig_settings.get("scale", 100) # percentage
    
    # Use native CSS zoom or transform to dynamically scale the image by percentage relative to its original size
    # zoom works excellently in Chromium to scale both visual and layout box size proportionately.
    sig_style = f'zoom: {sig_scale / 100.0}; mix-blend-mode: multiply;'

    valid_extensions = [".png", ".jpg", ".jpeg"]
    sig_file = None
    for ext in valid_extensions:
        temp_path = os.path.join(BASE_DIR, f"unterschrift{ext}")
        if os.path.exists(temp_path):
            sig_file = temp_path
            break
            
    if sig_file:
        html = html.replace("{{ SIGNATURE_IMG }}", f'<img src="file://{sig_file}" class="signature-img" style="{sig_style}" />')
    else:
        # Default placeholder if no signature exists
        html = html.replace("{{ SIGNATURE_IMG }}", f'<div style="height: 20mm;"></div>')

    with open(output_html_path, "w", encoding="utf-8") as f:
        f.write(html)
    
    return output_html_path, is_force_single

async def generate_pdf(html_path, output_filename, force_single_page=False):
    pdf_out = os.path.join(BASE_DIR, output_filename)
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        # Set proper print viewport emulation (A4 @ 96DPI approx = 794x1122)
        await page.set_viewport_size({"width": 794, "height": 1122})
        await page.emulate_media(media="print")
        await page.goto(f"file://{html_path}", wait_until="networkidle")
        
        if force_single_page:
            # Inject Javascript loop to actively reduce font sizes until the document height shrinks to 1 page
            await page.evaluate("""() => {
                let currentSize = 11.0;
                // A4 height is 1122px. Top margin (45mm)=170px, Bottom (20mm)=75px. Total margins=245px.
                // 1122 - 245 = 877px absolute physical maximum body height. 
                // DIN 5008 mandates a minimum of 10pt for readability.
                const max_printable_height = 800;
                while (document.body.scrollHeight > max_printable_height && currentSize > 10.0) {
                    currentSize -= 0.5;
                    document.body.style.fontSize = currentSize + 'pt';
                    const elements = document.querySelectorAll('.empfaenger, .datum, .betreff, .text-body p, .signature-name, .anlagen');
                    elements.forEach(el => {
                        el.style.fontSize = currentSize + 'pt';
                        el.style.marginBottom = Math.max(0.5, currentSize / 5) + 'mm';
                    });
                }
            }""")
            
        await page.pdf(
            path=pdf_out,
            format="A4",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"}
        )
        await browser.close()
    
    if os.path.exists(html_path):
        os.remove(html_path)

    print(f"✅ Anschreiben PDF erfolgreich generiert: {pdf_out}")

def main():
    parser = argparse.ArgumentParser(description="Generiere ein Anschreiben-PDF")
    parser.add_argument("--config", default="config.json", help="Pfad zur config.json Datei")
    parser.add_argument("--motivation", default="motivation.txt", help="Pfad zur motivation.txt Datei")
    args = parser.parse_args()

    config_path = os.path.abspath(args.config)
    motivation_path = os.path.abspath(args.motivation)

    OUTPUT_HTML = os.path.join(BASE_DIR, f"temp_{os.path.basename(args.config)}.html")

    try:
        conf, bet, anr, txt, gru = load_data(config_path, motivation_path)
        html_file, is_force = generate_html(conf, bet, anr, txt, gru, OUTPUT_HTML)
        
        sender_name = conf.get("sender", {}).get("name", "Bewerber").replace(" ", "_").replace("ö", "oe").replace("ü", "ue").replace("ä", "ae")
        output_filename = f"Bewerbung_Anschreiben_{sender_name}.pdf"
        
        asyncio.run(generate_pdf(html_file, output_filename, is_force))
    except Exception as e:
        print(f"❌ Fehler bei der Generierung: {e}")

if __name__ == "__main__":
    main()
