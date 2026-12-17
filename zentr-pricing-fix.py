from pathlib import Path
from datetime import datetime
import json
import shutil
import re
import sys

ROOT = Path(".")
LANGS = ["sq", "en", "tr", "sr", "ru"]
FILES = [
    Path("index.html"),
    Path("pricing.html"),
    Path("services.html"),
    *[Path(f"locales/{lang}.json") for lang in LANGS],
]

# Her dilde aynı ticari koşullar korunur.
T = {
"en": {
    "home": [
        "✓ Custom design tailored to your business",
        "✓ Responsive design for all screens",
        "✓ Albanian and English (2 languages)",
        "✓ SEO, WhatsApp and contact integration",
        "✓ Google Maps integration",
        "✓ First-year domain, hosting, SSL and technical support"
    ],
    "booking": "Online booking system",
    "store": "Full online store",
    "storePrice": "Fixed price · €269",
    "homeNote": "First-year domain, hosting, SSL and technical support included. Renewals are paid separately from year two.",
    "seo": "Transparent fixed prices: business website €119, online store €269, booking add-on €19 and WhatsApp ordering add-on €9.",
    "service62": "First-year technical support covers technical issues with the delivered website and its installed features.",
    "service63": "After the first year, technical support is available for a one-time fee when needed. New features and major changes are quoted separately.",
    "standard": [
        "Custom website design",
        "Responsive layout for mobile, tablet and desktop",
        "Two languages: Albanian and English",
        "SEO, WhatsApp and contact integration",
        "Google Maps integration",
        "Domain, hosting, SSL and technical support for the first year"
    ],
    "standardFixed": "Fixed price · First year included",
    "storeLabel": "ONLINE STORE PACKAGE",
    "store": [
        "Product creation and editing",
        "Product categories and individual product pages",
        "Shopping cart and order management",
        "WhatsApp ordering integration included free",
        "Online card payment integration",
        "Stock tracking and management panel",
        "Domain, hosting, SSL and technical support for the first year"
    ],
    "storeFixed": "Fixed price · €269",
    "storeFee": "Payment provider account requirements, transaction fees and commissions are the customer's responsibility.",
    "supportLabel": "FIRST YEAR INCLUDED",
    "supportTitle": "Technical support for the first year.",
    "supportIntro": "The first year includes technical support for the delivered website. New features and major design changes are not included.",
    "support": [
        ["Technical bug fixes", "Help resolving technical errors related to the delivered website."],
        ["Website operation", "Help with website accessibility, availability and basic operation."],
        ["Basic security checks", "Basic checks related to the website's technical security."],
        ["Small technical adjustments", "Small technical corrections to the delivered website."]
    ],
    "supportAfter": "After the first year, technical support is available for a one-time fee as needed.",
    "faq": [
        ["Are the package prices fixed?",
         "Yes. The standard website is €119 and the online store is €269, both one-time fixed prices. Booking is a one-time €19 add-on and WhatsApp ordering is a one-time €9 add-on. Work outside the agreed scope is quoted separately."],
        ["What is included in the €119 website?",
         "Custom responsive design, Albanian and English, SEO, WhatsApp and contact integration, Google Maps, plus domain, hosting, SSL and technical support for the first year."],
        ["What is included in the €269 online store?",
         "Product management, categories, product pages, shopping cart, order management, free WhatsApp ordering, card payment integration, stock tracking and a management panel. First-year domain, hosting, SSL and technical support are included. Payment provider fees and commissions are paid by the customer."],
        ["How do payment and delivery work?",
         "30% is paid upfront and is non-refundable. The remaining 70% is paid on delivery. Work begins after the upfront payment and receipt of all required materials. Delivery is within a maximum of one week after the required materials have been received."]
    ],
    "k93": "From the second year, domain and hosting renewals are paid by the customer. Technical support after the first year is charged separately when needed.",
    "k94": "First-year support covers technical bug fixes, website accessibility and operation, basic security checks and small technical adjustments.",
    "k95": "Online payment provider account requirements, transaction fees and commissions are the customer's responsibility."
},
"tr": {
    "home": [
        "✓ İşletmenize özel tasarım",
        "✓ Tüm ekranlara duyarlı mobil tasarım",
        "✓ Arnavutça ve İngilizce (2 dil)",
        "✓ SEO, WhatsApp ve iletişim entegrasyonu",
        "✓ Google Haritalar entegrasyonu",
        "✓ İlk yıl domain, hosting, SSL ve teknik destek"
    ],
    "booking": "Online rezervasyon sistemi",
    "store": "Tam kapsamlı online mağaza",
    "storePrice": "Sabit fiyat · €269",
    "homeNote": "İlk yıl domain, hosting, SSL ve teknik destek dahildir. İkinci yıldan itibaren yenilemeler müşteri tarafından ödenir.",
    "seo": "Şeffaf sabit fiyatlar: standart web sitesi 119 €, online mağaza 269 €, rezervasyon eklentisi 19 € ve WhatsApp sipariş eklentisi 9 €.",
    "service62": "İlk yıl teknik destek, teslim edilen web sitesi ve kurulu özelliklerle ilgili teknik sorunların giderilmesini kapsar.",
    "service63": "İlk yıldan sonra teknik destek gerektiğinde tek seferlik ücretle sunulur. Yeni özellikler ve büyük tasarım değişiklikleri ayrıca fiyatlandırılır.",
    "standard": [
        "İşletmenize özel web sitesi tasarımı",
        "Telefon, tablet ve bilgisayarlara duyarlı tasarım",
        "İki dil: Arnavutça ve İngilizce",
        "SEO, WhatsApp ve iletişim entegrasyonu",
        "Google Haritalar entegrasyonu",
        "İlk yıl domain, hosting, SSL ve teknik destek"
    ],
    "standardFixed": "Sabit fiyat · İlk yıl dahil",
    "storeLabel": "ONLINE MAĞAZA PAKETİ",
    "store": [
        "Ürün ekleme ve düzenleme",
        "Ürün kategorileri ve ayrı ürün sayfaları",
        "Alışveriş sepeti ve sipariş yönetimi",
        "Ücretsiz WhatsApp sipariş entegrasyonu",
        "Online kartla ödeme entegrasyonu",
        "Stok takibi ve yönetim paneli",
        "İlk yıl domain, hosting, SSL ve teknik destek"
    ],
    "storeFixed": "Sabit fiyat · €269",
    "storeFee": "Ödeme sağlayıcısının hesap şartları, işlem ücretleri ve komisyonları müşteriye aittir.",
    "supportLabel": "İLK YIL DAHİL",
    "supportTitle": "İlk yıl boyunca teknik destek.",
    "supportIntro": "İlk yıl teslim edilen web sitesi için teknik destek dahildir. Yeni özellikler ve büyük tasarım değişiklikleri bu kapsama girmez.",
    "support": [
        ["Teknik hata düzeltmeleri", "Teslim edilen web sitesiyle ilgili teknik hataların giderilmesi."],
        ["Web sitesinin çalışması", "Web sitesine erişim, kullanılabilirlik ve temel çalışma sorunlarında yardım."],
        ["Temel güvenlik kontrolleri", "Web sitesinin teknik güvenliğiyle ilgili temel kontroller."],
        ["Küçük teknik düzenlemeler", "Teslim edilen web sitesinde küçük teknik düzeltmeler."]
    ],
    "supportAfter": "İlk yıldan sonra teknik destek ihtiyaç halinde tek seferlik ücretle sunulur.",
    "faq": [
        ["Paket fiyatları sabit mi?",
         "Evet. Standart web sitesi sabit 119 €, online mağaza sabit 269 € ve ikisi de tek seferlik ödemedir. Rezervasyon eklentisi tek seferlik 19 €, WhatsApp sipariş eklentisi tek seferlik 9 € tutarındadır. Kararlaştırılan kapsam dışındaki işler ayrıca fiyatlandırılır."],
        ["119 € web sitesi paketine neler dahil?",
         "Özel ve mobil uyumlu tasarım, Arnavutça ve İngilizce, SEO, WhatsApp ve iletişim entegrasyonu, Google Haritalar, ayrıca ilk yıl domain, hosting, SSL ve teknik destek dahildir."],
        ["269 € online mağaza paketinde neler var?",
         "Ürün yönetimi, kategoriler, ürün sayfaları, alışveriş sepeti, sipariş yönetimi, ücretsiz WhatsApp siparişi, kartla ödeme entegrasyonu, stok takibi ve yönetim paneli dahildir. İlk yıl domain, hosting, SSL ve teknik destek de dahildir. Ödeme sağlayıcısının ücret ve komisyonları müşteriye aittir."],
        ["Ödeme ve teslimat nasıl gerçekleşiyor?",
         "Başlangıçta %30 ödeme alınır ve bu ödeme iade edilmez. Kalan %70 teslimatta ödenir. Çalışma, başlangıç ödemesi ve gerekli tüm materyaller alındıktan sonra başlar. Gerekli materyaller teslim edildikten sonra en geç bir hafta içinde tamamlanır."]
    ],
    "k93": "İkinci yıldan itibaren domain ve hosting yenilemeleri müşteri tarafından ödenir. İlk yıldan sonraki teknik destek gerektiğinde ayrıca ücretlendirilir.",
    "k94": "İlk yıl desteği; teknik hata düzeltmeleri, web sitesine erişim ve çalışma sorunları, temel güvenlik kontrolleri ve küçük teknik düzenlemeleri kapsar.",
    "k95": "Online ödeme sağlayıcısının hesap şartları, işlem ücretleri ve komisyonları müşteriye aittir."
},
"sq": {
    "home": [
        "✓ Dizajn i personalizuar për biznesin tuaj",
        "✓ Dizajn i përshtatshëm për të gjitha ekranet",
        "✓ Dy gjuhë: shqip dhe anglisht",
        "✓ SEO, integrim me WhatsApp dhe kontakt",
        "✓ Integrim me Google Maps",
        "✓ Domain, hosting, SSL dhe mbështetje teknike për vitin e parë"
    ],
    "booking": "Sistem rezervimi online",
    "store": "Dyqan online i plotë",
    "storePrice": "Çmim fiks · €269",
    "homeNote": "Domain, hosting, SSL dhe mbështetja teknike për vitin e parë janë të përfshira. Nga viti i dytë, rinovimet paguhen nga klienti.",
    "seo": "Çmime fikse dhe transparente: website standard 119 €, dyqan online 269 €, rezervime online 19 € dhe porosi përmes WhatsApp 9 €.",
    "service62": "Mbështetja teknike për vitin e parë mbulon problemet teknike të website-it të dorëzuar dhe funksioneve të instaluara.",
    "service63": "Pas vitit të parë, mbështetja teknike ofrohet me pagesë njëherëshe sipas nevojës. Funksionet e reja dhe ndryshimet e mëdha të dizajnit tarifohen veçmas.",
    "standard": [
        "Dizajn i personalizuar i website-it",
        "Dizajn i përshtatshëm për telefon, tablet dhe kompjuter",
        "Dy gjuhë: shqip dhe anglisht",
        "SEO, integrim me WhatsApp dhe kontakt",
        "Integrim me Google Maps",
        "Domain, hosting, SSL dhe mbështetje teknike për vitin e parë"
    ],
    "standardFixed": "Çmim fiks · Viti i parë i përfshirë",
    "storeLabel": "PAKETA E DYQANIT ONLINE",
    "store": [
        "Shtimi dhe përditësimi i produkteve",
        "Kategoritë dhe faqet individuale të produkteve",
        "Shporta dhe menaxhimi i porosive",
        "Integrimi falas i porosive përmes WhatsApp",
        "Integrimi i pagesave online me kartë",
        "Ndjekja e stokut dhe paneli i menaxhimit",
        "Domain, hosting, SSL dhe mbështetje teknike për vitin e parë"
    ],
    "storeFixed": "Çmim fiks · €269",
    "storeFee": "Kërkesat e llogarisë, tarifat e transaksioneve dhe komisionet e ofruesit të pagesave paguhen nga klienti.",
    "supportLabel": "VITI I PARË I PËRFSHIRË",
    "supportTitle": "Mbështetje teknike gjatë vitit të parë.",
    "supportIntro": "Viti i parë përfshin mbështetje teknike për website-in e dorëzuar. Funksionet e reja dhe ndryshimet e mëdha të dizajnit nuk përfshihen.",
    "support": [
        ["Korrigjimi i gabimeve teknike", "Ndihmë për zgjidhjen e gabimeve teknike të website-it të dorëzuar."],
        ["Funksionimi i website-it", "Ndihmë për qasjen, disponueshmërinë dhe funksionimin bazë të website-it."],
        ["Kontrolle bazë të sigurisë", "Kontrolle bazë për sigurinë teknike të website-it."],
        ["Rregullime të vogla teknike", "Korrigjime të vogla teknike në website-in e dorëzuar."]
    ],
    "supportAfter": "Pas vitit të parë, mbështetja teknike ofrohet me pagesë njëherëshe sipas nevojës.",
    "faq": [
        ["A janë fikse çmimet e paketave?",
         "Po. Website standard kushton 119 € dhe dyqani online 269 €, të dyja me pagesë fikse njëherëshe. Rezervimet kushtojnë 19 € dhe porositë përmes WhatsApp 9 €, gjithashtu pagesa njëherëshe. Punët jashtë fushës së dakorduar tarifohen veçmas."],
        ["Çfarë përfshihet në website-in prej 119 €?",
         "Dizajn i personalizuar dhe responsive, shqip dhe anglisht, SEO, integrim me WhatsApp dhe kontakt, Google Maps, si dhe domain, hosting, SSL dhe mbështetje teknike për vitin e parë."],
        ["Çfarë përfshihet në dyqanin online prej 269 €?",
         "Menaxhimi i produkteve, kategoritë, faqet e produkteve, shporta, menaxhimi i porosive, porositë falas përmes WhatsApp, integrimi i pagesave me kartë, ndjekja e stokut dhe paneli i menaxhimit. Përfshihen gjithashtu domain, hosting, SSL dhe mbështetja teknike për vitin e parë. Tarifat dhe komisionet e ofruesit të pagesave paguhen nga klienti."],
        ["Si funksionojnë pagesa dhe dorëzimi?",
         "30% paguhen paraprakisht dhe nuk kthehen. 70% e mbetur paguhet në dorëzim. Puna fillon pasi të merret pagesa fillestare dhe të gjitha materialet e nevojshme. Projekti përfundon brenda maksimumi një jave pasi të jenë dorëzuar materialet."]
    ],
    "k93": "Nga viti i dytë, rinovimi i domain-it dhe hosting-ut paguhet nga klienti. Mbështetja teknike pas vitit të parë tarifohet veçmas sipas nevojës.",
    "k94": "Mbështetja për vitin e parë përfshin korrigjimin e gabimeve teknike, qasjen dhe funksionimin e website-it, kontrollet bazë të sigurisë dhe rregullimet e vogla teknike.",
    "k95": "Kërkesat e llogarisë, tarifat e transaksioneve dhe komisionet e ofruesit të pagesave online paguhen nga klienti."
},
"sr": {
    "home": [
        "✓ Dizajn prilagođen vašem poslovanju",
        "✓ Prilagođeno telefonima, tabletima i računarima",
        "✓ Dva jezika: albanski i engleski",
        "✓ SEO, WhatsApp i kontakt integracija",
        "✓ Google Maps integracija",
        "✓ Domen, hosting, SSL i tehnička podrška tokom prve godine"
    ],
    "booking": "Sistem online rezervacija",
    "store": "Kompletna online prodavnica",
    "storePrice": "Fiksna cena · €269",
    "homeNote": "Domen, hosting, SSL i tehnička podrška za prvu godinu su uključeni. Od druge godine korisnik plaća obnovu.",
    "seo": "Transparentne fiksne cene: standardni sajt 119 €, online prodavnica 269 €, rezervacije 19 € i WhatsApp poručivanje 9 €.",
    "service62": "Tehnička podrška tokom prve godine pokriva tehničke probleme isporučenog sajta i instaliranih funkcija.",
    "service63": "Nakon prve godine tehnička podrška se naplaćuje jednokratno po potrebi. Nove funkcije i veće izmene dizajna posebno se obračunavaju.",
    "standard": [
        "Dizajn sajta prilagođen vašem poslovanju",
        "Prilagođeno telefonima, tabletima i računarima",
        "Dva jezika: albanski i engleski",
        "SEO, WhatsApp i kontakt integracija",
        "Google Maps integracija",
        "Domen, hosting, SSL i tehnička podrška tokom prve godine"
    ],
    "standardFixed": "Fiksna cena · Prva godina uključena",
    "storeLabel": "PAKET ONLINE PRODAVNICE",
    "store": [
        "Dodavanje i uređivanje proizvoda",
        "Kategorije i pojedinačne stranice proizvoda",
        "Korpa i upravljanje porudžbinama",
        "Besplatna WhatsApp integracija za poručivanje",
        "Integracija online plaćanja karticama",
        "Praćenje zaliha i kontrolni panel",
        "Domen, hosting, SSL i tehnička podrška tokom prve godine"
    ],
    "storeFixed": "Fiksna cena · €269",
    "storeFee": "Zahteve naloga, naknade za transakcije i provizije pružaoca platnih usluga plaća kupac.",
    "supportLabel": "PRVA GODINA UKLJUČENA",
    "supportTitle": "Tehnička podrška tokom prve godine.",
    "supportIntro": "Prva godina uključuje tehničku podršku za isporučeni sajt. Nove funkcije i veće izmene dizajna nisu uključene.",
    "support": [
        ["Ispravke tehničkih grešaka", "Pomoć u rešavanju tehničkih grešaka na isporučenom sajtu."],
        ["Rad sajta", "Pomoć u vezi sa pristupom, dostupnošću i osnovnim radom sajta."],
        ["Osnovne bezbednosne provere", "Osnovne provere tehničke bezbednosti sajta."],
        ["Manje tehničke izmene", "Manje tehničke ispravke na isporučenom sajtu."]
    ],
    "supportAfter": "Nakon prve godine tehnička podrška se naplaćuje jednokratno po potrebi.",
    "faq": [
        ["Da li su cene paketa fiksne?",
         "Da. Standardni sajt košta 119 €, a online prodavnica 269 €, uz jednokratno plaćanje. Dodatak za rezervacije iznosi 19 €, a WhatsApp poručivanje 9 €, takođe jednokratno. Radovi van dogovorenog obima posebno se naplaćuju."],
        ["Šta je uključeno u sajt od 119 €?",
         "Prilagođen responsive dizajn, albanski i engleski jezik, SEO, WhatsApp i kontakt integracija, Google Maps, kao i domen, hosting, SSL i tehnička podrška tokom prve godine."],
        ["Šta je uključeno u online prodavnicu od 269 €?",
         "Upravljanje proizvodima, kategorije, stranice proizvoda, korpa, upravljanje porudžbinama, besplatno WhatsApp poručivanje, integracija kartičnog plaćanja, praćenje zaliha i kontrolni panel. Uključeni su domen, hosting, SSL i tehnička podrška tokom prve godine. Naknade i provizije pružaoca plaćanja plaća kupac."],
        ["Kako funkcionišu plaćanje i rok isporuke?",
         "30% se plaća unapred i taj iznos se ne vraća. Preostalih 70% plaća se po isporuci. Rad počinje nakon uplate avansa i prijema svih potrebnih materijala. Projekat se završava najkasnije u roku od jedne nedelje nakon prijema materijala."]
    ],
    "k93": "Od druge godine korisnik plaća obnovu domena i hostinga. Tehnička podrška nakon prve godine naplaćuje se posebno po potrebi.",
    "k94": "Podrška tokom prve godine obuhvata tehničke ispravke, pristup i rad sajta, osnovne bezbednosne provere i manje tehničke izmene.",
    "k95": "Zahteve naloga, naknade za transakcije i provizije pružaoca online plaćanja plaća kupac."
},
"ru": {
    "home": [
        "✓ Индивидуальный дизайн для вашего бизнеса",
        "✓ Адаптация для телефонов, планшетов и компьютеров",
        "✓ Два языка: албанский и английский",
        "✓ SEO, интеграция WhatsApp и контактов",
        "✓ Интеграция Google Maps",
        "✓ Домен, хостинг, SSL и техподдержка в первый год"
    ],
    "booking": "Система онлайн-бронирования",
    "store": "Полноценный интернет-магазин",
    "storePrice": "Фиксированная цена · €269",
    "homeNote": "Домен, хостинг, SSL и техническая поддержка включены на первый год. Начиная со второго года продление оплачивает клиент.",
    "seo": "Прозрачные фиксированные цены: стандартный сайт — 119 €, интернет-магазин — 269 €, бронирование — 19 €, заказы через WhatsApp — 9 €.",
    "service62": "Техническая поддержка в первый год охватывает технические проблемы готового сайта и установленных функций.",
    "service63": "После первого года техническая поддержка оплачивается отдельно разовым платежом по мере необходимости. Новые функции и крупные изменения дизайна рассчитываются отдельно.",
    "standard": [
        "Индивидуальный дизайн сайта для бизнеса",
        "Адаптация для телефонов, планшетов и компьютеров",
        "Два языка: албанский и английский",
        "SEO, интеграция WhatsApp и контактов",
        "Интеграция Google Maps",
        "Домен, хостинг, SSL и техническая поддержка на первый год"
    ],
    "standardFixed": "Фиксированная цена · Первый год включён",
    "storeLabel": "ПАКЕТ ИНТЕРНЕТ-МАГАЗИНА",
    "store": [
        "Добавление и редактирование товаров",
        "Категории и отдельные страницы товаров",
        "Корзина и управление заказами",
        "Бесплатная интеграция заказов через WhatsApp",
        "Интеграция оплаты банковскими картами",
        "Учёт остатков и панель управления",
        "Домен, хостинг, SSL и техническая поддержка на первый год"
    ],
    "storeFixed": "Фиксированная цена · €269",
    "storeFee": "Требования к аккаунту платёжного провайдера, комиссии за транзакции и сборы оплачивает клиент.",
    "supportLabel": "ВКЛЮЧЕНО НА ПЕРВЫЙ ГОД",
    "supportTitle": "Техническая поддержка в течение первого года.",
    "supportIntro": "В первый год входит техническая поддержка готового сайта. Новые функции и крупные изменения дизайна не включены.",
    "support": [
        ["Исправление технических ошибок", "Помощь в устранении технических ошибок готового сайта."],
        ["Работа сайта", "Помощь с доступностью, доступом и базовой работой сайта."],
        ["Базовые проверки безопасности", "Базовые проверки технической безопасности сайта."],
        ["Небольшие технические изменения", "Небольшие технические исправления готового сайта."]
    ],
    "supportAfter": "После первого года техническая поддержка оплачивается отдельно разовым платежом по мере необходимости.",
    "faq": [
        ["Цены пакетов фиксированные?",
         "Да. Стандартный сайт стоит 119 €, интернет-магазин — 269 €. Это фиксированные разовые платежи. Бронирование стоит 19 €, интеграция заказов через WhatsApp — 9 €, также разово. Работы вне согласованного объёма оплачиваются отдельно."],
        ["Что входит в сайт за 119 €?",
         "Индивидуальный адаптивный дизайн, албанский и английский языки, SEO, интеграция WhatsApp и контактов, Google Maps, а также домен, хостинг, SSL и техническая поддержка на первый год."],
        ["Что входит в интернет-магазин за 269 €?",
         "Управление товарами, категории, страницы товаров, корзина, управление заказами, бесплатные заказы через WhatsApp, интеграция оплаты картами, учёт остатков и панель управления. Домен, хостинг, SSL и техническая поддержка на первый год также включены. Комиссии и сборы платёжного провайдера оплачивает клиент."],
        ["Как происходит оплата и доставка проекта?",
         "30% оплачивается авансом; эта сумма не возвращается. Оставшиеся 70% оплачиваются при сдаче проекта. Работа начинается после аванса и получения всех необходимых материалов. Проект завершается не позднее одной недели после получения материалов."]
    ],
    "k93": "Начиная со второго года клиент оплачивает продление домена и хостинга. Техническая поддержка после первого года оплачивается отдельно по мере необходимости.",
    "k94": "Поддержка первого года включает исправление технических ошибок, доступность и работу сайта, базовые проверки безопасности и небольшие технические изменения.",
    "k95": "Требования к аккаунту платёжного провайдера, комиссии за транзакции и сборы оплачивает клиент."
}
}

