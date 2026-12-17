import json
from pathlib import Path

ROOT = Path(__file__).parent

# Her sayfada kullanılan çeviriler
T = {
"en": {
"services": ["Services","Digital solutions","for your business.","Everything you need to build a stronger online presence, attract customers and grow your business.","WHAT WE OFFER","Our services.","Business Websites","Modern websites for your brand and customers.","Booking Systems","Let customers request appointments online.","WhatsApp Ordering","Let customers order products through WhatsApp.","Online Stores","Present and sell your products online.","Responsive Design","Websites for phones, tablets and computers.","Website Support","Technical assistance for your website.","HAVE A PROJECT IN MIND?","Let's build something great together.","Tell us about your business and what you need.","Contact ZenTR"],
"pricing": ["Pricing","Simple pricing.","No surprises.","Professional websites and digital solutions at straightforward prices.","OUR PRICES","Choose your solution.","One-time project prices. No monthly design fees.","Business Website","A professional online presence for your business.","START HERE","Custom website design","Mobile-friendly layout","Domain and hosting for the first year","Contact and business information","Lifetime technical support","Online Booking","Let customers request appointments through your website.","Booking form","Customer contact details","WhatsApp Ordering","Make it easier for customers to order products.","Product presentation","Orders sent through WhatsApp","Online Store","An online store for presenting and selling products.","Online product catalogue","Product pages","Shopping experience","Custom project requirements","Choose this plan","Add to website","Discuss your project","Final project scope and additional costs are confirmed before work begins.","READY TO GET STARTED?","Your business deserves a better website.","Contact ZenTR"],
"demos": ["Demos","Ideas made","to work.","Explore website concepts designed for different types of businesses. Each design can be adapted to your brand.","Website concepts.","Examples of what your business website could look like.","Restaurant","A modern restaurant website with menu and contact details.","Barbershop","A stylish website for barbers and grooming studios.","Local Business","A professional website to present your services.","Cafe & Coffee","An inviting website for cafes and coffee shops.","These are visual design concepts, not live customer websites.","Have an idea in mind?","Let's create a website that fits your business.","Start a project"]
},
"sq": {
"services": ["Shërbimet","Zgjidhje digjitale","për biznesin tuaj.","Gjithçka që ju nevojitet për një prani më të fortë në internet dhe më shumë klientë.","ÇFARË OFROJMË","Shërbimet tona.","Uebfaqe për biznese","Uebfaqe moderne për markën dhe klientët tuaj.","Sisteme rezervimi","Lejoni klientët të kërkojnë termine online.","Porosi në WhatsApp","Lejoni klientët të porosisin produkte në WhatsApp.","Dyqane online","Prezantoni dhe shisni produktet tuaja online.","Dizajn responsive","Uebfaqe për telefona, tableta dhe kompjuterë.","Mbështetje teknike","Ndihmë teknike për uebfaqen tuaj.","KENI NJË PROJEKT?","Le të ndërtojmë diçka të shkëlqyer së bashku.","Na tregoni për biznesin dhe nevojat tuaja.","Kontaktoni ZenTR"],
"pricing": ["Çmimet","Çmime të qarta.","Pa surpriza.","Uebfaqe profesionale dhe zgjidhje digjitale me çmime të qarta.","ÇMIMET TONA","Zgjidhni zgjidhjen tuaj.","Çmime njëherëshe. Pa tarifa mujore për dizajnin.","Uebfaqe për biznes","Prani profesionale online për biznesin tuaj.","FILLONI KËTU","Dizajn i personalizuar","Dizajn për telefona","Domen dhe hosting për vitin e parë","Informacionet e kontaktit dhe biznesit","Mbështetje teknike gjatë gjithë jetës","Rezervime online","Lejoni klientët të kërkojnë termine në uebfaqe.","Formular rezervimi","Të dhënat e kontaktit të klientit","Porosi në WhatsApp","Lehtësoni porositjen e produkteve.","Prezantimi i produkteve","Porositë dërgohen në WhatsApp","Dyqan online","Dyqan online për prezantimin dhe shitjen e produkteve.","Katalog produktesh","Faqe produktesh","Përvojë blerjeje","Kërkesa të personalizuara","Zgjidhni këtë plan","Shtojeni në uebfaqe","Diskutoni projektin","Kostot dhe përmbajtja e projektit konfirmohen para fillimit të punës.","GATI PËR TË FILLUAR?","Biznesi juaj meriton një uebfaqe më të mirë.","Kontaktoni ZenTR"],
"demos": ["Demo","Ide të krijuara","për biznesin.","Shikoni konceptet e uebfaqeve për lloje të ndryshme biznesesh. Dizajni përshtatet me markën tuaj.","Konceptet e uebfaqeve.","Shembuj se si mund të duket uebfaqja e biznesit tuaj.","Restorant","Uebfaqe moderne me menu dhe informacione kontakti.","Berberhane","Uebfaqe elegante për berberë dhe studio kujdesi.","Biznes lokal","Uebfaqe profesionale për prezantimin e shërbimeve.","Kafene","Uebfaqe mikpritëse për kafene dhe dyqane kafeje.","Këto janë koncepte vizuale, jo faqe reale të klientëve.","Keni një ide?","Le të krijojmë një uebfaqe për biznesin tuaj.","Filloni projektin"]
},
"tr": {
"services": ["Hizmetler","Dijital çözümler","işletmeniz için.","İnternette daha güçlü bir varlık ve daha fazla müşteri kazanmanız için ihtiyacınız olan her şey.","NELER SUNUYORUZ","Hizmetlerimiz.","Kurumsal Web Siteleri","Markanıza ve müşterilerinize uygun modern web siteleri.","Rezervasyon Sistemleri","Müşterileriniz internetten randevu talep edebilsin.","WhatsApp Sipariş","Müşteriler ürünleri inceleyip WhatsApp'tan sipariş verebilsin.","Online Mağazalar","Ürünlerinizi internette sergileyin ve satın.","Responsive Tasarım","Telefon, tablet ve bilgisayarlara uyumlu siteler.","Teknik Destek","Web siteniz için teknik destek.","AKLINIZDA BİR PROJE Mİ VAR?","Birlikte harika bir şey oluşturalım.","Bize işletmenizden ve ihtiyaçlarınızdan bahsedin.","ZenTR ile iletişime geç"],
"pricing": ["Fiyatlar","Net fiyatlar.","Sürpriz yok.","Şeffaf fiyatlarla profesyonel web siteleri ve dijital çözümler.","FİYATLARIMIZ","Size uygun çözümü seçin.","Tek seferlik proje ücretleri. Aylık tasarım ücreti yok.","Kurumsal Web Sitesi","İşletmeniz için profesyonel internet varlığı.","BURADAN BAŞLAYIN","Özel web sitesi tasarımı","Mobil uyumlu tasarım","İlk yıl alan adı ve hosting","İletişim ve işletme bilgileri","Ömür boyu teknik destek","Online Rezervasyon","Müşterileriniz web sitenizden randevu talep edebilsin.","Rezervasyon formu","Müşteri iletişim bilgileri","WhatsApp Sipariş","Müşterilerinizin ürün sipariş etmesini kolaylaştırın.","Ürün sunumu","WhatsApp üzerinden sipariş gönderimi","Online Mağaza","Ürünlerinizi sergilemek ve satmak için online mağaza.","Online ürün kataloğu","Ürün sayfaları","Alışveriş deneyimi","Özel proje ihtiyaçları","Bu paketi seç","Web sitesine ekle","Projenizi görüşelim","Proje kapsamı ve ek ücretler işe başlamadan önce netleştirilir.","BAŞLAMAYA HAZIR MISINIZ?","İşletmeniz daha iyi bir web sitesini hak ediyor.","ZenTR ile iletişime geç"],
"demos": ["Demolar","İşletmeniz için","tasarlanan fikirler.","Farklı işletmeler için web sitesi konseptlerini inceleyin. Her tasarım markanıza uyarlanabilir.","Web sitesi konseptleri.","İşletmenizin web sitesinin nasıl görünebileceğine dair örnekler.","Restoran","Menü ve iletişim bilgileri içeren modern restoran sitesi.","Berber","Berberler ve bakım stüdyoları için şık web sitesi.","Yerel İşletme","Hizmetlerinizi tanıtmak için profesyonel web sitesi.","Kafe & Kahve","Kafeler ve kahveciler için sıcak bir dijital görünüm.","Bunlar görsel konseptlerdir, gerçek müşteri siteleri değildir.","Aklınızda bir fikir mi var?","İşletmenize uygun bir web sitesi oluşturalım.","Projeye başlayın"]
},
"sr": {
"services": ["Usluge","Digitalna rešenja","za vaš biznis.","Sve što vam je potrebno za snažnije prisustvo na internetu i privlačenje klijenata.","ŠTA NUDIMO","Naše usluge.","Poslovni sajtovi","Moderni sajtovi prilagođeni vašem brendu i klijentima.","Sistem rezervacija","Omogućite klijentima da zatraže termine online.","WhatsApp poručivanje","Klijenti mogu naručivati proizvode putem WhatsApp-a.","Online prodavnice","Predstavite i prodajte proizvode na internetu.","Responsive dizajn","Sajtovi prilagođeni telefonima, tabletima i računarima.","Tehnička podrška","Tehnička pomoć za vaš sajt.","IMATE IDEJU ZA PROJEKAT?","Hajde da zajedno napravimo nešto sjajno.","Recite nam nešto o svom poslu i potrebama.","Kontaktirajte ZenTR"],
"pricing": ["Cene","Jasne cene.","Bez iznenađenja.","Profesionalni sajtovi i digitalna rešenja po jasnim cenama.","NAŠE CENE","Izaberite svoje rešenje.","Jednokratne cene. Bez mesečnih naknada za dizajn.","Poslovni sajt","Profesionalno prisustvo vašeg poslovanja na internetu.","POČNITE OVDE","Dizajn sajta po meri","Prilagođeno mobilnim uređajima","Domen i hosting za prvu godinu","Kontakt i poslovne informacije","Doživotna tehnička podrška","Online rezervacije","Omogućite klijentima da zatraže termine preko sajta.","Forma za rezervacije","Kontakt podaci klijenata","WhatsApp poručivanje","Olakšajte klijentima naručivanje proizvoda.","Predstavljanje proizvoda","Porudžbine preko WhatsApp-a","Online prodavnica","Online prodavnica za predstavljanje i prodaju proizvoda.","Katalog proizvoda","Stranice proizvoda","Iskustvo kupovine","Posebni zahtevi projekta","Izaberite ovaj paket","Dodajte na sajt","Razgovarajmo o projektu","Obim projekta i dodatni troškovi potvrđuju se pre početka rada.","SPREMNI DA POČNETE?","Vašem biznisu treba bolji sajt.","Kontaktirajte ZenTR"],
"demos": ["Demo","Ideje kreirane","za vaš biznis.","Pogledajte koncepte sajtova za različite vrste poslovanja. Dizajn se može prilagoditi vašem brendu.","Koncepti sajtova.","Primeri kako bi sajt vašeg poslovanja mogao da izgleda.","Restoran","Moderan sajt restorana sa menijem i kontakt informacijama.","Berbernica","Moderan sajt za berbere i studije za negu.","Lokalni biznis","Profesionalan sajt za predstavljanje vaših usluga.","Kafić","Prijatan sajt za kafiće i prodavnice kafe.","Ovo su vizuelni koncepti, a ne aktivni sajtovi klijenata.","Imate ideju?","Napravimo sajt koji odgovara vašem poslovanju.","Pokrenite projekat"]
},
"ru": {
"services": ["Услуги","Цифровые решения","для вашего бизнеса.","Всё необходимое для сильного присутствия в интернете и привлечения клиентов.","ЧТО МЫ ПРЕДЛАГАЕМ","Наши услуги.","Сайты для бизнеса","Современные сайты с учётом вашего бренда и клиентов.","Системы бронирования","Позвольте клиентам записываться онлайн.","Заказы через WhatsApp","Клиенты смогут заказывать товары через WhatsApp.","Интернет-магазины","Представляйте и продавайте товары онлайн.","Адаптивный дизайн","Сайты для телефонов, планшетов и компьютеров.","Техническая поддержка","Техническая помощь для вашего сайта.","ЕСТЬ ИДЕЯ ДЛЯ ПРОЕКТА?","Давайте создадим что-то отличное вместе.","Расскажите о вашем бизнесе и потребностях.","Связаться с ZenTR"],
"pricing": ["Цены","Понятные цены.","Без сюрпризов.","Профессиональные сайты и цифровые решения по прозрачным ценам.","НАШИ ЦЕНЫ","Выберите решение.","Разовая оплата проекта. Без ежемесячной платы за дизайн.","Сайт для бизнеса","Профессиональное присутствие вашего бизнеса в интернете.","НАЧНИТЕ ЗДЕСЬ","Индивидуальный дизайн сайта","Адаптация для мобильных устройств","Домен и хостинг на первый год","Контактная информация и данные бизнеса","Пожизненная техническая поддержка","Онлайн-бронирование","Позвольте клиентам записываться через ваш сайт.","Форма бронирования","Контактные данные клиентов","Заказы через WhatsApp","Упростите заказ товаров для клиентов.","Представление товаров","Отправка заказов через WhatsApp","Интернет-магазин","Магазин для представления и продажи товаров.","Каталог товаров","Страницы товаров","Удобный процесс покупки","Индивидуальные требования проекта","Выбрать этот план","Добавить к сайту","Обсудить проект","Объём проекта и дополнительные расходы согласовываются до начала работы.","ГОТОВЫ НАЧАТЬ?","Ваш бизнес заслуживает лучшего сайта.","Связаться с ZenTR"],
"demos": ["Демо","Идеи, созданные","для бизнеса.","Посмотрите концепции сайтов для разных типов бизнеса. Дизайн можно адаптировать под ваш бренд.","Концепции сайтов.","Примеры того, как может выглядеть сайт вашей компании.","Ресторан","Современный сайт ресторана с меню и контактами.","Барбершоп","Стильный сайт для барбершопов и студий ухода.","Местный бизнес","Профессиональный сайт для презентации ваших услуг.","Кафе и кофе","Уютный сайт для кафе и кофеен.","Это визуальные концепции, а не действующие сайты клиентов.","У вас есть идея?","Создадим сайт, который подойдёт вашему бизнесу.","Начать проект"]
}
}

