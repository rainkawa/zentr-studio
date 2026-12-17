from pathlib import Path
from datetime import datetime
import re
import shutil
import sys

ROOT = Path.cwd()

PAGES = [
    "index.html",
    "about.html",
    "services.html",
    "pricing.html",
    "contact.html",
    "faq.html",
    "demos.html",
    "barber.html",
    "beauty.html",
    "massage.html",
    "restaurant.html",
    "tattoo.html",
]

print("\n===== ZENTR STUDIO V4.7 SECURITY & PERFORMANCE =====\n")

# ---------------------------------------------------------
# 1. PRE-FLIGHT CHECKS
# ---------------------------------------------------------

if not (ROOT / "assets/js/app.js").is_file():
    raise SystemExit("[ERROR] assets/js/app.js bulunamadı.")

if not (ROOT / "assets/css/style.css").is_file():
    raise SystemExit("[ERROR] assets/css/style.css bulunamadı.")

missing = [name for name in PAGES if not (ROOT / name).is_file()]
if missing:
    raise SystemExit("[ERROR] Eksik HTML dosyaları: " + ", ".join(missing))

for name in PAGES:
    content = (ROOT / name).read_text(encoding="utf-8")
    if not re.search(r"<head\b", content, re.I):
        raise SystemExit(f"[ERROR] {name}: HTML head alanı bulunamadı.")

print("[OK] 12 HTML sayfası bulundu.")
print("[OK] Ana JavaScript ve CSS dosyaları bulundu.")

# ---------------------------------------------------------
# 2. BACKUP
# ---------------------------------------------------------

stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
BACKUP = ROOT.parent / f"web-studio-backup-v4.7-{stamp}"

FILES_TO_BACKUP = PAGES + [".gitignore"]

for name in FILES_TO_BACKUP:
    source = ROOT / name
    if source.exists():
        target = BACKUP / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)

print(f"[OK] Yedek oluşturuldu: {BACKUP}")

# ---------------------------------------------------------
# 3. PERFORMANCE: IMAGE LOADING
# ---------------------------------------------------------

def update_img_tag(match, counter):
    tag = match.group(0)
    index = counter[0]
    counter[0] += 1

    def set_attribute(source, name, value):
        pattern = re.compile(
            rf'(\s{re.escape(name)}\s*=\s*)(["\'])(.*?)\2',
            re.I | re.S
        )

        if pattern.search(source):
            return pattern.sub(
                lambda m: m.group(1) + m.group(2) + value + m.group(2),
                source,
                count=1
            )

        if re.search(rf'\s{re.escape(name)}(?:\s|=|/?>)', source, re.I):
            return source

        return source[:-1] + f' {name}="{value}">'

    # Hero/first image: eager loading.
    # Other images: lazy loading.
    loading = "eager" if index == 0 else "lazy"

    tag = set_attribute(tag, "loading", loading)
    tag = set_attribute(tag, "decoding", "async")

    if index == 0:
        tag = set_attribute(tag, "fetchpriority", "high")

    return tag


def optimize_html_images(html):
    counter = [0]

    html = re.sub(
        r"<img\b[^>]*>",
        lambda match: update_img_tag(match, counter),
        html,
        flags=re.I
    )

    return html, counter[0]


# ---------------------------------------------------------
# 4. PERFORMANCE: RESOURCE PRECONNECT
# ---------------------------------------------------------

IMAGE_PRECONNECT = (
    '<link rel="preconnect" href="https://images.unsplash.com" crossorigin>'
)

def add_preconnect(html):
    if "images.unsplash.com" not in html:
        return html

    if re.search(
        r'<link\b[^>]*rel=["\']preconnect["\'][^>]*'
        r'href=["\']https://images\.unsplash\.com["\']',
        html,
        re.I
    ):
        return html

    return re.sub(
        r"(<head\b[^>]*>)",
        lambda m: m.group(1) + "\n" + IMAGE_PRECONNECT + "\n",
        html,
        count=1,
        flags=re.I
    )


# ---------------------------------------------------------
# 5. HTML UPDATES
# ---------------------------------------------------------

total_images = 0
optimized_pages = 0

for name in PAGES:
    path = ROOT / name
    original = path.read_text(encoding="utf-8")

    updated, image_count = optimize_html_images(original)
    updated = add_preconnect(updated)

    if updated != original:
        path.write_text(updated, encoding="utf-8")
        optimized_pages += 1

    total_images += image_count

