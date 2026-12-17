from pathlib import Path
from datetime import datetime
import json
import shutil
import subprocess
import sys

ROOT = Path.cwd()
LOCALES = ["sq", "en", "tr", "sr", "ru"]

FILES = [
    Path("index.html"),
    Path("pricing.html"),
    Path("services.html"),
    *[Path(f"locales/{lang}.json") for lang in LOCALES],
]

# ---------------------------------------------------------
# 1. ÇEVİRİLER
# ---------------------------------------------------------

STORE_LABELS = {
    "sq": "Dyqan online",
    "en": "Full online store",
    "tr": "Online mağaza",
    "sr": "Online prodavnica",
    "ru": "Интернет-магазин",
}

SUPPORT_TITLES = {
    "sq": "Konfigurimi i website-it dhe mbështetja teknike",
    "en": "Website Setup & Technical Support",
    "tr": "Web Sitesi Kurulumu ve Teknik Destek",
    "sr": "Podešavanje sajta i tehnička podrška",
    "ru": "Настройка сайта и техническая поддержка",
}

CTA_TEXTS = {
    "sq": "Na tregoni çfarë dëshironi të ndërtoni. Do t'ju ndihmojmë të zgjidhni zgjidhjen e duhur dhe të konfirmojmë detajet para fillimit të projektit.",
    "en": "Tell us what you want to build. We'll help you choose the right solution and confirm the details before the project starts.",
    "tr": "Nasıl bir web sitesi istediğinizi anlatın. Size uygun çözümü belirleyelim ve proje başlamadan önce tüm detayları netleştirelim.",
    "sr": "Recite nam šta želite da napravite. Pomoći ćemo vam da izaberete odgovarajuće rešenje i potvrdimo detalje pre početka projekta.",
    "ru": "Расскажите, какой сайт вы хотите создать. Мы поможем выбрать подходящее решение и согласуем все детали до начала проекта.",
}

# ---------------------------------------------------------
# 2. ÖN KONTROLLER
# ---------------------------------------------------------

if not (ROOT / "index.html").is_file():
    sys.exit("HATA: index.html bulunamadı. Önce ~/web-studio klasörüne gir.")

if not (ROOT / "locales").is_dir():
    sys.exit("HATA: locales klasörü bulunamadı.")

missing = [str(p) for p in FILES if not (ROOT / p).is_file()]
if missing:
    sys.exit("HATA: Gerekli dosyalar bulunamadı:\n" + "\n".join(missing))

# Bütün dosyaları belleğe al. Henüz hiçbir dosyaya yazma.
original = {p: (ROOT / p).read_text(encoding="utf-8") for p in FILES}
updated = dict(original)

locale_data = {}
for lang in LOCALES:
    path = Path(f"locales/{lang}.json")
    try:
        data = json.loads(original[path])
    except Exception as exc:
        sys.exit(f"HATA: {path} geçerli JSON değil: {exc}")

    if not isinstance(data.get("pricing"), dict):
        sys.exit(f"HATA: {path} içinde pricing alanı bulunamadı.")
    if not isinstance(data.get("pricing_page"), dict):
        sys.exit(f"HATA: {path} içinde pricing_page alanı bulunamadı.")
    if not isinstance(data.get("services_page"), dict):
        sys.exit(f"HATA: {path} içinde services_page alanı bulunamadı.")

    revised = data["pricing_page"].get("revised")
    if not isinstance(revised, dict):
        sys.exit(f"HATA: {path} içinde pricing_page.revised bulunamadı.")

    required_store_keys = [f"store{i}" for i in range(1, 8)]
    missing_store = [k for k in required_store_keys if not revised.get(k)]
    if missing_store:
        sys.exit(f"HATA: {path} ürün özellikleri eksik: {missing_store}")

    locale_data[lang] = data

# HTML kaynaklarının beklenen sürümde olduğunu doğrula.
index_text = original[Path("index.html")]
pricing_text = original[Path("pricing.html")]
services_text = original[Path("services.html")]

required_index = [
    'data-i18n="pricing.feature6"',
    'data-i18n="pricing.store"',
    'data-i18n="pricing.storePrice"',
]
for marker in required_index:
    if marker not in index_text:
        sys.exit(f"HATA: index.html beklenen işaret bulunamadı: {marker}")

if pricing_text.count('data-i18n="pricing_page.k68"') != 2:
    sys.exit("HATA: pricing.html içinde k68 kullanım sayısı beklenen 2 değil. Dosyayı değiştirmedim.")

support_start = '<article class="service-detail service-detail-wide">'
if services_text.count(support_start) != 1:
    sys.exit("HATA: services.html teknik destek kartı tekil olarak bulunamadı.")

