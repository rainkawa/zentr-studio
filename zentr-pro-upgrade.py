#!/usr/bin/env python3
# ZenTR Studio - Professional upgrade
# Python standard library only.

import os
import re
import json
import shutil
import subprocess
from pathlib import Path
from datetime import datetime

ROOT = Path.cwd()

TARGETS = [
    "index.html",
    "services.html",
    "pricing.html",
    "demos.html",
    "assets/js/app.js",
    "assets/css/style.css",
    "locales/sq.json",
    "locales/en.json",
    "locales/tr.json",
    "locales/sr.json",
    "locales/ru.json",
]

missing = [p for p in TARGETS if not (ROOT / p).is_file()]
if missing:
    raise SystemExit("Eksik dosyalar bulundu:\n" + "\n".join(missing))

if not (ROOT / ".git").exists():
    raise SystemExit("Git deposu bulunamadı. Yanlış klasörde olabilirsin.")

# Stop rather than overwrite uncommitted work.
status = subprocess.run(
    ["git", "status", "--porcelain"],
    cwd=ROOT,
    capture_output=True,
    text=True
)
if status.returncode != 0:
    raise SystemExit("Git durumu okunamadı. İşlem durduruldu.")

# Ignore only this upgrade script; preserve detection of all other changes.
dirty_lines = [
    line for line in status.stdout.splitlines()
    if line[3:].strip() != "zentr-pro-upgrade.py"
]

if dirty_lines:
    print("\\n".join(dirty_lines))
    raise SystemExit(
        "Projede başka kaydedilmemiş Git değişiklikleri var. "
        "Güvenlik için işlem durduruldu."
    )

# Validate all locale files before touching anything.
locales = {}
for lang in ("sq", "en", "tr", "sr", "ru"):
    path = ROOT / f"locales/{lang}.json"
    try:
        locales[lang] = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"{path} JSON hatası: {exc}")

# Timestamped full backup of every file this script will change.
stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup = ROOT / "backup" / f"zentr-upgrade-{stamp}"
backup.mkdir(parents=True, exist_ok=False)

for relative in TARGETS:
    destination = backup / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / relative, destination)

print(f"[OK] Yedek oluşturuldu: {backup.relative_to(ROOT)}")


# ---------------------------------------------------------
# TRANSLATIONS
# ---------------------------------------------------------