# Her dil için JSON'a çevirileri ekle
for lang, groups in T.items():
    path = ROOT / "locales" / f"{lang}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for group, values in groups.items():
        data[group + "_page"] = {f"k{i}": value for i, value in enumerate(values)}
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

header = """
<header class="header">
<a class="logo" href="index.html">ZenTR<span>.</span></a>
<nav>
<a href="demos.html" data-i18n="nav.demos">Demos</a>
<a href="services.html" data-i18n="nav.services">Services</a>
<a href="pricing.html" data-i18n="nav.pricing">Pricing</a>
</nav>
<div class="header-actions"><div class="language-menu">
<button id="language-button" type="button">🇦🇱</button>
<div id="language-options" class="language-options">
<button type="button" data-lang="sq">🇦🇱 Shqip</button>
<button type="button" data-lang="en">🇬🇧 English</button>
<button type="button" data-lang="tr">🇹🇷 Türkçe</button>
<button type="button" data-lang="sr">🇷🇸 Српски</button>
<button type="button" data-lang="ru">🇷🇺 Русский</button>
</div></div>
<a class="nav-button" href="index.html#contact" data-i18n="nav.contact">Let's talk ↗</a>
</div></header>
"""

footer = """
<footer><a class="logo" href="index.html">ZenTR<span>.</span></a>
<span>© 2026 ZenTR Studio. All rights reserved.</span>
<a href="#top">Back to top ↑</a></footer>
<script src="assets/js/app.js"></script>
"""

