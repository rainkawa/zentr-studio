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

    let activeLanguage = defaultLanguage;
    let languageRequest = 0;

    // Storage can be blocked by browser privacy settings or sandbox policies.
    function readStoredLanguage() {
      try {
        const value = window.localStorage.getItem("nova-language");
        return supportedLanguages.includes(value) ? value : defaultLanguage;
      } catch (error) {
        console.warn("Language storage is unavailable.", error);
        return defaultLanguage;
      }
    }

    function saveStoredLanguage(language) {
      try {
        window.localStorage.setItem("nova-language", language);
      } catch (error) {
        console.warn("Language preference could not be saved.", error);
      }
    }

    function getTranslation(object, path) {
      if (!object || typeof path !== "string") return undefined;

      return path.split(".").reduce((current, key) => {
        if (
          current &&
          Object.prototype.hasOwnProperty.call(current, key)
        ) {
          return current[key];
        }
        return undefined;
      }, object);
    }

    // Only simple formatting tags are allowed in translated HTML.
    // All attributes are discarded; no event handlers, styles or URLs survive.
    function safeTranslatedFragment(source) {
      const template = document.createElement("template");
      template.innerHTML = String(source);
      const output = document.createDocumentFragment();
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

      Array.from(template.content.childNodes).forEach(node => {
        copySafeNode(node, output);
      });

      return output;
    }

    function updateMeta(name, content, attribute = "name") {
      if (!content) return;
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
      const page = file.replace(".html", "");
      const data = getTranslation(translations, `seo.${page}`);

      if (!Array.isArray(data) || data.length < 2) return;

      const [title, description] = data;
      document.title = title;

      updateMeta("description", description);
      updateMeta("og:title", title, "property");
      updateMeta("og:description", description, "property");
      updateMeta("twitter:title", title);
      updateMeta("twitter:description", description);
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

      // Render pipe-separated translation values as safe list items.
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

      if (languageButton) {
        languageButton.textContent = flags[language];
        languageButton.setAttribute(
          "aria-label",
          language === "tr" ? "Dil seç" :
          language === "sq" ? "Zgjidh gjuhën" :
          language === "sr" ? "Izaberite jezik" :
          language === "ru" ? "Выбрать язык" :
          "Choose language"
        );
      }

      if (languageOptions) {
        languageOptions.querySelectorAll("[data-lang]").forEach(button => {
          const selected = button.dataset.lang === language;
          button.classList.toggle("active", selected);
          button.setAttribute("aria-pressed", String(selected));
        });
      }

      updateSEO(translations);
      activeLanguage = language;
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

        const contentType = response.headers.get("content-type") || "";
        if (!contentType.includes("json")) {
          throw new Error("Language file did not return JSON.");
        }

        const translations = await response.json();

        if (!translations || typeof translations !== "object") {
          throw new Error("Invalid language data.");
        }

        if (requestId !== languageRequest) return;

        applyTranslations(translations, selected);
        saveStoredLanguage(selected);
      } catch (error) {
        console.error("Language loading error:", error);

        if (selected !== defaultLanguage && requestId === languageRequest) {
          await loadLanguage(defaultLanguage);
        }
      }
    }

    function setMenuOpen(open) {
      if (!menuToggle || !navigation) return;

      menuToggle.setAttribute("aria-expanded", String(open));
      menuToggle.setAttribute(
        "aria-label",
        open ? "Close navigation" : "Open navigation"
      );

      document.querySelector(".header")?.classList.toggle("menu-open", open);
      navigation.classList.toggle("open", open);
    }

    function setLanguageMenuOpen(open) {
      if (!languageButton || !languageOptions) return;

      languageOptions.classList.toggle("open", open);
      languageButton.setAttribute("aria-expanded", String(open));
    }

    if (menuToggle && navigation) {
      menuToggle.addEventListener("click", () => {
        const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
        setMenuOpen(!isOpen);
      });

      navigation.querySelectorAll("a").forEach(link => {
        link.addEventListener("click", () => setMenuOpen(false));
      });
    }

    if (languageButton && languageOptions) {
      languageButton.setAttribute("aria-expanded", "false");

      languageButton.addEventListener("click", event => {
        event.stopPropagation();
        const isOpen = languageOptions.classList.contains("open");
        setLanguageMenuOpen(!isOpen);
      });

      languageOptions.querySelectorAll("[data-lang]").forEach(button => {
        button.addEventListener("click", async () => {
          await loadLanguage(button.dataset.lang);
          setLanguageMenuOpen(false);
        });
      });
    }

    document.addEventListener("click", event => {
      if (!event.target.closest(".language-menu")) {
        setLanguageMenuOpen(false);
      }

      if (
        navigation &&
        menuToggle &&
        !event.target.closest(".header")
      ) {
        setMenuOpen(false);
      }
    });

    document.addEventListener("keydown", event => {
      if (event.key === "Escape") {
        setMenuOpen(false);
        setLanguageMenuOpen(false);
      }
    });

    // Close the mobile menu when moving back to desktop layout.
    window.addEventListener("resize", () => {
      if (window.innerWidth > 850) setMenuOpen(false);
    }, { passive: true });

    // Smooth scrolling only for valid in-page targets.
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
