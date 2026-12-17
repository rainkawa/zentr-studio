from pathlib import Path
from datetime import datetime
import json
import re
import shutil
import subprocess
import sys

ROOT = Path(".")
LOCALES = ["sq", "en", "tr", "sr", "ru"]

MAIN_PAGES = [
    "index.html", "about.html", "services.html",
    "pricing.html", "contact.html", "faq.html", "demos.html"
]

DEMO_PAGES = [
    "barber.html", "beauty.html", "massage.html",
    "restaurant.html", "tattoo.html"
]

LOCALE_FILES = [Path("locales") / f"{lang}.json" for lang in LOCALES]
APP_JS = Path("assets/js/app.js")
CSS_FILE = Path("assets/css/style.css")

REQUIRED = [Path(p) for p in MAIN_PAGES + DEMO_PAGES]
REQUIRED += LOCALE_FILES + [APP_JS, CSS_FILE]

for path in REQUIRED:
    if not path.is_file():
        raise SystemExit(f"HATA: Gerekli dosya bulunamadı: {path}")

print("\n===== ZENTR STUDIO V4.5 QUALITY UPGRADE =====")

# ---------------------------------------------------------
# 1. LOAD AND VALIDATE EXISTING FILES
# ---------------------------------------------------------

original = {p: p.read_text(encoding="utf-8") for p in REQUIRED}
updated = dict(original)

locales = {}
for lang, path in zip(LOCALES, LOCALE_FILES):
    try:
        locales[lang] = json.loads(original[path])
    except Exception as exc:
        raise SystemExit(f"HATA: {path} JSON okunamadı: {exc}")

def flatten_keys(obj, prefix=""):
    result = set()
    if isinstance(obj, dict):
        for key, value in obj.items():
            full = f"{prefix}.{key}" if prefix else key
            result.add(full)
            result.update(flatten_keys(value, full))
    return result

key_sets = {lang: flatten_keys(data) for lang, data in locales.items()}
reference_keys = key_sets["sq"]

for lang in LOCALES[1:]:
    missing = reference_keys - key_sets[lang]
    extra = key_sets[lang] - reference_keys
    if missing or extra:
        raise SystemExit(
            f"HATA: {lang} çeviri anahtarları tutarsız.\n"
            f"Eksik: {sorted(missing)[:15]}\n"
            f"Fazla: {sorted(extra)[:15]}"
        )

print(f"[OK] Beş dil dosyası yüklendi. Ortak anahtar: {len(reference_keys)}")

# ---------------------------------------------------------
# 2. ADD ACCESSIBILITY TRANSLATIONS
# ---------------------------------------------------------

accessibility_translations = {
    "sq": {
        "skipToContent": "Kalo te përmbajtja kryesore",
        "openNavigation": "Hap navigimin",
        "closeNavigation": "Mbyll navigimin",
        "chooseLanguage": "Zgjidh gjuhën",
        "mainNavigation": "Navigimi kryesor"
    },
    "en": {
        "skipToContent": "Skip to main content",
        "openNavigation": "Open navigation",
        "closeNavigation": "Close navigation",
        "chooseLanguage": "Choose language",
        "mainNavigation": "Main navigation"
    },
    "tr": {
        "skipToContent": "Ana içeriğe geç",
        "openNavigation": "Menüyü aç",
        "closeNavigation": "Menüyü kapat",
        "chooseLanguage": "Dil seç",
        "mainNavigation": "Ana navigasyon"
    },
    "sr": {
        "skipToContent": "Pređi na glavni sadržaj",
        "openNavigation": "Otvori navigaciju",
        "closeNavigation": "Zatvori navigaciju",
        "chooseLanguage": "Izaberite jezik",
        "mainNavigation": "Glavna navigacija"
    },
    "ru": {
        "skipToContent": "Перейти к основному содержимому",
        "openNavigation": "Открыть меню",
        "closeNavigation": "Закрыть меню",
        "chooseLanguage": "Выбрать язык",
        "mainNavigation": "Основная навигация"
    }
}

for lang in LOCALES:
    locales[lang]["accessibility"] = accessibility_translations[lang]
    updated[Path("locales") / f"{lang}.json"] = (
        json.dumps(locales[lang], ensure_ascii=False, indent=2) + "\n"
    )

# ---------------------------------------------------------
# 3. UPDATE MAIN SITE HTML
# ---------------------------------------------------------

