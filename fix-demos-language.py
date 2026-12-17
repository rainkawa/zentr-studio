from pathlib import Path
import json

ROOT = Path(".")
FILES = ["sq", "en", "tr", "sr", "ru"]

translations = {
"sq": {
"k18":"Tattoo & Piercing","k19":"Identitet digjital për artistë dhe studio të pavarura.",
"k20":"Masazh & Mirëqenie","k21":"Një përvojë e qetë digjitale e përqendruar te mirëqenia.",
"k22":"Bukuri & Estetikë","k23":"Prani elegante online për sallone bukurie dhe profesionistë të estetikës.",
"k24":"USHQIM & MIKPRITJE","k25":"KUJDESI & FLOKËT","k26":"TATTOO & PIERCING","k27":"MIRËQENIE & MASAZH","k28":"BUKURI & ESTETIKË",
"k29":"Jo shabllone. Koncepte të veçanta dizajni.",
"k30":"Këto janë projekte demonstrimi të krijuara për të treguar qasjen tonë në dizajn. Biznesi juaj do të ketë dizajnin e vet, të ndërtuar sipas markës, shërbimeve dhe objektivave tuaja.",
"k31":"PROJEKTI JUAJ I ARDHSHËM",
"k32":"Biznesi juaj meriton identitetin e vet digjital.",
"k33":"Na tregoni për biznesin tuaj dhe le të krijojmë një faqe interneti të projektuar posaçërisht për ju.",
"k34":"FILLONI NJË BISEDË",
"k35":"PËRZGJEDHJE DIZAJNESH",
"k36":"Pesë industri. Pesë drejtime të veçanta dizajni.",
"k37":"Eksploroni koleksionin",
"k38":"Shikoni çmimet",
"k39":"05 KONCEPTE DIZAJNI",
"k40":"IDENTITETE TË PAVARURA",
"k41":"DIZAJN I PERSONALIZUAR",
"k42":"KRIJUAR PËR BIZNESE",
"k43":"PORTOFOLI",
"k44":"KONCEPT UEBFAQEJE",
"k45":"Kthehu në fillim"
},
"en": {
"k18":"Tattoo & Piercing","k19":"A bold digital identity for independent artists and studios.",
"k20":"Massage & Wellness","k21":"A calm digital experience built around wellbeing.",
"k22":"Beauty & Aesthetics","k23":"An elegant online presence for beauty studios and aesthetic professionals.",
"k24":"FOOD & HOSPITALITY","k25":"GROOMING & HAIR","k26":"TATTOO & PIERCING","k27":"WELLNESS & MASSAGE","k28":"BEAUTY & AESTHETICS",
"k29":"Not templates. Individual design concepts.",
"k30":"These are independent showcase projects created to demonstrate our design approach. Your business gets its own design, built around your brand, services and goals.",
"k31":"YOUR NEXT PROJECT",
"k32":"Your business deserves its own digital identity.",
"k33":"Tell us about your business and let's create a website designed specifically for you.",
"k34":"START A CONVERSATION",
"k35":"SELECTED WORK",
"k36":"Five industries. Five individual design directions.",
"k37":"EXPLORE THE COLLECTION",
"k38":"View our pricing",
"k39":"05 DESIGN CONCEPTS",
"k40":"INDEPENDENT IDENTITIES",
"k41":"CUSTOM WEB DESIGN",
"k42":"MADE FOR BUSINESSES",
"k43":"PORTFOLIO",
"k44":"WEBSITE CONCEPT",
"k45":"Back to top"
},
"tr": {
"k18":"Dövme & Piercing","k19":"Bağımsız sanatçılar ve stüdyolar için güçlü bir dijital kimlik.",
"k20":"Masaj & Wellness","k21":"İyi yaşam odaklı, sakin ve rafine bir dijital deneyim.",
"k22":"Güzellik & Estetik","k23":"Güzellik merkezleri ve estetik profesyonelleri için zarif bir çevrimiçi kimlik.",
"k24":"YİYECEK & MİSAFİRLİK","k25":"BAKIM & SAÇ","k26":"DÖVME & PIERCING","k27":"WELLNESS & MASAJ","k28":"GÜZELLİK & ESTETİK",
"k29":"Şablon değil. Her biri ayrı tasarım konsepti.",
"k30":"Bunlar tasarım yaklaşımımızı göstermek için hazırlanmış bağımsız demo projeleridir. İşletmeniz için markanıza, hizmetlerinize ve hedeflerinize göre sıfırdan özel bir tasarım hazırlanır.",
"k31":"SIRADAKİ PROJENİZ",
"k32":"İşletmeniz kendine özgü bir dijital kimliği hak ediyor.",
"k33":"İşletmenizi anlatın, yalnızca size özel tasarlanmış bir web sitesi oluşturalım.",
"k34":"GÖRÜŞMEYE BAŞLAYIN",
"k35":"SEÇİLMİŞ TASARIMLAR",
"k36":"Beş sektör. Beş farklı tasarım yaklaşımı.",
"k37":"KOLEKSİYONU KEŞFEDİN",
"k38":"Fiyatları inceleyin",
"k39":"05 TASARIM KONSEPTİ",
"k40":"BAĞIMSIZ KİMLİKLER",
"k41":"ÖZEL WEB TASARIMI",
"k42":"İŞLETMELER İÇİN",
"k43":"PORTFÖY",
"k44":"WEB SİTESİ KONSEPTİ",
"k45":"Başa dön"
},
"sr": {
"k18":"Tetovaža i pirsing","k19":"Snažan digitalni identitet za nezavisne umetnike i studije.",
"k20":"Masaža i wellness","k21":"Mirno digitalno iskustvo usmereno na dobrobit i opuštanje.",
"k22":"Lepota i estetika","k23":"Elegantno online predstavljanje za salone lepote i estetske stručnjake.",
"k24":"HRANA I UGOSTITELJSTVO","k25":"NEGA I FRIZERSKI SALONI","k26":"TETOVAŽA I PIRСING","k27":"WELLNESS I MASAŽA","k28":"LEPOTA I ESTETIKA",
"k29":"Nisu šabloni. Svaki dizajn je poseban koncept.",
"k30":"Ovo su nezavisni demo projekti koji prikazuju naš pristup dizajnu. Vaš biznis dobija sopstveni dizajn, prilagođen vašem brendu, uslugama i ciljevima.",
"k31":"VAŠ SLEDEĆI PROJEKAT",
"k32":"Vašem biznisu je potreban sopstveni digitalni identitet.",
"k33":"Recite nam nešto o svom poslovanju i napravićemo sajt dizajniran posebno za vas.",
"k34":"ZAPOČNITE RAZGOVOR",
"k35":"IZABRANI RADOVI",
"k36":"Pet industrija. Pet različitih pravaca dizajna.",
"k37":"POGLEDAJTE KOLEKCIJU",
"k38":"Pogledajte cene",
"k39":"05 DIZAJN KONCEPATA",
"k40":"NEZAVISNI IDENTITETI",
"k41":"DIZAJN PO MERI",
"k42":"ZA POSLOVANJA",
"k43":"PORTFOLIO",
"k44":"KONCEPT SAJTA",
"k45":"Nazad na vrh"
},
"ru": {
"k18":"Тату и пирсинг","k19":"Выразительный цифровой образ для независимых мастеров и студий.",
"k20":"Массаж и велнес","k21":"Спокойный цифровой опыт, ориентированный на самочувствие и отдых.",
"k22":"Красота и эстетика","k23":"Элегантное онлайн-представление для салонов красоты и специалистов эстетики.",
"k24":"ЕДА И ГОСТЕПРИИМСТВО","k25":"УХОД И ПРИЧЁСКИ","k26":"ТАТУ И ПИРСИНГ","k27":"ВЕЛНЕС И МАССАЖ","k28":"КРАСОТА И ЭСТЕТИКА",
"k29":"Не шаблоны. Самостоятельные концепции дизайна.",
"k30":"Это отдельные демонстрационные проекты, созданные для показа нашего подхода к дизайну. Для вашего бизнеса будет разработан собственный сайт с учётом бренда, услуг и целей.",
"k31":"ВАШ СЛЕДУЮЩИЙ ПРОЕКТ",
"k32":"Ваш бизнес заслуживает собственного цифрового образа.",
"k33":"Расскажите о своём бизнесе, и мы создадим сайт специально для вас.",
"k34":"НАЧАТЬ ОБЩЕНИЕ",
"k35":"ИЗБРАННЫЕ РАБОТЫ",
"k36":"Пять отраслей. Пять индивидуальных направлений дизайна.",
"k37":"ПОСМОТРЕТЬ КОЛЛЕКЦИЮ",
"k38":"Посмотреть цены",
"k39":"05 ДИЗАЙН-КОНЦЕПЦИЙ",
"k40":"САМОСТОЯТЕЛЬНЫЕ ОБРАЗЫ",
"k41":"ИНДИВИДУАЛЬНЫЙ ВЕБ-ДИЗАЙН",
"k42":"ДЛЯ БИЗНЕСА",
"k43":"ПОРТФОЛИО",
"k44":"КОНЦЕПЦИЯ САЙТА",
"k45":"Наверх"
}
}