def replace_once(source, old, new, label):
    count = source.count(old)
    if count != 1:
        raise RuntimeError(f"{label}: beklenen 1 eşleşme, bulunan: {count}")
    return source.replace(old, new, 1)

def replace_region(source, start, end, replacement, label):
    if source.count(start) != 1:
        raise RuntimeError(f"{label}: başlangıç işareti tekil değil.")
    a = source.index(start)
    b = source.find(end, a + len(start))
    if b < 0:
        raise RuntimeError(f"{label}: bitiş işareti bulunamadı.")
    return source[:a] + replacement + source[b + len(end):]

# Tüm hedef dosyaları önce doğrula.
for file in FILES:
    if not file.is_file():
        raise SystemExit(f"EKSİK DOSYA: {file}")

# JSON'ları belleğe al ve gerekli anahtarları doğrula.
locale_data = {}
for lang in LANGS:
    p = Path(f"locales/{lang}.json")
    try:
        locale_data[lang] = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        raise SystemExit(f"JSON okunamadı: {p}: {e}")

    for key in ("pricing", "pricing_page", "services_page", "seo"):
        if key not in locale_data[lang]:
            raise SystemExit(f"{p}: eksik bölüm: {key}")

# HTML değişikliklerini önce bellekte hazırla.
index = Path("index.html").read_text(encoding="utf-8")
pricing = Path("pricing.html").read_text(encoding="utf-8")
services = Path("services.html").read_text(encoding="utf-8")

