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

(async () => {
"use strict";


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

const translations = await loadDemoTranslations("beauty");;

const languageSelect=document.getElementById("language");
const nav=document.getElementById("navLinks");
const menuButton=document.getElementById("menuBtn");
const form=document.getElementById("bookingForm");
const status=document.getElementById("formStatus");
const date=document.getElementById("date");

let currentLanguage="sq";

function setLanguage(lang){
  if(!translations[lang]) lang="sq";
  currentLanguage=lang;
  const dict=translations[lang];

  document.documentElement.lang=lang;
  languageSelect.value=lang;

  document.querySelectorAll("[data-i18n]").forEach(element=>{
    const key=element.dataset.i18n;
    if(Object.prototype.hasOwnProperty.call(dict,key)){
      element.replaceChildren(safeTranslatedFragment(dict[key]));
    }
  });

  status.classList.remove("show");

  const titles={
    sq:"AURA — Beauty Atelier",
    en:"AURA — Beauty Atelier",
    tr:"AURA — Güzellik Atölyesi",
    sr:"AURA — Beauty Atelier",
    ru:"AURA — Ателье красоты"
  };
  document.title=titles[lang];
  try{safeStorageSet("aura-language",lang)}catch(e){}
}

languageSelect.addEventListener("change",event=>{
  setLanguage(event.target.value);
});

menuButton.addEventListener("click",()=>{
  const opened=nav.classList.toggle("open");
  menuButton.setAttribute("aria-expanded",String(opened));
  menuButton.textContent=opened?"×":"☰";
});

nav.querySelectorAll("a").forEach(link=>{
  link.addEventListener("click",()=>{
    nav.classList.remove("open");
    menuButton.setAttribute("aria-expanded","false");
    menuButton.textContent="☰";
  });
});

const now=new Date();
const today=new Date(now.getTime()-now.getTimezoneOffset()*60000).toISOString().slice(0,10);
date.min=today;

form.addEventListener("submit",event=>{
  event.preventDefault();
  if(!form.reportValidity()){
    status.textContent=translations[currentLanguage].formError;
    status.classList.add("show");
    return;
  }
  status.textContent=translations[currentLanguage].formSuccess;
  status.classList.add("show");
  form.reset();
  date.min=today;
});

/* Broken remote images never leave empty spaces. */
document.querySelectorAll("img").forEach(img=>{
  img.addEventListener("error",()=>{
    if(img.dataset.failed)return;
    img.dataset.failed="1";
    const fallback=document.createElement("div");
    fallback.className="photo-fallback";
    fallback.textContent="AURA";
    img.replaceWith(fallback);
  });
});

document.getElementById("year").textContent=new Date().getFullYear();

let saved="sq";
try{saved=safeStorageGet("aura-language")||"sq"}catch(e){}
setLanguage(saved);
})();