for lang in FILES:
    path = ROOT / "locales" / f"{lang}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    page = data.setdefault("demos_page", {})
    page.update(translations[lang])
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )
    print("Updated:", path)

path = ROOT / "demos.html"
html = path.read_text(encoding="utf-8")

# Restore the shared language selector used by the main website.
old = '''  <div class="header-actions">
    <a class="nav-button" href="https://wa.me/38349317381"'''

new = '''  <div class="header-actions">
    <div class="language-menu">
      <button id="language-button" type="button" aria-label="Choose language" aria-expanded="false">🇦🇱</button>
      <div id="language-options" class="language-options">
        <button type="button" data-lang="sq">🇦🇱 Shqip</button>
        <button type="button" data-lang="en">🇬🇧 English</button>
        <button type="button" data-lang="tr">🇹🇷 Türkçe</button>
        <button type="button" data-lang="sr">🇷🇸 Српски</button>
        <button type="button" data-lang="ru">🇷🇺 Русский</button>
      </div>
    </div>
    <a class="nav-button" href="https://wa.me/38349317381"'''

if old not in html:
    raise SystemExit("Could not locate header-actions. No HTML changes made.")

html = html.replace(old, new, 1)

# Navigation uses the same locale keys as the homepage.
html = html.replace('<a href="demos.html">Demos</a>',
                    '<a href="demos.html" data-i18n="nav.demos">Demos</a>')
