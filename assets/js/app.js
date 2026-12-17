(() => {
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