def make_page(title, body):
    return f'''<!DOCTYPE html>
<html lang="sq"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | ZenTR Studio</title>
<link rel="stylesheet" href="assets/css/style.css"></head>
<body id="top">{header}<main>{body}</main>{footer}</body></html>'''

def tr(key, fallback):
    return f'data-i18n="{key}">{fallback}</'

# SERVICES
services = """
<section class="services-page-hero">
<div class="eyebrow">ZENTR STUDIO · <span data-i18n="services_page.k0">Services</span></div>
<h1><span data-i18n="services_page.k1">Digital solutions</span><br><span data-i18n="services_page.k2">for your business.</span></h1>
<p data-i18n="services_page.k3">Everything you need to build a stronger online presence.</p>
<a class="button primary" href="index.html#contact">Let's work together ↗</a>
</section>
<section class="services-page-grid section">
<div class="eyebrow" data-i18n="services_page.k4">WHAT WE OFFER</div>
<h2 data-i18n="services_page.k5">Our services.</h2>
<div class="service-grid">
"""
service_items = [(6,7),(8,9),(10,11),(12,13),(14,15),(16,17)]
labels = ["01 / WEBSITE DESIGN","02 / ONLINE BOOKING","03 / ONLINE ORDERS","04 / E-COMMERCE","05 / MOBILE EXPERIENCE","06 / TECHNICAL CARE"]
for i, (a,b) in enumerate(service_items):
    services += f'<article><span>{labels[i]}</span><h3 data-i18n="services_page.k{a}"></h3><p data-i18n="services_page.k{b}"></p></article>'