def add_attribute(tag, name, value):
    if re.search(rf'\b{re.escape(name)}\s*=', tag, re.I):
        return re.sub(
            rf'\b{re.escape(name)}\s*=\s*(["\']).*?\1',
            f'{name}="{value}"',
            tag,
            count=1,
            flags=re.I
        )
    return tag[:-1] + f' {name}="{value}">'

for filename in MAIN_PAGES:
    path = Path(filename)
    html = updated[path]

    if not re.search(r"<header\b", html, re.I):
        raise SystemExit(f"HATA: {filename} içinde header bulunamadı.")

    if not re.search(r"<main\b", html, re.I):
        raise SystemExit(f"HATA: {filename} içinde main bulunamadı.")

    # Skip link.
    if 'href="#main-content"' not in html:
        skip = (
            '<a class="skip-link" href="#main-content" '
            'data-i18n="accessibility.skipToContent">'
            'Skip to main content</a>\n'
        )
        html = re.sub(r"(<header\b)", skip + r"\1", html, count=1, flags=re.I)

    # Main landmark.
    def fix_main(match):
        tag = match.group(0)
        if not re.search(r'\bid\s*=', tag, re.I):
            tag = tag[:-1] + ' id="main-content">'
        else:
            tag = re.sub(
                r'\bid\s*=\s*(["\']).*?\1',
                'id="main-content"',
                tag,
                count=1,
                flags=re.I
            )
        if not re.search(r'\btabindex\s*=', tag, re.I):
            tag = tag[:-1] + ' tabindex="-1">'
        return tag

    html = re.sub(r"<main\b[^>]*>", fix_main, html, count=1, flags=re.I)

    # Mobile menu button.
    def fix_menu_button(match):
        tag = match.group(0)
        tag = add_attribute(tag, "type", "button")
        tag = add_attribute(tag, "aria-controls", "site-navigation")
        tag = add_attribute(tag, "aria-expanded", "false")
        tag = add_attribute(tag, "aria-label", "Open navigation")
        return tag

    html, menu_count = re.subn(
        r'<button\b(?=[^>]*class=["\'][^"\']*menu-toggle)[^>]*>',
        fix_menu_button,
        html,
        count=1,
        flags=re.I
    )

    if menu_count != 1:
        raise SystemExit(f"HATA: {filename} menü düğmesi bulunamadı.")

    # Navigation landmark.
    html = re.sub(
        r'<nav\b(?=[^>]*id=["\']site-navigation["\'])[^>]*>',
        lambda m: add_attribute(m.group(0), "aria-label", "Main navigation"),
        html,
        count=1,
        flags=re.I
    )

    # Mark current page in navigation.
    def mark_current_nav(match):
        block = match.group(0)

        def mark_link(link_match):
            tag = link_match.group(0)
            href = re.search(r'href=["\']([^"\']+)["\']', tag, re.I)
            if href and href.group(1).split("#")[0] == filename:
                return add_attribute(tag, "aria-current", "page")
            return re.sub(r'\s+aria-current=["\'][^"\']*["\']', "", tag)

        return re.sub(r"<a\b[^>]*>", mark_link, block, flags=re.I)

    html = re.sub(
        r'<nav\b(?=[^>]*id=["\']site-navigation["\'])[\s\S]*?</nav>',
        mark_current_nav,
        html,
        count=1,
        flags=re.I
    )

    # Language button.
    def fix_language_button(match):
        tag = match.group(0)
        tag = add_attribute(tag, "type", "button")
        tag = add_attribute(tag, "aria-controls", "language-options")
        tag = add_attribute(tag, "aria-haspopup", "menu")
        tag = add_attribute(tag, "aria-expanded", "false")
        tag = add_attribute(tag, "aria-label", "Choose language")
        return tag

    html, language_count = re.subn(
        r'<button\b(?=[^>]*id=["\']language-button["\'])[^>]*>',
        fix_language_button,
        html,
        count=1,
        flags=re.I
    )

    if language_count != 1:
        raise SystemExit(f"HATA: {filename} dil düğmesi bulunamadı.")

    # Language options menu.
    def fix_language_options(match):
        tag = match.group(0)
        tag = add_attribute(tag, "role", "menu")
        tag = add_attribute(tag, "aria-label", "Choose language")
        tag = add_attribute(tag, "hidden", "hidden")
        return tag

    html = re.sub(
        r'<div\b(?=[^>]*id=["\']language-options["\'])[^>]*>',
        fix_language_options,
        html,
        count=1,
        flags=re.I
    )

    # Language menu items.
    html = re.sub(
        r'<button\b(?=[^>]*data-lang=["\'][a-z]{2}["\'])[^>]*>',
        lambda m: add_attribute(
            add_attribute(m.group(0), "role", "menuitem"),
            "tabindex", "-1"
        ),
        html,
        flags=re.I
    )

    updated[path] = html

