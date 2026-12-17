from pathlib import Path
from datetime import datetime, timezone
from html import escape
import json
import re
import shutil
import struct
import zlib
import os
import sys
import xml.etree.ElementTree as ET

ROOT = Path.cwd()

# Alan adın değişirse yalnızca bu satırı güncelle.
SITE_URL = "https://zentrstudio.com"

PAGES = {
    "index.html": (
        "ZenTR Studio | Custom Web Design in Kosovo",
        "ZenTR Studio creates custom, responsive websites and digital experiences for businesses in Kosovo and the Balkans."
    ),
    "about.html": (
        "About ZenTR Studio | Digital Design & Development",
        "Meet ZenTR Studio, our approach to custom web design and digital development for businesses across the Balkans."
    ),
    "services.html": (
        "Web Design Services | ZenTR Studio",
        "Explore custom website design, online booking, WhatsApp ordering, e-commerce and technical support."
    ),
    "pricing.html": (
        "Website Design Prices & Packages | ZenTR Studio",
        "Clear website design prices: business websites from €119, online stores from €269 and optional booking and ordering features."
    ),
    "contact.html": (
        "Contact ZenTR Studio | Start Your Project",
        "Contact ZenTR Studio to discuss a custom website, online store or digital project for your business."
    ),
    "faq.html": (
        "Frequently Asked Questions | ZenTR Studio",
        "Find answers about ZenTR Studio services, website prices, payments, project delivery and technical support."
    ),
    "demos.html": (
        "Website Design Concepts | ZenTR Studio",
        "Explore five independent website design concepts created by ZenTR Studio for different business industries."
    ),
    "barber.html": (
        "NOIR Grooming Studio | Website Design Concept",
        "Explore NOIR, an independent barber and grooming website design concept created by ZenTR Studio."
    ),
    "beauty.html": (
        "AURA Beauty Atelier | Website Design Concept",
        "Explore AURA, an independent beauty and aesthetics website design concept created by ZenTR Studio."
    ),
    "massage.html": (
        "SŌMA Wellness | Website Design Concept",
        "Explore SŌMA, an independent massage and wellness website design concept created by ZenTR Studio."
    ),
    "restaurant.html": (
        "CASA OLIVA | Restaurant Website Design Concept",
        "Explore CASA OLIVA, an independent restaurant website design concept created by ZenTR Studio."
    ),
    "tattoo.html": (
        "INK THEORY | Tattoo Website Design Concept",
        "Explore INK THEORY, an independent tattoo and piercing website design concept created by ZenTR Studio."
    )
}

FAVICON = ROOT / "assets/images/favicon.svg"
OG_IMAGE = ROOT / "assets/images/og-cover.png"

def page_url(filename):
    return SITE_URL + ("/" if filename == "index.html" else "/" + filename)

def remove_existing_seo(html):
    patterns = [
        r'<meta\b(?=[^>]*\bname=["\']description["\'])[^>]*>\s*',
        r'<meta\b(?=[^>]*\bname=["\']robots["\'])[^>]*>\s*',
        r'<meta\b(?=[^>]*\bname=["\']referrer["\'])[^>]*>\s*',
        r'<meta\b(?=[^>]*\bname=["\']author["\'])[^>]*>\s*',
        r'<meta\b(?=[^>]*\bproperty=["\']og:[^"\']+["\'])[^>]*>\s*',
        r'<meta\b(?=[^>]*\bname=["\']twitter:[^"\']+["\'])[^>]*>\s*',
        r'<link\b(?=[^>]*\brel=["\']canonical["\'])[^>]*>\s*',
        r'<link\b(?=[^>]*\brel=["\'](?:icon|shortcut icon)["\'])[^>]*>\s*',
        r'<script\b(?=[^>]*\btype=["\']application/ld\+json["\'])[^>]*>.*?</script>\s*'
    ]
    for pattern in patterns:
        html = re.sub(pattern, "", html, flags=re.I | re.S)
    return html