translations = {
"en": {
    "seo": {
        "index": ["ZenTR Studio | Professional Websites for Businesses", "Professional websites for businesses in Kosovo. Modern design, mobile-friendly layouts and clear pricing."],
        "services": ["Web Design Services | ZenTR Studio", "Website design, booking requests, WhatsApp ordering, online stores and ongoing technical support."],
        "pricing": ["Website Design Prices & Packages | ZenTR Studio", "Transparent website prices: business websites from €119, booking add-on €29, WhatsApp ordering €9 and online stores from €269."],
        "demos": ["Website Design Examples | ZenTR Studio", "Explore website design concepts for restaurants, barbershops, cafés and local businesses."]
    },
    "pricing_page": {
        "k7": "Business Website",
        "k8": "A professional presentation website that builds trust, explains your services and makes it easy for customers to contact your business.",
        "k9": "BUSINESS FOUNDATION",
        "k10": "Custom business-focused website design",
        "k11": "Responsive layout for mobile, tablet and desktop",
        "k12": "Domain name and hosting included for the first year",
        "k13": "Business details, services, gallery and contact information",
        "k14": "Free ongoing technical support and website maintenance",
        "k15": "Online Booking System",
        "k16": "Let customers send appointment or reservation requests directly from your website.",
        "k17": "Online appointment request form",
        "k18": "Customer contact and appointment details",
        "k19": "WhatsApp Order Redirect",
        "k20": "Display products or menu items and send the customer's prepared order to your WhatsApp chat.",
        "k21": "Product or menu presentation",
        "k22": "Prepared order message sent to WhatsApp",
        "k23": "Online Store",
        "k24": "A dedicated online shop for businesses that want customers to browse products and place orders through a store experience.",
        "k25": "Online product catalogue",
        "k26": "Individual product pages",
        "k27": "Shopping and order flow",
        "k28": "Store setup tailored to the agreed project scope",
        "k29": "Choose this plan",
        "k30": "Add to website",
        "k31": "Discuss your project",
        "k32": "The exact project scope, included features and any third-party costs are confirmed before work begins.",
        "k37": "More than the initial launch.",
        "k38": "We stay available to help keep the website and the features we install working properly.",
        "k39": "Free website revisions",
        "k40": "Text, image, contact-detail and existing-page adjustments are included after launch.",
        "k41": "Free technical support",
        "k42": "Help with website errors, display issues, broken links and technical problems related to the delivered website.",
        "k43": "Domain and hosting assistance",
        "k44": "Help with domain settings, hosting configuration, server availability and website publishing.",
        "k45": "Feature support",
        "k46": "Troubleshooting for the installed booking, WhatsApp ordering and online store features.",
        "k61": "Are these one-time prices?",
        "k62": "Yes. The listed website setup prices are one-time project fees. The first year of domain and hosting is included. From the second year onward, domain and hosting renewal charges are paid separately by the customer.",
        "k63": "What does the WhatsApp ordering add-on do?",
        "k64": "It displays products or menu items and redirects the prepared order to your WhatsApp chat. It is not a separate payment gateway or an automated online checkout system.",
        "k65": "Is the online store price fixed?",
        "k66": "€269 is the starting setup price. The final quote depends on the product catalogue, store structure and agreed functionality.",
        "k67": "Are revisions and technical support free?",
        "k68": "Yes. Revisions to the delivered website, technical troubleshooting and support for the installed features are free. Domain and hosting renewal fees and external provider charges are not included after the first year.",
        "k78": "Professional business presentation · One-time setup",
        "k79": "Added to the €119 business website package",
        "k80": "Starting setup price · Final scope confirmed in advance",
        "k81": "A professional digital identity for your business, built to present your services and earn customer confidence.",
        "k82": "Suitable for salons, barbershops, clinics, studios and service businesses.",
        "k83": "Suitable for restaurants, cafés and businesses that accept orders through WhatsApp.",
        "k84": "For businesses that need a dedicated product catalogue and online shopping experience.",
        "k85": "Appointment date, time and customer details",
        "k86": "Appointment request delivered to your chosen contact channel",
        "k87": "Customer's selected products and order details",
        "k88": "WhatsApp redirection with a prepared order message",
        "k90": "FREE REVISIONS",
        "k91": "FREE TECHNICAL SUPPORT",
        "k92": "FIRST YEAR DOMAIN & HOSTING INCLUDED",
        "k93": "From the second year, domain and hosting renewals are paid separately.",
        "k94": "Support covers the delivered website, its hosting/domain setup and the features installed by ZenTR.",
        "k95": "New third-party subscriptions, paid provider services and external transaction fees are not included."
    }
},
"tr": {
    "seo": {
        "index": ["ZenTR Studio | İşletmeler İçin Profesyonel Web Siteleri", "Kosova'daki işletmeler için modern, mobil uyumlu ve profesyonel web sitesi tasarımı."],
        "services": ["Web Tasarım Hizmetleri | ZenTR Studio", "Kurumsal web sitesi, online randevu, WhatsApp sipariş yönlendirmesi, online mağaza ve teknik destek."],
        "pricing": ["Web Sitesi Fiyatları ve Paketler | ZenTR Studio", "Şeffaf web sitesi fiyatları: Standart site 119 €, online rezervasyon +29 €, WhatsApp sipariş yönlendirmesi +9 €, online mağaza 269 €'dan başlayan fiyatlarla."],
        "demos": ["Web Sitesi Tasarım Örnekleri | ZenTR Studio", "Restoran, berber, kafe ve yerel işletmeler için web sitesi tasarım örneklerini keşfedin."]
    },
    "pricing_page": {
        "k7": "Standart Kurumsal Web Sitesi",
        "k8": "İşletmenizi profesyonel biçimde tanıtan, güven oluşturan, hizmetlerinizi açıklayan ve müşterilerin sizinle kolayca iletişim kurmasını sağlayan tanıtım sitesi.",
        "k9": "KURUMSAL BAŞLANGIÇ PAKETİ",
        "k10": "İşletmenize özel web sitesi tasarımı",
        "k11": "Telefon, tablet ve bilgisayarlara uyumlu tasarım",
        "k12": "İlk yıl domain ve hosting dahil",
        "k13": "İşletme bilgileri, hizmetler, galeri ve iletişim alanları",
        "k14": "Ücretsiz sürekli teknik destek ve site bakımı",
        "k15": "Online Rezervasyon Sistemi",
        "k16": "Müşterileriniz siteniz üzerinden doğrudan randevu veya rezervasyon talebi gönderebilir.",
        "k17": "Online randevu / rezervasyon talep formu",
        "k18": "Müşteri iletişim ve randevu bilgileri",
        "k19": "WhatsApp Sipariş Yönlendirmesi",
        "k20": "Ürün veya menüleri sergileyin; müşterinin hazırlanan siparişini WhatsApp sohbetinize yönlendirin.",
        "k21": "Ürün veya menü sunumu",
        "k22": "Hazırlanan sipariş mesajının WhatsApp'a aktarılması",
        "k23": "Online Mağaza",
        "k24": "Ürünlerini ayrı bir online mağaza deneyimiyle sergilemek ve sipariş almak isteyen işletmelere özel mağaza kurulumu.",
        "k25": "Online ürün kataloğu",
        "k26": "Ürünlere özel sayfalar",
        "k27": "Alışveriş ve sipariş akışı",
        "k28": "Kararlaştırılan proje kapsamına göre mağaza kurulumu",
        "k29": "Paketi seç",
        "k30": "Siteye ekle",
        "k31": "Projenizi görüşelim",
        "k32": "Proje kapsamı, dahil olan özellikler ve üçüncü taraf hizmet maliyetleri işe başlamadan önce netleştirilir.",
        "k37": "Sadece yayına almakla kalmıyoruz.",
        "k38": "Web sitenizin ve kurduğumuz özelliklerin düzgün çalışmaya devam etmesi için destek sağlıyoruz.",
        "k39": "Ücretsiz site revizyonları",
        "k40": "Yayın sonrasında metin, görsel, iletişim bilgileri ve mevcut sayfalardaki düzenlemeler ücretsizdir.",
        "k41": "Ücretsiz teknik destek",
        "k42": "Web sitesi hataları, görüntüleme sorunları, bozuk bağlantılar ve teslim edilen siteyle ilgili teknik problemlerde yardım.",
        "k43": "Domain ve hosting desteği",
        "k44": "Alan adı ayarları, hosting yapılandırması, sunucu erişimi ve sitenin yayına alınması konusunda yardım.",
        "k45": "Kurulu sistemler için destek",
        "k46": "Kurulan rezervasyon, WhatsApp sipariş ve online mağaza özellikleriyle ilgili sorunların giderilmesi.",
        "k61": "Bunlar tek seferlik fiyatlar mı?",
        "k62": "Evet. Listelenen site kurulum ücretleri tek seferlik proje ücretidir. İlk yıl domain ve hosting dahildir. İkinci yıldan itibaren domain ve hosting yenileme ücretleri müşteri tarafından ayrıca ödenir.",
        "k63": "WhatsApp sipariş eklentisi nasıl çalışır?",
        "k64": "Ürünleri veya menüyü gösterir ve hazırlanan siparişi WhatsApp sohbetinize yönlendirir. Ayrı bir ödeme altyapısı veya otomatik online ödeme sistemi değildir.",
        "k65": "Online mağaza fiyatı sabit mi?",
        "k66": "269 € başlangıç kurulum fiyatıdır. Nihai ücret ürün kataloğuna, mağaza yapısına ve kararlaştırılan özelliklere göre belirlenir.",
        "k67": "Revizyonlar ve teknik destek ücretsiz mi?",
        "k68": "Evet. Teslim edilen sitenin revizyonları, teknik sorunların giderilmesi ve kurulan özelliklerle ilgili destek ücretsizdir. İlk yıldan sonraki domain/hosting yenilemeleri ve harici sağlayıcı ücretleri buna dahil değildir.",
        "k78": "Profesyonel işletme tanıtımı · Tek seferlik kurulum",
        "k79": "119 € standart web sitesi paketine eklenir",
        "k80": "Başlangıç kurulum fiyatı · Kapsam önceden netleştirilir",
        "k81": "İşletmenizin hizmetlerini tanıtan ve müşterilerde güven oluşturan profesyonel bir dijital kimlik.",
        "k82": "Kuaför, berber, klinik, stüdyo ve hizmet işletmeleri için uygundur.",
        "k83": "WhatsApp üzerinden sipariş alan restoran, kafe ve işletmeler için uygundur.",
        "k84": "Ürün kataloğu ve online alışveriş deneyimine ihtiyaç duyan işletmeler için.",
        "k85": "Randevu tarihi, saati ve müşteri bilgileri",
        "k86": "Rezervasyon talebinin belirlenen iletişim kanalına iletilmesi",
        "k87": "Müşterinin seçtiği ürünler ve sipariş ayrıntıları",
        "k88": "Hazırlanmış sipariş mesajıyla WhatsApp'a yönlendirme",
        "k90": "ÜCRETSİZ REVİZYON",
        "k91": "ÜCRETSİZ TEKNİK DESTEK",
        "k92": "İLK YIL DOMAIN VE HOSTING DAHİL",
        "k93": "İkinci yıldan itibaren domain ve hosting yenilemeleri ayrıca ödenir.",
        "k94": "Destek; teslim edilen siteyi, domain/hosting kurulumunu ve ZenTR tarafından kurulan özellikleri kapsar.",
        "k95": "Yeni üçüncü taraf abonelikleri, ücretli sağlayıcı hizmetleri ve harici işlem komisyonları dahil değildir."
    }
},
"sq": {
    "seo": {
        "index": ["ZenTR Studio | Website Profesionale për Biznese", "Website moderne dhe profesionale për bizneset në Kosovë."],
        "services": ["Shërbimet e Web Dizajnit | ZenTR Studio", "Website biznesi, rezervime online, porosi përmes WhatsApp, dyqane online dhe mbështetje teknike."],
        "pricing": ["Çmimet dhe Paketat | ZenTR Studio", "Çmime transparente: website standard 119 €, rezervime online +29 €, porosi WhatsApp +9 €, dyqan online nga 269 €."],
        "demos": ["Shembuj të Web Dizajnit | ZenTR Studio", "Shikoni konceptet e website-ve për restorante, berberë, kafene dhe biznese lokale."]
    },
    "pricing_page": {
        "k7": "Website për Biznes",
        "k8": "Një website profesional prezantues që ndërton besim, shpjegon shërbimet tuaja dhe e bën kontaktin me biznesin tuaj më të lehtë.",
        "k9": "PAKETA BAZË PËR BIZNES",
        "k10": "Dizajn i personalizuar për biznesin tuaj",
        "k11": "Dizajn për telefona, tableta dhe kompjuterë",
        "k12": "Domain dhe hosting për vitin e parë",
        "k13": "Informacion biznesi, shërbime, galeri dhe kontakte",
        "k14": "Mbështetje teknike dhe mirëmbajtje falas",
        "k15": "Sistem Rezervimi Online",
        "k16": "Klientët mund të dërgojnë kërkesa për termine ose rezervime përmes website-it tuaj.",
        "k17": "Formular për kërkesa rezervimi",
        "k18": "Të dhënat e kontaktit dhe rezervimit",
        "k19": "Porosi përmes WhatsApp",
        "k20": "Shfaqni produktet ose menunë dhe dërgoni porosinë e përgatitur në WhatsApp.",
        "k21": "Prezantim i produkteve ose menusë",
        "k22": "Mesazh i përgatitur i porosisë në WhatsApp",
        "k23": "Dyqan Online",
        "k24": "Dyqan online për bizneset që duan të prezantojnë produkte dhe të pranojnë porosi përmes një përvoje të dedikuar blerjeje.",
        "k25": "Katalog produktesh online",
        "k26": "Faqe individuale të produkteve",
        "k27": "Proces blerjeje dhe porosie",
        "k28": "Konfigurim sipas projektit të dakorduar",
        "k29": "Zgjidh këtë paketë",
        "k30": "Shto në website",
        "k31": "Diskuto projektin",
        "k32": "Përmbajtja e projektit dhe çdo kosto e palëve të treta konfirmohen para fillimit.",
        "k37": "Mbështetje edhe pas publikimit.",
        "k38": "Ndihmojmë që website-i dhe funksionet e instaluara të vazhdojnë të punojnë siç duhet.",
        "k39": "Ndryshime falas në website",
        "k40": "Përditësimet e tekstit, imazheve, kontakteve dhe faqeve ekzistuese janë falas.",
        "k41": "Mbështetje teknike falas",
        "k42": "Ndihmë për gabime, probleme shfaqjeje dhe lidhje të prishura në website.",
        "k43": "Ndihmë për domain dhe hosting",
        "k44": "Ndihmë për konfigurimin e domain-it, hosting-ut dhe serverit.",
        "k45": "Mbështetje për funksionet",
        "k46": "Zgjidhje problemesh për rezervimet, porositë WhatsApp dhe dyqanin online.",
        "k61": "A janë këto çmime njëherëshe?",
        "k62": "Po. Çmimet e listuara janë pagesa njëherëshe për projektin. Domain dhe hosting për vitin e parë janë të përfshira. Nga viti i dytë, rinovimi paguhet veçmas nga klienti.",
        "k63": "Si funksionon porosia përmes WhatsApp?",
        "k64": "Shfaq produktet ose menunë dhe e ridrejton porosinë e përgatitur në WhatsApp. Nuk është sistem i veçantë pagese online.",
        "k65": "A është çmimi i dyqanit online fiks?",
        "k66": "269 € është çmimi fillestar. Çmimi final varet nga katalogu, struktura dhe funksionet e dakorduara.",
        "k67": "A janë falas ndryshimet dhe mbështetja?",
        "k68": "Po. Ndryshimet në website-in e dorëzuar, zgjidhja e problemeve teknike dhe mbështetja për funksionet e instaluara janë falas. Rinovimi i domain-it dhe hosting-ut pas vitit të parë paguhet veçmas.",
        "k78": "Prezantim profesional · Pagesë njëherëshe",
        "k79": "Shtohet te paketa bazë prej 119 €",
        "k80": "Çmim fillestar · Përmbajtja konfirmohet paraprakisht",
        "k81": "Identitet profesional online për të prezantuar shërbimet dhe biznesin tuaj.",
        "k82": "I përshtatshëm për sallone, berberë, klinika dhe shërbime.",
        "k83": "Për restorante dhe kafene që marrin porosi përmes WhatsApp.",
        "k84": "Për biznese që kanë nevojë për katalog dhe blerje online.",
        "k85": "Data, ora dhe të dhënat e klientit",
        "k86": "Kërkesa dërgohet në kanalin e kontaktit të zgjedhur",
        "k87": "Produktet e zgjedhura dhe detajet e porosisë",
        "k88": "Ridrejtim në WhatsApp me mesazh të përgatitur",
        "k90": "NDRYSHIME FALAS",
        "k91": "MBËSHTETJE TEKNIKE FALAS",
        "k92": "DOMAIN DHE HOSTING PËR VITIN E PARË",
        "k93": "Nga viti i dytë, rinovimi i domain-it dhe hosting-ut paguhet veçmas.",
        "k94": "Mbështetja përfshin website-in, konfigurimin e domain/hosting dhe funksionet e instaluara nga ZenTR.",
        "k95": "Abonimet e reja të palëve të treta dhe tarifat e shërbimeve të jashtme nuk përfshihen."
    }
},
"sr": {
    "seo": {
        "index": ["ZenTR Studio | Profesionalni Sajtovi za Biznise", "Moderni i profesionalni sajtovi za preduzeća na Kosovu."],
        "services": ["Usluge Izrade Sajtova | ZenTR Studio", "Poslovni sajtovi, online rezervacije, WhatsApp porudžbine, internet prodavnice i tehnička podrška."],
        "pricing": ["Cene i Paketi za Izradu Sajtova | ZenTR Studio", "Transparentne cene: standardni sajt 119 €, online rezervacije +29 €, WhatsApp porudžbine +9 €, internet prodavnica od 269 €."],
        "demos": ["Primeri Dizajna Sajtova | ZenTR Studio", "Pogledajte primere sajtova za restorane, berbernice, kafiće i lokalne firme."]
    },
    "pricing_page": {
        "k7": "Poslovni Sajt",
        "k8": "Profesionalni prezentacioni sajt koji gradi poverenje, predstavlja vaše usluge i olakšava kontakt sa vašim poslovanjem.",
        "k9": "OSNOVA ZA POSLOVANJE",
        "k10": "Dizajn prilagođen vašem poslovanju",
        "k11": "Prilagođeno telefonima, tabletima i računarima",
        "k12": "Domen i hosting uključeni za prvu godinu",
        "k13": "Podaci o firmi, usluge, galerija i kontakt",
        "k14": "Besplatna stalna tehnička podrška i održavanje",
        "k15": "Sistem Online Rezervacija",
        "k16": "Klijenti mogu slati zahteve za termine i rezervacije direktno preko sajta.",
        "k17": "Online formular za rezervacije",
        "k18": "Kontakt podaci i detalji termina",
        "k19": "WhatsApp Poručivanje",
        "k20": "Prikažite proizvode ili meni i preusmerite pripremljenu porudžbinu u WhatsApp razgovor.",
        "k21": "Prikaz proizvoda ili menija",
        "k22": "Pripremljena poruka porudžbine za WhatsApp",
        "k23": "Online Prodavnica",
        "k24": "Posebna online prodavnica za firme koje žele da predstave proizvode i primaju porudžbine online.",
        "k25": "Online katalog proizvoda",
        "k26": "Pojedinačne stranice proizvoda",
        "k27": "Proces kupovine i poručivanja",
        "k28": "Podešavanje prema dogovorenom obimu projekta",
        "k29": "Izaberite paket",
        "k30": "Dodaj na sajt",
        "k31": "Razgovarajmo o projektu",
        "k32": "Obim projekta i svi troškovi spoljnih usluga potvrđuju se pre početka rada.",
        "k37": "Podrška i nakon pokretanja.",
        "k38": "Pomažemo da sajt i instalirane funkcije nastave pravilno da rade.",
        "k39": "Besplatne izmene sajta",
        "k40": "Izmene teksta, slika, kontakata i postojećih stranica su besplatne.",
        "k41": "Besplatna tehnička podrška",
        "k42": "Pomoć u vezi sa greškama sajta, prikazom, linkovima i tehničkim problemima.",
        "k43": "Podrška za domen i hosting",
        "k44": "Pomoć oko podešavanja domena, hostinga i servera.",
        "k45": "Podrška za instalirane funkcije",
        "k46": "Otklanjanje problema sa rezervacijama, WhatsApp porudžbinama i online prodavnicom.",
        "k61": "Da li su ovo jednokratne cene?",
        "k62": "Da. Navedene cene su jednokratne naknade za izradu projekta. Domen i hosting za prvu godinu su uključeni. Od druge godine korisnik posebno plaća obnovu domena i hostinga.",
        "k63": "Kako funkcioniše WhatsApp poručivanje?",
        "k64": "Prikazuje proizvode ili meni i preusmerava pripremljenu porudžbinu u WhatsApp. Ne uključuje poseban sistem online plaćanja.",
        "k65": "Da li je cena online prodavnice fiksna?",
        "k66": "269 € je početna cena. Konačna cena zavisi od kataloga, strukture prodavnice i dogovorenih funkcija.",
        "k67": "Da li su izmene i podrška besplatne?",
        "k68": "Da. Izmene isporučenog sajta, tehnička pomoć i podrška za instalirane funkcije su besplatni. Obnova domena i hostinga nakon prve godine plaća se posebno.",
        "k78": "Profesionalna prezentacija · Jednokratna izrada",
        "k79": "Dodaje se na paket sajta od 119 €",
        "k80": "Početna cena · Obim se unapred dogovara",
        "k81": "Profesionalni digitalni identitet koji predstavlja vaše usluge i gradi poverenje klijenata.",
        "k82": "Pogodno za salone, berbernice, klinike i uslužne delatnosti.",
        "k83": "Za restorane i kafiće koji primaju porudžbine preko WhatsApp-a.",
        "k84": "Za firme kojima su potrebni katalog proizvoda i online kupovina.",
        "k85": "Datum, vreme i podaci o klijentu",
        "k86": "Zahtev se šalje izabranim kanalom kontakta",
        "k87": "Izabrani proizvodi i detalji porudžbine",
        "k88": "Preusmeravanje u WhatsApp sa pripremljenom porukom",
        "k90": "BESPLATNE IZMENE",
        "k91": "BESPLATNA TEHNIČKA PODRŠKA",
        "k92": "DOMEN I HOSTING UKLJUČENI PRVE GODINE",
        "k93": "Od druge godine obnova domena i hostinga plaća se posebno.",
        "k94": "Podrška obuhvata isporučeni sajt, podešavanje domena/hostinga i funkcije koje je instalirao ZenTR.",
        "k95": "Nove pretplate trećih strana i naknade spoljnih provajdera nisu uključene."
    }
},
"ru": {
    "seo": {
        "index": ["ZenTR Studio | Профессиональные Сайты для Бизнеса", "Современные профессиональные сайты для компаний в Косово."],
        "services": ["Услуги Веб-Дизайна | ZenTR Studio", "Сайты для бизнеса, онлайн-бронирование, заказы через WhatsApp, интернет-магазины и техническая поддержка."],
        "pricing": ["Цены и Пакеты на Создание Сайтов | ZenTR Studio", "Прозрачные цены: стандартный сайт 119 €, бронирование +29 €, заказы WhatsApp +9 €, интернет-магазин от 269 €."],
        "demos": ["Примеры Дизайна Сайтов | ZenTR Studio", "Примеры сайтов для ресторанов, барбершопов, кафе и местных компаний."]
    },
    "pricing_page": {
        "k7": "Сайт для бизнеса",
        "k8": "Профессиональный презентационный сайт, который укрепляет доверие, рассказывает об услугах и помогает клиентам связаться с вашей компанией.",
        "k9": "ОСНОВА ДЛЯ БИЗНЕСА",
        "k10": "Индивидуальный дизайн для вашей компании",
        "k11": "Адаптация для телефонов, планшетов и компьютеров",
        "k12": "Домен и хостинг включены на первый год",
        "k13": "Информация о компании, услуги, галерея и контакты",
        "k14": "Бесплатная постоянная техническая поддержка",
        "k15": "Система Онлайн-Бронирования",
        "k16": "Клиенты могут отправлять запросы на запись или бронирование прямо через сайт.",
        "k17": "Форма онлайн-запроса на бронирование",
        "k18": "Контактные данные и детали записи",
        "k19": "Заказы через WhatsApp",
        "k20": "Показывайте товары или меню и отправляйте подготовленный заказ в ваш WhatsApp.",
        "k21": "Представление товаров или меню",
        "k22": "Подготовленное сообщение заказа для WhatsApp",
        "k23": "Интернет-магазин",
        "k24": "Отдельный интернет-магазин для компаний, которым нужно представлять товары и принимать заказы онлайн.",
        "k25": "Каталог товаров онлайн",
        "k26": "Отдельные страницы товаров",
        "k27": "Процесс покупки и оформления заказа",
        "k28": "Настройка магазина в рамках согласованного проекта",
        "k29": "Выбрать пакет",
        "k30": "Добавить на сайт",
        "k31": "Обсудить проект",
        "k32": "Объём проекта и расходы на сторонние услуги согласуются до начала работы.",
        "k37": "Поддержка после запуска.",
        "k38": "Помогаем поддерживать корректную работу сайта и установленных функций.",
        "k39": "Бесплатные изменения сайта",
        "k40": "Изменения текста, изображений, контактов и существующих страниц бесплатны.",
        "k41": "Бесплатная техническая поддержка",
        "k42": "Помощь с ошибками сайта, отображением, ссылками и техническими проблемами.",
        "k43": "Помощь с доменом и хостингом",
        "k44": "Помощь с настройкой домена, хостинга и сервера.",
        "k45": "Поддержка установленных функций",
        "k46": "Устранение проблем с бронированием, заказами WhatsApp и интернет-магазином.",
        "k61": "Это разовые цены?",
        "k62": "Да. Указанные цены являются разовой оплатой за проект. Домен и хостинг включены на первый год. Начиная со второго года клиент отдельно оплачивает продление домена и хостинга.",
        "k63": "Как работает заказ через WhatsApp?",
        "k64": "Система показывает товары или меню и перенаправляет подготовленный заказ в WhatsApp. Отдельная система онлайн-оплаты не входит.",
        "k65": "Цена интернет-магазина фиксированная?",
        "k66": "269 € — начальная стоимость. Итоговая цена зависит от каталога, структуры магазина и согласованных функций.",
        "k67": "Изменения и поддержка бесплатны?",
        "k68": "Да. Изменения готового сайта, техническая помощь и поддержка установленных функций бесплатны. Продление домена и хостинга после первого года оплачивается отдельно.",
        "k78": "Профессиональная презентация · Разовая оплата",
        "k79": "Добавляется к пакету сайта за 119 €",
        "k80": "Начальная стоимость · Объём согласуется заранее",
        "k81": "Профессиональный цифровой образ компании, представляющий услуги и укрепляющий доверие клиентов.",
        "k82": "Подходит салонам, барбершопам, клиникам и сфере услуг.",
        "k83": "Для ресторанов и кафе, принимающих заказы через WhatsApp.",
        "k84": "Для компаний, которым нужен каталог товаров и онлайн-покупки.",
        "k85": "Дата, время и контактные данные клиента",
        "k86": "Запрос отправляется выбранным каналом связи",
        "k87": "Выбранные товары и детали заказа",
        "k88": "Переход в WhatsApp с подготовленным сообщением",
        "k90": "БЕСПЛАТНЫЕ ИЗМЕНЕНИЯ",
        "k91": "БЕСПЛАТНАЯ ТЕХНИЧЕСКАЯ ПОДДЕРЖКА",
        "k92": "ДОМЕН И ХОСТИНГ ВКЛЮЧЕНЫ НА ПЕРВЫЙ ГОД",
        "k93": "Со второго года продление домена и хостинга оплачивается отдельно.",
        "k94": "Поддержка включает готовый сайт, настройки домена/хостинга и функции, установленные ZenTR.",
        "k95": "Новые сторонние подписки и платежи внешним поставщикам не включены."
    }
}
}