# Ana sayfa: eski rezervasyon fiyatı yalnızca bir kez bulunmalı.
index = replace_once(index, "<b>+€29</b>", "<b>+€19</b>", "Ana sayfa rezervasyon fiyatı")

# Standart paket listesi.
standard_start = '<ul>\n    <li data-i18n="pricing_page.k10">'
standard_end = "\n   </ul>"
standard_html = """<ul>
    <li data-i18n="pricing_page.revised.standard1"></li>
    <li data-i18n="pricing_page.revised.standard2"></li>
    <li data-i18n="pricing_page.revised.standard3"></li>
    <li data-i18n="pricing_page.revised.standard4"></li>
    <li data-i18n="pricing_page.revised.standard5"></li>
    <li data-i18n="pricing_page.revised.standard6"></li>
   </ul>"""
pricing = replace_region(pricing, standard_start, standard_end, standard_html, "Standart paket listesi")

# Standart paket alt fiyat açıklaması.
pricing = replace_once(
    pricing,
    '<small data-i18n="pricing_page.k78">Fixed price · First year included</small>',
    '<small data-i18n="pricing_page.revised.standardFixed"></small>',
    "Standart paket fiyat açıklaması"
)

# Online mağaza kartı listesi.
store_marker = '<span class="pricing-number">04 / E-COMMERCE</span>'
if pricing.count(store_marker) != 1:
    raise RuntimeError("Online mağaza kartı bulunamadı veya birden fazla.")