html = html.replace('<a href="services.html">Services</a>',
                    '<a href="services.html" data-i18n="nav.services">Services</a>')
html = html.replace('<a href="pricing.html">Pricing</a>',
                    '<a href="pricing.html" data-i18n="nav.pricing">Pricing</a>')
html = html.replace('''Let's talk ↗
    </a>''',
                    '''<span data-i18n="nav.contact">Let's talk ↗</span>
    </a>''')

# Main page content: existing translation keys + new category keys.
replacements = {
'ZENTR STUDIO / SELECTED WORK':'<span data-i18n="demos_page.k35">SELECTED WORK</span>',
'Digital experiences.<br>':'<span data-i18n="demos_page.k1">Digital experiences.</span><br>',
'<span>Distinct identities.</span>':'<span data-i18n="demos_page.k2">Distinct identities.</span>',
'Five industries. Five individual design directions. Explore our website concepts and discover what a thoughtfully designed digital presence can look like.':'<span data-i18n="demos_page.k36">Five industries. Five individual design directions.</span>',
'EXPLORE THE COLLECTION':'<span data-i18n="demos_page.k37">EXPLORE THE COLLECTION</span>',
'View our pricing':'<span data-i18n="demos_page.k38">View our pricing</span>',
'05 DESIGN CONCEPTS':'<span data-i18n="demos_page.k39">05 DESIGN CONCEPTS</span>',
'INDEPENDENT IDENTITIES':'<span data-i18n="demos_page.k40">INDEPENDENT IDENTITIES</span>',
'CUSTOM WEB DESIGN':'<span data-i18n="demos_page.k41">CUSTOM WEB DESIGN</span>',
'MADE FOR BUSINESSES':'<span data-i18n="demos_page.k42">MADE FOR BUSINESSES</span>',
'01 / THE COLLECTION':'<span data-i18n="demos_page.k4">Website concepts.</span>',
'Explore the concepts.':'<span data-i18n="demos_page.k5">Explore the concepts.</span>',
'FOOD & HOSPITALITY':'<span data-i18n="demos_page.k24">FOOD & HOSPITALITY</span>',
'GROOMING & HAIR':'<span data-i18n="demos_page.k25">GROOMING & HAIR</span>',
'TATTOO & PIERCING':'<span data-i18n="demos_page.k26">TATTOO & PIERCING</span>',
'WELLNESS & MASSAGE':'<span data-i18n="demos_page.k27">WELLNESS & MASSAGE</span>',
'BEAUTY & AESTHETICS':'<span data-i18n="demos_page.k28">BEAUTY & AESTHETICS</span>',
'Restaurant<br>& Dining.':'<span data-i18n="demos_page.k6">Restaurant</span><br>& Dining.',
'A digital home for memorable dining experiences.':'<span data-i18n="demos_page.k7">A modern restaurant website with menu and contact information.</span>',
'Barber &<br>Hair Studio.':'<span data-i18n="demos_page.k8">Barber</span><br>& Hair Studio.',
'A sharp identity for modern grooming professionals.':'<span data-i18n="demos_page.k9">A stylish website for barbers and grooming studios.</span>',
'Tattoo &<br>Piercing.':'<span data-i18n="demos_page.k18">Tattoo & Piercing</span>',
'A bold digital identity for independent artists.':'<span data-i18n="demos_page.k19">A bold digital identity for independent artists and studios.</span>',
'Massage &<br>Wellness.':'<span data-i18n="demos_page.k20">Massage & Wellness</span>',
'A calm and refined experience built around wellbeing.':'<span data-i18n="demos_page.k21">A calm digital experience built around wellbeing.</span>',
'Beauty &<br>Aesthetics.':'<span data-i18n="demos_page.k22">Beauty & Aesthetics</span>',
'An elegant online presence for beauty studios,<n> salons and aesthetic professionals.':'<span data-i18n="demos_page.k23">An elegant online presence for beauty studios and aesthetic professionals.</span>',
'RESTAURANT WEBSITE CONCEPT':'<span data-i18n="demos_page.k44">WEBSITE CONCEPT</span>',
'BARBER WEBSITE CONCEPT':'<span data-i18n="demos_page.k44">WEBSITE CONCEPT</span>',
'TATTOO STUDIO WEBSITE CONCEPT':'<span data-i18n="demos_page.k44">WEBSITE CONCEPT</span>',
'WELLNESS WEBSITE CONCEPT':'<span data-i18n="demos_page.k44">WEBSITE CONCEPT</span>',
'BEAUTY CENTER WEBSITE CONCEPT':'<span data-i18n="demos_page.k44">WEBSITE CONCEPT</span>',
'Not templates. Individual design concepts.':'<span data-i18n="demos_page.k29">Not templates. Individual design concepts.</span>',
'These are independent showcase projects created to demonstrate our design approach. Your business gets its own design, built around your brand, services and goals.':'<span data-i18n="demos_page.k30">These are independent showcase projects created to demonstrate our design approach.</span>',
'02 / YOUR NEXT PROJECT':'<span data-i18n="demos_page.k31">YOUR NEXT PROJECT</span>',
'Your business deserves its own digital identity.':'<span data-i18n="demos_page.k32">Your business deserves its own digital identity.</span>',
"Tell us about your business and let's create a website designed specifically for you.":'<span data-i18n="demos_page.k33">Tell us about your business and let\\'s create a website designed specifically for you.</span>',
'START A CONVERSATION':'<span data-i18n="demos_page.k34">START A CONVERSATION</span>',
'Back to top ↑':'<span data-i18n="demos_page.k45">Back to top ↑</span>'
}

for old_text, new_text in replacements.items():
    if old_text in html:
        html = html.replace(old_text, new_text, 1)

# Translate page title and description through the existing SEO system.
html = html.replace(
    '<title>Website Design Portfolio | ZenTR Studio</title>',
    '<title data-seo-title>Website Design Portfolio | ZenTR Studio</title>'
)

path.write_text(html, encoding="utf-8")
print("Updated:", path)
print("Language selector and translation attributes installed.")