print(f"[OK] Görsel optimizasyonu uygulanan sayfa: {optimized_pages}")
print(f"[OK] Kontrol edilen img etiketi: {total_images}")
print("[OK] Lazy loading, async decoding ve ilk görsel önceliği ayarlandı.")
print("[OK] Unsplash bağlantısı için preconnect kontrol edildi.")

# ---------------------------------------------------------
# 6. GITIGNORE HARDENING
# ---------------------------------------------------------

gitignore = ROOT / ".gitignore"
existing = gitignore.read_text(encoding="utf-8") if gitignore.exists() else ""

extra_rules = [
    "",
    "# Python generated files",
    "__pycache__/",
    "*.py[cod]",
    "",
    "# Local environments and logs",
    ".venv/",
    "venv/",
    "*.log",
    ".pytest_cache/",
    "",
    "# Build output",
    "dist/",
    "build/",
]

new_rules = [
    line for line in extra_rules
    if line and line not in existing.splitlines()
]

if new_rules:
    with gitignore.open("a", encoding="utf-8") as file:
        file.write("\n" + "\n".join(new_rules) + "\n")

print("[OK] .gitignore güvenli yerel dosya kuralları güncellendi.")

# ---------------------------------------------------------
# 7. SECURITY HEADERS: NETLIFY / CLOUDFLARE PAGES
# ---------------------------------------------------------

headers_content = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY
  Permissions-Policy: camera=(), microphone=(), geolocation=()