print("[OK] Ana sayfaların navigasyon ve erişilebilirlik işaretlemeleri düzenlendi.")

# ---------------------------------------------------------
# 4. REMOVE INACTIVE EMAIL LINK
# ---------------------------------------------------------

contact_path = Path("contact.html")
contact_html = updated[contact_path]

contact_html, removed = re.subn(
    r'<a\b(?=[^>]*href=["\']mailto:[^"\']+["\'])[^>]*>([\s\S]*?)</a>',
    r'<div class="contact-link-disabled">\1</div>',
    contact_html,
    count=1,
    flags=re.I
)

if removed:
    updated[contact_path] = contact_html

# No inactive mailto links should remain in the main website.
for filename in MAIN_PAGES:
    if re.search(r'href=["\']mailto:', updated[Path(filename)], re.I):
        raise SystemExit(f"HATA: {filename} içinde mailto bağlantısı kaldı.")

print("[OK] Aktif olmayan e-posta bağlantısı kaldırıldı.")

# ---------------------------------------------------------
# 5. SECURE DEMO TRANSLATION HTML AND STORAGE
# ---------------------------------------------------------

SAFE_HELPERS = r'''
function safeTranslatedFragment(source) {
  const parser = new DOMParser();
  const parsed = parser.parseFromString(String(source), "text/html");
  const fragment = document.createDocumentFragment();
  const allowed = new Set(["BR", "SPAN", "STRONG", "EM"]);

  function copyNode(node, parent) {
    if (node.nodeType === Node.TEXT_NODE) {
      parent.appendChild(document.createTextNode(node.nodeValue || ""));
      return;
    }

    if (node.nodeType !== Node.ELEMENT_NODE) return;

    const tag = node.tagName.toUpperCase();

    if (!allowed.has(tag)) {
      Array.from(node.childNodes).forEach(child => copyNode(child, parent));
      return;
    }

    const clean = document.createElement(tag.toLowerCase());

    if (tag !== "BR") {
      Array.from(node.childNodes).forEach(child => copyNode(child, clean));
    }

    parent.appendChild(clean);
  }

  Array.from(parsed.body.childNodes).forEach(node => copyNode(node, fragment));
  return fragment;
}

function safeStorageGet(key, fallback = null) {
  try {
    const value = window.localStorage.getItem(key);
    return value === null ? fallback : value;
  } catch (_) {
    return fallback;
  }
}

function safeStorageSet(key, value) {
  try {
    window.localStorage.setItem(key, value);
    return true;
  } catch (_) {
    return false;
  }
}
'''

for filename in DEMO_PAGES:
    path = Path(filename)
    html = updated[path]

    if not re.search(r"<script\b", html, re.I):
        raise SystemExit(f"HATA: {filename} içinde script bulunamadı.")

    # Replace translation-driven HTML insertion with sanitized DOM nodes.
    html, replacements = re.subn(
        r'\b(element|el)\.innerHTML\s*=\s*([^;]+);',
        lambda m: f'{m.group(1)}.replaceChildren(safeTranslatedFragment({m.group(2).strip()}));',
        html
    )

    # These demo pages use HTML-formatted translation strings.
    if replacements < 1:
        raise SystemExit(
            f"HATA: {filename} içinde beklenen çeviri HTML işlemi bulunamadı."
        )

    # Make every localStorage access failure-safe.
    html = re.sub(r'(?:window\.)?\blocalStorage\.getItem\s*\(', 'safeStorageGet(', html)
    html = re.sub(r'(?:window\.)?\blocalStorage\.setItem\s*\(', 'safeStorageSet(', html)

    # Insert helpers once into the first non-JSON inline script.
    script_pattern = r'(<script(?![^>]*application/ld\+json)[^>]*>)'
    html, helper_count = re.subn(
        script_pattern,
        lambda m: m.group(1) + SAFE_HELPERS,
        html,
        count=1,
        flags=re.I
    )

    if helper_count != 1:
        raise SystemExit(f"HATA: {filename} güvenlik yardımcıları eklenemedi.")

    if re.search(r'\b(?:element|el)\.innerHTML\s*=', html):
        raise SystemExit(f"HATA: {filename} içinde güvensiz innerHTML kaldı.")

    check_html = html.replace(SAFE_HELPERS, "", 1)
    if re.search(r'(?:window\.)?\blocalStorage\s*\.\s*(?:getItem|setItem)\s*\(', check_html):
        raise SystemExit(f"HATA: {filename} içinde korunmasız depolama kaldı.")

    updated[path] = html

