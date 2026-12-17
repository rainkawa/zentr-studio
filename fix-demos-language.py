from pathlib import Path
from datetime import datetime
import json
import re
import shutil
import sys

ROOT = Path(".")
LANGUAGES = ["sq", "en", "tr", "sr", "ru"]

# --------------------------------------------------
# TRANSLATIONS
# --------------------------------------------------

T = {
"sq": {
"k18":"ZENTR STUDIO / PUNË TË PËRZGJEDHURA",
"k19":"Përvoja digjitale.<br><span>Identitete unike.</span>",
"k20":"Pesë industri. Pesë drejtime të veçanta dizajni. Eksploroni konceptet tona të faqeve dhe zbuloni se si mund të duket një prani digjitale e krijuar me kujdes.",
"k21":"EKSPLORONI KOLEKSIONIN",
"k22":"Shikoni çmimet",
"k23":"KONCEPTE DIZAJNI",
"k24":"IDENTITETE TË PAVARURA",
"k25":"DIZAJN I PERSONALIZUAR",
"k26":"KRIJUAR PËR BIZNESE",
"k27":"01 / KOLEKSIONI",
"k28":"Eksploroni konceptet.",
"k29":"Çdo industri ka karakterin e vet. Çdo koncept është krijuar me gjuhë vizuale, atmosferë dhe përvojë përdoruesi të ndryshme.",
"k30":"01 — 05 / PORTOFOL",
"k31":"USHQIM DHE MIKPRITJE",
"k32":"Restorant<br>& Gastronomi.",
"k33":"Një hapësirë digjitale për përvoja të paharrueshme gastronomike.",
"k34":"KONCEPT FAQEJE RESTORANTI",
"k35":"KUJDESI DHE FLOKËT",
"k36":"Berber<br>& Studio Flokësh.",
"k37":"Identitet i veçantë për profesionistët modernë të kujdesit personal.",
"k38":"KONCEPT FAQEJE BERBERI",
"k39":"TATTOO DHE PIERCING",
"k40":"Tattoo<br>& Piercing.",
"k41":"Identitet digjital i guximshëm për artistë dhe studio të pavarura.",
"k42":"KONCEPT FAQEJE STUDIOJE TATTOO",
"k43":"MIRËQENIE DHE MASAZH",
"k44":"Masazh<br>& Mirëqenie.",
"k45":"Një përvojë e qetë dhe elegante e përqendruar te mirëqenia.",
"k46":"KONCEPT FAQEJE MIRËQENIEJE",
"k47":"BUKURI DHE ESTETIKË",
"k48":"Bukuri<br>& Estetikë.",
"k49":"Prani elegante online për studio bukurie, sallone dhe profesionistë të estetikës.",
"k50":"KONCEPT FAQEJE QENDRE BUKURIE",
"k51":"Jo shabllone. Koncepte individuale dizajni.",
"k52":"Këto janë projekte të pavarura demonstrimi që tregojnë qasjen tonë në dizajn. Biznesi juaj do të ketë dizajnin e vet, të krijuar sipas markës, shërbimeve dhe objektivave tuaja.",
"k53":"02 / PROJEKTI JUAJ I ARDHSHËM",
"k54":"Biznesi juaj meriton identitetin e vet digjital.",
"k55":"Na tregoni për biznesin tuaj dhe le të krijojmë një faqe interneti të projektuar posaçërisht për ju.",
"k56":"FILLONI NJË BISEDË",
"k57":"Kthehu në krye ↑",
"k58":"© 2026 ZenTR Studio. Të gjitha të drejtat e rezervuara."
},
"en": {
"k18":"ZENTR STUDIO / SELECTED WORK",
"k19":"Digital experiences.<br><span>Distinct identities.</span>",
"k20":"Five industries. Five individual design directions. Explore our website concepts and discover what a thoughtfully designed digital presence can look like.",
"k21":"EXPLORE THE COLLECTION",
"k22":"View our pricing",
"k23":"DESIGN CONCEPTS",
"k24":"INDEPENDENT IDENTITIES",
"k25":"CUSTOM WEB DESIGN",
"k26":"MADE FOR BUSINESSES",
"k27":"01 / THE COLLECTION",
"k28":"Explore the concepts.",
"k29":"Every industry has its own character. Each concept is designed with a different visual language, atmosphere and user experience.",
"k30":"01 — 05 / PORTFOLIO",
"k31":"FOOD & HOSPITALITY",
"k32":"Restaurant<br>& Dining.",
"k33":"A digital home for memorable dining experiences.",
"k34":"RESTAURANT WEBSITE CONCEPT",
"k35":"GROOMING & HAIR",
"k36":"Barber &<br>Hair Studio.",
"k37":"A sharp identity for modern grooming professionals.",
"k38":"BARBER WEBSITE CONCEPT",
"k39":"TATTOO & PIERCING",
"k40":"Tattoo &<br>Piercing.",
"k41":"A bold digital identity for independent artists and studios.",
"k42":"TATTOO STUDIO WEBSITE CONCEPT",
"k43":"WELLNESS & MASSAGE",
"k44":"Massage &<br>Wellness.",
"k45":"A calm and refined experience built around wellbeing.",
"k46":"WELLNESS WEBSITE CONCEPT",
"k47":"BEAUTY & AESTHETICS",
"k48":"Beauty &<br>Aesthetics.",
"k49":"An elegant online presence for beauty studios, salons and aesthetic professionals.",
"k50":"BEAUTY CENTER WEBSITE CONCEPT",
"k51":"Not templates. Individual design concepts.",
"k52":"These are independent showcase projects created to demonstrate our design approach. Your business gets its own design, built around your brand, services and goals.",
"k53":"02 / YOUR NEXT PROJECT",
"k54":"Your business deserves its own digital identity.",
"k55":"Tell us about your business and let's create a website designed specifically for you.",
"k56":"START A CONVERSATION",
"k57":"Back to top ↑",
"k58":"© 2026 ZenTR Studio. All rights reserved."
},
"tr": {
"k18":"ZENTR STUDIO / SEÇİLMİŞ ÇALIŞMALAR",
"k19":"Dijital deneyimler.<br><span>Özgün kimlikler.</span>",
"k20":"Beş sektör. Beş farklı tasarım yaklaşımı. Web sitesi konseptlerimizi keşfedin ve özenle tasarlanmış bir dijital varlığın nasıl görünebileceğini görün.",
"k21":"KOLEKSİYONU KEŞFET",
"k22":"Fiyatlarımızı inceleyin",
"k23":"TASARIM KONSEPTLERİ",
"k24":"BAĞIMSIZ KİMLİKLER",
"k25":"ÖZGÜN WEB TASARIMI",
"k26":"İŞLETMELER İÇİN TASARLANDI",
"k27":"01 / KOLEKSİYON",
"k28":"Konseptleri keşfedin.",
"k29":"Her sektörün kendine özgü bir karakteri vardır. Her konsept farklı bir görsel dil, atmosfer ve kullanıcı deneyimiyle tasarlanmıştır.",
"k30":"01 — 05 / PORTFÖY",
"k31":"YİYECEK & MİSAFİRPERVERLİK",
"k32":"Restoran<br>& Gastronomi.",
"k33":"Unutulmaz yemek deneyimleri için dijital bir adres.",
"k34":"RESTORAN WEB SİTESİ KONSEPTİ",
"k35":"BAKIM & SAÇ",
"k36":"Berber &<br>Saç Stüdyosu.",
"k37":"Modern bakım profesyonelleri için güçlü bir kimlik.",
"k38":"BERBER WEB SİTESİ KONSEPTİ",
"k39":"DÖVME & PIERCING",
"k40":"Dövme &<br>Piercing.",
"k41":"Bağımsız sanatçılar ve stüdyolar için cesur bir dijital kimlik.",
"k42":"DÖVME STÜDYOSU WEB SİTESİ KONSEPTİ",
"k43":"SAĞLIK & MASAJ",
"k44":"Masaj &<br>Wellness.",
"k45":"İyi yaşamı merkeze alan sakin ve rafine bir deneyim.",
"k46":"WELLNESS WEB SİTESİ KONSEPTİ",
"k47":"GÜZELLİK & ESTETİK",
"k48":"Güzellik &<br>Estetik.",
"k49":"Güzellik stüdyoları, salonlar ve estetik uzmanları için zarif bir dijital görünüm.",
"k50":"GÜZELLİK MERKEZİ WEB SİTESİ KONSEPTİ",
"k51":"Şablon değil. Her biri özgün tasarım konsepti.",
"k52":"Bunlar tasarım yaklaşımımızı göstermek için oluşturulmuş bağımsız tanıtım projeleridir. İşletmenize markanıza, hizmetlerinize ve hedeflerinize göre sıfırdan kendi tasarımınızı hazırlıyoruz.",
"k53":"02 / SIRADAKİ PROJENİZ",
"k54":"İşletmeniz kendine özgü bir dijital kimliği hak ediyor.",
"k55":"Bize işletmenizden bahsedin. Size özel tasarlanmış bir web sitesi oluşturalım.",
"k56":"İLETİŞİME GEÇİN",
"k57":"Başa dön ↑",
"k58":"© 2026 ZenTR Studio. Tüm hakları saklıdır."
},
"sr": {
"k18":"ZENTR STUDIO / ODABRANI RADOVI",
"k19":"Digitalna iskustva.<br><span>Jedinstveni identiteti.</span>",
"k20":"Pet industrija. Pet različitih pravaca dizajna. Istražite naše koncepte sajtova i otkrijte kako može izgledati pažljivo osmišljeno digitalno prisustvo.",
"k21":"ISTRAŽITE KOLEKCIJU",
"k22":"Pogledajte cene",
"k23":"KONCEPTI DIZAJNA",
"k24":"JEDINSTVENI IDENTITETI",
"k25":"PRILAGOĐEN WEB DIZAJN",
"k26":"KREIRANO ZA BIZNISE",
"k27":"01 / KOLEKCIJA",
"k28":"Istražite koncepte.",
"k29":"Svaka industrija ima svoj karakter. Svaki koncept je osmišljen kroz poseban vizuelni jezik, atmosferu i korisničko iskustvo.",
"k30":"01 — 05 / PORTFOLIO",
"k31":"HRANA I UGOSTITELJSTVO",
"k32":"Restoran<br>& Gastronomija.",
"k33":"Digitalni prostor za nezaboravna gastronomska iskustva.",
"k34":"KONCEPT SAJTA RESTORANA",
"k35":"NEGA I KOSA",
"k36":"Berbernica &<br>Hair Studio.",
"k37":"Snažan identitet za moderne profesionalce u oblasti nege.",
"k38":"KONCEPT SAJTA BERBERNICE",
"k39":"TETOVAŽE I PIERCING",
"k40":"Tetovaže &<br>Piercing.",
"k41":"Snažan digitalni identitet za nezavisne umetnike i studije.",
"k42":"KONCEPT SAJTA TATTOO STUDIJA",
"k43":"WELLNESS I MASAŽA",
"k44":"Masaža &<br>Wellness.",
"k45":"Mirno i elegantno iskustvo usmereno na dobrobit.",
"k46":"KONCEPT WELLNESS SAJTA",
"k47":"LEPOTA I ESTETIKA",
"k48":"Lepota &<br>Estetika.",
"k49":"Elegantno digitalno prisustvo za salone lepote i stručnjake za estetiku.",
"k50":"KONCEPT SAJTA BEAUTY CENTRA",
"k51":"Nisu šabloni. Svaki dizajn je poseban koncept.",
"k52":"Ovo su nezavisni demonstracioni projekti koji prikazuju naš pristup dizajnu. Vaš biznis dobija sopstveni dizajn prilagođen brendu, uslugama i ciljevima.",
"k53":"02 / VAŠ SLEDEĆI PROJEKAT",
"k54":"Vašem biznisu potreban je sopstveni digitalni identitet.",
"k55":"Recite nam nešto o svom biznisu i napravićemo sajt posebno za vas.",
"k56":"ZAPOČNITE RAZGOVOR",
"k57":"Nazad na vrh ↑",
"k58":"© 2026 ZenTR Studio. Sva prava zadržana."
},
"ru": {
"k18":"ZENTR STUDIO / ИЗБРАННЫЕ РАБОТЫ",
"k19":"Цифровые впечатления.<br><span>Уникальный стиль.</span>",
"k20":"Пять отраслей. Пять индивидуальных направлений дизайна. Изучите концепции наших сайтов и посмотрите, каким может быть продуманное цифровое присутствие.",
"k21":"СМОТРЕТЬ КОЛЛЕКЦИЮ",
"k22":"Посмотреть цены",
"k23":"КОНЦЕПЦИИ ДИЗАЙНА",
"k24":"УНИКАЛЬНЫЕ ИДЕНТИЧНОСТИ",
"k25":"ИНДИВИДУАЛЬНЫЙ ВЕБ-ДИЗАЙН",
"k26":"СОЗДАНО ДЛЯ БИЗНЕСА",
"k27":"01 / КОЛЛЕКЦИЯ",
"k28":"Изучите концепции.",
"k29":"У каждой отрасли свой характер. Каждая концепция имеет собственный визуальный язык, атмосферу и пользовательский опыт.",
"k30":"01 — 05 / ПОРТФОЛИО",
"k31":"ЕДА И ГОСТЕПРИИМСТВО",
"k32":"Ресторан<br>& Гастрономия.",
"k33":"Цифровое пространство для незабываемых гастрономических впечатлений.",
"k34":"КОНЦЕПЦИЯ САЙТА РЕСТОРАНА",
"k35":"УХОД И ВОЛОСЫ",
"k36":"Барбершоп &<br>Студия волос.",
"k37":"Выразительный стиль для современных специалистов по уходу.",
"k38":"КОНЦЕПЦИЯ САЙТА БАРБЕРШОПА",
"k39":"ТАТУ И ПИРСИНГ",
"k40":"Тату &<br>Пирсинг.",
"k41":"Смелая цифровая идентичность независимых мастеров и студий.",
"k42":"КОНЦЕПЦИЯ САЙТА ТАТУ-СТУДИИ",
"k43":"ЗДОРОВЬЕ И МАССАЖ",
"k44":"Массаж &<br>Оздоровление.",
"k45":"Спокойная и изысканная атмосфера, ориентированная на благополучие.",
"k46":"КОНЦЕПЦИЯ WELLNESS-САЙТА",
"k47":"КРАСОТА И ЭСТЕТИКА",
"k48":"Красота &<br>Эстетика.",
"k49":"Элегантное присутствие в интернете для салонов красоты и специалистов эстетики.",
"k50":"КОНЦЕПЦИЯ САЙТА ЦЕНТРА КРАСОТЫ",
"k51":"Не шаблоны. Индивидуальные концепции дизайна.",
"k52":"Это независимые демонстрационные проекты, показывающие наш подход к дизайну. Ваш бизнес получит собственный сайт с учётом бренда, услуг и целей.",
"k53":"02 / ВАШ СЛЕДУЮЩИЙ ПРОЕКТ",
"k54":"Ваш бизнес заслуживает собственной цифровой идентичности.",
"k55":"Расскажите нам о своём бизнесе, и мы создадим сайт специально для вас.",
"k56":"НАЧАТЬ ОБЩЕНИЕ",
"k57":"Наверх ↑",
"k58":"© 2026 ZenTR Studio. Все права защищены."
}
}