services += """
</div></section>
<section class="contact section">
<div class="eyebrow" data-i18n="services_page.k18">HAVE A PROJECT IN MIND?</div>
<h2 data-i18n="services_page.k19">Let's build something great together.</h2>
<p data-i18n="services_page.k20">Tell us about your business and what you need.</p>
<a class="button primary" href="index.html#contact" data-i18n="services_page.k21">Contact ZenTR</a>
</section>
"""
(ROOT / "services.html").write_text(make_page("Services", services), encoding="utf-8")

# PRICING
pricing = """
<section class="pricing-page-hero">
<div class="eyebrow">ZENTR STUDIO · <span data-i18n="pricing_page.k0">Pricing</span></div>
<h1><span data-i18n="pricing_page.k1">Simple pricing.</span><br><span data-i18n="pricing_page.k2">No surprises.</span></h1>
<p data-i18n="pricing_page.k3">Professional websites and digital solutions at straightforward prices.</p>
<a class="button primary" href="index.html#contact">Get started ↗</a>
</section>
<section class="pricing-page-content section">
<div class="eyebrow" data-i18n="pricing_page.k4">OUR PRICES</div>
<h2 data-i18n="pricing_page.k5">Choose your solution.</h2>
<p class="pricing-intro" data-i18n="pricing_page.k6">One-time project prices.</p>
<div class="pricing-cards">
"""
cards = [
(7,8,9,119,[10,11,12,13,14],"Choose this plan"),
(15,16,17,39,[18,19],"Add to website"),
(20,21,22,60,[23,24],"Add to website"),
(25,26,27,269,[28,29,30,31],"Discuss your project")
]
for idx,(name,desc,label,price,features,button) in enumerate(cards):
    pricing += '<article class="pricing-card'+(' featured' if idx==0 else '')+'"><div class="pricing-card-top">'
    pricing += f'<span class="pricing-label" data-i18n="pricing_page.k{label}"></span><h3 data-i18n="pricing_page.k{name}"></h3><p data-i18n="pricing_page.k{desc}"></p></div>'
    pricing += f'<div class="pricing-price">{"+" if idx in (1,2) else ""}€{price} <span>{" / starting from" if idx==3 else " / one-time"}</span></div><ul>'
    for f in features:
        pricing += f'<li data-i18n="pricing_page.k{f}"></li>'
    pricing += f'</ul><a class="button {"primary" if idx==0 else "secondary"}" href="index.html#contact">{button} ↗</a></article>'