print("[OK] Beş demo sayfasındaki çeviri HTML ve depolama işlemleri güvenli hale getirildi.")

# ---------------------------------------------------------
# 6. REPLACE SHARED APPLICATION JAVASCRIPT
# ---------------------------------------------------------

APP_JS_SOURCE = r'''(() => {
  "use strict";

  document.addEventListener("DOMContentLoaded", () => {
    const supportedLanguages = ["sq", "en", "tr", "sr", "ru"];
    const defaultLanguage = "sq";

    const flags = {
      sq: "🇦🇱",
      en: "🇬🇧",
      tr: "🇹🇷",
      sr: "🇷🇸",
      ru: "🇷🇺"
    };

    const languageButton = document.getElementById("language-button");
    const languageOptions = document.getElementById("language-options");
    const menuToggle = document.querySelector(".menu-toggle");
    const navigation = document.getElementById("site-navigation");
    const languageMenu = document.querySelector(".language-menu");
    const header = document.querySelector(".header");

    let languageRequest = 0;
    let currentLanguage = defaultLanguage;

    const labels = {
      sq: {
        open: "Hap navigimin",
        close: "Mbyll navigimin",
        language: "Zgjidh gjuhën",
        nav: "Navigimi kryesor"
      },
      en: {
        open: "Open navigation",
        close: "Close navigation",
        language: "Choose language",
        nav: "Main navigation"
      },
      tr: {
        open: "Menüyü aç",
        close: "Menüyü kapat",
        language: "Dil seç",
        nav: "Ana navigasyon"
      },
      sr: {
        open: "Otvori navigaciju",
        close: "Zatvori navigaciju",
        language: "Izaberite jezik",
        nav: "Glavna navigacija"
      },
      ru: {
        open: "Открыть меню",
        close: "Закрыть меню",
        language: "Выбрать язык",
        nav: "Основная навигация"
      }
    };

    function readStoredLanguage() {
      try {
        const value = window.localStorage.getItem("nova-language");
        return supportedLanguages.includes(value) ? value : defaultLanguage;
      } catch (_) {
        return defaultLanguage;
      }
    }

    function saveStoredLanguage(language) {
      try {
        window.localStorage.setItem("nova-language", language);
      } catch (_) {
        // The selected language still works for the current page session.
      }
    }

    function getTranslation(object, path) {
      if (!object || typeof path !== "string") return undefined;

      return path.split(".").reduce((current, key) => {
        if (
          current &&
          typeof current === "object" &&
          Object.prototype.hasOwnProperty.call(current, key)
        ) {
          return current[key];
        }
        return undefined;
      }, object);
    }

    // Parse translated markup into a detached document and copy only
    // harmless formatting elements. No attributes or URLs are retained.
    function safeTranslatedFragment(source) {
      const parser = new DOMParser();
      const parsed = parser.parseFromString(String(source), "text/html");
      const fragment = document.createDocumentFragment();
      const allowedTags = new Set(["BR", "SPAN", "STRONG", "EM"]);

      function copySafeNode(node, parent) {
        if (node.nodeType === Node.TEXT_NODE) {
          parent.appendChild(document.createTextNode(node.nodeValue || ""));
          return;
        }

        if (node.nodeType !== Node.ELEMENT_NODE) return;

        const tag = node.tagName.toUpperCase();

        if (!allowedTags.has(tag)) {
          Array.from(node.childNodes).forEach(child => {
            copySafeNode(child, parent);
          });
          return;
        }

        const clean = document.createElement(tag.toLowerCase());

        if (tag !== "BR") {
          Array.from(node.childNodes).forEach(child => {
            copySafeNode(child, clean);
          });
        }

        parent.appendChild(clean);
      }

      Array.from(parsed.body.childNodes).forEach(node => {
        copySafeNode(node, fragment);
      });

      return fragment;
    }

    function updateMeta(name, content, attribute = "name") {
      if (typeof content !== "string" || !content) return;

      let element = document.head.querySelector(
        `meta[${attribute}="${name}"]`
      );

      if (!element) {
        element = document.createElement("meta");
        element.setAttribute(attribute, name);
        document.head.appendChild(element);
      }

      element.setAttribute("content", content);
    }

    function updateSEO(translations) {
      const file = window.location.pathname.split("/").pop() || "index.html";
      const page = file.replace(/\.html$/i, "");
      const data = getTranslation(translations, `seo.${page}`);

      if (!Array.isArray(data) || data.length < 2) return;

      const [title, description] = data;
      if (typeof title !== "string" || typeof description !== "string") return;

      document.title = title;
      updateMeta("description", description);
      updateMeta("og:title", title, "property");
      updateMeta("og:description", description, "property");
      updateMeta("twitter:title", title);
      updateMeta("twitter:description", description);
    }

    function updateControlLabels(language) {
      const copy = labels[language] || labels[defaultLanguage];

      if (languageButton) {
        languageButton.textContent = flags[language] || flags[defaultLanguage];
        languageButton.setAttribute("aria-label", copy.language);
      }

      if (menuToggle) {
        const open = menuToggle.getAttribute("aria-expanded") === "true";
        menuToggle.setAttribute("aria-label", open ? copy.close : copy.open);
      }

      if (navigation) {
        navigation.setAttribute("aria-label", copy.nav);
      }

      if (languageOptions) {
        languageOptions.setAttribute("aria-label", copy.language);
      }
    }

    function applyTranslations(translations, language) {
      document.documentElement.lang = language;
      document.documentElement.setAttribute("dir", "ltr");

      document.querySelectorAll("[data-i18n]").forEach(element => {
        const value = getTranslation(translations, element.dataset.i18n);
        if (typeof value === "string") {
          element.textContent = value;
        }
      });

      document.querySelectorAll("[data-i18n-html]").forEach(element => {
        const value = getTranslation(
          translations,
          element.dataset.i18nHtml
        );

        if (typeof value === "string") {
          element.replaceChildren(safeTranslatedFragment(value));
        }
      });

      document.querySelectorAll("[data-i18n-list]").forEach(element => {
        const value = getTranslation(
          translations,
          element.dataset.i18nList
        );

        if (typeof value !== "string") return;

        const fragment = document.createDocumentFragment();

        value.split("|")
          .map(item => item.trim())
          .filter(Boolean)
          .forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            fragment.appendChild(li);
          });

        element.replaceChildren(fragment);
      });

      if (languageOptions) {
        languageOptions.querySelectorAll("[data-lang]").forEach(button => {
          const selected = button.dataset.lang === language;
          button.classList.toggle("active", selected);
          button.setAttribute("aria-pressed", String(selected));
        });
      }

      currentLanguage = language;
      updateControlLabels(language);
      updateSEO(translations);
    }

    async function loadLanguage(language) {
      const selected = supportedLanguages.includes(language)
        ? language
        : defaultLanguage;

      const requestId = ++languageRequest;

      try {
        const response = await fetch(`locales/${selected}.json`, {
          method: "GET",
          credentials: "same-origin",
          cache: "no-cache",
          headers: { "Accept": "application/json" }
        });

        if (!response.ok) {
          throw new Error(`Language file request failed: ${response.status}`);
        }

        const translations = await response.json();

        if (
          !translations ||
          typeof translations !== "object" ||
          !translations.nav ||
          !translations.accessibility
        ) {
          throw new Error("Invalid or incomplete language file.");
        }

        if (requestId !== languageRequest) return false;

        applyTranslations(translations, selected);
        saveStoredLanguage(selected);
        return true;
      } catch (error) {
        console.error("Language loading error:", error);

        if (selected !== defaultLanguage && requestId === languageRequest) {
          return await loadLanguage(defaultLanguage);
        }

        return false;
      }
    }

    function isMobileNavigation() {
      return window.matchMedia("(max-width: 850px)").matches;
    }

    function setMenuOpen(open, restoreFocus = false) {
      if (!menuToggle || !navigation) return;

      const mobile = isMobileNavigation();

      menuToggle.setAttribute("aria-expanded", String(open));
      navigation.classList.toggle("open", open && mobile);
      header?.classList.toggle("menu-open", open && mobile);

      navigation.hidden = mobile && !open;

      const copy = labels[currentLanguage] || labels[defaultLanguage];
      menuToggle.setAttribute("aria-label", open ? copy.close : copy.open);

      if (open && mobile) {
        navigation.querySelector("a")?.focus();
      } else if (restoreFocus) {
        menuToggle.focus();
      }
    }

    function setLanguageMenuOpen(open, focusFirst = false) {
      if (!languageButton || !languageOptions) return;

      languageOptions.hidden = !open;
      languageOptions.classList.toggle("open", open);
      languageButton.setAttribute("aria-expanded", String(open));

      if (open && focusFirst) {
        languageOptions.querySelector("[data-lang]")?.focus();
      }
    }

    function getLanguageItems() {
      return languageOptions
        ? Array.from(languageOptions.querySelectorAll("[data-lang]"))
        : [];
    }

    function focusLanguageItem(index) {
      const items = getLanguageItems();
      if (!items.length) return;

      const safeIndex = Math.max(0, Math.min(index, items.length - 1));
      items[safeIndex].focus();
    }

    if (menuToggle && navigation) {
      menuToggle.addEventListener("click", () => {
        const open = menuToggle.getAttribute("aria-expanded") === "true";
        setMenuOpen(!open);
      });

      navigation.querySelectorAll("a").forEach(link => {
        link.addEventListener("click", () => setMenuOpen(false));
      });

      setMenuOpen(false);
    }

    if (languageButton && languageOptions) {
      languageOptions.hidden = true;
      languageButton.setAttribute("aria-expanded", "false");

      languageButton.addEventListener("click", () => {
        const open = languageButton.getAttribute("aria-expanded") === "true";
        setLanguageMenuOpen(!open, !open);
      });

      languageButton.addEventListener("keydown", event => {
        if (event.key === "ArrowDown" || event.key === "ArrowUp") {
          event.preventDefault();
          setLanguageMenuOpen(true);
          focusLanguageItem(event.key === "ArrowDown" ? 0 : getLanguageItems().length - 1);
        }
      });

      languageOptions.addEventListener("keydown", event => {
        const items = getLanguageItems();
        const index = items.indexOf(document.activeElement);

        if (event.key === "Escape") {
          event.preventDefault();
          setLanguageMenuOpen(false);
          languageButton.focus();
          return;
        }

        if (event.key === "ArrowDown") {
          event.preventDefault();
          focusLanguageItem((index + 1) % items.length);
        } else if (event.key === "ArrowUp") {
          event.preventDefault();
          focusLanguageItem((index - 1 + items.length) % items.length);
        } else if (event.key === "Home") {
          event.preventDefault();
          focusLanguageItem(0);
        } else if (event.key === "End") {
          event.preventDefault();
          focusLanguageItem(items.length - 1);
        }
      });

      languageOptions.querySelectorAll("[data-lang]").forEach(button => {
        button.addEventListener("click", async () => {
          const changed = await loadLanguage(button.dataset.lang);
          setLanguageMenuOpen(false);
          if (!changed) languageButton.focus();
        });
      });

      languageMenu?.addEventListener("focusout", event => {
        if (!languageMenu.contains(event.relatedTarget)) {
          setLanguageMenuOpen(false);
        }
      });
    }

    document.addEventListener("click", event => {
      const target = event.target;

      if (!(target instanceof Element)) return;

      if (languageMenu && !languageMenu.contains(target)) {
        setLanguageMenuOpen(false);
      }

      if (header && !header.contains(target)) {
        setMenuOpen(false);
      }
    });

    document.addEventListener("keydown", event => {
      if (event.key !== "Escape") return;

      const menuWasOpen =
        menuToggle?.getAttribute("aria-expanded") === "true";
      const languageWasOpen =
        languageButton?.getAttribute("aria-expanded") === "true";

      setMenuOpen(false, menuWasOpen);
      setLanguageMenuOpen(false);

      if (languageWasOpen) languageButton?.focus();
    });

    function syncNavigationToViewport() {
      if (!navigation || !menuToggle) return;

      if (isMobileNavigation()) {
        const open = menuToggle.getAttribute("aria-expanded") === "true";
        navigation.hidden = !open;
        navigation.classList.toggle("open", open);
      } else {
        navigation.hidden = false;
        navigation.classList.remove("open");
        header?.classList.remove("menu-open");
        menuToggle.setAttribute("aria-expanded", "false");
      }
    }

    window.addEventListener("resize", syncNavigationToViewport, {
      passive: true
    });

    syncNavigationToViewport();

    document.querySelectorAll('a[href^="#"]').forEach(link => {
      link.addEventListener("click", event => {
        const href = link.getAttribute("href");
        if (!href || href === "#") return;

        let target = null;

        try {
          target = document.querySelector(href);
        } catch (_) {
          return;
        }

        if (!target) return;

        event.preventDefault();

        target.scrollIntoView({
          behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches
            ? "auto"
            : "smooth",
          block: "start"
        });
      });
    });

    loadLanguage(readStoredLanguage());
  });
})();
'''