store_pos = pricing.index(store_marker)
store_article = pricing.rfind('<article class="pricing-card">', 0, store_pos)
store_list_start = pricing.index("   <ul>", store_article)
store_list_end = pricing.index("   </ul>", store_list_start) + len("   </ul>")

store_html = """   <ul>
    <li data-i18n="pricing_page.revised.store1"></li>
    <li data-i18n="pricing_page.revised.store2"></li>
    <li data-i18n="pricing_page.revised.store3"></li>
    <li data-i18n="pricing_page.revised.store4"></li>
    <li data-i18n="pricing_page.revised.store5"></li>
    <li data-i18n="pricing_page.revised.store6"></li>
    <li data-i18n="pricing_page.revised.store7"></li>
   </ul>
   <p class="pricing-card-note" data-i18n="pricing_page.revised.storeFee"></p>"""
pricing = pricing[:store_list_start] + store_html + pricing[store_list_end:]

# Mağaza kartının sabit fiyat etiketi.
pricing = replace_once(
    pricing,
    '<span>Fixed price · €269</span>',
    '<span data-i18n="pricing_page.revised.storeFixed"></span>',
    "Online mağaza sabit fiyat etiketi"
)
pricing = replace_once(
    pricing,
    '<span class="pricing-label" data-i18n="pricing_page.k91">ADVANCED SOLUTION</span>',
    '<span class="pricing-label" data-i18n="pricing_page.revised.storeLabel"></span>',
    "Online mağaza kartı etiketi"
)