pricing += """
</div>
<p class="pricing-note" data-i18n="pricing_page.k32">Final project scope and additional costs are confirmed before work begins.</p>
</section>
<section class="contact section">
<div class="eyebrow" data-i18n="pricing_page.k33">READY TO GET STARTED?</div>
<h2 data-i18n="pricing_page.k34">Your business deserves a better website.</h2>
<a class="button primary" href="index.html#contact" data-i18n="pricing_page.k35">Contact ZenTR</a>
</section>
"""
(ROOT / "pricing.html").write_text(make_page("Pricing", pricing), encoding="utf-8")

# DEMOS
demos = """
<section class="demos-page-hero">
<div class="eyebrow">ZENTR STUDIO · <span data-i18n="demos_page.k0">Demos</span></div>
<h1><span data-i18n="demos_page.k1">Ideas made</span><br><span data-i18n="demos_page.k2">to work.</span></h1>
<p data-i18n="demos_page.k3">Explore website concepts designed for different types of businesses.</p>
<a class="button primary" href="index.html#contact">Start a project ↗</a>
</section>
<section class="demos-page-content section">
<div class="eyebrow">ZENTR STUDIO</div>
<h2 data-i18n="demos_page.k4">Website concepts.</h2>
<p class="demos-intro" data-i18n="demos_page.k5">Examples of what your business website could look like.</p>
<div class="demo-showcase">
"""
demo_cards = [
("restaurant-preview","CASA.","FRESH · LOCAL · SEASONAL","Good food.<br>Good moments.","EXPLORE MENU",6,7,"01 / FOOD & HOSPITALITY"),
("barber-preview","GENTLEMAN.","THE ART OF GROOMING","Look sharp.<br>Feel confident.","BOOK AN APPOINTMENT",8,9,"02 / PERSONAL CARE"),
("business-preview","ATELIER.","BUILT AROUND YOUR NEEDS","Ideas into<br>results.","DISCOVER MORE",10,11,"03 / PROFESSIONAL SERVICES"),
("cafe-preview","DAILY CUP.","YOUR DAILY RITUAL","Take a break.<br>Stay a while.","OUR MENU",12,13,"04 / CAFE & COFFEE")
]
for cls,brand,small,headline,button,name,desc,category in demo_cards:
    demos += f"""
<article class="showcase-card"><div class="showcase-preview {cls}">
<div class="mock-nav"><b>{brand}</b><span>MENU　 ABOUT　 CONTACT</span></div>
<div class="mock-content"><small>{small}</small><strong>{headline}</strong><i>{button}</i></div>
</div><div class="showcase-info"><span>{category}</span>
<h3 data-i18n="demos_page.k{name}"></h3><p data-i18n="demos_page.k{desc}"></p></div></article>
"""
demos += """
</div><p class="demo-disclaimer" data-i18n="demos_page.k14">These are visual design concepts, not live customer websites.</p>
</section>
<section class="contact section">
<h2 data-i18n="demos_page.k15">Have an idea in mind?</h2>
<p data-i18n="demos_page.k16">Let's create a website that fits your business.</p>
<a class="button primary" href="index.html#contact" data-i18n="demos_page.k17">Start a project</a>
</section>
"""
(ROOT / "demos.html").write_text(make_page("Demos", demos), encoding="utf-8")

# Ana sayfa bağlantılarını güncelle
p = ROOT / "index.html"
s = p.read_text(encoding="utf-8")
s = s.replace('href="#demos"', 'href="demos.html"')
s = s.replace('href="#services"', 'href="services.html"')
s = s.replace('href="#pricing"', 'href="pricing.html"')
p.write_text(s, encoding="utf-8")

print("ZenTR pages and 5-language translations updated.")