updated[APP_JS] = APP_JS_SOURCE

# ---------------------------------------------------------
# 7. CLEAN OLD CSS AND ADD ACCESSIBLE NAVIGATION STYLES
# ---------------------------------------------------------

css = updated[CSS_FILE]

# This old selector is not used by any current HTML page.
css, removed_legacy = re.subn(
    r'/\*\s*Minimal language selector\s*\*/[\s\S]*?/\*\s*Custom language dropdown\s*\*/',
    '/* Custom language dropdown */',
    css,
    count=1,
    flags=re.I
)

if removed_legacy != 1:
    raise SystemExit("HATA: Eski dil seçici CSS bloğu güvenli şekilde bulunamadı.")

# Remove the duplicated old 700px header-actions gap rule.
css = re.sub(
    r'@media\s*\(max-width:\s*700px\)\s*\{\s*\.header-actions\s*\{\s*gap:\s*9px;\s*\}\s*\}',
    '',
    css,
    count=1,
    flags=re.I
)

CSS_ADDITIONS = r'''

/* =========================================================
   V4.5 ACCESSIBILITY AND NAVIGATION QUALITY
   ========================================================= */

[hidden] {
  display: none !important;
}

html {
  scroll-padding-top: 90px;
}

.skip-link {
  position: fixed;
  top: 12px;
  left: 12px;
  z-index: 10000;
  padding: 12px 16px;
  color: #111;
  background: var(--accent);
  border: 2px solid var(--text);
  border-radius: 5px;
  font-size: 14px;
  font-weight: 700;
  transform: translateY(-160%);
  transition: transform .18s ease;
}

.skip-link:focus {
  transform: translateY(0);
  outline: 3px solid var(--text);
  outline-offset: 3px;
}

.header .primary-nav a[aria-current="page"] {
  color: var(--accent);
}

.header .primary-nav a:focus-visible,
.header a:focus-visible,
.header button:focus-visible,
.button:focus-visible,
.language-options button:focus-visible,
.contact-links a:focus-visible,
.contact-links .contact-link-disabled:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 4px;
}

.menu-toggle {
  touch-action: manipulation;
}

.language-options[hidden] {
  display: none !important;
}

.language-options button[aria-pressed="true"] {
  color: var(--accent);
  background: #292b30;
}

.contact-links .contact-link-disabled {
  display: flex;
  flex-direction: column;
  gap: 5px;
  padding: 17px 0;
  border-bottom: 1px solid var(--border);
  color: var(--muted);
  cursor: default;
}

#main-content:focus {
  outline: none;
}

@media (max-width: 850px) {
  .header .primary-nav[hidden] {
    display: none !important;
  }

  .header .primary-nav:not([hidden]) {
    display: flex;
  }

  .header .primary-nav a {
    min-height: 48px;
  }

  .menu-toggle,
  #language-button,
  .language-options button {
    -webkit-tap-highlight-color: transparent;
    touch-action: manipulation;
  }
}

@media (prefers-reduced-motion: reduce) {
  .skip-link {
    transition: none;
  }
}
'''