# Eski, süresiz destek izlenimi veren destek panelini değiştir.
support_start = '<div class="pricing-support-panel">'
support_end = "\n\n</section>"
support_html = """<div class="pricing-support-panel">
  <div class="pricing-support-heading">
    <span class="pricing-label" data-i18n="pricing_page.revised.supportLabel"></span>
    <h3 data-i18n="pricing_page.revised.supportTitle"></h3>
    <p data-i18n="pricing_page.revised.supportIntro"></p>
  </div>
  <div class="pricing-support-grid">
    <article><span>01</span><h4 data-i18n="pricing_page.revised.support1Title"></h4><p data-i18n="pricing_page.revised.support1Desc"></p></article>
    <article><span>02</span><h4 data-i18n="pricing_page.revised.support2Title"></h4><p data-i18n="pricing_page.revised.support2Desc"></p></article>
    <article><span>03</span><h4 data-i18n="pricing_page.revised.support3Title"></h4><p data-i18n="pricing_page.revised.support3Desc"></p></article>
    <article><span>04</span><h4 data-i18n="pricing_page.revised.support4Title"></h4><p data-i18n="pricing_page.revised.support4Desc"></p></article>
  </div>
  <p class="pricing-support-renewal" data-i18n="pricing_page.k93"></p>
  <p class="pricing-support-renewal" data-i18n="pricing_page.revised.supportAfter"></p>
</div>"""
pricing = replace_region(pricing, support_start, support_end, support_html, "Teknik destek paneli")

