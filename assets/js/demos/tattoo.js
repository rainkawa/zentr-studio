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

const translations = await loadDemoTranslations("tattoo");;

const languageSelect=document.getElementById("language");
function setLanguage(lang){
 const dict=translations[lang]||translations.sq;
 document.documentElement.lang=lang;
 document.querySelectorAll("[data-i18n]").forEach(el=>{
  const key=el.dataset.i18n;
  if(dict[key]) el.replaceChildren(safeTranslatedFragment(dict[key]));
 });
 languageSelect.value=lang;
 try{safeStorageSet("inkTheoryLanguage",lang)}catch(e){}
}
let saved="sq";
try{saved=safeStorageGet("inkTheoryLanguage")||"sq"}catch(e){}
setLanguage(translations[saved]?saved:"sq");
languageSelect.addEventListener("change",e=>setLanguage(e.target.value));

document.getElementById("menuBtn").addEventListener("click",()=>{
 document.getElementById("navlinks").classList.toggle("open");
});
document.querySelectorAll(".navlinks a").forEach(a=>a.addEventListener("click",()=>{
 document.getElementById("navlinks").classList.remove("open");
}));

document.getElementById("bookingForm").addEventListener("submit",e=>{
 e.preventDefault();
 const msg=document.getElementById("formMessage");
 msg.style.display="block";
 msg.textContent=translations[languageSelect.value].form_demo;
});

const observer=new IntersectionObserver(entries=>{
 entries.forEach(entry=>{
  if(entry.isIntersecting){
   entry.target.classList.add("visible");
   observer.unobserve(entry.target);
  }
 });
},{threshold:.12});
document.querySelectorAll(".reveal").forEach(el=>observer.observe(el));

/* Hide failed remote images gracefully instead of showing broken-image icons. */
document.querySelectorAll("img").forEach(img=>{
 img.addEventListener("error",()=>{
  img.style.opacity="0";
  img.parentElement.classList.add("image-unavailable");
  img.parentElement.style.background="linear-gradient(135deg,#292722,#171715)";
 });
});

})();