# ---------------------------------------------------------
# 3. JSON DÜZENLEMELERİ
# ---------------------------------------------------------

for lang in LOCALES:
    data = locale_data[lang]

    # Ana sayfadaki pricing.store bir etiket olmalı, dizi değil.
    data["pricing"]["store"] = STORE_LABELS[lang]

    # FAQ cevabı ile alt CTA metnini birbirinden ayır.
    data["pricing_page"]["ctaText"] = CTA_TEXTS[lang]

    # Hizmetler sayfasının teknik destek başlığı için bağımsız anahtar.
    data["services_page"]["supportTitle"] = SUPPORT_TITLES[lang]

    path = Path(f"locales/{lang}.json")
    updated[path] = json.dumps(
        data,
        ensure_ascii=False,
        indent=2
    ) + "\n"

# ---------------------------------------------------------
# 4. ANA SAYFA YEDEK METİNLERİ
# ---------------------------------------------------------

def replace_exact_once(source, old, new, label):
    count = source.count(old)
    if count == 1:
        return source.replace(old, new, 1)
    if count == 0 and new in source:
        return source
    raise RuntimeError(
        f"{label}: beklenen metin bir kez bulunmalıydı; bulunan: {count}"
    )

index_text = replace_exact_once(
    index_text,
    '<li data-i18n="pricing.feature6">✓ Lifetime technical support</li>',
    '<li data-i18n="pricing.feature6">✓ First-year domain, hosting, SSL and technical support</li>',
    "Ana sayfa teknik destek yedek metni"
)

index_text = replace_exact_once(
    index_text,
    '<b data-i18n="pricing.storePrice">From €269 total</b>',
    '<b data-i18n="pricing.storePrice">Fixed price · €269</b>',
    "Ana sayfa online mağaza fiyatı"
)

updated[Path("index.html")] = index_text

# ---------------------------------------------------------
# 5. FİYAT SAYFASI CTA ÇAKIŞMASI
# ---------------------------------------------------------

old_cta = '<p data-i18n="pricing_page.k68">Tell us what you want to build. We’ll help you choose the right solution and confirm the details before the project starts.</p>'
new_cta = '<p data-i18n="pricing_page.ctaText">Tell us what you want to build. We’ll help you choose the right solution and confirm the details before the project starts.</p>'

pricing_text = replace_exact_once(
    pricing_text,
    old_cta,
    new_cta,
    "Fiyat sayfası CTA metni"
)

updated[Path("pricing.html")] = pricing_text

# ---------------------------------------------------------
# 6. HİZMETLER SAYFASI TEKNİK DESTEK KARTI
# ---------------------------------------------------------

start = services_text.find(support_start)
end = services_text.find("</article>", start)

if start < 0 or end < 0:
    sys.exit("HATA: Teknik destek kartının sınırları belirlenemedi.")

end += len("</article>")
support_block = services_text[start:end]

support_block = replace_exact_once(
    support_block,
    'data-i18n="services_page.k61"',
    'data-i18n="services_page.supportTitle"',
    "Teknik destek başlığı"
)

# Karttaki dört etiket sırasıyla k64, k65, k66, k67 olmalı.
for old_key, new_key in [
    ("services_page.k63", "services_page.k64"),
    ("services_page.k64", "services_page.k65"),
    ("services_page.k65", "services_page.k66"),
    ("services_page.k66", "services_page.k67"),
]:
    old_marker = f'data-i18n="{old_key}"'
    new_marker = f'data-i18n="{new_key}"'

    if old_marker not in support_block:
        # Daha önce uygulanmışsa yeni anahtar zaten bulunabilir.
        if new_marker in support_block:
            continue
        sys.exit(f"HATA: Teknik destek kartında {old_key} bulunamadı.")

    # Sıralı dönüşüm çakışmasını önlemek için aşağıda geçici anahtar kullanılıyor.
    support_block = support_block.replace(
        old_marker,
        f'data-i18n="__V42_{old_key}__"',
        1
    )

for old_key, new_key in [
    ("services_page.k63", "services_page.k64"),
    ("services_page.k64", "services_page.k65"),
    ("services_page.k65", "services_page.k66"),
    ("services_page.k66", "services_page.k67"),
]:
    support_block = support_block.replace(
        f'data-i18n="__V42_{old_key}__"',
        f'data-i18n="{new_key}"',
        1
    )

services_text = (
    services_text[:start]
    + support_block
    + services_text[end:]
)

updated[Path("services.html")] = services_text

# ---------------------------------------------------------
# 7. YAZMADAN ÖNCE SON DOĞRULAMALAR
# ---------------------------------------------------------