def schema_for(filename, title, description, url):
    organization = {
        "@type": "Organization",
        "@id": SITE_URL + "/#organization",
        "name": "ZenTR Studio",
        "url": SITE_URL + "/",
        "description": "Independent digital design and development studio serving businesses in Kosovo and the Balkans.",
        "logo": SITE_URL + "/assets/images/favicon.svg",
        "areaServed": {
            "@type": "Country",
            "name": "Kosovo"
        },
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": "+38349317381",
            "contactType": "customer support",
            "availableLanguage": [
                "Albanian", "English", "Turkish", "Serbian", "Russian"
            ]
        }
    }

    website = {
        "@type": "WebSite",
        "@id": SITE_URL + "/#website",
        "url": SITE_URL + "/",
        "name": "ZenTR Studio",
        "publisher": {"@id": SITE_URL + "/#organization"},
        "inLanguage": ["sq", "en", "tr", "sr", "ru"]
    }

    page_type = "WebPage"
    if filename == "contact.html":
        page_type = "ContactPage"
    elif filename == "demos.html":
        page_type = "CollectionPage"

    webpage = {
        "@type": page_type,
        "@id": url + "#webpage",
        "url": url,
        "name": title,
        "description": description,
        "isPartOf": {"@id": SITE_URL + "/#website"},
        "publisher": {"@id": SITE_URL + "/#organization"},
        "inLanguage": ["sq", "en", "tr", "sr", "ru"]
    }

    graph = [organization, website, webpage]

    # Showcase pages are design concepts, not real businesses.
    concepts = {
        "barber.html": "NOIR Grooming Studio website design concept",
        "beauty.html": "AURA Beauty Atelier website design concept",
        "massage.html": "SŌMA Wellness website design concept",
        "restaurant.html": "CASA OLIVA restaurant website design concept",
        "tattoo.html": "INK THEORY tattoo and piercing website design concept"
    }

    if filename in concepts:
        webpage["about"] = {
            "@type": "CreativeWork",
            "name": concepts[filename],
            "creator": {"@id": SITE_URL + "/#organization"}
        }

    if filename == "pricing.html":
        webpage["mainEntity"] = {
            "@type": "OfferCatalog",
            "name": "ZenTR Studio Website Packages",
            "itemListElement": [
                {
                    "@type": "Offer",
                    "name": "Business Website",
                    "price": "119",
                    "priceCurrency": "EUR"
                },
                {
                    "@type": "Offer",
                    "name": "Online Store",
                    "price": "269",
                    "priceCurrency": "EUR"
                },
                {
                    "@type": "Offer",
                    "name": "Online Booking Add-on",
                    "price": "19",
                    "priceCurrency": "EUR"
                },
                {
                    "@type": "Offer",
                    "name": "WhatsApp Ordering Add-on",
                    "price": "9",
                    "priceCurrency": "EUR"
                }
            ]
        }

    return {
        "@context": "https://schema.org",
        "@graph": graph
    }

def make_seo_block(filename, title, description):
    url = page_url(filename)
    image_url = SITE_URL + "/assets/images/og-cover.png"

    tags = [
        f'<meta name="description" content="{escape(description, quote=True)}">',
        '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">',
        '<meta name="author" content="ZenTR Studio">',
        '<meta name="referrer" content="strict-origin-when-cross-origin">',
        f'<link rel="canonical" href="{escape(url, quote=True)}">',
        '<link rel="icon" type="image/svg+xml" href="assets/images/favicon.svg">',
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="ZenTR Studio">',
        f'<meta property="og:url" content="{escape(url, quote=True)}">',
        f'<meta property="og:title" content="{escape(title, quote=True)}">',
        f'<meta property="og:description" content="{escape(description, quote=True)}">',
        f'<meta property="og:image" content="{image_url}">',
        f'<meta property="og:image:secure_url" content="{image_url}">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="ZenTR Studio — Digital Design and Development">',
        '<meta property="og:locale" content="sq_AL">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{escape(title, quote=True)}">',
        f'<meta name="twitter:description" content="{escape(description, quote=True)}">',
        f'<meta name="twitter:image" content="{image_url}">',
        '<meta name="twitter:image:alt" content="ZenTR Studio — Digital Design and Development">'
    ]

    schema = schema_for(filename, title, description, url)
    schema_text = json.dumps(schema, ensure_ascii=False, indent=2)
    schema_text = schema_text.replace("<", "\\u003c")

    tags.append(
        '<script type="application/ld+json">\n' +
        schema_text +
        '\n</script>'
    )
    return "\n".join(tags)