if "V4.5 ACCESSIBILITY AND NAVIGATION QUALITY" not in css:
    css += CSS_ADDITIONS

updated[CSS_FILE] = css

# ---------------------------------------------------------
# 8. TRANSLATION REFERENCE AUDIT
# ---------------------------------------------------------

def resolve_key(data, dotted):
    value = data
    for part in dotted.split("."):
        if not isinstance(value, dict) or part not in value:
            return None
        value = value[part]
    return value

for filename in MAIN_PAGES:
    html = updated[Path(filename)]
    references = set()

    for attr in ("data-i18n", "data-i18n-html", "data-i18n-list"):
        references.update(
            re.findall(rf'{attr}=["\']([^"\']+)["\']', html)
        )

    for lang in LOCALES:
        missing = [
            key for key in references
            if not isinstance(resolve_key(locales[lang], key), str)
        ]

        if missing:
            raise SystemExit(
                f"HATA: {filename} / {lang} dilinde eksik çeviri:\n"
                + ", ".join(sorted(missing)[:25])
            )

print("[OK] Ana site HTML çeviri referansları beş dilde doğrulandı.")

# ---------------------------------------------------------
# 9. STRUCTURAL AND SECURITY CHECKS
# ---------------------------------------------------------

for filename in MAIN_PAGES:
    html = updated[Path(filename)]

    if 'id="main-content"' not in html:
        raise SystemExit(f"HATA: {filename} ana içerik alanı eksik.")

    if 'href="#main-content"' not in html:
        raise SystemExit(f"HATA: {filename} skip link eksik.")

    if 'id="site-navigation"' not in html:
        raise SystemExit(f"HATA: {filename} navigasyon kimliği eksik.")

    if 'aria-controls="language-options"' not in html:
        raise SystemExit(f"HATA: {filename} dil menüsü bağlantısı eksik.")

