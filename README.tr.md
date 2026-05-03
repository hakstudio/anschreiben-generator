# Anschreiben Generator (Motivasyon Mektubu Oluşturucu)

🌍 [English](README.md) | [Deutsch](README.de.md) | [Türkçe](README.tr.md)

Almanya iş piyasası (Ausbildung, staj veya genel iş başvuruları) için **DIN 5008** standardına tam uyumlu, profesyonel PDF mektuplar oluşturma aracıdır. Modern HTML/CSS altyapısı ve Playwright ile piksel-mükemmel PDF çıktısı alınır.

## DIN 5008 Uygunluğu

Bu oluşturucu aşağıdaki DIN 5008 standartlarını kesin olarak uygular:

- **Form A** (27 mm üst boşluk) ve **Form B** (45 mm üst boşluk — varsayılan) `din_form` ayarı ile desteklenir.
- **Tüm elementlerde tek tip 11pt yazı boyutu** (gönderici, alıcı, tarih, metin). Minimum izin verilen: **10pt**.
- **Sola hizalı metin** (Flattersatz) — iki yana yasla (justify) DIN 5008'e uygun değildir.
- **Sadece konu satırı (Betreff) kalın yazılır.** İsim/adreslerde kalın veya BÜYÜK HARF kullanılmaz.
- **Hiyerarşik boşluklar** boş satır mantığıyla (em birimi), sabit milimetre değil.
- **Otomatik tek sayfa sığdırma** JavaScript font ölçeklemesi ile (alt sınır: 10pt).

### Kelime Sınırları (Tek Sayfa)

| Kelime | Font Boyutu | Durum |
|---|---|---|
| 250 | 11pt (ölçekleme yok) | ⭐ İdeal |
| 300 | 10.5pt | ✔ İyi |
| 350 | 10pt (minimum) | ⚠ Maksimum |
| 400+ | Taşma | ❌ Sığmaz |

## Kurulum ve Kullanım

**Önemli:** Kişisel bilgilerin Git'e yansımaması için `.example` dosyaları kullanılır.

### 1. Ayar Dosyasını Oluştur
```bash
cp config.example.json config.json
```
`config.json` dosyasını açıp bilgilerini yaz:
- **`sender`**: Adın, adresin, telefonun, e-postan ve opsiyonel GitHub/LinkedIn.
- **`recipient`**: Şirket adı, muhatap ve adres. Sadece kelimelerin baş harfi büyük (BÜYÜK HARF KULLANMA).
- **`date`**: Alfanümerik Almanca tarih (örn. "15. Mai 2026").
- **`anlagen`**: Ekler listesi (Lebenslauf, Zeugnisse vb.).
- **`font`**: Yazı tipi ve boyutu (varsayılan: 11pt).
- **`settings.din_form`**: `"A"` (27mm üst) veya `"B"` (45mm üst, varsayılan).
- **`settings.force_single_page`**: `true` yapınca metin otomatik tek sayfaya sığdırılır.

### 2. Motivasyon Metnini Oluştur
```bash
cp motivation.example.txt motivation.txt
```
`motivation.txt` içine mektubunu yaz:
- **`BETREFF:`** Konu başlığı (PDF'te kalın — tek kalın element).
- **`ANREDE:`** Selamlama ("Sehr geehrte Damen und Herren," gibi).
- **`TEXT:`** Ana metin. Boş satırlar yeni paragraf oluşturur.
- **`GRUSS:`** Kapanış ("Mit freundlichen Grüßen,").

### 3. İmzanı Ekle
- **`unterschrift.png`**, **`.jpg`** veya **`.jpeg`** olarak klasöre kaydet.
- **Süper Özellik:** Beyaz arka planı silmene gerek yok! `mix-blend-mode: multiply` ile otomatik şeffaf olur.

### 4. PDF Oluştur
Playwright gerekli (`pip install playwright && playwright install chromium`):
```bash
python3 generate_anschreiben.py
```
Farklı dosyalar için:
```bash
python3 generate_anschreiben.py --config basvuru1_config.json --motivation basvuru1_metin.txt
```

Profesyonel PDF (örn. `Bewerbung_Anschreiben_Max_Mustermann.pdf`) oluşturulur.
