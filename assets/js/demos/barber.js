(async () => {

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

    
async function loadDemoTranslations(page) {
  const languages = ["sq", "en", "tr", "sr", "ru"];

  const entries = await Promise.all(
    languages.map(async lang => {
      const response = await fetch(
        new URL("locales/" + lang + ".json", document.baseURI)
      );

      if (!response.ok) {
        throw new Error("Dil dosyası yüklenemedi: " + lang);
      }

      const data = await response.json();
      const dictionary = data.demoPages && data.demoPages[page];

      if (!dictionary) {
        throw new Error("Demo çevirisi bulunamadı: " + page + "/" + lang);
      }

      return [lang, dictionary];
    })
  );

  return Object.fromEntries(entries);
}

const translations = await loadDemoTranslations("barber");;

    const languageSelect = document.getElementById("languageSelect");

    function setLanguage(lang) {
      const dictionary = translations[lang] || translations.sq;
      document.documentElement.lang = lang;

      document.querySelectorAll("[data-i18n]").forEach(element => {
        const key = element.getAttribute("data-i18n");
        if (dictionary[key]) element.textContent = dictionary[key];
      });

      document.querySelectorAll("[data-i18n-html]").forEach(element => {
        const key = element.getAttribute("data-i18n-html");
        if (dictionary[key]) element.replaceChildren(safeTranslatedFragment(dictionary[key]));
      });

      languageSelect.value = lang;
      try { safeStorageSet("noir-language", lang); } catch (error) {}
    }

    languageSelect.addEventListener("change", event => setLanguage(event.target.value));

    let savedLanguage = "sq";
    try {
      const stored = safeStorageGet("noir-language");
      if (stored && translations[stored]) savedLanguage = stored;
    } catch (error) {}
    setLanguage(savedLanguage);

    // Mobile navigation
    const menuToggle = document.getElementById("menuToggle");
    const navLinks = document.getElementById("navLinks");

    menuToggle.addEventListener("click", () => {
      const isOpen = navLinks.classList.toggle("open");
      menuToggle.textContent = isOpen ? "×" : "☰";
      menuToggle.setAttribute("aria-expanded", String(isOpen));
    });

    navLinks.querySelectorAll("a").forEach(link => {
      link.addEventListener("click", () => {
        navLinks.classList.remove("open");
        menuToggle.textContent = "☰";
        menuToggle.setAttribute("aria-expanded", "false");
      });
    });

    // Navbar scroll state
    const navbar = document.getElementById("navbar");
    function updateNavbar() {
      navbar.classList.toggle("scrolled", window.scrollY > 35);
    }
    window.addEventListener("scroll", updateNavbar, { passive: true });
    updateNavbar();

    // Scroll reveal
    const revealObserver = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });

    document.querySelectorAll(".reveal").forEach(element => revealObserver.observe(element));

    // Booking form: demonstration only
    const dateInput = document.getElementById("bookingDate");
    const today = new Date();
    const localToday = new Date(today.getTime() - today.getTimezoneOffset() * 60000)
      .toISOString().split("T")[0];
    dateInput.min = localToday;

    document.getElementById("bookingForm").addEventListener("submit", event => {
      event.preventDefault();
      if (!event.currentTarget.reportValidity()) return;
      const lang = languageSelect.value;
      alert(translations[lang]["alert.demo"]);
      event.currentTarget.reset();
      dateInput.min = localToday;
    });

    document.getElementById("year").textContent = new Date().getFullYear();
  
})();