# Small built-in bitmap font for the social sharing image.
FONT = {
    "Z": ["11111","00001","00010","00100","01000","10000","11111"],
    "E": ["11111","10000","10000","11110","10000","10000","11111"],
    "N": ["10001","11001","10101","10011","10001","10001","10001"],
    "T": ["11111","00100","00100","00100","00100","00100","00100"],
    "R": ["11110","10001","10001","11110","10100","10010","10001"],
    "S": ["01111","10000","10000","01110","00001","00001","11110"],
    "U": ["10001","10001","10001","10001","10001","10001","01110"],
    "D": ["11110","10001","10001","10001","10001","10001","11110"],
    "I": ["11111","00100","00100","00100","00100","00100","11111"],
    "O": ["01110","10001","10001","10001","10001","10001","01110"]
}

def build_og_png():
    width, height = 1200, 630
    white_pixels = set()
    muted_pixels = set()

    def add_text(text, start_x, start_y, scale, target):
        cursor = start_x
        for char in text:
            glyph = FONT.get(char)
            if glyph:
                for gy, line in enumerate(glyph):
                    for gx, bit in enumerate(line):
                        if bit == "1":
                            for sy in range(scale):
                                for sx in range(scale):
                                    target.add((
                                        cursor + gx * scale + sx,
                                        start_y + gy * scale + sy
                                    ))
                cursor += 6 * scale
            else:
                cursor += 6 * scale

    add_text("ZENTR", 90, 215, 13, white_pixels)
    add_text("STUDIO", 95, 345, 6, muted_pixels)

    raw = bytearray()

    for y in range(height):
        raw.append(0)
        for x in range(width):
            t = x / (width - 1)
            r = int(15 + 7 * t)
            g = int(17 + 8 * t)
            b = int(20 + 4 * t)

            # Subtle technical grid.
            if x % 80 == 0 or y % 80 == 0:
                r += 4
                g += 5
                b += 5

            # Oversized geometric Z mark on the right.
            top = 760 <= x <= 1110 and 85 <= y <= 155
            bottom = 760 <= x <= 1110 and 475 <= y <= 545
            center = 1080 - int((y - 155) * 0.82)
            diagonal = 155 < y < 475 and abs(x - center) <= 32

            if top or bottom or diagonal:
                r, g, b = 67, 100, 49

            # Accent line.
            if 85 <= x <= 92 and 215 <= y <= 410:
                r, g, b = 164, 240, 107

            if (x, y) in white_pixels:
                r, g, b = 245, 245, 239
            elif (x, y) in muted_pixels:
                r, g, b = 164, 240, 107

            raw.extend((r, g, b))

    def chunk(kind, data):
        return (
            struct.pack(">I", len(data)) +
            kind + data +
            struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)
        )

    png = (
        b"\x89PNG\r\n\x1a\n" +
        chunk(b"IHDR", struct.pack(">2I5B", width, height, 8, 2, 0, 0, 0)) +
        chunk(b"IDAT", zlib.compress(bytes(raw), 9)) +
        chunk(b"IEND", b"")
    )
    return png