for lang, data in translations.items():
    locales[lang].setdefault("seo", {}).update(data["seo"])
    locales[lang].setdefault("pricing_page", {}).update(data["pricing_page"])

    # Homepage pricing card language.
    p = locales[lang].setdefault("pricing", {})
    if lang == "en":
        p.update({
            "label": "BUSINESS WEBSITE",
            "description": "A professional presentation website for your business.",
            "feature1": "✓ Custom business website design",
            "feature2": "✓ Mobile-friendly on every screen",
            "feature3": "✓ Contact and WhatsApp integration",
            "feature4": "✓ Google Maps integration",
            "feature5": "✓ Domain and hosting included for year one",
            "feature6": "✓ Free revisions and ongoing technical support",
            "note": "Domain and hosting renewals are paid separately from year two."
        })
    elif lang == "tr":
        p.update({
            "label": "STANDART KURUMSAL WEB SİTESİ",
            "description": "İşletmenizi profesyonel biçimde tanıtan kurumsal web sitesi.",
            "feature1": "✓ İşletmenize özel web tasarımı",
            "feature2": "✓ Tüm ekranlara mobil uyum",
            "feature3": "✓ İletişim ve WhatsApp bağlantısı",
            "feature4": "✓ Google Haritalar entegrasyonu",
            "feature5": "✓ İlk yıl domain ve hosting dahil",
            "feature6": "✓ Ücretsiz revizyon ve sürekli teknik destek",
            "note": "İkinci yıldan itibaren domain ve hosting yenilemeleri ayrıca ödenir.",
            "booking": "Online rezervasyon sistemi",
            "orders": "WhatsApp sipariş yönlendirmesi",
            "store": "Doğrudan online mağaza kurulumu",
            "storePrice": "Başlangıç fiyatı €269"
        })
    elif lang == "sq":
        p.update({
            "label": "WEBSITE STANDARD PËR BIZNES",
            "description": "Website prezantues profesional për biznesin tuaj.",
            "feature1": "✓ Dizajn i personalizuar",
            "feature2": "✓ I përshtatshëm për telefona dhe kompjuterë",
            "feature3": "✓ Kontakt dhe WhatsApp",
            "feature4": "✓ Integrim me Google Maps",
            "feature5": "✓ Domain dhe hosting për vitin e parë",
            "feature6": "✓ Ndryshime dhe mbështetje teknike falas",
            "note": "Nga viti i dytë, rinovimi i domain-it dhe hosting-ut paguhet veçmas.",
            "booking": "Sistem rezervimi online",
            "orders": "Porosi përmes WhatsApp",
            "store": "Konfigurim i dyqanit online",
            "storePrice": "Çmimi fillon nga €269"
        })
    elif lang == "sr":
        p.update({
            "label": "STANDARDNI POSLOVNI SAJT",
            "description": "Profesionalni prezentacioni sajt za vaše poslovanje.",
            "feature1": "✓ Dizajn prilagođen vašem poslovanju",
            "feature2": "✓ Prilagođen svim ekranima",
            "feature3": "✓ Kontakt i WhatsApp integracija",
            "feature4": "✓ Google Maps integracija",
            "feature5": "✓ Domen i hosting za prvu godinu",
            "feature6": "✓ Besplatne izmene i tehnička podrška",
            "note": "Od druge godine obnova domena i hostinga plaća se posebno.",
            "booking": "Sistem online rezervacija",
            "orders": "WhatsApp poručivanje",
            "store": "Izrada online prodavnice",
            "storePrice": "Početna cena €269"
        })
    elif lang == "ru":
        p.update({
            "label": "СТАНДАРТНЫЙ САЙТ ДЛЯ БИЗНЕСА",
            "description": "Профессиональный презентационный сайт вашей компании.",
            "feature1": "✓ Индивидуальный дизайн",
            "feature2": "✓ Адаптация для всех экранов",
            "feature3": "✓ Контакты и WhatsApp",
            "feature4": "✓ Интеграция Google Maps",
            "feature5": "✓ Домен и хостинг на первый год",
            "feature6": "✓ Бесплатные изменения и техподдержка",
            "note": "Со второго года продление домена и хостинга оплачивается отдельно.",
            "booking": "Система онлайн-бронирования",
            "orders": "Заказы через WhatsApp",
            "store": "Создание интернет-магазина",
            "storePrice": "Начальная цена €269"
        })

    # Service-page support language.
    service = locales[lang].setdefault("services_page", {})
    if lang == "en":
        service["k62"] = "Free ongoing technical support for the delivered website, domain and hosting setup, server issues and installed booking or store features."
    elif lang == "tr":
        service["k62"] = "Teslim edilen web sitesi, domain ve hosting kurulumu, sunucu sorunları, rezervasyon ve mağaza özellikleri için ücretsiz sürekli teknik destek."
    elif lang == "sq":
        service["k62"] = "Mbështetje teknike falas për website-in, domain-in, hosting-un, serverin dhe funksionet e instaluara."
    elif lang == "sr":
        service["k62"] = "Besplatna tehnička podrška za sajt, domen, hosting, server i instalirane funkcije."
    elif lang == "ru":
        service["k62"] = "Бесплатная техническая поддержка сайта, домена, хостинга, сервера и установленных функций."