# --------------------------------------------------
# HELPERS
# --------------------------------------------------

def fail(message):
    print("\nОШИБКА:", message)
    sys.exit(1)

def replace_once(source, pattern, replacement, label, flags=0):
    result, count = re.subn(pattern, replacement, source, count=1, flags=flags)
    if count != 1:
        fail(f"Не удалось найти блок: {label}")
    return result

def i18n(key, fallback, html=False):
    attr = "data-i18n-html" if html else "data-i18n"
    return f'<span {attr}="demos_page.{key}">{fallback}</span>'

# --------------------------------------------------
# READ AND VALIDATE
# --------------------------------------------------

demo_path = ROOT / "demos.html"
index_path = ROOT / "index.html"

if not demo_path.exists() or not index_path.exists():
    fail("Не найдены demos.html или index.html. Запустите скрипт из ~/web-studio.")

html = demo_path.read_text(encoding="utf-8")
index = index_path.read_text(encoding="utf-8")

if 'id="language-button"' not in index or 'id="language-options"' not in index:
    fail("Не найден оригинальный языковой переключатель в index.html.")

selector_match = re.search(
    r'(<div class="language-menu">.*?</div>\s*</div>)\s*<a class="nav-button"',
    index,
    re.S
)
if not selector_match:
    fail("Не удалось извлечь оригинальный языковой переключатель.")