/*.html
  Cache-Control: no-cache

/assets/*
  Cache-Control: public, max-age=86400
"""

# ---------------------------------------------------------
# 8. SECURITY HEADERS: APACHE
# ---------------------------------------------------------

apache_content = """# ZenTR Studio security headers
# Requires Apache mod_headers.
# HTTPS redirect and HSTS are intentionally not enabled yet.

<IfModule mod_headers.c>
    Header always set X-Content-Type-Options "nosniff"
    Header always set Referrer-Policy "strict-origin-when-cross-origin"
    Header always set X-Frame-Options "DENY"
    Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
</IfModule>
"""

# ---------------------------------------------------------
# 9. SECURITY HEADERS: NGINX
# ---------------------------------------------------------

nginx_content = """# Add inside the relevant server { } block.
# HTTPS redirect and HSTS are intentionally not enabled yet.

add_header X-Content-Type-Options "nosniff" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header X-Frame-Options "DENY" always;
add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;
"""

# ---------------------------------------------------------
# 10. DEPLOYMENT DOCUMENTATION
# ---------------------------------------------------------

documentation = """# ZenTR Studio — Security Headers

This project is currently developed and tested on localhost.

## Which file should be used?

- Netlify / Cloudflare Pages: `_headers`
- Apache hosting: `.htaccess`
- Nginx hosting: `nginx-security-headers.conf`

Do not install all three configurations on the same server.
Use only the configuration supported by the hosting provider.

## Headers included

- X-Content-Type-Options
- Referrer-Policy
- X-Frame-Options
- Permissions-Policy

## Intentionally deferred

### HTTPS and HSTS

Enable HTTPS redirection and HSTS only after:
1. The final domain is configured.
2. A valid TLS certificate is installed.
3. HTTP-to-HTTPS redirection is tested.
4. All site resources work over HTTPS.

### Content Security Policy (CSP)

A strict CSP is not enabled yet.

The current demo pages contain inline JavaScript, inline CSS,
and inline event handlers. A strict CSP could break these pages.

Before enabling CSP:
1. Move inline JavaScript into external files.
2. Remove inline event handlers.
3. Move inline CSS into external stylesheets where practical.
4. Define and test the required external resource origins.
5. Test CSP in report-only mode before enforcement.

Do not add `unsafe-eval`.

## Localhost limitation

Python's built-in HTTP server does not read `_headers`,
`.htaccess`, or Nginx configuration files.

These files become effective only when deployed to a compatible
server or hosting provider.

## Forms

The main contact form prepares a WhatsApp message.
Demo booking forms are demonstrations and do not create real bookings.
No server-side form processing or database is configured.
"""

new_files = {
    "_headers": headers_content,
    ".htaccess": apache_content,
    "nginx-security-headers.conf": nginx_content,
    "SECURITY-HEADERS.md": documentation,
}

for name, content in new_files.items():
    path = ROOT / name

    if path.exists():
        print(f"[SKIP] Var olan dosya korunuyor: {name}")
        continue

    path.write_text(content, encoding="utf-8")
    print(f"[OK] Oluşturuldu: {name}")

# ---------------------------------------------------------
# 11. SECRET SCAN
# ---------------------------------------------------------

SECRET_PATTERNS = [
    (
        "PRIVATE KEY",
        re.compile(
            r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"
        )
    ),
    (
        "AWS ACCESS KEY",
        re.compile(r"\bAKIA[0-9A-Z]{16}\b")
    ),
    (
        "GITHUB TOKEN",
        re.compile(r"\b(?:ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b")
    ),
    (
        "SLACK TOKEN",
        re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")
    ),
    (
        "STRIPE LIVE SECRET",
        re.compile(r"\bsk_live_[A-Za-z0-9]{20,}\b")
    ),
    (
        "GOOGLE API KEY",
        re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")
    ),
]

SKIP_DIRS = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    "dist",
    "build",
}

secret_findings = []
scanned_files = 0

for path in ROOT.rglob("*"):
    if not path.is_file():
        continue

    if any(part in SKIP_DIRS for part in path.parts):
        continue

    if path.stat().st_size > 2_000_000:
        continue

    try:
        content = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue

    scanned_files += 1

    for line_number, line in enumerate(content.splitlines(), 1):
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(line):
                secret_findings.append(
                    (str(path.relative_to(ROOT)), line_number, label)
                )

print(f"\n[OK] Gizli bilgi taraması: {scanned_files} metin dosyası")

if secret_findings:
    print("[WARNING] Olası gizli bilgi eşleşmeleri bulundu:")

    for filename, line_number, label in secret_findings:
        # Secret value is never printed.
        print(f"  {filename}:{line_number} — {label}")

    print("[WARNING] Eşleşmeleri manuel incele. Değerleri GitHub'a gönderme.")
else:
    print("[OK] Bilinen anahtar/token desenlerinde eşleşme bulunmadı.")

# ---------------------------------------------------------
# 12. SECURITY / PERFORMANCE AUDIT
# ---------------------------------------------------------

print("\n===== AUDIT RESULTS =====")

total_inline_events = 0
total_inline_scripts = 0
total_external_images = 0
total_target_blank = 0
total_missing_noopener = 0
total_forms = 0
total_images_found = 0

for name in PAGES:
    content = (ROOT / name).read_text(encoding="utf-8")

    inline_events = len(re.findall(r"\son[a-z]+\s*=", content, re.I))
    inline_scripts = len(re.findall(
        r"<script\b(?![^>]*\bsrc\s*=)[^>]*>",
        content,
        re.I
    ))
    external_images = len(re.findall(
        r"<img\b[^>]*src\s*=\s*['\"]https?://",
        content,
        re.I
    ))
    target_blank = len(re.findall(
        r"<a\b[^>]*target\s*=\s*['\"]_blank['\"]",
        content,
        re.I
    ))

    blank_links = re.findall(
        r"<a\b[^>]*target\s*=\s*['\"]_blank['\"][^>]*>",
        content,
        re.I
    )

    missing_noopener = sum(
        1 for tag in blank_links
        if not re.search(r"\bnoopener\b", tag, re.I)
    )

    forms = len(re.findall(r"<form\b", content, re.I))
    images = len(re.findall(r"<img\b", content, re.I))

    total_inline_events += inline_events
    total_inline_scripts += inline_scripts
    total_external_images += external_images
    total_target_blank += target_blank
    total_missing_noopener += missing_noopener
    total_forms += forms
    total_images_found += images

    print(
        f"{name}: images={images}, "
        f"inline_scripts={inline_scripts}, "
        f"inline_events={inline_events}, "
        f"forms={forms}"
    )

print("\n===== SUMMARY =====")
print(f"HTML pages: {len(PAGES)}")
print(f"Images: {total_images_found}")
print(f"External image tags: {total_external_images}")
print(f"Inline script blocks: {total_inline_scripts}")
print(f"Inline event handlers: {total_inline_events}")
print(f"Forms: {total_forms}")
print(f"Links using target=_blank: {total_target_blank}")
print(f"target=_blank missing noopener: {total_missing_noopener}")

if total_missing_noopener:
    print("[WARNING] Güvenli olmayan yeni sekme bağlantıları manuel incelenmeli.")
else:
    print("[OK] target=_blank bağlantılarında noopener kontrolü temiz.")

if total_inline_scripts or total_inline_events:
    print("[INFO] CSP henüz etkinleştirilmedi; inline kodlar mevcut.")

print("\n===== V4.7 COMPLETE =====")
print("Yedek:", BACKUP)
print("Domain/HTTPS canlı testi yapılmadı; localhost için atlandı.")
print("Dosyalar otomatik commit veya push edilmedi.")