# Save validated locale files.
for lang, data in locales.items():
    path = ROOT / f"locales/{lang}.json"
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )

print("[OK] 5 языковых файла обновлены.")


# ---------------------------------------------------------
# PRICING PAGE HTML
# ---------------------------------------------------------

pricing_path = ROOT / "pricing.html"
pricing = pricing_path.read_text(encoding="utf-8")

replacements = {
    '<span class="pricing-label">OPTIONAL ADD-ON</span>':
        '<span class="pricing-label" data-i18n="pricing_page.k90">OPTIONAL ADD-ON</span>',
    '<span class="pricing-label">ADVANCED SOLUTION</span>':
        '<span class="pricing-label" data-i18n="pricing_page.k91">ADVANCED SOLUTION</span>',
    '<strong>+€39</strong>':
        '<strong>+€29</strong>',
    '<strong>+€60</strong>':
        '<strong>+€9</strong>',
    '<span>one-time add-on</span>':
        '<span data-i18n="pricing_page.k77">one-time add-on</span>',
    '<small>Added to your business website package</small>':
        '<small data-i18n="pricing_page.k79">Added to your business website package</small>',
    '<span>starting from</span>':
        '<span data-i18n="pricing_page.k80">starting from</span>',
}

for old, new in replacements.items():
    if old not in pricing:
        raise SystemExit("pricing.html beklenen alan bulunamadı: " + old)
    pricing = pricing.replace(old, new, 1)