selector = selector_match.group(1)

if 'class="demos-page"' not in html:
    fail("Это не ожидаемая версия demos.html.")

# --------------------------------------------------
# HEADER: USE THE SAME LANGUAGE SYSTEM AS INDEX
# --------------------------------------------------

header = '''<header class="header">
  <a class="logo" href="index.html">ZenTR<span>.</span></a>

  <button class="menu-toggle" type="button"
    aria-label="Open navigation"
    aria-controls="site-navigation"
    aria-expanded="false">
    <span></span><span></span><span></span>
  </button>

  <nav class="primary-nav" id="site-navigation" aria-label="Main navigation">
    <a href="demos.html" data-i18n="nav.demos">Demos</a>
    <a href="services.html" data-i18n="nav.services">Services</a>
    <a href="pricing.html" data-i18n="nav.pricing">Pricing</a>
  </nav>

  <div class="header-actions">
    SELECTOR_PLACEHOLDER
    <a class="nav-button" href="https://wa.me/38349317381"
       target="_blank" rel="noopener noreferrer" data-i18n="nav.contact">
      Let's talk ↗
    </a>
  </div>
</header>'''.replace("SELECTOR_PLACEHOLDER", selector)

html = replace_once(
    html,
    r'<header class="header">.*?</header>',
    lambda m: header,
    "header",
    re.S
)

