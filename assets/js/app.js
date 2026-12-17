document.addEventListener("DOMContentLoaded", async () => {
  const languageButton = document.getElementById("language-button");
  const languageOptions = document.getElementById("language-options");

  const supportedLanguages = ["sq", "en", "tr", "sr", "ru"];
  const defaultLanguage = "sq";

  const flags = {
    sq: "🇦🇱",
    en: "🇬🇧",
    tr: "🇹🇷",
    sr: "🇷🇸",
    ru: "🇷🇺"
  };

  async function loadLanguage(language) {
    if (!supportedLanguages.includes(language)) {
      language = defaultLanguage;
    }

    try {
      const response = await fetch(`locales/${language}.json`);

      if (!response.ok) {
        throw new Error("Language file could not be loaded.");
      }

      const translations = await response.json();

      document.documentElement.lang = language;

      document.querySelectorAll("[data-i18n]").forEach(element => {
        const value = getTranslation(translations, element.dataset.i18n);
        if (value !== undefined) element.textContent = value;
      });

      document.querySelectorAll("[data-i18n-html]").forEach(element => {
        const value = getTranslation(translations, element.dataset.i18nHtml);
        if (value !== undefined) element.innerHTML = value;
      });

      localStorage.setItem("nova-language", language);

      if (languageButton) {
        languageButton.textContent = flags[language];
      }

      if (languageOptions) {
        languageOptions.querySelectorAll("[data-lang]").forEach(button => {
          button.classList.toggle("active", button.dataset.lang === language);
        });
      }

    } catch (error) {
      console.error("Language loading error:", error);

      if (language !== defaultLanguage) {
        await loadLanguage(defaultLanguage);
      }
    }
  }

  function getTranslation(object, path) {
    return path.split(".").reduce((result, key) => {
      return result && result[key] !== undefined ? result[key] : undefined;
    }, object);
  }

  const savedLanguage = localStorage.getItem("nova-language");

  await loadLanguage(
    savedLanguage && supportedLanguages.includes(savedLanguage)
      ? savedLanguage
      : defaultLanguage
  );

  if (languageButton && languageOptions) {
    languageButton.addEventListener("click", () => {
      languageOptions.classList.toggle("open");
    });

    languageOptions.querySelectorAll("[data-lang]").forEach(button => {
      button.addEventListener("click", async () => {
        await loadLanguage(button.dataset.lang);
        languageOptions.classList.remove("open");
      });
    });

    document.addEventListener("click", event => {
      if (!event.target.closest(".language-menu")) {
        languageOptions.classList.remove("open");
      }
    });
  }

  document.querySelectorAll('a[href^="#"]').forEach(link => {
    link.addEventListener("click", event => {
      const target = document.querySelector(link.getAttribute("href"));

      if (target) {
        event.preventDefault();
        target.scrollIntoView({
          behavior: "smooth",
          block: "start"
        });
      }
    });
  });
});
