from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from urllib.request import Request, urlopen
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
import re
import shutil
import sys

ROOT = Path(".")
FILES = [
    "barber.html",
    "beauty.html",
    "massage.html",
    "restaurant.html",
    "tattoo.html",
]

EXPECTED_IMAGES = 44
TIMEOUT = 25

def get_attr(tag, name):
    m = re.search(
        r'\b' + re.escape(name) + r'\s*=\s*(["\'])(.*?)\1',
        tag,
        re.I | re.S
    )
    return m.group(2) if m else None

def jpeg_dimensions(data):
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("JPEG başlığı bulunamadı")

    i = 2
    sof = {
        0xC0, 0xC1, 0xC2, 0xC3,
        0xC5, 0xC6, 0xC7,
        0xC9, 0xCA, 0xCB,
        0xCD, 0xCE, 0xCF
    }

    while i < len(data):
        while i < len(data) and data[i] != 0xFF:
            i += 1

        while i < len(data) and data[i] == 0xFF:
            i += 1

        if i >= len(data):
            break

        marker = data[i]
        i += 1

        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            continue

        if i + 2 > len(data):
            break

        length = int.from_bytes(data[i:i+2], "big")

        if length < 2 or i + length > len(data):
            break

        if marker in sof:
            if length < 7:
                break

            height = int.from_bytes(data[i+3:i+5], "big")
            width = int.from_bytes(data[i+5:i+7], "big")

            if width and height:
                return width, height

        if marker == 0xDA:
            break

        i += length

    raise ValueError("JPEG boyut bilgisi okunamadı")

def jpeg_url(original):
    parts = urlsplit(original)
    params = [
        (k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
        if k not in ("auto", "fm")
    ]
    params.append(("fm", "jpg"))

    return urlunsplit((
        parts.scheme,
        parts.netloc,
        parts.path,
        urlencode(params),
        parts.fragment
    ))

def fetch_dimensions(url):
    if not url.startswith("https://images.unsplash.com/"):
        raise ValueError("Beklenmeyen görsel adresi: " + url)

    request = Request(
        jpeg_url(url),
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "image/jpeg"
        }
    )

    with urlopen(request, timeout=TIMEOUT) as response:
        data = response.read(20 * 1024 * 1024 + 1)

    if len(data) > 20 * 1024 * 1024:
        raise ValueError("Görsel boyutu sınırı aşıldı")

    return jpeg_dimensions(data)

def add_dimensions(tag, dimensions):
    width, height = dimensions

    # Mevcut değerleri koru; yalnızca eksik olanları tamamla.
    if not re.search(r'\bwidth\s*=', tag, re.I):
        tag = re.sub(r'\s*/?>$', lambda m: f' width="{width}"' + m.group(0), tag)

    if not re.search(r'\bheight\s*=', tag, re.I):
        tag = re.sub(r'\s*/?>$', lambda m: f' height="{height}"' + m.group(0), tag)

    return tag

print("=" * 65)
print("ZEN TR STUDIO — V5.2 PERFORMANCE OPTIMIZATION")
print("=" * 65)

originals = {}
page_data = {}
total = 0

for filename in FILES:
    path = ROOT / filename

    if not path.exists():
        sys.exit("HATA: Dosya bulunamadı: " + filename)

    content = path.read_text(encoding="utf-8")
    tags = list(re.finditer(r"<img\b[^>]*>", content, re.I | re.S))

    page_data[filename] = (content, tags)
    total += len(tags)

    for match in tags:
        src = get_attr(match.group(0), "src")

        if not src:
            sys.exit(f"HATA: {filename} içinde src eksik görsel var.")

        originals[src] = None

if total != EXPECTED_IMAGES:
    sys.exit(
        f"HATA: Beklenen {EXPECTED_IMAGES} görsel, bulunan {total}. "
        "Dosyalar değiştirilmedi."
    )

print(f"\nToplam görsel: {total}")
print(f"Benzersiz görsel adresi: {len(originals)}")
print("\nGörsellerin gerçek boyutları alınıyor...")

errors = []

with ThreadPoolExecutor(max_workers=5) as executor:
    jobs = {
        executor.submit(fetch_dimensions, url): url
        for url in originals
    }

    for future in as_completed(jobs):
        url = jobs[future]
        try:
            originals[url] = future.result()
            print("OK:", url.split("/")[-1][:38], originals[url])
        except Exception as e:
            errors.append((url, str(e)))
            print("HATA:", url, str(e))

if errors:
    print("\nİşlem durduruldu. HTML dosyaları değiştirilmedi.")
    for url, error in errors:
        print("-", url, "=>", error)
    sys.exit(1)

# Tüm boyutlar başarıyla alındı. Şimdi yedekle ve uygula.
backup = Path("..") / (
    "web-studio-v5.2-backup-" +
    datetime.now().strftime("%Y%m%d-%H%M%S")
)
backup.mkdir(parents=True, exist_ok=False)

for filename in FILES:
    shutil.copy2(ROOT / filename, backup / filename)

print("\nYedek oluşturuldu:", backup.resolve())

updated = 0
total_updated = 0

for filename in FILES:
    content, tags = page_data[filename]
    new_content = content
    count = 0

    for match in reversed(tags):
        tag = match.group(0)
        src = get_attr(tag, "src")
        dimensions = originals[src]

        new_tag = add_dimensions(tag, dimensions)

        if new_tag != tag:
            new_content = (
                new_content[:match.start()] +
                new_tag +
                new_content[match.end():]
            )
            count += 1

    if count:
        (ROOT / filename).write_text(
            new_content,
            encoding="utf-8"
        )
        updated += 1
        total_updated += count

    print(f"{filename}: {count} görsel güncellendi")

# Son kontrol
print("\n" + "=" * 65)
print("V5.2 SON KONTROL")
print("=" * 65)

remaining = 0

for filename in FILES:
    content = (ROOT / filename).read_text(encoding="utf-8")
    tags = re.findall(r"<img\b[^>]*>", content, re.I | re.S)

    missing = 0
    for tag in tags:
        if not get_attr(tag, "width") or not get_attr(tag, "height"):
            missing += 1

    remaining += missing
    print(f"{filename}: {len(tags)} görsel | Eksik boyut: {missing}")

print("-" * 65)
print("Toplam güncellenen görsel:", total_updated)
print("Değiştirilen sayfa:", updated)
print("Eksik width/height:", remaining)
print("Yedek:", backup.resolve())

if remaining:
    sys.exit("UYARI: Bazı görsellerde boyut bilgisi hâlâ eksik.")

print("\nV5.2 PERFORMANCE OPTIMIZATION TAMAMLANDI.")
print("GitHub'a otomatik push yapılmadı.")
