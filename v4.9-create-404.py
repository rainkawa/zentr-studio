from pathlib import Path
from datetime import datetime
import json
import shutil
import re

ROOT = Path(".")
LOCALES = ["sq", "en", "tr", "sr", "ru"]
FILES = [Path(f"locales/{lang}.json") for lang in LOCALES]

for f in FILES:
    if not f.exists():
        raise SystemExit(f"ERROR: Required file not found: {f}")

if not Path("assets/js/app.js").exists():
    raise SystemExit("ERROR: assets/js/app.js not found.")

stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup = Path(f"backups/v4.9-{stamp}")

for f in FILES:
    if f.exists():
        dest = backup / f
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dest)

print(f"Backup created: {backup}")

translations = {
    "sq": {
        "title": "Kjo faqe nuk u gjet.",
        "description": "Adresa që kërkove nuk ekziston ose është zhvendosur. Por mund të vazhdosh të eksplorosh ZenTR Studio.",
        "eyebrow": "GABIMI 404 · FAQE E PANGJESHME",
        "home": "Kthehu në faqen kryesore",
        "demos": "Shiko dizajnet",
        "contact": "Na kontakto",
        "note": "MOS U SHQETËSO. LE TË GJEJMË RRUGËN E DUHUR.",
        "code": "NUK U GJET",
        "seo_title": "Faqja nuk u gjet (404) | ZenTR Studio",
        "seo_description": "Faqja që kërkoni nuk u gjet. Kthehuni te ZenTR Studio dhe eksploroni dizajnet dhe shërbimet tona."
    },
    "en": {
        "title": "This page couldn't be found.",
        "description": "The address you entered doesn't exist or may have been moved. You can still explore what ZenTR Studio has to offer.",
        "eyebrow": "ERROR 404 · PAGE NOT FOUND",
        "home": "Back to homepage",
        "demos": "Explore designs",
        "contact": "Contact us",
        "note": "NO WORRIES. LET'S GET YOU BACK ON TRACK.",
        "code": "NOT FOUND",
        "seo_title": "Page Not Found (404) | ZenTR Studio",
        "seo_description": "The page you requested could not be found. Return to ZenTR Studio to explore our designs and services."
    },
    "tr": {
        "title": "Bu sayfa bulunamadı.",
        "description": "Girdiğin adres mevcut değil veya taşınmış olabilir. Yine de ZenTR Studio çalışmalarını keşfetmeye devam edebilirsin.",
        "eyebrow": "404 HATASI · SAYFA BULUNAMADI",
        "home": "Ana sayfaya dön",
        "demos": "Tasarımları keşfet",
        "contact": "İletişime geç",
        "note": "SORUN DEĞİL. DOĞRU YOLU BİRLİKTE BULALIM.",
        "code": "BULUNAMADI",
        "seo_title": "Sayfa Bulunamadı (404) | ZenTR Studio",
        "seo_description": "Aradığınız sayfa bulunamadı. ZenTR Studio ana sayfasına dönerek tasarımlarımızı ve hizmetlerimizi keşfedin."
    },
    "sr": {
        "title": "Ova stranica nije pronađena.",
        "description": "Adresa koju ste uneli ne postoji ili je možda premeštena. Ipak možete istražiti šta ZenTR Studio nudi.",
        "eyebrow": "GREŠKA 404 · STRANICA NIJE PRONAĐENA",
        "home": "Nazad na početnu stranicu",
        "demos": "Pogledajte dizajne",
        "contact": "Kontaktirajte nas",
        "note": "BEZ BRIGE. VRATIMO SE NA PRAVI PUT.",
        "code": "NIJE PRONAĐENO",
        "seo_title": "Stranica nije pronađena (404) | ZenTR Studio",
        "seo_description": "Tražena stranica nije pronađena. Vratite se na ZenTR Studio i istražite naše dizajne i usluge."
    },
    "ru": {
        "title": "Эта страница не найдена.",
        "description": "Введённый адрес не существует или страница была перемещена. Вы всё ещё можете познакомиться с проектами ZenTR Studio.",
        "eyebrow": "ОШИБКА 404 · СТРАНИЦА НЕ НАЙДЕНА",
        "home": "На главную",
        "demos": "Посмотреть дизайны",
        "contact": "Связаться с нами",
        "note": "НЕ БЕСПОКОЙТЕСЬ. ДАВАЙТЕ НАЙДЁМ НУЖНЫЙ ПУТЬ.",
        "code": "НЕ НАЙДЕНО",
        "seo_title": "Страница не найдена (404) | ZenTR Studio",
        "seo_description": "Запрошенная страница не найдена. Вернитесь на сайт ZenTR Studio и изучите наши дизайны и услуги."
    }
}