# Eski included-section, aynı çeviri anahtarlarını başka anlamlarda kullandığı
# ve tekrar içerik oluşturduğu için kaldırılır.
pricing = replace_region(
    pricing,
    '<section class="pricing-section included-section">',
    "</section>",
    "",
    "Tekrarlanan included-section"
)

# Fiyatlandırma SSS bölümünü kararlaştırılan şartlarla yenile.
faq_start = '<section class="pricing-section">\n <div class="pricing-faq">'
faq_html = """<section class="pricing-section">
 <div class="pricing-faq">
  <div>
   <div class="eyebrow" data-i18n="pricing_page.k59">GOOD TO KNOW</div>
   <h2 data-i18n-html="pricing_page.k60">Clear answers.<br>Before we begin.</h2>
  </div>
  <div class="faq-list">
   <article class="faq-item">
    <h3 data-i18n="pricing_page.k61"></h3>
    <p data-i18n="pricing_page.k62"></p>
   </article>
   <article class="faq-item">
    <h3 data-i18n="pricing_page.k63"></h3>
    <p data-i18n="pricing_page.k64"></p>
   </article>
   <article class="faq-item">
    <h3 data-i18n="pricing_page.k65"></h3>
    <p data-i18n="pricing_page.k66"></p>
   </article>
   <article class="faq-item">
    <h3 data-i18n="pricing_page.k67"></h3>
    <p data-i18n="pricing_page.k68"></p>
   </article>
  </div>
 </div>
</section>"""
pricing = replace_region(pricing, faq_start, "</section>", faq_html, "Fiyatlandırma SSS")