# --------------------------------------------------
# PAGE CONTENT TRANSLATION ATTRIBUTES
# --------------------------------------------------

replacements = [
(
r'<div class="portfolio-eyebrow">\s*ZENTR STUDIO / SELECTED WORK\s*</div>',
f'<div class="portfolio-eyebrow">{i18n("k18","ZENTR STUDIO / SELECTED WORK")}</div>',
"hero eyebrow"
),
(
r'<h1>\s*Digital experiences\.<br>\s*<span>Distinct identities\.</span>\s*</h1>',
f'<h1 {""}>'.replace(' >','>') + i18n("k19","Digital experiences.<br><span>Distinct identities.</span>",True) + '</h1>',
"hero title"
),
(
r'<p class="portfolio-hero-description">\s*Five industries\..*?look like\.\s*</p>',
f'<p class="portfolio-hero-description">{i18n("k20","Five industries. Five individual design directions. Explore our website concepts and discover what a thoughtfully designed digital presence can look like.")}</p>',
"hero description"
),
(
r'<a class="portfolio-primary-link" href="#concepts">\s*EXPLORE THE COLLECTION\s*<span>↘</span>\s*</a>',
f'<a class="portfolio-primary-link" href="#concepts">{i18n("k21","EXPLORE THE COLLECTION")} <span>↘</span></a>',
"explore link"
),
(
r'<a class="portfolio-text-link" href="pricing.html">\s*View our pricing\s*</a>',
f'<a class="portfolio-text-link" href="pricing.html">{i18n("k22","View our pricing")}</a>',
"pricing link"
),
(
r'<div class="portfolio-strip">\s*.*?</div>\s*<!-- PORTFOLIO -->',
'''<div class="portfolio-strip">
    <span><strong>05</strong> '''+i18n("k23","DESIGN CONCEPTS")+'''</span>
    <span>'''+i18n("k24","INDEPENDENT IDENTITIES")+'''</span>
    <span>'''+i18n("k25","CUSTOM WEB DESIGN")+'''</span>
    <span>'''+i18n("k26","MADE FOR BUSINESSES")+'''</span>
  </div>

  <!-- PORTFOLIO -->''',
"portfolio strip"
),
(
r'<div class="portfolio-eyebrow">01 / THE COLLECTION</div>',
f'<div class="portfolio-eyebrow">{i18n("k27","01 / THE COLLECTION")}</div>',
"collection eyebrow"
),
(
r'<h2>Explore the concepts\.</h2>',
f'<h2>{i18n("k28","Explore the concepts.")}</h2>',
"collection title"
),
(
r'<p>\s*Every industry has its own character\..*?user experience\.\s*</p>',
f'<p>{i18n("k29","Every industry has its own character. Each concept is designed with a different visual language, atmosphere and user experience.")}</p>',
"collection description"
),
(
r'<div class="portfolio-counter">01 — 05 / PORTFOLIO</div>',
f'<div class="portfolio-counter">{i18n("k30","01 — 05 / PORTFOLIO")}</div>',
"portfolio counter"
),
(
r'<span class="portfolio-card-type">FOOD & HOSPITALITY</span>',
f'<span class="portfolio-card-type">{i18n("k31","FOOD & HOSPITALITY")}</span>',
"restaurant category"
),
(
r'<h3>Restaurant<br>& Dining\.</h3>',
f'<h3>{i18n("k32","Restaurant<br>& Dining.",True)}</h3>',
"restaurant heading"
),
(
r'<p>A digital home for memorable dining experiences\.</p>',
f'<p>{i18n("k33","A digital home for memorable dining experiences.")}</p>',
"restaurant description"
),
(
r'<span>RESTAURANT WEBSITE CONCEPT</span>',
f'<span>{i18n("k34","RESTAURANT WEBSITE CONCEPT")}</span>',
"restaurant footer"
),
(
r'<span class="portfolio-card-type">GROOMING & HAIR</span>',
f'<span class="portfolio-card-type">{i18n("k35","GROOMING & HAIR")}</span>',
"barber category"
),
(
r'<h3>Barber &<br>Hair Studio\.</h3>',
f'<h3>{i18n("k36","Barber &<br>Hair Studio.",True)}</h3>',
"barber heading"
),
(
r'<p>A sharp identity for modern grooming professionals\.</p>',
f'<p>{i18n("k37","A sharp identity for modern grooming professionals.")}</p>',
"barber description"
),
(
r'<span>BARBER WEBSITE CONCEPT</span>',
f'<span>{i18n("k38","BARBER WEBSITE CONCEPT")}</span>',
"barber footer"
),
(
r'<span class="portfolio-card-type">TATTOO & PIERCING</span>',
f'<span class="portfolio-card-type">{i18n("k39","TATTOO & PIERCING")}</span>',
"tattoo category"
),
(
r'<h3>Tattoo &<br>Piercing\.</h3>',
f'<h3>{i18n("k40","Tattoo &<br>Piercing.",True)}</h3>',
"tattoo heading"
),
(
r'<p>A bold digital identity for independent artists\.</p>',
f'<p>{i18n("k41","A bold digital identity for independent artists and studios.")}</p>',
"tattoo description"
),
(
r'<span>TATTOO STUDIO WEBSITE CONCEPT</span>',
f'<span>{i18n("k42","TATTOO STUDIO WEBSITE CONCEPT")}</span>',
"tattoo footer"
),
(
r'<span class="portfolio-card-type">WELLNESS & MASSAGE</span>',
f'<span class="portfolio-card-type">{i18n("k43","WELLNESS & MASSAGE")}</span>',
"massage category"
),
(
r'<h3>Massage &<br>Wellness\.</h3>',
f'<h3>{i18n("k44","Massage &<br>Wellness.",True)}</h3>',
"massage heading"
),
(
r'<p>A calm and refined experience built around wellbeing\.</p>',
f'<p>{i18n("k45","A calm and refined experience built around wellbeing.")}</p>',
"massage description"
),
(
r'<span>WELLNESS WEBSITE CONCEPT</span>',
f'<span>{i18n("k46","WELLNESS WEBSITE CONCEPT")}</span>',
"massage footer"
),
(
r'<span class="portfolio-card-type">BEAUTY & AESTHETICS</span>',
f'<span class="portfolio-card-type">{i18n("k47","BEAUTY & AESTHETICS")}</span>',
"beauty category"
),
(
r'<h3>Beauty &<br>Aesthetics\.</h3>',
f'<h3>{i18n("k48","Beauty &<br>Aesthetics.",True)}</h3>',
"beauty heading"
),
(
r'<p>\s*An elegant online presence for beauty studios,\s*salons and aesthetic professionals\.\s*</p>',
f'<p>{i18n("k49","An elegant online presence for beauty studios, salons and aesthetic professionals.")}</p>',
"beauty description"
),
(
r'<span>BEAUTY CENTER WEBSITE CONCEPT</span>',
f'<span>{i18n("k50","BEAUTY CENTER WEBSITE CONCEPT")}</span>',
"beauty footer"
),
(
r'<h3>Not templates\. Individual design concepts\.</h3>',
f'<h3>{i18n("k51","Not templates. Individual design concepts.")}</h3>',
"custom design title"
),
(
r'<p>\s*These websites are independent showcase projects created\s*to demonstrate our design approach\..*?goals\.\s*</p>',
f'<p>{i18n("k52","These are independent showcase projects created to demonstrate our design approach. Your business gets its own design, built around your brand, services and goals.")}</p>',
"custom design description"
),
(
r'<div class="portfolio-eyebrow">\s*02 / YOUR NEXT PROJECT\s*</div>',
f'<div class="portfolio-eyebrow">{i18n("k53","02 / YOUR NEXT PROJECT")}</div>',
"CTA eyebrow"
),
(
r'<h2>Your business deserves its own digital identity\.</h2>',
f'<h2>{i18n("k54","Your business deserves its own digital identity.")}</h2>',
"CTA title"
),
(
r'<p>\s*Tell us about your business and let\'s create a website\s*designed specifically for you\.\s*</p>',
f'<p>{i18n("k55","Tell us about your business and let\\'s create a website designed specifically for you.")}</p>',
"CTA description"
),
(
r'<a class="portfolio-final-button"(.*?)>\s*START A CONVERSATION\s*<span>↗</span>\s*</a>',
lambda m: '<a class="portfolio-final-button"'+m.group(1)+'>'+i18n("k56","START A CONVERSATION")+' <span>↗</span></a>',
"CTA button"
),
(
r'<a href="#top">Back to top ↑</a>',
f'<a href="#top">{i18n("k57","Back to top ↑")}</a>',
"back to top"
),
(
r'<span>© 2026 ZenTR Studio\. All rights reserved\.</span>',
f'<span>{i18n("k58","© 2026 ZenTR Studio. All rights reserved.")}</span>',
"copyright"
)
]