# Update all language files without changing existing translations.
for lang in LOCALES:
    path = Path(f"locales/{lang}.json")
    data = json.loads(path.read_text(encoding="utf-8"))

    if not isinstance(data.get("seo"), dict):
        raise SystemExit(f"ERROR: Invalid seo structure in {path}")

    t = translations[lang]

    data["error404"] = {
        "eyebrow": t["eyebrow"],
        "title": t["title"],
        "description": t["description"],
        "home": t["home"],
        "demos": t["demos"],
        "contact": t["contact"],
        "note": t["note"],
        "code": t["code"]
    }

    data["seo"]["404"] = [
        t["seo_title"],
        t["seo_description"]
    ]

    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )

print("Updated all five language files.")

html = r'''<!DOCTYPE html>
<html lang="sq">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#101114">
<meta name="robots" content="noindex,follow">
<meta name="author" content="ZenTR Studio">
<meta name="referrer" content="strict-origin-when-cross-origin">

<title>Page Not Found (404) | ZenTR Studio</title>
<meta name="description" content="The page you requested could not be found. Return to ZenTR Studio to explore our designs and services.">

<link rel="icon" type="image/svg+xml" href="assets/images/favicon.svg">
<link rel="stylesheet" href="assets/css/style.css">

<style>
.error404-page {
  min-height: 100vh;
  min-height: 100svh;
  display: flex;
  flex-direction: column;
  overflow-x: clip;
  background: #101114;
  color: #f5f5f2;
}

.error404-page *,
.error404-page *::before,
.error404-page *::after {
  box-sizing: border-box;
}

.error404-page .header {
  position: relative;
  z-index: 20;
  flex-shrink: 0;
}

.error404-main {
  position: relative;
  isolation: isolate;
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 650px;
  padding: 90px 7%;
  overflow: hidden;
  background:
    radial-gradient(ellipse at 78% 35%, rgba(164,240,107,.105), transparent 34%),
    radial-gradient(ellipse at 15% 85%, rgba(164,240,107,.045), transparent 34%),
    #101114;
}

.error404-main::before {
  content: "";
  position: absolute;
  z-index: -1;
  width: 620px;
  height: 620px;
  right: -220px;
  top: -260px;
  border: 1px solid rgba(164,240,107,.12);
  border-radius: 50%;
  box-shadow:
    0 0 0 65px rgba(164,240,107,.018),
    0 0 0 130px rgba(164,240,107,.012);
  pointer-events: none;
}

.error404-main::after {
  content: "Z.";
  position: absolute;
  z-index: -1;
  right: 6%;
  bottom: -55px;
  color: rgba(255,255,255,.025);
  font-size: clamp(180px, 35vw, 420px);
  line-height: 1;
  font-weight: 800;
  letter-spacing: -25px;
  pointer-events: none;
}

.error404-content {
  width: 100%;
  max-width: 940px;
  margin: auto;
  text-align: center;
}

.error404-eyebrow {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  margin-bottom: 28px;
  color: #a4f06b;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 2.6px;
}

.error404-eyebrow::before,
.error404-eyebrow::after {
  content: "";
  width: 25px;
  height: 1px;
  background: #a4f06b;
}

.error404-number {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
  margin: 0 auto 18px;
  font-family: "Manrope", Arial, sans-serif;
  font-size: clamp(115px, 25vw, 245px);
  font-weight: 800;
  line-height: .85;
  letter-spacing: -15px;
  color: #f5f5f2;
}

.error404-number span:nth-child(2) {
  color: #a4f06b;
}

.error404-code {
  display: block;
  margin-top: 22px;
  color: #737780;
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 4px;
}

.error404-content h1 {
  max-width: 750px;
  margin: 34px auto 17px;
  font-family: "Manrope", Arial, sans-serif;
  font-size: clamp(30px, 5vw, 53px);
  line-height: 1.12;
  letter-spacing: -2px;
  font-weight: 700;
}

.error404-description {
  max-width: 560px;
  margin: 0 auto;
  color: #a5a6ad;
  font-size: 14px;
  line-height: 1.9;
}

.error404-actions {
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
  gap: 13px;
  margin-top: 34px;
}

.error404-actions .button {
  min-height: 49px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  padding: 13px 21px;
  text-decoration: none;
  font-size: 12px;
  font-weight: 700;
  transition: transform .2s, background .2s, border-color .2s;
}

.error404-actions .button:hover {
  transform: translateY(-3px);
}

.error404-actions .primary {
  background: #a4f06b;
  color: #11140e;
  border: 1px solid #a4f06b;
}

.error404-actions .primary:hover {
  background: #c3ff9d;
  border-color: #c3ff9d;
}

.error404-actions .secondary {
  background: transparent;
  color: #f5f5f2;
  border: 1px solid rgba(255,255,255,.2);
}

.error404-actions .secondary:hover {
  border-color: #a4f06b;
  color: #a4f06b;
}

.error404-note {
  display: block;
  margin-top: 42px;
  color: #6f737c;
  font-size: 9px;
  letter-spacing: 2px;
  line-height: 1.8;
}

.error404-page footer {
  flex-shrink: 0;
}

.error404-page .skip-link:focus {
  z-index: 1000;
}

@media (max-width: 850px) {
  .error404-main {
    min-height: 600px;
    padding: 75px 6%;
  }
}

@media (max-width: 600px) {
  .error404-main {
    min-height: 570px;
    padding: 65px 6%;
  }

  .error404-number {
    letter-spacing: -8px;
  }

  .error404-content h1 {
    letter-spacing: -1.2px;
  }

  .error404-description {
    font-size: 13px;
  }

  .error404-actions {
    flex-direction: column;
    align-items: stretch;
    max-width: 310px;
    margin: 29px auto 0;
  }

  .error404-actions .button {
    width: 100%;
  }

  .error404-note {
    max-width: 260px;
    margin: 32px auto 0;
  }
}

@media (prefers-reduced-motion: reduce) {
  .error404-actions .button {
    transition: none;
  }

  .error404-actions .button:hover {
    transform: none;
  }
}
</style>
</head>

<body class="error404-page" id="top">

<a class="skip-link" href="#main-content" data-i18n="accessibility.skipToContent">Skip to main content</a>

<header class="header">
  <a class="logo" href="index.html" aria-label="ZenTR Studio homepage">ZenTR<span>.</span></a>

  <button class="menu-toggle" type="button"
    aria-label="Open navigation"
    aria-controls="site-navigation"
    aria-expanded="false">
    <span></span><span></span><span></span>
  </button>

  <nav class="primary-nav" id="site-navigation" aria-label="Main navigation">
    <a href="demos.html" data-i18n="nav.demos">Designs</a>
    <a href="services.html" data-i18n="nav.services">Services</a>
    <a href="pricing.html" data-i18n="nav.pricing">Pricing</a>
    <a href="about.html" data-i18n="nav.about">About</a>
    <a href="faq.html" data-i18n="nav.faq">FAQ</a>
    <a href="contact.html" data-i18n="nav.contactPage">Contact</a>
    <a href="how-we-work.html" data-i18n="nav.process">How We Work</a>
  </nav>

  <div class="header-actions">
    <div class="language-menu">
      <button id="language-button" type="button"
        aria-label="Choose language"
        aria-controls="language-options"
        aria-haspopup="menu"
        aria-expanded="false">🇦🇱</button>

      <div id="language-options" class="language-options"
        role="menu" aria-label="Choose language" hidden="hidden">
        <button type="button" data-lang="sq" role="menuitem" tabindex="-1">🇦🇱 Shqip</button>
        <button type="button" data-lang="en" role="menuitem" tabindex="-1">🇬🇧 English</button>
        <button type="button" data-lang="tr" role="menuitem" tabindex="-1">🇹🇷 Türkçe</button>
        <button type="button" data-lang="sr" role="menuitem" tabindex="-1">🇷🇸 Српски</button>
        <button type="button" data-lang="ru" role="menuitem" tabindex="-1">🇷🇺 Русский</button>
      </div>
    </div>

    <a class="nav-button" href="https://wa.me/38349317381"
      target="_blank" rel="noopener noreferrer"
      data-i18n="nav.contact">Get in touch ↗</a>
  </div>
</header>

<main class="error404-main" id="main-content" tabindex="-1">
  <section class="error404-content" aria-labelledby="error404-title">

    <div class="error404-eyebrow" data-i18n="error404.eyebrow">
      ERROR 404 · PAGE NOT FOUND
    </div>

    <div class="error404-number" aria-label="404">
      <span>4</span><span>0</span><span>4</span>
    </div>

    <span class="error404-code" data-i18n="error404.code">NOT FOUND</span>

    <h1 id="error404-title" data-i18n="error404.title">
      This page couldn't be found.
    </h1>

    <p class="error404-description" data-i18n="error404.description">
      The address you entered doesn't exist or may have been moved.
    </p>

    <div class="error404-actions">
      <a class="button primary" href="index.html">
        <span data-i18n="error404.home">Back to homepage</span>
        <span aria-hidden="true">↗</span>
      </a>

      <a class="button secondary" href="demos.html">
        <span data-i18n="error404.demos">Explore designs</span>
        <span aria-hidden="true">↗</span>
      </a>

      <a class="button secondary" href="contact.html">
        <span data-i18n="error404.contact">Contact us</span>
        <span aria-hidden="true">↗</span>
      </a>
    </div>

    <span class="error404-note" data-i18n="error404.note">
      NO WORRIES. LET'S GET YOU BACK ON TRACK.
    </span>

  </section>
</main>

<footer>
  <a class="logo" href="index.html">ZenTR<span>.</span></a>
  <span data-i18n="footer.copyright">© 2026 ZenTR Studio. All rights reserved.</span>
  <a href="#top" data-i18n="footer.top">Back to top ↑</a>
</footer>

<script src="assets/js/app.js"></script>
</body>
</html>
'''

