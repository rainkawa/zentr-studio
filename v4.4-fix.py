from pathlib import Path
from datetime import datetime
import json
import re
import shutil
import sys

ROOT = Path(".")
LOCALES = ["en", "ru", "sq", "sr", "tr"]
PAGES = [
    "index.html",
    "about.html",
    "services.html",
    "pricing.html",
    "contact.html",
    "faq.html",
    "demos.html",
]
JS_FILE = Path("assets/js/app.js")
CSS_FILE = Path("assets/css/style.css")
CONTACT_FILE = Path("contact.html")
GITIGNORE = Path(".gitignore")
OLD_PYC = Path("__pycache__/v4.3-fix.cpython-314.pyc")

stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup_dir = Path("backup") / f"v4.4-{stamp}"

FILES = [
    *[Path(p) for p in PAGES],
    JS_FILE,
    CSS_FILE,
    GITIGNORE,
    *[Path(f"locales/{lang}.json") for lang in LOCALES],
    OLD_PYC,
]

originals = {}
for path in FILES:
    originals[path] = path.read_bytes() if path.exists() else None

def read(path):
    return path.read_text(encoding="utf-8")

def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

def flatten(obj, prefix=""):
    result = {}
    if isinstance(obj, dict):
        for key, value in obj.items():
            name = f"{prefix}.{key}" if prefix else key
            result.update(flatten(value, name))
    else:
        result[prefix] = obj
    return result

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