for filename in DEMO_PAGES:
    html = updated[Path(filename)]

    if "safeTranslatedFragment" not in html:
        raise SystemExit(f"HATA: {filename} güvenli çeviri fonksiyonu eksik.")

    if re.search(r'\b(?:element|el)\.innerHTML\s*=', html):
        raise SystemExit(f"HATA: {filename} güvensiz innerHTML kullanıyor.")

# Verify JSON and locale key parity again.
final_locales = {}
for lang in LOCALES:
    path = Path("locales") / f"{lang}.json"
    final_locales[lang] = json.loads(updated[path])

final_sets = {lang: flatten_keys(data) for lang, data in final_locales.items()}
for lang in LOCALES[1:]:
    if final_sets[lang] != final_sets["sq"]:
        raise SystemExit(f"HATA: Son kontrolde {lang} anahtarları farklı.")

# CSS basic balance check.
if updated[CSS_FILE].count("{") != updated[CSS_FILE].count("}"):
    raise SystemExit("HATA: CSS süslü parantez dengesi bozuk.")

# JavaScript syntax check if Node.js is installed.
node = shutil.which("node")
if node:
    test_file = ROOT / ".v45-app-check.js"
    test_file.write_text(updated[APP_JS], encoding="utf-8")
    result = subprocess.run(
        [node, "--check", str(test_file)],
        capture_output=True,
        text=True
    )
    test_file.unlink(missing_ok=True)

    if result.returncode != 0:
        raise SystemExit("HATA: app.js JavaScript sözdizimi kontrolü başarısız:\n" + result.stderr)

    print("[OK] app.js Node.js sözdizimi kontrolünden geçti.")