# Fix the two add-on labels individually.
booking_marker = '<span class="pricing-number">02 / BOOKINGS</span>'
orders_marker = '<span class="pricing-number">03 / ORDERS</span>'
if booking_marker not in pricing or orders_marker not in pricing:
    raise SystemExit("Pricing kartları beklenen yapıda değil.")

# Add precise WhatsApp scope note below the order card features.
orders_note = '<p class="pricing-card-note" data-i18n="pricing_page.k83">'
if orders_note not in pricing:
    raise SystemExit("WhatsApp kartı bulunamadı.")

support_section = """
<div class="pricing-support-panel">
  <div class="pricing-support-heading">
    <span class="pricing-label" data-i18n="pricing_page.k90">FREE REVISIONS</span>
    <h3 data-i18n="pricing_page.k37">More than the initial launch.</h3>
    <p data-i18n="pricing_page.k38">We stay available to help keep your website working properly.</p>
  </div>
  <div class="pricing-support-grid">
    <article><span>01</span><h4 data-i18n="pricing_page.k39">Free website revisions</h4><p data-i18n="pricing_page.k40">Text, image and page adjustments are included.</p></article>
    <article><span>02</span><h4 data-i18n="pricing_page.k41">Free technical support</h4><p data-i18n="pricing_page.k42">Help with website errors and technical problems.</p></article>
    <article><span>03</span><h4 data-i18n="pricing_page.k43">Domain and hosting assistance</h4><p data-i18n="pricing_page.k44">Help with domain, hosting and server configuration.</p></article>
    <article><span>04</span><h4 data-i18n="pricing_page.k45">Feature support</h4><p data-i18n="pricing_page.k46">Support for installed booking, WhatsApp and store features.</p></article>
  </div>
  <p class="pricing-support-renewal" data-i18n="pricing_page.k93">Domain and hosting renewals are paid separately from year two.</p>
  <p class="pricing-support-renewal" data-i18n="pricing_page.k95">External provider fees are not included.</p>
</div>
"""