for lang in LOCALES:
    data = json.loads(updated[Path(f"locales/{lang}.json")])

    if not isinstance(data["pricing"].get("store"), str):
        sys.exit(f"HATA: {lang} pricing.store metin değil.")

    if not data["pricing_page"].get("ctaText"):
        sys.exit(f"HATA: {lang} CTA çevirisi eksik.")

    if not data["services_page"].get("supportTitle"):
        sys.exit(f"HATA: {lang} teknik destek başlığı eksik.")

    revised = data["pricing_page"]["revised"]
    if not all(revised.get(f"store{i}") for i in range(1, 8)):
        sys.exit(f"HATA: {lang} online mağaza özellikleri eksik.")

# Yeni HTML anahtarlarının beş dilde de bulunduğunu kontrol et.
for lang in LOCALES:
    data = json.loads(updated[Path(f"locales/{lang}.json")])
    if not data["pricing_page"].get("ctaText"):
        sys.exit(f"HATA: {lang} pricing_page.ctaText bulunamadı.")
    if not data["services_page"].get("supportTitle"):
        sys.exit(f"HATA: {lang} services_page.supportTitle bulunamadı.")

# ---------------------------------------------------------
# 8. YEDEK AL VE DOSYALARI YAZ
# ---------------------------------------------------------

changed = [p for p in FILES if updated[p] != original[p]]

if not changed:
    print("V4.2 değişiklikleri zaten uygulanmış. Yeni değişiklik yok.")
    sys.exit(0)

backup_dir = Path("backup") / (
    "v4.2-" + datetime.now().strftime("%Y%m%d-%H%M%S")
)
backup_dir.mkdir(parents=True, exist_ok=False)

for path in changed:
    destination = backup_dir / path
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / path, destination)

try:
    for path in changed:
        target = ROOT / path
        temp = target.with_name(target.name + ".v42.tmp")
        temp.write_text(updated[path], encoding="utf-8")
        temp.replace(target)

except Exception as exc:
    print("YAZMA HATASI:", exc)
    print("Önceki dosyalar yedekten geri yükleniyor...")

    for path in changed:
        backup_file = backup_dir / path
        if backup_file.exists():
            shutil.copy2(backup_file, ROOT / path)

    sys.exit("V4.2 işlemi geri alındı.")

# ---------------------------------------------------------
# 9. SON KONTROLLER
# ---------------------------------------------------------

try:
    for lang in LOCALES:
        json.loads(
            (ROOT / f"locales/{lang}.json").read_text(encoding="utf-8")
        )

    final_index = (ROOT / "index.html").read_text(encoding="utf-8")
    final_pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
    final_services = (ROOT / "services.html").read_text(encoding="utf-8")

    assert "Lifetime technical support" not in final_index
    assert "From €269 total" not in final_index
    assert final_pricing.count('data-i18n="pricing_page.k68"') == 1
    assert final_pricing.count('data-i18n="pricing_page.ctaText"') == 1
    assert 'data-i18n="services_page.supportTitle"' in final_services

    for key in [
        "services_page.k64",
        "services_page.k65",
        "services_page.k66",
        "services_page.k67",
    ]:
        assert key in final_services, f"Eksik HTML anahtarı: {key}"

except Exception as exc:
    print("SON KONTROL BAŞARISIZ:", exc)
    print("Yedekten geri yükleniyor...")

    for path in changed:
        backup_file = backup_dir / path
        if backup_file.exists():
            shutil.copy2(backup_file, ROOT / path)

    sys.exit("Dosyalar geri yüklendi. Değişiklikler uygulanmadı.")

# Git diff kontrolü.
diff_check = subprocess.run(
    ["git", "diff", "--check"],
    cwd=ROOT,
    capture_output=True,
    text=True
)

if diff_check.returncode != 0:
    print(diff_check.stdout)
    print(diff_check.stderr)
    print("UYARI: Git diff --check hata verdi. Yedek:", backup_dir)
    sys.exit("Kontrol tamamlanamadı; dosyaları incelemeden commit/push yapma.")

print("\n" + "=" * 55)
print("ZenTR Studio — V4.2 DÜZELTMELERİ TAMAMLANDI")
print("=" * 55)
print("Güncellenen dosyalar:")
for path in changed:
    print("  ✓", path)

print("\nBeş dilin JSON kontrolü: BAŞARILI")
print("Fiyat sayfası CTA ayrımı: BAŞARILI")
print("Teknik destek kartı anahtarları: BAŞARILI")
print("Ana sayfa yedek metinleri: BAŞARILI")
print("Git diff --check: BAŞARILI")
print("\nYedek klasörü:", backup_dir)
print("\nCommit veya push yapılmadı.")
print("Değişiklikleri kontrol ettikten sonra GitHub'a gönderebilirsin.")