Path("404.html").write_text(html, encoding="utf-8")
print("Created 404.html")

# Validation
errors = []

for lang in LOCALES:
    path = Path(f"locales/{lang}.json")
    data = json.loads(path.read_text(encoding="utf-8"))

    required = [
        "eyebrow", "title", "description", "home",
        "demos", "contact", "note", "code"
    ]

    block = data.get("error404", {})
    for key in required:
        if not isinstance(block.get(key), str) or not block[key].strip():
            errors.append(f"{lang}: missing error404.{key}")

    seo = data.get("seo", {}).get("404")
    if not isinstance(seo, list) or len(seo) != 2:
        errors.append(f"{lang}: missing seo.404")

page = Path("404.html").read_text(encoding="utf-8")

for marker in [
    'id="main-content"',
    'id="site-navigation"',
    'id="language-button"',
    'id="language-options"',
    'data-i18n="error404.title"',
    'data-i18n="error404.description"',
    'data-i18n="error404.home"',
    'data-i18n="error404.demos"',
    'data-i18n="error404.contact"',
    'assets/js/app.js',
    'assets/css/style.css',
    'noindex,follow'
]:
    if marker not in page:
        errors.append(f"404.html: missing {marker}")

if page.count('data-lang=') != 5:
    errors.append("404.html: language selector must contain exactly five languages.")

if not Path("index.html").exists():
    errors.append("index.html missing.")

if errors:
    print("\nVALIDATION FAILED:")
    for error in errors:
        print(" -", error)
    raise SystemExit("Fix errors before committing.")

print("\n===================================")
print("V4.9 VALIDATION PASSED")
print("===================================")
print("404.html created")
print("5 locale files updated")
print("404 SEO translations added")
print("Existing app.js reused")
print("Navigation and language selector included")
print("No sitemap entry added (404 pages should not be indexed)")
print(f"Backup: {backup}")
print("\nNo Git commit or push was performed.")