def main():
    print("===== ZENTR STUDIO V4.6 SEO =====")

    if not (ROOT / "index.html").is_file():
        raise SystemExit("HATA: ~/web-studio klasöründe index.html bulunamadı.")

    if not FAVICON.is_file():
        raise SystemExit("HATA: assets/images/favicon.svg bulunamadı.")

    missing = [name for name in PAGES if not (ROOT / name).is_file()]
    if missing:
        raise SystemExit("HATA: Eksik sayfalar: " + ", ".join(missing))

    outputs = {}
    html_results = {}

    for filename, (title, description) in PAGES.items():
        path = ROOT / filename
        html = path.read_text(encoding="utf-8")

        if not re.search(r"<head\b", html, flags=re.I):
            raise SystemExit(f"HATA: {filename} içinde head etiketi bulunamadı.")

        html = remove_existing_seo(html)

        html = re.sub(
            r"<title\b[^>]*>.*?</title>",
            f"<title>{escape(title)}</title>",
            html,
            count=1,
            flags=re.I | re.S
        )

        if not re.search(r"<title\b", html, flags=re.I):
            raise SystemExit(f"HATA: {filename} içinde title oluşturulamadı.")

        block = make_seo_block(filename, title, description)
        html = re.sub(
            r"</head\s*>",
            block + "\n</head>",
            html,
            count=1,
            flags=re.I
        )

        if not re.search(r"</head\s*>", html, flags=re.I):
            raise SystemExit(f"HATA: {filename} head kapanışı bulunamadı.")

        # Validate metadata and JSON-LD before writing anything.
        checks = {
            "description": len(re.findall(r'<meta\b[^>]*\bname=["\']description["\']', html, re.I)),
            "canonical": len(re.findall(r'<link\b[^>]*\brel=["\']canonical["\']', html, re.I)),
            "og:url": len(re.findall(r'<meta\b[^>]*\bproperty=["\']og:url["\']', html, re.I)),
            "og:image": len(re.findall(r'<meta\b[^>]*\bproperty=["\']og:image["\']', html, re.I)),
            "twitter:card": len(re.findall(r'<meta\b[^>]*\bname=["\']twitter:card["\']', html, re.I)),
            "schema": len(re.findall(r'<script\b[^>]*application/ld\+json', html, re.I))
        }

        if any(value != 1 for value in checks.values()):
            raise SystemExit(f"HATA: {filename} SEO etiket kontrolü başarısız: {checks}")

        schema_match = re.search(
            r'<script\b[^>]*application/ld\+json[^>]*>(.*?)</script>',
            html,
            re.I | re.S
        )
        json.loads(schema_match.group(1))

        html_results[filename] = html
        outputs[Path(filename)] = html.encode("utf-8")

    # Generate social image.
    outputs[Path("assets/images/og-cover.png")] = build_og_png()

    today = datetime.now(timezone.utc).date().isoformat()

    sitemap_items = []
    for filename in PAGES:
        sitemap_items.append(
            "  <url>\n" +
            f"    <loc>{escape(page_url(filename))}</loc>\n" +
            f"    <lastmod>{today}</lastmod>\n" +
            "  </url>"
        )

    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "\n".join(sitemap_items) +
        "\n</urlset>\n"
    )

    robots = (
        "User-agent: *\n"
        "Allow: /\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
    )

    outputs[Path("sitemap.xml")] = sitemap.encode("utf-8")
    outputs[Path("robots.txt")] = robots.encode("utf-8")

    # Validate sitemap before touching project files.
    parsed = ET.fromstring(sitemap)
    namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    sitemap_urls = parsed.findall("s:url", namespace)

    if len(sitemap_urls) != len(PAGES):
        raise SystemExit("HATA: Sitemap sayfa sayısı doğrulanamadı.")

    if f"Sitemap: {SITE_URL}/sitemap.xml" not in robots:
        raise SystemExit("HATA: robots.txt sitemap bildirimi eksik.")

    # Backup outside the website repository.
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_dir = ROOT.parent / f"web-studio-backup-v4.6-seo-{stamp}"
    backup_dir.mkdir(parents=True, exist_ok=False)

    original_files = {}
    for relative in outputs:
        target = ROOT / relative
        original_files[relative] = target.exists()

        if target.exists():
            backup_target = backup_dir / relative
            backup_target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, backup_target)

    written = []

    try:
        for relative, content in outputs.items():
            target = ROOT / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            temp = target.with_name(target.name + ".v46tmp")

            with open(temp, "wb") as file:
                file.write(content)
                file.flush()
                os.fsync(file.fileno())

            os.replace(temp, target)
            written.append(relative)

    except Exception:
        print("HATA: Yazma sırasında sorun oluştu. Geri alma başlatılıyor.")

        for relative in reversed(written):
            target = ROOT / relative
            backup_target = backup_dir / relative

            if original_files[relative] and backup_target.exists():
                shutil.copy2(backup_target, target)
            elif target.exists():
                target.unlink()

        raise

    print("\n[OK] 12 HTML sayfası SEO etiketleriyle güncellendi.")
    print("[OK] Canonical ve Open Graph URL'leri eklendi.")
    print("[OK] Twitter Card etiketleri eklendi.")
    print("[OK] 12 sayfa için JSON-LD yapısal veri oluşturuldu.")
    print("[OK] 1200x630 Open Graph PNG görseli oluşturuldu.")
    print("[OK] robots.txt oluşturuldu.")
    print("[OK] sitemap.xml oluşturuldu.")
    print("[OK] Sitemap içindeki sayfa sayısı:", len(sitemap_urls))
    print("[OK] Mevcut favicon.svg korundu.")
    print("[OK] JSON-LD ve SEO etiketleri yazma öncesinde doğrulandı.")
    print("\nYedek klasörü:", backup_dir)
    print("\n===== V4.6 SEO TAMAMLANDI =====")

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("\nİŞLEM DURDURULDU:", error)
        sys.exit(1)