for item in replacements:
    pattern, replacement, label = item
    html = replace_once(html, pattern, replacement, label, re.S)

# SEO system already reads seo.demos. Mark the title for the existing app.js.
html = re.sub(
    r'<title(?![^>]*data-seo-title)([^>]*)>',
    r'<title data-seo-title\1>',
    html,
    count=1
)

# --------------------------------------------------
# UPDATE LOCALE FILES WITHOUT DELETING EXISTING DATA
# --------------------------------------------------

locale_data = {}

for lang in LANGUAGES:
    path = ROOT / "locales" / f"{lang}.json"
    if not path.exists():
        fail(f"Missing locale file: {path}")

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"Invalid JSON in {path}: {exc}")

    if "demos_page" not in data or "seo" not in data:
        fail(f"Expected demos_page/seo structure missing in {path}")

    for key, value in T[lang].items():
        data["demos_page"][key] = value

    locale_data[path] = json.dumps(
        data, ensure_ascii=False, indent=2
    ) + "\n"

# --------------------------------------------------
# VALIDATE BEFORE WRITING
# --------------------------------------------------

if html.count('id="language-button"') != 1:
    fail("Language button must appear exactly once.")

if html.count('id="language-options"') != 1:
    fail("Language options must appear exactly once.")

if html.count('data-lang="sq"') != 1 or html.count('data-lang="en"') != 1:
    fail("Language selector markup validation failed.")

if "assets/js/app.js" not in html:
    fail("The shared app.js script is missing.")

for key in T["en"]:
    if f'demos_page.{key}' not in html:
        fail(f"Translation attribute missing: {key}")

# --------------------------------------------------
# BACKUP AND WRITE
# --------------------------------------------------

backup_dir = ROOT / "backup" / (
    "demos-language-" + datetime.now().strftime("%Y%m%d-%H%M%S")
)
backup_dir.mkdir(parents=True, exist_ok=True)

files_to_backup = [demo_path] + list(locale_data.keys())

for path in files_to_backup:
    shutil.copy2(path, backup_dir / path.name)

demo_path.write_text(html, encoding="utf-8")

for path, content in locale_data.items():
    path.write_text(content, encoding="utf-8")

print("\n======================================")
print("ZenTR DEMOS LANGUAGE UPDATE COMPLETE")
print("======================================")
print("Updated: demos.html")
for lang in LANGUAGES:
    print(f"Updated: locales/{lang}.json")
print(f"\nBackup: {backup_dir}")
print("\nLanguages: sq / en / tr / sr / ru")
print("Shared language selector: installed")
print("Existing app.js: preserved")
print("Global CSS: preserved")
print("Demo pages: untouched")