footnote = '<p class="pricing-footnote" data-i18n="pricing_page.k32">'
start = pricing.find(footnote)
if start == -1:
    raise SystemExit("Pricing footnote bulunamadı.")
end = pricing.find("</p>", start) + 4
pricing = pricing[:end] + "\n" + support_section + pricing[end:]

# The FAQ now explains the actual WhatsApp redirect model and support.
pricing_path.write_text(pricing, encoding="utf-8")


# ---------------------------------------------------------
# HOMEPAGE PRICE DISPLAY
# ---------------------------------------------------------

index_path = ROOT / "index.html"
index_html = index_path.read_text(encoding="utf-8")

if '<b>+€39</b>' not in index_html or '<b>+€60</b>' not in index_html:
    raise SystemExit("Ana sayfadaki eski ek hizmet fiyatları bulunamadı.")

index_html = index_html.replace('<b>+€39</b>', '<b>+€29</b>', 1)
index_html = index_html.replace('<b>+€60</b>', '<b>+€9</b>', 1)
index_path.write_text(index_html, encoding="utf-8")


# ---------------------------------------------------------
# MOBILE NAVIGATION - ALL FOUR PAGES
# ---------------------------------------------------------

for filename in ("index.html", "services.html", "pricing.html", "demos.html"):
    path = ROOT / filename
    html = path.read_text(encoding="utf-8")

    if 'class="menu-toggle"' not in html:
        logo_pattern = r'(<a class="logo" href="[^"]*">ZenTR<span>\.</span></a>)'
        match = re.search(logo_pattern, html)
        if not match:
            raise SystemExit(f"{filename}: logo bulunamadı.")

        toggle = """
  <button class="menu-toggle" type="button"
    aria-label="Open navigation"
    aria-controls="site-navigation"
    aria-expanded="false">
    <span></span><span></span><span></span>
  </button>
"""
        html = html[:match.end()] + toggle + html[match.end():]

    nav_pattern = r'<nav>(.*?)</nav>'
    match = re.search(nav_pattern, html, flags=re.S)
    if not match:
        raise SystemExit(f"{filename}: navigation bulunamadı.")

    old_nav = match.group(0)
    new_nav = old_nav.replace(
        "<nav>",
        '<nav class="primary-nav" id="site-navigation" aria-label="Main navigation">',
        1
    )
    html = html.replace(old_nav, new_nav, 1)

    path.write_text(html, encoding="utf-8")

print("[OK] Mobil navigasyon dört sayfaya eklendi.")


# ---------------------------------------------------------
# SEO HEAD METADATA
# ---------------------------------------------------------

page_seo = {
    "index.html": ("index", "ZenTR Studio | Professional Websites for Businesses",
                   "Professional websites for businesses in Kosovo."),
    "services.html": ("services", "Services | ZenTR Studio",
                      "Website design, booking requests, WhatsApp ordering, online stores and technical support."),
    "pricing.html": ("pricing", "Pricing & Packages | ZenTR Studio",
                     "Transparent website design pricing and digital solutions."),
    "demos.html": ("demos", "Demos | ZenTR Studio",
                   "Explore website design concepts by ZenTR Studio.")
}

for filename, (key, title, description) in page_seo.items():
    path = ROOT / filename
    html = path.read_text(encoding="utf-8")

    html = re.sub(
        r"<title[^>]*>.*?</title>",
        f'<title data-seo-title>{title}</title>',
        html,
        count=1,
        flags=re.S
    )

    description_tag = f'<meta name="description" content="{description}">'
    if re.search(r'<meta\s+name=["\']description["\']', html, re.I):
        html = re.sub(
            r'<meta\s+name=["\']description["\'][^>]*>',
            description_tag,
            html,
            count=1,
            flags=re.I
        )
    else:
        html = html.replace("</head>", description_tag + "\n</head>", 1)

    extra_head = """
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ZenTR Studio">
<meta property="og:title" content="ZenTR Studio | Professional Websites">
<meta property="og:description" content="Professional websites and digital solutions for businesses in Kosovo.">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="ZenTR Studio | Professional Websites">
<meta name="twitter:description" content="Professional websites and digital solutions for businesses in Kosovo.">
<link rel="icon" type="image/svg+xml" href="assets/images/favicon.svg">
"""
    if 'property="og:type"' not in html:
        html = html.replace("</head>", extra_head + "\n</head>", 1)

    path.write_text(html, encoding="utf-8")

