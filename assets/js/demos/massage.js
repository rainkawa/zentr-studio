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

const translations = await loadDemoTranslations("massage");;

const languageSelect=document.getElementById("language");
function setLanguage(lang){
 const dict=translations[lang]||translations.sq;
 document.documentElement.lang=lang;
 document.querySelectorAll("[data-i18n]").forEach(el=>{
  const key=el.dataset.i18n;
  if(dict[key]!==undefined)el.textContent=dict[key];
 });
 document.querySelectorAll("[data-html]").forEach(el=>{
  const key=el.dataset.html;
  if(dict[key]!==undefined)el.replaceChildren(safeTranslatedFragment(dict[key]));
 });
 languageSelect.value=lang;
 try{safeStorageSet("soma-language",lang)}catch(e){}
}
let saved="sq";
try{saved=safeStorageGet("soma-language")||"sq"}catch(e){}
setLanguage(saved);
languageSelect.addEventListener("change",e=>setLanguage(e.target.value));

const menuToggle=document.getElementById("menuToggle");
const navLinks=document.getElementById("navLinks");
menuToggle.addEventListener("click",()=>{
 const open=navLinks.classList.toggle("open");
 menuToggle.textContent=open?"×":"☰";
});
navLinks.querySelectorAll("a").forEach(a=>a.addEventListener("click",()=>{
 navLinks.classList.remove("open");
 menuToggle.textContent="☰";
}));

const observer=new IntersectionObserver(entries=>{
 entries.forEach(entry=>{
  if(entry.isIntersecting){
   entry.target.classList.add("visible");
   observer.unobserve(entry.target);
  }
 });
},{threshold:.12});
document.querySelectorAll(".reveal").forEach(el=>observer.observe(el));

const dateInput=document.getElementById("date");
const today=new Date();
const localDate=new Date(today.getTime()-today.getTimezoneOffset()*60000).toISOString().split("T")[0];
dateInput.min=localDate;

document.getElementById("bookingForm").addEventListener("submit",e=>{
 e.preventDefault();
 const dict=translations[languageSelect.value]||translations.sq;
 document.getElementById("formMessage").textContent=dict.formSuccess;
 document.getElementById("formMessage").scrollIntoView({behavior:"smooth",block:"nearest"});
});

})();

// Hide failed remote images without inline HTML event handlers.
document.querySelectorAll("img").forEach((img) => {
    img.addEventListener("error", () => {
        img.style.display = "none";
    }, { once: true });
});

