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

const languages=["sq","en","tr","sr","ru"];
const flags={sq:"🇦🇱",en:"🇬🇧",tr:"🇹🇷",sr:"🇷🇸",ru:"🇷🇺"};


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

const translations = await loadDemoTranslations("restaurant");;

const photos=[
"https://images.unsplash.com/photo-1509440159596-0249088772ff?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1565680018434-b513d5e5fd47?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1473093295043-cdd812d0e601?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1467003909585-2f8a72700288?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1476124369491-e7addf5db371?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1533134242443-d4fd215305ad?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1488477181946-6428a0291777?auto=format&fit=crop&w=450&q=75",
"https://images.unsplash.com/photo-1606313564200-e75d5e30476c?auto=format&fit=crop&w=450&q=75"
];

const get=(obj,path)=>path.split(".").reduce((v,k)=>v&&v[k]!==undefined?v[k]:undefined,obj);
let currentCategory="all";

function renderMenu(category){
 currentCategory=category;
 const lang=document.documentElement.lang;
 const data=translations[lang].menu.items;
 const grid=document.getElementById("menu-grid");
 grid.replaceChildren();

 data.forEach((item,index)=>{
  if(category!=="all"&&item[2]!==category)return;
  const card=document.createElement("article");
  card.className="menu-card";
  const img=document.createElement("img");
  img.src=photos[index];img.alt=item[0];img.loading="lazy";
  const content=document.createElement("div");
  content.className="menu-card-content";
  const top=document.createElement("div");
  top.className="menu-card-top";
  const title=document.createElement("h3");
  title.textContent=item[0];
  const price=document.createElement("span");
  price.className="menu-price";price.textContent=item[3];
  const desc=document.createElement("p");
  desc.textContent=item[1];
  top.append(title,price);
  content.append(top,desc);
  card.append(img,content);
  grid.append(card);
 });
 document.querySelectorAll(".menu-tab").forEach(btn=>{
  btn.classList.toggle("active",btn.dataset.category===category);
 });
}

function setLanguage(lang){
 if(!languages.includes(lang))lang="sq";
 const data=translations[lang];
 document.documentElement.lang=lang;

 document.querySelectorAll("[data-i18n]").forEach(el=>{
  const value=get(data,el.dataset.i18n);
  if(typeof value==="string")el.textContent=value;
 });
 document.querySelectorAll("[data-i18n-html]").forEach(el=>{
  const value=get(data,el.dataset.i18nHtml);
  if(typeof value==="string")el.replaceChildren(safeTranslatedFragment(value));
 });
 document.querySelectorAll("[data-i18n-placeholder]").forEach(el=>{
  const value=get(data,el.dataset.i18nPlaceholder);
  if(typeof value==="string")el.placeholder=value;
 });

 document.getElementById("lang-trigger").textContent={sq:"🇦🇱",en:"🇬🇧",tr:"🇹🇷",sr:"🇷🇸",ru:"🇷🇺"}[lang];
 document.querySelectorAll("[data-lang]").forEach(btn=>{
  btn.classList.toggle("active",btn.dataset.lang===lang);
 });
 document.title={
  sq:"CASA OLIVA — Restorant",
  en:"CASA OLIVA — Restaurant",
  tr:"CASA OLIVA — Restoran",
  sr:"CASA OLIVA — Restoran",
  ru:"CASA OLIVA — Ресторан"
 }[lang];

 try{safeStorageSet("nova-language",lang)}catch(e){}
 renderMenu(currentCategory);
}

document.getElementById("menu-tabs").addEventListener("click",e=>{
 const btn=e.target.closest("[data-category]");
 if(btn)renderMenu(btn.dataset.category);
});

const langTrigger=document.getElementById("lang-trigger");
const langList=document.getElementById("lang-list");

langTrigger.addEventListener("click",e=>{
 e.stopPropagation();
 const open=langList.classList.toggle("open");
 langTrigger.setAttribute("aria-expanded",String(open));
});
langList.addEventListener("click",e=>{
 const btn=e.target.closest("[data-lang]");
 if(!btn)return;
 setLanguage(btn.dataset.lang);
 langList.classList.remove("open");
 langTrigger.setAttribute("aria-expanded","false");
});
document.addEventListener("click",e=>{
 if(!e.target.closest(".lang-wrap")){
  langList.classList.remove("open");
  langTrigger.setAttribute("aria-expanded","false");
 }
});

const header=document.getElementById("header");
const toggle=document.getElementById("menu-toggle");
toggle.addEventListener("click",()=>{
 const open=header.classList.toggle("menu-open");
 toggle.setAttribute("aria-expanded",String(open));
});
document.querySelectorAll("#navigation a").forEach(a=>{
 a.addEventListener("click",()=>{
  header.classList.remove("menu-open");
  toggle.setAttribute("aria-expanded","false");
 });
});
document.addEventListener("keydown",e=>{
 if(e.key==="Escape"){
  langList.classList.remove("open");
  header.classList.remove("menu-open");
  langTrigger.setAttribute("aria-expanded","false");
  toggle.setAttribute("aria-expanded","false");
 }
});

const date=document.getElementById("guest-date");
const now=new Date();
date.min=new Date(now.getTime()-now.getTimezoneOffset()*60000).toISOString().slice(0,10);

document.getElementById("booking-form").addEventListener("submit",e=>{
 e.preventDefault();
 document.getElementById("form-message").style.display="block";
});

document.getElementById("year").textContent=new Date().getFullYear();

let initial="sq";
try{
 const saved=safeStorageGet("nova-language");
 if(languages.includes(saved))initial=saved;
}catch(e){}
setLanguage(initial);
})();