# Favicon asset.
favicon_dir = ROOT / "assets/images"
favicon_dir.mkdir(parents=True, exist_ok=True)
(ROOT / "assets/images/favicon.svg").write_text(
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="14" fill="#101114"/>
<path d="M15 18h34v8H25v5h19c4 0 7 3 7 7v6c0 4-3 7-7 7H15v-8h26v-5H22c-4 0-7-3-7-7v-6c0-4 3-7 7-7z" fill="#f5f5f2"/>
<circle cx="49" cy="15" r="5" fill="#a4f06b"/>
</svg>
""",
    encoding="utf-8"
)

# Organization structured data: no fake localhost URL or invented address.
schema = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "name": "ZenTR Studio",
    "description": "Website design and digital services for businesses in Kosovo.",
    "areaServed": {
        "@type": "Country",
        "name": "Kosovo"
    },
    "contactPoint": {
        "@type": "ContactPoint",
        "telephone": "+38349317381",
        "contactType": "customer support",
        "availableLanguage": ["Albanian", "English", "Turkish", "Serbian", "Russian"]
    }
}

schema_script = (
    '<script type="application/ld+json">\n' +
    json.dumps(schema, ensure_ascii=False, indent=2) +
    '\n</script>\n'
)

for filename in page_seo:
    path = ROOT / filename
    html = path.read_text(encoding="utf-8")
    if 'application/ld+json' not in html:
        html = html.replace("</head>", schema_script + "</head>", 1)
    path.write_text(html, encoding="utf-8")


# ---------------------------------------------------------
# SECURE LANGUAGE / NAVIGATION JAVASCRIPT
# ---------------------------------------------------------

app_js = r'''(() => {
  "use strict";

  document.addEventListener("DOMContentLoaded", () => {
    const supportedLanguages = ["sq", "en", "tr", "sr", "ru"];
    const defaultLanguage = "sq";

    const flags = {
      sq: "🇦🇱",
      en: "🇬🇧",
      tr: "🇹🇷",
      sr: "🇷🇸",
      ru: "🇷🇺"
    };

    const languageButton = document.getElementById("language-button");
    const languageOptions = document.getElementById("language-options");
    const menuToggle = document.querySelector(".menu-toggle");
    const navigation = document.getElementById("site-navigation");

    let activeLanguage = defaultLanguage;
    let languageRequest = 0;

    // Storage can be blocked by browser privacy settings or sandbox policies.
    function readStoredLanguage() {
      try {
        const value = window.localStorage.getItem("nova-language");
        return supportedLanguages.includes(value) ? value : defaultLanguage;
      } catch (error) {
        console.warn("Language storage is unavailable.", error);
        return defaultLanguage;
      }
    }

    function saveStoredLanguage(language) {
      try {
        window.localStorage.setItem("nova-language", language);
      } catch (error) {
        console.warn("Language preference could not be saved.", error);
      }
    }

    function getTranslation(object, path) {
      if (!object || typeof path !== "string") return undefined;

      return path.split(".").reduce((current, key) => {
        if (
          current &&
          Object.prototype.hasOwnProperty.call(current, key)
        ) {
          return current[key];
        }
        return undefined;
      }, object);
    }

    // Only simple formatting tags are allowed in translated HTML.
    // All attributes are discarded; no event handlers, styles or URLs survive.
    function safeTranslatedFragment(source) {
      const template = document.createElement("template");
      template.innerHTML = String(source);
      const output = document.createDocumentFragment();
      const allowedTags = new Set(["BR", "SPAN", "STRONG", "EM"]);

      function copySafeNode(node, parent) {
        if (node.nodeType === Node.TEXT_NODE) {
          parent.appendChild(document.createTextNode(node.nodeValue || ""));
          return;
        }

        if (node.nodeType !== Node.ELEMENT_NODE) return;

        const tag = node.tagName.toUpperCase();

        if (!allowedTags.has(tag)) {
          Array.from(node.childNodes).forEach(child => {
            copySafeNode(child, parent);
          });
          return;
        }

        const clean = document.createElement(tag.toLowerCase());
        if (tag !== "BR") {
          Array.from(node.childNodes).forEach(child => {
            copySafeNode(child, clean);
          });
        }
        parent.appendChild(clean);
      }

      Array.from(template.content.childNodes).forEach(node => {
        copySafeNode(node, output);
      });

      return output;
    }

    function updateMeta(name, content, attribute = "name") {
      if (!content) return;
      let element = document.head.querySelector(
        `meta[${attribute}="${name}"]`
      );

      if (!element) {
        element = document.createElement("meta");
        element.setAttribute(attribute, name);
        document.head.appendChild(element);
      }

      element.setAttribute("content", content);
    }

    function updateSEO(translations) {
      const file = window.location.pathname.split("/").pop() || "index.html";
      const page = file.replace(".html", "");
      const data = getTranslation(translations, `seo.${page}`);

      if (!Array.isArray(data) || data.length < 2) return;

      const [title, description] = data;
      document.title = title;

      updateMeta("description", description);
      updateMeta("og:title", title, "property");
      updateMeta("og:description", description, "property");
      updateMeta("twitter:title", title);
      updateMeta("twitter:description", description);
    }

    function applyTranslations(translations, language) {
      document.documentElement.lang = language;
      document.documentElement.setAttribute("dir", "ltr");

      document.querySelectorAll("[data-i18n]").forEach(element => {
        const value = getTranslation(translations, element.dataset.i18n);
        if (typeof value === "string") {
          element.textContent = value;
        }
      });

      document.querySelectorAll("[data-i18n-html]").forEach(element => {
        const value = getTranslation(
          translations,
          element.dataset.i18nHtml
        );

        if (typeof value === "string") {
          element.replaceChildren(safeTranslatedFragment(value));
        }
      });

      if (languageButton) {
        languageButton.textContent = flags[language];
        languageButton.setAttribute(
          "aria-label",
          language === "tr" ? "Dil seç" :
          language === "sq" ? "Zgjidh gjuhën" :
          language === "sr" ? "Izaberite jezik" :
          language === "ru" ? "Выбрать язык" :
          "Choose language"
        );
      }

      if (languageOptions) {
        languageOptions.querySelectorAll("[data-lang]").forEach(button => {
          const selected = button.dataset.lang === language;
          button.classList.toggle("active", selected);
          button.setAttribute("aria-pressed", String(selected));
        });
      }

      updateSEO(translations);
      activeLanguage = language;
    }

    async function loadLanguage(language) {
      const selected = supportedLanguages.includes(language)
        ? language
        : defaultLanguage;

      const requestId = ++languageRequest;

      try {
        const response = await fetch(`locales/${selected}.json`, {
          method: "GET",
          credentials: "same-origin",
          cache: "no-cache",
          headers: { "Accept": "application/json" }
        });

        if (!response.ok) {
          throw new Error(`Language file request failed: ${response.status}`);
        }

        const contentType = response.headers.get("content-type") || "";
        if (!contentType.includes("json")) {
          throw new Error("Language file did not return JSON.");
        }

        const translations = await response.json();

        if (!translations || typeof translations !== "object") {
          throw new Error("Invalid language data.");
        }

        if (requestId !== languageRequest) return;

        applyTranslations(translations, selected);
        saveStoredLanguage(selected);
      } catch (error) {
        console.error("Language loading error:", error);

        if (selected !== defaultLanguage && requestId === languageRequest) {
          await loadLanguage(defaultLanguage);
        }
      }
    }

    function setMenuOpen(open) {
      if (!menuToggle || !navigation) return;

      menuToggle.setAttribute("aria-expanded", String(open));
      menuToggle.setAttribute(
        "aria-label",
        open ? "Close navigation" : "Open navigation"
      );

      document.querySelector(".header")?.classList.toggle("menu-open", open);
      navigation.classList.toggle("open", open);
    }

    function setLanguageMenuOpen(open) {
      if (!languageButton || !languageOptions) return;

      languageOptions.classList.toggle("open", open);
      languageButton.setAttribute("aria-expanded", String(open));
    }

    if (menuToggle && navigation) {
      menuToggle.addEventListener("click", () => {
        const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
        setMenuOpen(!isOpen);
      });

      navigation.querySelectorAll("a").forEach(link => {
        link.addEventListener("click", () => setMenuOpen(false));
      });
    }

    if (languageButton && languageOptions) {
      languageButton.setAttribute("aria-expanded", "false");

      languageButton.addEventListener("click", event => {
        event.stopPropagation();
        const isOpen = languageOptions.classList.contains("open");
        setLanguageMenuOpen(!isOpen);
      });

      languageOptions.querySelectorAll("[data-lang]").forEach(button => {
        button.addEventListener("click", async () => {
          await loadLanguage(button.dataset.lang);
          setLanguageMenuOpen(false);
        });
      });
    }

    document.addEventListener("click", event => {
      if (!event.target.closest(".language-menu")) {
        setLanguageMenuOpen(false);
      }

      if (
        navigation &&
        menuToggle &&
        !event.target.closest(".header")
      ) {
        setMenuOpen(false);
      }
    });

    document.addEventListener("keydown", event => {
      if (event.key === "Escape") {
        setMenuOpen(false);
        setLanguageMenuOpen(false);
      }
    });

    // Close the mobile menu when moving back to desktop layout.
    window.addEventListener("resize", () => {
      if (window.innerWidth > 850) setMenuOpen(false);
    }, { passive: true });

    // Smooth scrolling only for valid in-page targets.
    document.querySelectorAll('a[href^="#"]').forEach(link => {
      link.addEventListener("click", event => {
        const href = link.getAttribute("href");
        if (!href || href === "#") return;

        let target = null;
        try {
          target = document.querySelector(href);
        } catch (_) {
          return;
        }

        if (!target) return;

        event.preventDefault();
        target.scrollIntoView({
          behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches
            ? "auto"
            : "smooth",
          block: "start"
        });
      });
    });

    loadLanguage(readStoredLanguage());
  });
})();
'''

(ROOT / "assets/js/app.js").write_text(app_js, encoding="utf-8")
print("[OK] JavaScript güvenliği ve dil sistemi güncellendi.")


# ---------------------------------------------------------
# CSS - RESPONSIVE NAVIGATION + SUPPORT PANEL
# ---------------------------------------------------------

css_addition = r'''

/* =========================================================
   ZENTR PROFESSIONAL UPGRADE
   Accessible navigation, mobile layout and support section
   ========================================================= */

.header {
  position: relative;
  z-index: 1000;
  min-width: 0;
}

.header .logo {
  flex: 0 0 auto;
}

.primary-nav {
  align-items: center;
}

.primary-nav a {
  transition: color .2s ease;
}

.primary-nav a:focus-visible,
.header a:focus-visible,
.header button:focus-visible,
.button:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 4px;
}

.menu-toggle {
  display: none;
  width: 44px;
  height: 44px;
  padding: 10px;
  border: 1px solid var(--border);
  border-radius: 5px;
  background: transparent;
  color: var(--text);
  cursor: pointer;
  align-items: center;
  justify-content: center;
  flex-direction: column;
  gap: 5px;
  flex: 0 0 auto;
}

.menu-toggle span {
  display: block;
  width: 20px;
  height: 2px;
  border-radius: 2px;
  background: currentColor;
  transition: transform .2s ease, opacity .2s ease;
}

.header.menu-open .menu-toggle span:first-child {
  transform: translateY(7px) rotate(45deg);
}

.header.menu-open .menu-toggle span:nth-child(2) {
  opacity: 0;
}

.header.menu-open .menu-toggle span:last-child {
  transform: translateY(-7px) rotate(-45deg);
}

.language-menu {
  position: relative;
  z-index: 1002;
}

#language-button {
  min-width: 42px;
  min-height: 40px;
  cursor: pointer;
}

.language-options {
  z-index: 1005;
}

.language-options button {
  cursor: pointer;
}

.language-options button:focus-visible,
#language-button:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 3px;
}

.pricing-support-panel {
  margin-top: 32px;
  padding: 30px;
  border: 1px solid #34353c;
  background:
    radial-gradient(ellipse at 100% 0%, #a4f06b10, transparent 45%),
    #17181c;
}

.pricing-support-heading {
  max-width: 680px;
  margin-bottom: 28px;
}

.pricing-support-heading h3 {
  margin: 12px 0;
  color: var(--text);
  font-size: clamp(25px, 4vw, 36px);
  letter-spacing: -1px;
}

.pricing-support-heading p,
.pricing-support-renewal {
  color: #aeb0b7;
  font-size: 12px;
  line-height: 1.85;
}

.pricing-support-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1px;
  background: var(--border);
  border: 1px solid var(--border);
}

.pricing-support-grid article {
  min-width: 0;
  padding: 22px;
  background: #17181c;
}

.pricing-support-grid article > span {
  color: var(--accent);
  font-size: 10px;
}

.pricing-support-grid h4 {
  margin: 12px 0 7px;
  color: #f5f5f2;
  font-size: 14px;
}

.pricing-support-grid p {
  color: #aeb0b7;
  font-size: 11px;
  line-height: 1.8;
}

.pricing-support-renewal {
  margin-top: 16px;
}

@media (max-width: 850px) {
  .header {
    min-height: 72px;
    height: auto;
    padding: 12px 6%;
    display: grid;
    grid-template-columns: 1fr auto auto;
    gap: 12px;
    align-items: center;
  }

  .menu-toggle {
    display: flex;
    grid-column: 2;
    grid-row: 1;
  }

  .header .primary-nav {
    display: none;
    position: absolute;
    top: calc(100% + 1px);
    left: 0;
    right: 0;
    z-index: 1001;
    padding: 12px 6% 22px;
    flex-direction: column;
    align-items: stretch;
    gap: 0;
    background: #15161a;
    border-bottom: 1px solid var(--border);
    box-shadow: 0 18px 30px #0006;
  }

  .header .primary-nav.open {
    display: flex;
  }

  .header .primary-nav a {
    display: block;
    padding: 15px 4px;
    border-bottom: 1px solid #303138;
    font-size: 14px;
  }

  .header .primary-nav a:last-child {
    border-bottom: 0;
  }

  .header-actions {
    grid-column: 3;
    grid-row: 1;
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .header-actions .nav-button {
    display: none;
  }

  .language-options {
    right: 0;
    left: auto;
  }
}

@media (max-width: 620px) {
  .header {
    padding: 11px 5%;
    grid-template-columns: minmax(0, 1fr) auto auto;
    gap: 8px;
  }

  .header .logo {
    font-size: 23px;
  }

  .menu-toggle {
    width: 42px;
    height: 42px;
  }

  .header-actions {
    gap: 5px;
  }

  .pricing-support-panel {
    padding: 20px;
  }

  .pricing-support-grid {
    grid-template-columns: 1fr;
  }

  .pricing-support-grid article {
    padding: 18px;
  }
}

@media (prefers-reduced-motion: reduce) {
  html {
    scroll-behavior: auto !important;
  }

  *,
  *::before,
  *::after {
    animation-duration: .01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .01ms !important;
  }
}
'''

css_path = ROOT / "assets/css/style.css"
css = css_path.read_text(encoding="utf-8")

if "ZENTR PROFESSIONAL UPGRADE" not in css:
    css += "\n" + css_addition
css_path.write_text(css, encoding="utf-8")

print("[OK] Responsive CSS eklendi.")


# ---------------------------------------------------------
# VALIDATION
# ---------------------------------------------------------

# Parse all locale files again.
for lang in ("sq", "en", "tr", "sr", "ru"):
    json.loads((ROOT / f"locales/{lang}.json").read_text(encoding="utf-8"))

# Validate required page and navigation markers.
for filename in ("index.html", "services.html", "pricing.html", "demos.html"):
    html = (ROOT / filename).read_text(encoding="utf-8")

    checks = [
        'class="menu-toggle"',
        'id="site-navigation"',
        'assets/js/app.js',
        'assets/images/favicon.svg',
        'application/ld+json'
    ]

    for check in checks:
        if check not in html:
            raise SystemExit(f"{filename}: doğrulama başarısız: {check}")

# Verify pricing values.
pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
for value in ("€119", "+€29", "+€9", "€269"):
    if value not in pricing:
        raise SystemExit("Fiyat doğrulaması başarısız: " + value)

# Check for obsolete prices in current pricing pages.
for filename in ("index.html", "pricing.html"):
    html = (ROOT / filename).read_text(encoding="utf-8")
    if "+€39" in html or "+€60" in html:
        raise SystemExit(f"{filename}: eski fiyat bulundu.")

# JavaScript syntax validation if Node.js is installed.
node = shutil.which("node")
if node:
    result = subprocess.run(
        ["node", "--check", "assets/js/app.js"],
        cwd=ROOT,
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        raise SystemExit("JavaScript syntax hatası:\n" + result.stderr)
    print("[OK] JavaScript syntax kontrolü başarılı.")
else:
    print("[UYARI] Node.js bulunamadı; JS syntax kontrolü atlandı.")

# Git whitespace validation.
diff_check = subprocess.run(
    ["git", "diff", "--check"],
    cwd=ROOT,
    capture_output=True,
    text=True
)
if diff_check.returncode != 0:
    raise SystemExit("Git diff kontrolü başarısız:\n" + diff_check.stdout + diff_check.stderr)

print("")
print("============================================")
print(" ZENTR STUDIO PROFESSIONAL UPGRADE COMPLETE")
print("============================================")
print("Fiyatlar:")
print("  Standart web sitesi       €119")
print("  Online rezervasyon        +€29")
print("  WhatsApp sipariş          +€9")
print("  Online mağaza             €269'dan başlayan")
print("")
print("Güncellenen alanlar:")
print("  - 5 dil dosyası")
print("  - Güvenli dil değiştirme sistemi")
print("  - Güvenli HTML çeviri temizleme")
print("  - localStorage hata yönetimi")
print("  - 4 sayfada mobil navigasyon")
print("  - SEO meta etiketleri")
print("  - Open Graph ve Twitter meta etiketleri")
print("  - Schema.org yapılandırılmış veri")
print("  - SVG favicon")
print("  - Ücretsiz destek ve revizyon açıklamaları")
print("  - Responsive CSS")
print("")
print("Yedek:", backup.relative_to(ROOT))
print("Domain yok: canonical, hreflang ve sitemap ertelendi.")
print("============================================")