# Ana sayfadaki açıklama ve etiketler.
index = replace_once(
    index,
    '<small data-i18n="pricing.note">Additional services and renewal costs are quoted separately.</small>',
    '<small data-i18n="pricing.note"></small>',
    "Ana sayfa fiyat notu"
)

# Hizmetler sayfasındaki eski sürekli destek iddiası, çeviri anahtarları üzerinden düzeltilir.
if 'data-i18n="services_page.k62"' not in services or 'data-i18n="services_page.k63"' not in services:
    raise RuntimeError("services.html içinde beklenen teknik destek çeviri alanları bulunamadı.")

# Yeni çevirileri JSON dosyalarına uygula.
for lang in LANGS:
    data = locale_data[lang]
    t = T[lang]

    # Ana sayfa fiyat kartı.
    for i, value in enumerate(t["home"], 1):
        data["pricing"][f"feature{i}"] = value
    data["pricing"]["booking"] = t["booking"]
    data["pricing"]["store"] = t["store"]
    data["pricing"]["storePrice"] = t["storePrice"]
    data["pricing"]["note"] = t["homeNote"]

    # Arama motoru açıklaması.
    data["seo"]["pricing"][1] = t["seo"]

    # Hizmetler sayfası: yalnızca ilk yıl desteği.
    data["services_page"]["k62"] = t["service62"]
    data["services_page"]["k63"] = t["service63"]

    pp = data["pricing_page"]
    pp["k61"], pp["k62"] = t["faq"][0]
    pp["k63"], pp["k64"] = t["faq"][1]
    pp["k65"], pp["k66"] = t["faq"][2]
    pp["k67"], pp["k68"] = t["faq"][3]
    pp["k93"] = t["k93"]
    pp["k94"] = t["k94"]
    pp["k95"] = t["k95"]

    revised = {
        "standard1": t["standard"][0],
        "standard2": t["standard"][1],
        "standard3": t["standard"][2],
        "standard4": t["standard"][3],
        "standard5": t["standard"][4],
        "standard6": t["standard"][5],
        "standardFixed": t["standardFixed"],
        "storeLabel": t["storeLabel"],
        "store1": t["store"][0],
        "store2": t["store"][1],
        "store3": t["store"][2],
        "store4": t["store"][3],
        "store5": t["store"][4],
        "store6": t["store"][5],
        "store7": t["store"][6],
        "storeFixed": t["storeFixed"],
        "storeFee": t["storeFee"],
        "supportLabel": t["supportLabel"],
        "supportTitle": t["supportTitle"],
        "supportIntro": t["supportIntro"],
        "support1Title": t["support"][0][0],
        "support1Desc": t["support"][0][1],
        "support2Title": t["support"][1][0],
        "support2Desc": t["support"][1][1],
        "support3Title": t["support"][2][0],
        "support3Desc": t["support"][2][1],
        "support4Title": t["support"][3][0],
        "support4Desc": t["support"][3][1],
        "supportAfter": t["supportAfter"]
    }
    pp["revised"] = revised

# JSON değişikliklerini bellekte doğrula.
for lang in LANGS:
    data = locale_data[lang]
    assert data["pricing"]["feature3"]
    assert data["pricing_page"]["revised"]["storeFee"]
    assert len(data["seo"]["pricing"]) >= 2

# Yedek al.
backup_dir = Path("backup") / ("pricing-fix-" + datetime.now().strftime("%Y%m%d-%H%M%S"))
backup_dir.mkdir(parents=True, exist_ok=False)
for file in FILES:
    destination = backup_dir / file
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(file, destination)

# Dosyaları yaz.
Path("index.html").write_text(index, encoding="utf-8")
Path("pricing.html").write_text(pricing, encoding="utf-8")

for lang in LANGS:
    p = Path(f"locales/{lang}.json")
    p.write_text(
        json.dumps(locale_data[lang], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )

print("DÜZELTME TAMAMLANDI")
print("Yedek:", backup_dir)
print("Güncellenen dosyalar:")
for f in FILES:
    print(" -", f)