try:
    # -------------------------------------------------
    # 1. BACKUP
    # -------------------------------------------------
    backup_dir.mkdir(parents=True, exist_ok=True)

    for path, content in originals.items():
        if content is not None:
            target = backup_dir / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)

    print("[1/8] Backup created:", backup_dir)

    # -------------------------------------------------
    # 2. LOCALIZATION
    # -------------------------------------------------
    translations = {
        "en": {
            "skip": "Skip to main content",
            "email": "Email",
            "k14": "First-year technical support for the delivered website",
            "k39": "First-year technical support",
            "k40": "Technical support for issues related to the delivered website during the first year.",
            "k41": "Website operation",
            "k42": "Help with website accessibility and basic operation.",
            "k43": "Basic security checks",
            "k44": "Basic technical security checks for the delivered website.",
            "k45": "Small technical adjustments",
            "k46": "Minor technical corrections to the delivered website.",
        },
        "tr": {
            "skip": "Ana içeriğe geç",
            "email": "E-posta",
            "k14": "Teslim edilen web sitesi için ilk yıl teknik destek",
            "k39": "İlk yıl teknik destek",
            "k40": "İlk yıl boyunca teslim edilen web sitesiyle ilgili teknik sorunlarda destek.",
            "k41": "Web sitesinin çalışması",
            "k42": "Web sitesine erişim ve temel çalışma sorunlarında yardım.",
            "k43": "Temel güvenlik kontrolleri",
            "k44": "Teslim edilen web sitesi için temel teknik güvenlik kontrolleri.",
            "k45": "Küçük teknik düzenlemeler",
            "k46": "Teslim edilen web sitesinde küçük teknik düzeltmeler.",
        },
        "sq": {
            "skip": "Kalo te përmbajtja kryesore",
            "email": "Email",
            "k14": "Mbështetje teknike gjatë vitit të parë për uebfaqen e dorëzuar",
            "k39": "Mbështetje teknike për vitin e parë",
            "k40": "Mbështetje për problemet teknike të uebfaqes së dorëzuar gjatë vitit të parë.",
            "k41": "Funksionimi i uebfaqes",
            "k42": "Ndihmë për qasjen dhe funksionimin bazë të uebfaqes.",
            "k43": "Kontrolle bazë të sigurisë",
            "k44": "Kontrolle bazë të sigurisë teknike për uebfaqen e dorëzuar.",
            "k45": "Rregullime të vogla teknike",
            "k46": "Korrigjime të vogla teknike në uebfaqen e dorëzuar.",
        },
        "sr": {
            "skip": "Pređi na glavni sadržaj",
            "email": "E-pošta",
            "k14": "Tehnička podrška za isporučeni sajt tokom prve godine",
            "k39": "Tehnička podrška tokom prve godine",
            "k40": "Tehnička podrška za probleme sa isporučenim sajtom tokom prve godine.",
            "k41": "Rad veb-sajta",
            "k42": "Pomoć u vezi sa dostupnošću i osnovnim radom sajta.",
            "k43": "Osnovne bezbednosne provere",
            "k44": "Osnovne tehničke bezbednosne provere isporučenog sajta.",
            "k45": "Manje tehničke izmene",
            "k46": "Manje tehničke ispravke na isporučenom sajtu.",
        },
        "ru": {
            "skip": "Перейти к основному содержимому",
            "email": "Электронная почта",
            "k14": "Техническая поддержка переданного сайта в течение первого года",
            "k39": "Техническая поддержка в течение первого года",
            "k40": "Техническая помощь по вопросам работы переданного сайта в течение первого года.",
            "k41": "Работа сайта",
            "k42": "Помощь с доступностью и базовой работой сайта.",
            "k43": "Базовые проверки безопасности",
            "k44": "Базовые технические проверки безопасности переданного сайта.",
            "k45": "Небольшие технические изменения",
            "k46": "Небольшие технические исправления переданного сайта.",
        },
    }

    locale_data = {}

    for lang in LOCALES:
        path = Path(f"locales/{lang}.json")
        data = json.loads(read(path))

        data.setdefault("accessibility", {})
        data["accessibility"]["skipToContent"] = translations[lang]["skip"]

        data.setdefault("contact", {})
        data["contact"]["emailLabel"] = translations[lang]["email"]

        pricing = data.setdefault("pricing_page", {})
        pricing["k14"] = translations[lang]["k14"]

        for key in ["k39", "k40", "k41", "k42", "k43", "k44", "k45", "k46"]:
            pricing[key] = translations[lang][key]

        locale_data[lang] = data
        write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")

    print("[2/8] Five locale files updated.")

    # -------------------------------------------------
    # 3. SKIP LINKS + MAIN LANDMARKS
    # -------------------------------------------------
    for filename in PAGES:
        path = Path(filename)
        html = read(path)

        if 'class="skip-link"' not in html:
            body = re.search(r"<body\b[^>]*>", html, re.I)
            require(body is not None, f"{filename}: body tag not found.")

            link = (
                '\n<a class="skip-link" href="#main-content" '
                'data-i18n="accessibility.skipToContent">'
                'Skip to main content</a>\n'
            )
            html = html[:body.end()] + link + html[body.end():]

        main = re.search(r"<main\b[^>]*>", html, re.I)
        require(main is not None, f"{filename}: main tag not found.")

        opening = main.group(0)

        if not re.search(r'\bid=["\']main-content["\']', opening, re.I):
            require(
                not re.search(r"\bid\s*=", opening, re.I),
                f"{filename}: main already has another ID."
            )
            updated = opening[:-1] + ' id="main-content">'
            html = html[:main.start()] + updated + html[main.end():]

        # Give the language selector a programmatic relationship
        # to its options container.
        pattern = re.compile(
            r'(<button\b[^>]*\bid=["\']language-button["\'][^>]*)(>)',
            re.I
        )

        def add_language_controls(match):
            tag = match.group(1)
            if "aria-controls=" not in tag:
                tag += ' aria-controls="language-options"'
            return tag + match.group(2)

        html, count = pattern.subn(add_language_controls, html, count=1)
        require(count == 1, f"{filename}: language button not found.")

        write(path, html)

    print("[3/8] Skip links and main landmarks added to seven pages.")

    # -------------------------------------------------
    # 4. CONTACT EMAIL STATUS
    # -------------------------------------------------
    contact = read(CONTACT_FILE)

    old_email = (
        '<a href="mailto:info@zentrstudio.com">'
        '<strong>Email</strong><span>info@zentrstudio.com</span></a>'
    )

    new_email = (
        '<div class="contact-link-static">'
        '<strong data-i18n="contact.emailLabel">Email</strong>'
        '<span>info@zentrstudio.com</span></div>'
    )

    if old_email in contact:
        contact = contact.replace(old_email, new_email, 1)
    elif 'class="contact-link-static"' not in contact:
        raise RuntimeError("Contact email block did not match expected source.")

    contact = contact.replace(
        ".contact-links a{display:block;",
        ".contact-links a,.contact-links .contact-link-static{display:block;",
        1
    )

    require(
        'class="contact-link-static"' in contact,
        "Static email contact block was not created."
    )
    require(
        "mailto:info@zentrstudio.com" not in contact,
        "Inactive email still has a mailto link."
    )

    write(CONTACT_FILE, contact)
    print("[4/8] Inactive email is no longer presented as a working link.")

    # -------------------------------------------------
    # 5. ACCESSIBLE GLOBAL CSS
    # -------------------------------------------------
    css = read(CSS_FILE)

    if ".skip-link {" not in css:
        css += """

/* V4.4 — keyboard accessibility */
.skip-link {
  position: fixed;
  top: 12px;
  left: 12px;
  z-index: 100000;
  padding: 12px 18px;
  background: var(--accent);
  color: #101114;
  font-weight: 700;
  border-radius: 5px;
  text-decoration: none;
  transform: translateY(-160%);
  transition: transform .2s ease;
}

.skip-link:focus,
.skip-link:focus-visible {
  transform: translateY(0);
}

:where(a, button, input, textarea, select, summary):focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 3px;
}

.primary-nav a[aria-current="page"] {
  color: var(--text);
}

@media (prefers-reduced-motion: reduce) {
  .skip-link {
    transition: none;
  }
}
"""

    write(CSS_FILE, css)
    print("[5/8] Keyboard focus and skip-link styles added.")

    # -------------------------------------------------
    # 6. JAVASCRIPT NAVIGATION + KEYBOARD BEHAVIOUR
    # -------------------------------------------------
    js = read(JS_FILE)

    if "function updateCurrentNavigation()" not in js:
        marker = "    function applyTranslations(translations, language) {"
        require(marker in js, "Translation function marker not found.")

        helper = """    function updateCurrentNavigation() {
      const currentFile =
        window.location.pathname.split("/").filter(Boolean).pop() ||
        "index.html";

      document.querySelectorAll(
        ".primary-nav a[href], .header-actions a[href]"
      ).forEach(link => {
        const href = link.getAttribute("href") || "";

        if (/^(?:[a-z][a-z0-9+.-]*:|\\\\/\\\\/|#)/i.test(href)) {
          link.removeAttribute("aria-current");
          return;
        }

        const target = href.split(/[?#]/)[0].split("/").pop() || "index.html";

        if (target === currentFile) {
          link.setAttribute("aria-current", "page");
        } else {
          link.removeAttribute("aria-current");
        }
      });
    }

"""
        js = js.replace(marker, helper + marker, 1)

    if "const localeCodes =" not in js:
        marker = '      updateMeta("twitter:description", description);'
        require(marker in js, "SEO metadata insertion point not found.")

        js = js.replace(
            marker,
            marker + """

      const localeCodes = {
        sq: "sq_AL",
        en: "en_US",
        tr: "tr_TR",
        sr: "sr_RS",
        ru: "ru_RU"
      };

      updateMeta(
        "og:locale",
        localeCodes[language] || "en_US",
        "property"
      );""",
            1
        )

    js = js.replace(
        "    function updateSEO(translations) {",
        "    function updateSEO(translations, language) {",
        1
    )

    old_apply = """      updateSEO(translations);
      activeLanguage = language;"""

    new_apply = """      activeLanguage = language;
      updateSEO(translations, language);
      updateCurrentNavigation();"""

    if old_apply in js:
        js = js.replace(old_apply, new_apply, 1)
    elif "updateSEO(translations, language);" not in js:
        raise RuntimeError("SEO translation call could not be updated.")

    old_escape = """      if (event.key === "Escape") {
        setMenuOpen(false);
        setLanguageMenuOpen(false);
      }"""

    new_escape = """      if (event.key === "Escape") {
        const menuWasOpen =
          Boolean(navigation?.classList.contains("open"));
        const languageWasOpen =
          Boolean(languageOptions?.classList.contains("open"));

        setMenuOpen(false);
        setLanguageMenuOpen(false);

        if (menuWasOpen) {
          menuToggle?.focus();
        } else if (languageWasOpen) {
          languageButton?.focus();
        }
      }"""

    if old_escape in js:
        js = js.replace(old_escape, new_escape, 1)
    elif "const menuWasOpen =" not in js:
        raise RuntimeError("Escape-key handler could not be updated.")

    write(JS_FILE, js)
    print("[6/8] Navigation state, SEO locale and keyboard focus updated.")

    # -------------------------------------------------
    # 7. REPOSITORY HYGIENE
    # -------------------------------------------------
    ignore = read(GITIGNORE) if GITIGNORE.exists() else ""

    additions = []
    if "__pycache__/" not in ignore:
        additions.append("__pycache__/")
    if "*.py[cod]" not in ignore:
        additions.append("*.py[cod]")

    if additions:
        ignore = ignore.rstrip() + "\n\n# Python generated files\n"
        ignore += "\n".join(additions) + "\n"
        write(GITIGNORE, ignore)

    # Remove only the accidentally committed compiled V4.3 file.
    # Keep v4.3-fix.py and all backup/source files.
    if OLD_PYC.exists():
        OLD_PYC.unlink()

    print("[7/8] Python bytecode ignored; old compiled V4.3 artifact removed.")

    # -------------------------------------------------
    # 8. VALIDATION
    # -------------------------------------------------
    flattened = {
        lang: flatten(data)
        for lang, data in locale_data.items()
    }

    reference_keys = set(flattened["en"])

    for lang in LOCALES:
        require(
            set(flattened[lang]) == reference_keys,
            f"Locale key mismatch: {lang}"
        )

    missing = []

    for filename in PAGES:
        html = read(filename)
        refs = re.findall(
            r'data-i18n(?:-html|-list)?=["\']([^"\']+)["\']',
            html
        )

        for key in set(refs):
            for lang in LOCALES:
                if key not in flattened[lang]:
                    missing.append(f"{filename}: {key} ({lang})")

        require(
            'class="skip-link"' in html,
            f"{filename}: skip link missing."
        )
        require(
            'id="main-content"' in html,
            f"{filename}: main-content ID missing."
        )

    require(not missing, "Missing translations:\n" + "\n".join(missing[:30]))

    require(
        'class="contact-link-static"' in read(CONTACT_FILE),
        "Contact email display validation failed."
    )

    require(
        "function updateCurrentNavigation()" in read(JS_FILE),
        "Navigation JavaScript validation failed."
    )

    require(
        "updateMeta(" in read(JS_FILE) and 'og:locale' in read(JS_FILE),
        "SEO locale validation failed."
    )

    require(
        not OLD_PYC.exists(),
        "Old compiled V4.3 artifact still exists."
    )

    require(
        Path("v4.3-fix.py").exists(),
        "V4.3 source script unexpectedly missing."
    )

    for lang in LOCALES:
        json.loads(read(Path(f"locales/{lang}.json")))

    print("[8/8] All V4.4 validation checks passed.")
    print()
    print("V4.4 SUCCESS")
    print("Pages:", len(PAGES))
    print("Locales:", len(LOCALES))
    print("Translation keys per locale:", len(reference_keys))
    print("Missing translation references:", len(missing))
    print("Backup:", backup_dir)
    print()
    print("v4.3-fix.py preserved.")
    print("No Git commit or push was performed.")

except Exception as error:
    print("\nV4.4 ERROR:", error)
    print("Restoring original files...")

    for path, content in originals.items():
        if content is None:
            if path.exists():
                path.unlink()
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)

    print("Rollback completed.")
    sys.exit(1)