else:
    print("[UYARI] Node.js bulunamadı; JavaScript sözdizimi kontrolü atlandı.")

# ---------------------------------------------------------
# 10. BACKUP AND ATOMIC WRITE
# ---------------------------------------------------------

backup_name = "backup/v4.5-quality-" + datetime.now().strftime("%Y%m%d-%H%M%S")
backup_dir = ROOT / backup_name
backup_dir.mkdir(parents=True, exist_ok=False)

for path in updated:
    destination = backup_dir / path
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, destination)

print(f"[OK] Yedek oluşturuldu: {backup_name}")

written = []

try:
    for path, content in updated.items():
        temp = path.with_name(path.name + ".v45tmp")
        temp.write_text(content, encoding="utf-8")
        temp.replace(path)
        written.append(path)

except Exception as exc:
    print("HATA: Dosyalar yazılırken sorun oluştu:", exc)
    print("Önceki dosyalar yedekten geri yükleniyor...")

    for path in written:
        shutil.copy2(backup_dir / path, path)

    raise SystemExit("Güncelleme geri alındı.")

# ---------------------------------------------------------
# 11. FINAL CHECKS
# ---------------------------------------------------------

for path in LOCALE_FILES:
    json.loads(path.read_text(encoding="utf-8"))

for filename in MAIN_PAGES + DEMO_PAGES:
    content = Path(filename).read_text(encoding="utf-8")
    if not content.strip():
        raise SystemExit(f"SON KONTROL HATASI: {filename} boş.")

print("\n" + "=" * 54)
print("ZEN TR STUDIO V4.5 QUALITY UPGRADE TAMAMLANDI")
print("=" * 54)
print("Güncellenen ana sayfalar :", len(MAIN_PAGES))
print("Güncellenen demo sayfaları:", len(DEMO_PAGES))
print("Güncellenen dil dosyaları :", len(LOCALE_FILES))
print("Güncellenen JS dosyası   : assets/js/app.js")
print("Güncellenen CSS dosyası  : assets/css/style.css")
print("Yedek klasörü            :", backup_name)
print("\nGit commit veya push yapılmadı.")
print("Şimdi git diff --check ve git status kontrolü yapabilirsin.")
