from pathlib import Path
from datetime import datetime
import json, re, shutil, sys

ROOT = Path(".")
LOCALES = ["sq", "en", "tr", "sr", "ru"]
STAMP = datetime.now().strftime("%Y%m%d-%H%M%S")
BACKUP = ROOT / f"backup/phase1-{STAMP}"

required = [
    "index.html", "pricing.html", "services.html",
    "demos.html", "assets/js/app.js", "assets/css/style.css"
]
missing = [x for x in required if not (ROOT / x).is_file()]
if missing:
    sys.exit("Eksik dosyalar: " + ", ".join(missing))

# Değişikliklerden önce yedek
BACKUP.mkdir(parents=True, exist_ok=True)
for name in required + [f"locales/{x}.json" for x in LOCALES]:
    src = ROOT / name
    if src.exists():
        dest = BACKUP / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)

translations = {
"en": {
"nav.about":"About", "nav.faq":"FAQ", "nav.contactPage":"Contact",
"about.kicker":"ABOUT ZENTR", "about.title":"Digital ideas. Built with purpose.",
"about.intro":"ZenTR Studio creates custom digital experiences for businesses and independent professionals across the Balkans.",
"about.storyTitle":"A name with a history. A studio with a direction.",
"about.story":"ZenTR first appeared as a project name in game development in 2016. Over time, the same software team expanded that creative and technical foundation into a wider digital studio. Today, ZenTR brings together web design, software development and digital brand identity.",
"about.approachTitle":"No generic templates. No unnecessary complexity.",
"about.approach":"Every project is designed around the business, its customers and its goals. We focus on clear communication, transparent pricing, thoughtful design and practical technology.",
"about.servicesTitle":"What we do",
"about.services":"Website design and development|E-commerce solutions|Booking and appointment systems|Business management systems|Custom software development|Brand identity design|SEO and digital visibility|Website maintenance and technical support",
"about.founderTitle":"Creative and technical direction",
"about.founder":"Mert (Rainkawa) Yüksel — Founder of ZenTR Studio. Responsible for the creative and technical direction of the studio.",
"about.delivery":"Projects are completed within a maximum of one week after all required content and initial materials have been received from the client.",
"about.cta":"Have a project in mind?",
"faq.kicker":"HELP & INFORMATION", "faq.title":"Frequently asked questions",
"faq.intro":"Straight answers about our services, pricing and process.",
"faq.q1":"What services does ZenTR provide?", "faq.a1":"We design and develop business websites, online stores, booking systems, business management systems, custom software and brand identities. We also provide SEO, maintenance and technical support.",
"faq.q2":"Are your websites built from templates?", "faq.a2":"No. Each project is designed and developed around the individual business. We do not simply resell generic ready-made templates.",
"faq.q3":"What is included in the €119 website package?", "faq.a3":"Custom design, responsive layout, Albanian and English languages, SEO foundations, WhatsApp integration, contact details, Google Maps, and the first year of domain, hosting, SSL and technical support.",
"faq.q4":"What is included in the €269 online store?", "faq.a4":"Product creation and editing, categories, product pages, shopping cart, order management, WhatsApp ordering, online card payment integration, stock tracking and a management panel. The first year of domain, hosting, SSL and technical support is included. Payment provider fees and account requirements are the customer's responsibility.",
"faq.q5":"How much do additional features cost?", "faq.a5":"The booking system is a one-time €19 add-on. WhatsApp ordering integration is a one-time €9 add-on. WhatsApp ordering is already included at no extra charge in the online store package. Other features are quoted separately.",
"faq.q6":"How does payment work?", "faq.a6":"We accept bank transfer and cash payments within Prishtina. The payment schedule is 30% upfront and 70% when the project is delivered. The upfront payment is non-refundable.",
"faq.q7":"When does the delivery period begin?", "faq.a7":"Work starts after the 30% upfront payment has been received and all required materials have been supplied. Delivery is within a maximum of one week from that point.",
"faq.q8":"Who provides the website text and photos?", "faq.a8":"ZenTR prepares the website text. The client supplies business photos, or we can use suitable stock photography at the client's request.",
"faq.q9":"Which languages are included?", "faq.a9":"The standard website package includes Albanian and English. Additional languages can be added for an extra fee. The ZenTR website itself is available in Albanian, English, Turkish, Serbian and Russian.",
"faq.q10":"What happens after the first year?", "faq.a10":"The first year of domain, hosting, SSL and technical support is included. From the second year, the customer pays domain and hosting renewal costs. Further technical support is charged separately when needed.",
"faq.q11":"What does first-year technical support cover?", "faq.a11":"It covers technical bugs, website availability and operation issues, basic security checks and small technical adjustments. New features and major design changes are not included.",
"faq.q12":"Can I request changes?", "faq.a12":"Changes within the agreed project scope are included. New features, additional systems or work outside the agreed scope may require an additional fee, confirmed before work begins.",
"faq.q13":"How does online card payment work?", "faq.a13":"We integrate the selected payment provider. Provider commissions, transaction fees and account requirements are the customer's responsibility.",
"faq.q14":"Where does ZenTR work?", "faq.a14":"ZenTR Studio works with businesses and independent professionals across the Balkans.",
"faq.q15":"How can I discuss a project?", "faq.a15":"Contact us through WhatsApp or Instagram. Project requests are handled through WhatsApp.",
"contact.kicker":"GET IN TOUCH", "contact.title":"Let's talk about your project.",
"contact.intro":"Tell us what you are building. We will get back to you through WhatsApp.",
"contact.name":"Full name", "contact.email":"Email address",
"contact.subject":"Subject", "contact.message":"Your message",
"contact.send":"Continue to WhatsApp", "contact.whatsapp":"WhatsApp",
"contact.instagram":"Instagram", "contact.emailNote":"Email contact will be activated when the domain goes live.",
"contact.formNote":"This form opens WhatsApp with your message. It does not store or email submissions.",
"contact.office":"No walk-in office. Contact us online.",
"contact.validation":"Please complete all fields with a valid email address.",
"contact.success":"WhatsApp is opening with your message.",
},
"sq": {
"nav.about":"Rreth nesh", "nav.faq":"Pyetje", "nav.contactPage":"Kontakt",
"about.kicker":"RRETH ZENTR", "about.title":"Ide digjitale. Të ndërtuara me qëllim.",
"about.intro":"ZenTR Studio krijon përvoja digjitale të personalizuara për biznese dhe profesionistë të pavarur në Ballkan.",
"about.storyTitle":"Një emër me histori. Një studio me drejtim.",
"about.story":"ZenTR u shfaq për herë të parë si emër projekti në zhvillimin e lojërave në vitin 2016. Me kalimin e kohës, i njëjti ekip softuerik e zgjeroi këtë bazë krijuese dhe teknike në një studio më të gjerë digjitale. Sot ZenTR bashkon dizajnin e faqeve, zhvillimin e softuerit dhe identitetin digjital të markës.",
"about.approachTitle":"Pa shabllone gjenerike. Pa kompleksitet të panevojshëm.",
"about.approach":"Çdo projekt ndërtohet sipas biznesit, klientëve dhe synimeve të tij. Përqendrohemi në komunikim të qartë, çmime transparente, dizajn të menduar dhe teknologji praktike.",
"about.servicesTitle":"Çfarë bëjmë",
"about.services":"Dizajn dhe zhvillim faqesh interneti|Zgjidhje për tregti elektronike|Sisteme rezervimi dhe takimesh|Sisteme menaxhimi biznesi|Zhvillim softueri të personalizuar|Dizajn identiteti të markës|SEO dhe dukshmëri digjitale|Mirëmbajtje dhe mbështetje teknike",
"about.founderTitle":"Drejtimi kreativ dhe teknik",
"about.founder":"Mert (Rainkawa) Yüksel — Themelues i ZenTR Studio. Përgjegjës për drejtimin kreativ dhe teknik të studios.",
"about.delivery":"Projektet përfundojnë brenda maksimumi një jave pasi klienti të ketë dorëzuar të gjithë përmbajtjen dhe materialet fillestare të nevojshme.",
"about.cta":"Keni një projekt në mendje?",
"faq.kicker":"NDIHMË DHE INFORMACION", "faq.title":"Pyetje të shpeshta",
"faq.intro":"Përgjigje të qarta për shërbimet, çmimet dhe procesin tonë.",
"faq.q1":"Çfarë shërbimesh ofron ZenTR?", "faq.a1":"Ne krijojmë faqe biznesi, dyqane online, sisteme rezervimi, sisteme menaxhimi, softuer të personalizuar dhe identitete markash. Ofrojmë gjithashtu SEO, mirëmbajtje dhe mbështetje teknike.",
"faq.q2":"A ndërtohen faqet me shabllone?", "faq.a2":"Jo. Çdo projekt projektohet dhe zhvillohet sipas biznesit përkatës. Nuk rishesim thjesht shabllone të gatshme gjenerike.",
"faq.q3":"Çfarë përfshin paketa e faqes prej 119 €?", "faq.a3":"Dizajn i personalizuar, përshtatje për celularë, gjuhët shqip dhe anglisht, bazat e SEO, integrim WhatsApp, kontaktet, Google Maps dhe viti i parë i domenit, hostimit, SSL-së dhe mbështetjes teknike.",
"faq.q4":"Çfarë përfshin dyqani online prej 269 €?", "faq.a4":"Krijim dhe redaktim produktesh, kategori, faqe produktesh, shportë, menaxhim porosish, porosi me WhatsApp, integrim pagese me kartë, ndjekje stoku dhe panel menaxhimi. Përfshihet viti i parë i domenit, hostimit, SSL-së dhe mbështetjes teknike. Tarifat dhe kushtet e ofruesit të pagesave i mbulon klienti.",
"faq.q5":"Sa kushtojnë veçoritë shtesë?", "faq.a5":"Sistemi i rezervimeve kushton një herë 19 €. Integrimi i porosive me WhatsApp kushton një herë 9 €. Porositë me WhatsApp përfshihen pa pagesë shtesë në paketën e dyqanit online. Veçoritë e tjera vlerësohen veçmas.",
"faq.q6":"Si funksionon pagesa?", "faq.a6":"Pranojmë transfertë bankare dhe pagesë me para në dorë në Prishtinë. Pagesa bëhet 30% paraprakisht dhe 70% në dorëzim. Pagesa paraprake nuk kthehet.",
"faq.q7":"Kur fillon afati i dorëzimit?", "faq.a7":"Puna fillon pasi të pranohet pagesa paraprake prej 30% dhe të dorëzohen të gjitha materialet e nevojshme. Dorëzimi bëhet brenda maksimumi një jave nga ai moment.",
"faq.q8":"Kush i përgatit tekstet dhe fotografitë?", "faq.a8":"ZenTR përgatit tekstet e faqes. Klienti siguron fotografitë e biznesit ose, me kërkesën e tij, mund të përdorim fotografi të përshtatshme stock.",
"faq.q9":"Cilat gjuhë përfshihen?", "faq.a9":"Paketa standarde përfshin shqip dhe anglisht. Gjuhët e tjera shtohen me pagesë. Vetë faqja e ZenTR është në shqip, anglisht, turqisht, serbisht dhe rusisht.",
"faq.q10":"Çfarë ndodh pas vitit të parë?", "faq.a10":"Viti i parë i domenit, hostimit, SSL-së dhe mbështetjes teknike përfshihet. Nga viti i dytë, klienti paguan rinovimin e domenit dhe hostimit. Mbështetja teknike pas vitit të parë tarifohet veçmas sipas nevojës.",
"faq.q11":"Çfarë përfshin mbështetja teknike e vitit të parë?", "faq.a11":"Përfshin rregullimin e gabimeve teknike, problemet e qasjes dhe funksionimit të faqes, kontrolle bazë sigurie dhe përshtatje të vogla teknike. Veçoritë e reja dhe ndryshimet e mëdha të dizajnit nuk përfshihen.",
"faq.q12":"A mund të kërkoj ndryshime?", "faq.a12":"Ndryshimet brenda fushës së dakorduar përfshihen. Veçoritë e reja, sistemet shtesë ose puna jashtë fushës së dakorduar mund të kenë pagesë shtesë, e cila konfirmohet para fillimit.",
"faq.q13":"Si funksionon pagesa me kartë online?", "faq.a13":"Ne integrojmë ofruesin e zgjedhur të pagesave. Komisionet, tarifat e transaksioneve dhe kushtet e llogarisë i mbulon klienti.",
"faq.q14":"Ku punon ZenTR?", "faq.a14":"ZenTR Studio bashkëpunon me biznese dhe profesionistë të pavarur në të gjithë Ballkanin.",
"faq.q15":"Si mund të diskutoj një projekt?", "faq.a15":"Na kontaktoni përmes WhatsApp ose Instagram. Kërkesat për projekte trajtohen përmes WhatsApp.",
"contact.kicker":"NA KONTAKTONI", "contact.title":"Le të flasim për projektin tuaj.",
"contact.intro":"Na tregoni çfarë dëshironi të ndërtoni. Do t'ju përgjigjemi përmes WhatsApp.",
"contact.name":"Emri i plotë", "contact.email":"Adresa e emailit",
"contact.subject":"Subjekti", "contact.message":"Mesazhi juaj",
"contact.send":"Vazhdoni në WhatsApp", "contact.whatsapp":"WhatsApp",
"contact.instagram":"Instagram", "contact.emailNote":"Kontakti me email aktivizohet kur domeni të jetë funksional.",
"contact.formNote":"Ky formular hap WhatsApp me mesazhin tuaj. Të dhënat nuk ruhen dhe nuk dërgohen me email.",
"contact.office":"Nuk kemi zyrë për pritje. Na kontaktoni online.",
"contact.validation":"Plotësoni të gjitha fushat dhe vendosni një email të vlefshëm.",
"contact.success":"WhatsApp po hapet me mesazhin tuaj."
},
"tr": {
"nav.about":"Hakkımızda", "nav.faq":"SSS", "nav.contactPage":"İletişim",
"about.kicker":"ZENTR HAKKINDA", "about.title":"Dijital fikirler. Amaçla tasarlanır.",
"about.intro":"ZenTR Studio, Balkanlar genelindeki işletmeler ve bağımsız profesyoneller için özel dijital deneyimler geliştirir.",
"about.storyTitle":"Geçmişi olan bir isim. Hedefi olan bir stüdyo.",
"about.story":"ZenTR adı ilk kez 2016 yılında oyun geliştirme alanında bir proje adı olarak kullanıldı. Zaman içinde aynı yazılım ekibi bu yaratıcı ve teknik altyapıyı daha kapsamlı bir dijital stüdyoya dönüştürdü. Bugün ZenTR; web tasarımı, yazılım geliştirme ve dijital marka kimliğini bir araya getiriyor.",
"about.approachTitle":"Hazır şablon yok. Gereksiz karmaşa yok.",
"about.approach":"Her proje işletmenin, müşterilerinin ve hedeflerinin ihtiyaçlarına göre tasarlanır. Açık iletişim, şeffaf fiyatlandırma, nitelikli tasarım ve işlevsel teknolojiye odaklanırız.",
"about.servicesTitle":"Neler yapıyoruz",
"about.services":"Web tasarımı ve geliştirme|E-ticaret çözümleri|Rezervasyon ve randevu sistemleri|İşletme yönetim sistemleri|Özel yazılım geliştirme|Marka kimliği tasarımı|SEO ve dijital görünürlük|Web sitesi bakım ve teknik destek",
"about.founderTitle":"Yaratıcı ve teknik yönetim",
"about.founder":"Mert (Rainkawa) Yüksel — ZenTR Studio kurucusu. Stüdyonun yaratıcı ve teknik yönetiminden sorumludur.",
"about.delivery":"Projeler, gerekli içerik ve başlangıç materyalleri müşteriden teslim alındıktan sonra en geç 1 hafta içinde tamamlanır.",
"about.cta":"Aklınızda bir proje mi var?",
"faq.kicker":"YARDIM VE BİLGİ", "faq.title":"Sıkça sorulan sorular",
"faq.intro":"Hizmetlerimiz, fiyatlarımız ve çalışma sürecimiz hakkında net yanıtlar.",
"faq.q1":"ZenTR hangi hizmetleri sunuyor?", "faq.a1":"Kurumsal web siteleri, online mağazalar, rezervasyon sistemleri, işletme yönetim sistemleri, özel yazılım ve marka kimliği tasarlıyoruz. SEO, bakım ve teknik destek de sunuyoruz.",
"faq.q2":"Web siteleri hazır şablonlarla mı hazırlanıyor?", "faq.a2":"Hayır. Her proje ilgili işletmeye özel tasarlanır ve geliştirilir. Genel kullanıma yönelik hazır şablonları yeniden satmıyoruz.",
"faq.q3":"119 € web sitesi paketine neler dahil?", "faq.a3":"Özel tasarım, mobil uyumluluk, Arnavutça ve İngilizce dilleri, SEO altyapısı, WhatsApp entegrasyonu, iletişim bilgileri, Google Maps ve ilk yıl domain, hosting, SSL ve teknik destek dahildir.",
"faq.q4":"269 € online mağaza paketine neler dahil?", "faq.a4":"Ürün ekleme ve düzenleme, kategoriler, ürün sayfaları, sepet, sipariş yönetimi, WhatsApp siparişi, online kart ödeme entegrasyonu, stok takibi ve yönetim paneli dahildir. İlk yıl domain, hosting, SSL ve teknik destek de dahildir. Ödeme sağlayıcısının komisyonları ve hesap koşulları müşteriye aittir.",
"faq.q5":"Ek özelliklerin fiyatı nedir?", "faq.a5":"Rezervasyon sistemi tek seferlik 19 €'dur. WhatsApp sipariş entegrasyonu tek seferlik 9 €'dur. WhatsApp siparişi online mağaza paketinde ücretsizdir. Diğer özellikler ayrıca fiyatlandırılır.",
"faq.q6":"Ödeme nasıl yapılıyor?", "faq.a6":"Banka havalesi ve Priştine içinde nakit ödeme kabul ediyoruz. Ödeme %30 başlangıçta, %70 teslimatta yapılır. Başlangıç ödemesi iade edilmez.",
"faq.q7":"Teslimat süresi ne zaman başlar?", "faq.a7":"Çalışma, %30 ön ödeme alındığında ve gerekli tüm materyaller teslim edildiğinde başlar. Bu tarihten itibaren en geç bir hafta içinde teslim edilir.",
"faq.q8":"Web sitesi metinlerini ve fotoğrafları kim sağlar?", "faq.a8":"Web sitesi metinlerini ZenTR hazırlar. İşletme fotoğraflarını müşteri sağlar veya talep edilirse uygun stok fotoğraflar kullanılabilir.",
"faq.q9":"Hangi diller pakete dahil?", "faq.a9":"Standart paket Arnavutça ve İngilizceyi içerir. Diğer diller ek ücretle eklenebilir. ZenTR'nin kendi sitesi Arnavutça, İngilizce, Türkçe, Sırpça ve Rusça dillerindedir.",
"faq.q10":"İlk yıldan sonra ne olur?", "faq.a10":"İlk yıl domain, hosting, SSL ve teknik destek dahildir. İkinci yıldan itibaren domain ve hosting yenileme ücretlerini müşteri öder. İlk yıldan sonraki teknik destek ihtiyaç halinde ayrıca ücretlendirilir.",
"faq.q11":"İlk yıl teknik destek neleri kapsar?", "faq.a11":"Teknik hataların giderilmesi, sitenin erişilebilirliği ve çalışmasıyla ilgili sorunlar, temel güvenlik kontrolleri ve küçük teknik düzenlemeler dahildir. Yeni özellikler ve büyük tasarım değişiklikleri dahil değildir.",
"faq.q12":"Değişiklik talep edebilir miyim?", "faq.a12":"Üzerinde anlaşılan proje kapsamındaki değişiklikler dahildir. Yeni özellikler, ek sistemler veya kapsam dışı işler başlamadan önce ayrıca fiyatlandırılır.",
"faq.q13":"Online kart ödemesi nasıl çalışır?", "faq.a13":"Seçilen ödeme sağlayıcısını entegre ederiz. Sağlayıcı komisyonları, işlem ücretleri ve hesap gereklilikleri müşteriye aittir.",
"faq.q14":"ZenTR hangi bölgede hizmet veriyor?", "faq.a14":"ZenTR Studio, Balkanlar genelindeki işletmeler ve bağımsız profesyonellerle çalışır.",
"faq.q15":"Projem hakkında nasıl görüşebilirim?", "faq.a15":"WhatsApp veya Instagram üzerinden ulaşabilirsiniz. Proje talepleri WhatsApp üzerinden alınır.",
"contact.kicker":"İLETİŞİME GEÇİN", "contact.title":"Projenizi konuşalım.",
"contact.intro":"Ne geliştirmek istediğinizi anlatın. Size WhatsApp üzerinden dönüş yapalım.",
"contact.name":"Ad soyad", "contact.email":"E-posta adresi",
"contact.subject":"Konu", "contact.message":"Mesajınız",
"contact.send":"WhatsApp'a devam et", "contact.whatsapp":"WhatsApp",
"contact.instagram":"Instagram", "contact.emailNote":"E-posta iletişimi domain aktif olduğunda kullanılabilir olacak.",
"contact.formNote":"Bu form mesajınızı WhatsApp'ta açar. Başvurular kaydedilmez veya e-posta ile gönderilmez.",
"contact.office":"Fiziksel müşteri kabul ofisimiz yoktur. Online iletişim kurabilirsiniz.",
"contact.validation":"Lütfen tüm alanları geçerli bir e-posta adresiyle doldurun.",
"contact.success":"Mesajınız WhatsApp'ta açılıyor."
},
"sr": {
"nav.about":"O nama", "nav.faq":"Česta pitanja", "nav.contactPage":"Kontakt",
"about.kicker":"O ZENTR", "about.title":"Digitalne ideje. Sa jasnom svrhom.",
"about.intro":"ZenTR Studio kreira prilagođena digitalna iskustva za preduzeća i nezavisne profesionalce širom Balkana.",
"about.storyTitle":"Ime sa istorijom. Studio sa pravcem.",
"about.story":"ZenTR se prvi put pojavio kao naziv projekta u razvoju video-igara 2016. godine. Vremenom je isti softverski tim proširio tu kreativnu i tehničku osnovu u širi digitalni studio. Danas ZenTR objedinjuje web dizajn, razvoj softvera i digitalni identitet brenda.",
"about.approachTitle":"Bez generičkih šablona. Bez nepotrebne složenosti.",
"about.approach":"Svaki projekat se oblikuje prema poslovanju, njegovim klijentima i ciljevima. Fokusiramo se na jasnu komunikaciju, transparentne cene, promišljen dizajn i praktičnu tehnologiju.",
"about.servicesTitle":"Čime se bavimo",
"about.services":"Dizajn i razvoj web sajtova|E-commerce rešenja|Sistemi za rezervacije i zakazivanje|Sistemi za upravljanje poslovanjem|Razvoj prilagođenog softvera|Dizajn identiteta brenda|SEO i digitalna vidljivost|Održavanje sajtova i tehnička podrška",
"about.founderTitle":"Kreativno i tehničko vođstvo",
"about.founder":"Mert (Rainkawa) Yüksel — osnivač ZenTR Studio. Zadužen za kreativno i tehničko usmeravanje studija.",
"about.delivery":"Projekti se završavaju u roku od najviše jedne nedelje nakon što klijent dostavi sav potreban sadržaj i početne materijale.",
"about.cta":"Imate projekat na umu?",
"faq.kicker":"POMOĆ I INFORMACIJE", "faq.title":"Često postavljana pitanja",
"faq.intro":"Jasni odgovori o uslugama, cenama i načinu rada.",
"faq.q1":"Koje usluge ZenTR pruža?", "faq.a1":"Dizajniramo poslovne sajtove, online prodavnice, sisteme za rezervacije, poslovne sisteme, prilagođeni softver i identitete brendova. Pružamo i SEO, održavanje i tehničku podršku.",
"faq.q2":"Da li su sajtovi napravljeni od gotovih šablona?", "faq.a2":"Ne. Svaki projekat se dizajnira i razvija prema konkretnom poslovanju. Ne preprodajemo generičke gotove šablone.",
"faq.q3":"Šta uključuje paket sajta od 119 €?", "faq.a3":"Prilagođeni dizajn, responzivan prikaz, albanski i engleski jezik, SEO osnove, WhatsApp integraciju, kontakt podatke, Google Maps i prvu godinu domena, hostinga, SSL-a i tehničke podrške.",
"faq.q4":"Šta uključuje online prodavnica od 269 €?", "faq.a4":"Dodavanje i uređivanje proizvoda, kategorije, stranice proizvoda, korpu, upravljanje porudžbinama, WhatsApp poručivanje, integraciju kartičnog plaćanja, praćenje zaliha i administrativni panel. Uključena je prva godina domena, hostinga, SSL-a i tehničke podrške. Naknade i uslovi pružaoca plaćanja su odgovornost klijenta.",
"faq.q5":"Koliko koštaju dodatne funkcije?", "faq.a5":"Sistem za rezervacije je jednokratno 19 €. WhatsApp integracija za porudžbine je jednokratno 9 €. WhatsApp poručivanje je već uključeno bez dodatne naknade u paketu online prodavnice. Ostale funkcije se posebno naplaćuju.",
"faq.q6":"Kako funkcioniše plaćanje?", "faq.a6":"Prihvatamo bankovni transfer i gotovinu u Prištini. Plaćanje je 30% unapred i 70% po isporuci. Avans se ne vraća.",
"faq.q7":"Kada počinje rok isporuke?", "faq.a7":"Rad počinje nakon prijema avansa od 30% i svih potrebnih materijala. Isporuka je u roku od najviše jedne nedelje od tog trenutka.",
"faq.q8":"Ko obezbeđuje tekstove i fotografije?", "faq.a8":"ZenTR priprema tekstove sajta. Klijent dostavlja fotografije poslovanja ili, na zahtev, možemo koristiti odgovarajuće stock fotografije.",
"faq.q9":"Koji jezici su uključeni?", "faq.a9":"Standardni paket uključuje albanski i engleski. Dodatni jezici se naplaćuju posebno. ZenTR sajt je dostupan na albanskom, engleskom, turskom, srpskom i ruskom.",
"faq.q10":"Šta se dešava nakon prve godine?", "faq.a10":"Prva godina domena, hostinga, SSL-a i tehničke podrške je uključena. Od druge godine klijent plaća obnovu domena i hostinga. Tehnička podrška nakon prve godine se naplaćuje po potrebi.",
"faq.q11":"Šta pokriva tehnička podrška tokom prve godine?", "faq.a11":"Obuhvata tehničke greške, dostupnost i rad sajta, osnovne bezbednosne provere i manje tehničke izmene. Nove funkcije i velike dizajnerske izmene nisu uključene.",
"faq.q12":"Mogu li da tražim izmene?", "faq.a12":"Izmene u okviru dogovorenog obima projekta su uključene. Nove funkcije, dodatni sistemi i rad van dogovorenog obima posebno se naplaćuju uz prethodnu potvrdu.",
"faq.q13":"Kako funkcioniše online plaćanje karticom?", "faq.a13":"Integrisaćemo izabranog pružaoca plaćanja. Provizije, transakcione naknade i uslovi naloga su odgovornost klijenta.",
"faq.q14":"Gde ZenTR pruža usluge?", "faq.a14":"ZenTR Studio sarađuje sa preduzećima i nezavisnim profesionalcima širom Balkana.",
"faq.q15":"Kako mogu da razgovaram o projektu?", "faq.a15":"Kontaktirajte nas putem WhatsApp-a ili Instagrama. Zahtevi za projekte obrađuju se putem WhatsApp-a.",
"contact.kicker":"KONTAKT", "contact.title":"Razgovarajmo o vašem projektu.",
"contact.intro":"Recite nam šta želite da izgradite. Odgovorićemo vam putem WhatsApp-a.",
"contact.name":"Ime i prezime", "contact.email":"Email adresa",
"contact.subject":"Tema", "contact.message":"Vaša poruka",
"contact.send":"Nastavite na WhatsApp", "contact.whatsapp":"WhatsApp",
"contact.instagram":"Instagram", "contact.emailNote":"Email kontakt biće aktiviran kada domen bude aktivan.",
"contact.formNote":"Ovaj obrazac otvara WhatsApp sa vašom porukom. Prijave se ne čuvaju niti šalju emailom.",
"contact.office":"Nemamo fizičku kancelariju za prijem. Kontaktirajte nas online.",
"contact.validation":"Popunite sva polja i unesite ispravnu email adresu.",
"contact.success":"WhatsApp se otvara sa vašom porukom."
},
"ru": {
"nav.about":"О студии", "nav.faq":"Вопросы", "nav.contactPage":"Контакты",
"about.kicker":"О ZENTR", "about.title":"Цифровые идеи. Продуманные решения.",
"about.intro":"ZenTR Studio создаёт индивидуальные цифровые решения для компаний и независимых специалистов на Балканах.",
"about.storyTitle":"Имя с историей. Студия с направлением.",
"about.story":"Впервые ZenTR появилось как название проекта в разработке игр в 2016 году. Со временем та же команда разработчиков расширила творческую и техническую основу до полноценной цифровой студии. Сегодня ZenTR объединяет веб-дизайн, разработку программного обеспечения и цифровую идентичность бренда.",
"about.approachTitle":"Без типовых шаблонов. Без лишней сложности.",
"about.approach":"Каждый проект создаётся с учётом бизнеса, его клиентов и целей. Мы ценим ясную коммуникацию, прозрачные цены, продуманный дизайн и практичные технологии.",
"about.servicesTitle":"Наши направления",
"about.services":"Дизайн и разработка сайтов|Решения для электронной торговли|Системы бронирования и записи|Системы управления бизнесом|Разработка индивидуального ПО|Дизайн фирменного стиля|SEO и цифровая видимость|Поддержка и обслуживание сайтов",
"about.founderTitle":"Креативное и техническое руководство",
"about.founder":"Mert (Rainkawa) Yüksel — основатель ZenTR Studio. Отвечает за креативное и техническое направление студии.",
"about.delivery":"Проекты выполняются в срок до одной недели после получения от клиента всего необходимого контента и исходных материалов.",
"about.cta":"У вас есть идея проекта?",
"faq.kicker":"ПОМОЩЬ И ИНФОРМАЦИЯ", "faq.title":"Часто задаваемые вопросы",
"faq.intro":"Понятные ответы об услугах, ценах и процессе работы.",
"faq.q1":"Какие услуги предоставляет ZenTR?", "faq.a1":"Мы разрабатываем сайты для бизнеса, интернет-магазины, системы бронирования, системы управления бизнесом, индивидуальное программное обеспечение и фирменный стиль. Также предоставляем SEO, обслуживание и техническую поддержку.",
"faq.q2":"Сайты создаются на готовых шаблонах?", "faq.a2":"Нет. Каждый проект разрабатывается с учётом конкретного бизнеса. Мы не перепродаём универсальные готовые шаблоны.",
"faq.q3":"Что входит в пакет сайта за 119 €?", "faq.a3":"Индивидуальный дизайн, адаптация для мобильных устройств, албанский и английский языки, базовая SEO-оптимизация, интеграция WhatsApp, контактная информация, Google Maps, а также первый год домена, хостинга, SSL и технической поддержки.",
"faq.q4":"Что входит в интернет-магазин за 269 €?", "faq.a4":"Добавление и редактирование товаров, категории, страницы товаров, корзина, управление заказами, заказы через WhatsApp, интеграция оплаты картой, учёт остатков и панель управления. Первый год домена, хостинга, SSL и технической поддержки включён. Комиссии и требования платёжного провайдера оплачивает клиент.",
"faq.q5":"Сколько стоят дополнительные функции?", "faq.a5":"Система бронирования — разовый платёж 19 €. Интеграция заказов через WhatsApp — разовый платёж 9 €. В интернет-магазине заказы через WhatsApp уже включены бесплатно. Остальные функции рассчитываются отдельно.",
"faq.q6":"Как производится оплата?", "faq.a6":"Принимаем банковский перевод и наличные в Приштине. Оплата: 30% авансом и 70% при передаче проекта. Аванс не возвращается.",
"faq.q7":"Когда начинается срок выполнения?", "faq.a7":"Работа начинается после получения аванса 30% и всех необходимых материалов. Срок выполнения — не более одной недели с этого момента.",
"faq.q8":"Кто готовит тексты и фотографии?", "faq.a8":"Тексты сайта готовит ZenTR. Фотографии бизнеса предоставляет клиент или, по его запросу, мы используем подходящие стоковые изображения.",
"faq.q9":"Какие языки включены?", "faq.a9":"Стандартный пакет включает албанский и английский. Другие языки добавляются за отдельную плату. Сайт ZenTR доступен на албанском, английском, турецком, сербском и русском.",
"faq.q10":"Что происходит после первого года?", "faq.a10":"Первый год домена, хостинга, SSL и технической поддержки включён. Со второго года клиент оплачивает продление домена и хостинга. Техническая поддержка после первого года оплачивается отдельно по мере необходимости.",
"faq.q11":"Что включает техническая поддержка первого года?", "faq.a11":"Исправление технических ошибок, проблем с доступностью и работой сайта, базовые проверки безопасности и небольшие технические корректировки. Новые функции и крупные изменения дизайна не включены.",
"faq.q12":"Можно ли запрашивать изменения?", "faq.a12":"Изменения в рамках согласованного объёма проекта включены. Новые функции, дополнительные системы и работы за пределами согласованного объёма оплачиваются отдельно после подтверждения.",
"faq.q13":"Как работает онлайн-оплата картой?", "faq.a13":"Мы интегрируем выбранного платёжного провайдера. Его комиссии, транзакционные сборы и требования к аккаунту оплачивает клиент.",
"faq.q14":"В каких регионах работает ZenTR?", "faq.a14":"ZenTR Studio работает с компаниями и независимыми специалистами по всему Балканскому региону.",
"faq.q15":"Как обсудить проект?", "faq.a15":"Свяжитесь с нами через WhatsApp или Instagram. Запросы по проектам принимаются через WhatsApp.",
"contact.kicker":"СВЯЗАТЬСЯ", "contact.title":"Давайте обсудим ваш проект.",
"contact.intro":"Расскажите, что вы хотите создать. Мы ответим вам через WhatsApp.",
"contact.name":"Имя и фамилия", "contact.email":"Электронная почта",
"contact.subject":"Тема", "contact.message":"Ваше сообщение",
"contact.send":"Продолжить в WhatsApp", "contact.whatsapp":"WhatsApp",
"contact.instagram":"Instagram", "contact.emailNote":"Связь по электронной почте станет доступна после запуска домена.",
"contact.formNote":"Форма откроет WhatsApp с вашим сообщением. Заявки не сохраняются и не отправляются по email.",
"contact.office":"У нас нет офиса для приёма посетителей. Свяжитесь с нами онлайн.",
"contact.validation":"Заполните все поля и укажите корректный адрес электронной почты.",
"contact.success":"WhatsApp открывается с вашим сообщением."
}
}

# Update translations and SEO
for lang in LOCALES:
    path = ROOT / f"locales/{lang}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for key, value in translations[lang].items():
        group, item = key.split(".", 1)
        data.setdefault(group, {})[item] = value

    seo = data.setdefault("seo", {})
    seo["about"] = {
        "sq": ["Rreth ZenTR Studio | Dizajn dhe Zhvillim Digjital", "Njihuni me ZenTR Studio, ekipin, qasjen dhe shërbimet tona digjitale në Ballkan."],
        "en": ["About ZenTR Studio | Digital Design & Development", "Meet ZenTR Studio, our approach, team and digital services across the Balkans."],
        "tr": ["ZenTR Studio Hakkında | Dijital Tasarım ve Geliştirme", "ZenTR Studio'nun yaklaşımını, ekibini ve Balkanlar genelindeki dijital hizmetlerini keşfedin."],
        "sr": ["O ZenTR Studio | Digitalni dizajn i razvoj", "Upoznajte ZenTR Studio, naš pristup i digitalne usluge širom Balkana."],
        "ru": ["О ZenTR Studio | Цифровой дизайн и разработка", "Познакомьтесь с ZenTR Studio, нашим подходом и цифровыми услугами на Балканах."]
    }[lang]
    seo["faq"] = {
        "sq": ["Pyetje të shpeshta | ZenTR Studio", "Përgjigje për çmimet, shërbimet, pagesat dhe procesin e punës me ZenTR."],
        "en": ["Frequently Asked Questions | ZenTR Studio", "Answers about ZenTR services, pricing, payments, delivery and support."],
        "tr": ["Sıkça Sorulan Sorular | ZenTR Studio", "ZenTR hizmetleri, fiyatlandırma, ödeme, teslimat ve destek hakkında yanıtlar."],
        "sr": ["Česta pitanja | ZenTR Studio", "Odgovori o uslugama, cenama, plaćanju, isporuci i podršci ZenTR studija."],
        "ru": ["Часто задаваемые вопросы | ZenTR Studio", "Ответы об услугах, ценах, оплате, сроках и поддержке ZenTR."]
    }[lang]
    seo["contact"] = {
        "sq": ["Kontakt | ZenTR Studio", "Kontaktoni ZenTR Studio për web dizajn, zhvillim softueri dhe zgjidhje digjitale."],
        "en": ["Contact ZenTR Studio | Start a Project", "Contact ZenTR Studio about web design, software development and digital solutions."],
        "tr": ["İletişim | ZenTR Studio", "Web tasarım, yazılım geliştirme ve dijital çözümler için ZenTR Studio ile iletişime geçin."],
        "sr": ["Kontakt | ZenTR Studio", "Kontaktirajte ZenTR Studio za web dizajn, razvoj softvera i digitalna rešenja."],
        "ru": ["Контакты | ZenTR Studio", "Свяжитесь с ZenTR Studio по вопросам веб-дизайна, разработки ПО и цифровых решений."]
    }[lang]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# Pricing corrections, preserving existing structure and translation keys
p = ROOT / "pricing.html"
html = p.read_text(encoding="utf-8")
replacements = {
    "<strong>+€29</strong>": "<strong>+€19</strong>",
    '<small data-i18n="pricing_page.k78">Starting package · Customised to your business</small>':
    '<small data-i18n="pricing_page.k78">Fixed price · First year included</small>',
    '<small data-i18n="pricing_page.k80">Final quote depends on catalogue and functionality</small>':
    '<small data-i18n="pricing_page.k80">Fixed price · First year included</small>',
    '<li data-i18n="pricing_page.k10">Custom website design</li>':
    '<li data-i18n="pricing_page.k10">Custom website design</li>\n    <li>Two languages: Albanian and English</li>\n    <li>SEO, WhatsApp and contact integration</li>\n    <li>Google Maps integration</li>\n    <li>SSL certificate and first-year technical support</li>',
    '<li data-i18n="pricing_page.k14">Technical support</li>':
    '<li>First-year technical support</li>',
    '<li data-i18n="pricing_page.k25">Online product catalogue</li>\n    <li data-i18n="pricing_page.k26">Product pages</li>\n    <li data-i18n="pricing_page.k27">Shopping experience</li>\n    <li data-i18n="pricing_page.k28">Custom project requirements</li>':
    '<li>Product creation and editing</li>\n    <li>Product categories and pages</li>\n    <li>Shopping cart and order management</li>\n    <li>WhatsApp ordering included free</li>\n    <li>Online card payment integration</li>\n    <li>Stock tracking and management panel</li>\n    <li>First year domain, hosting, SSL and technical support</li>',
}
for old, new in replacements.items():
    if old not in html:
        print("UYARI: Fiyatlandırma eşleşmesi bulunamadı:", old[:90])
    else:
        html = html.replace(old, new, 1)

html = html.replace(
    '<span data-i18n="pricing_page.k76">one-time payment</span>',
    '<span data-i18n="pricing_page.k76">one-time payment</span>'
)
html = html.replace(
    '<strong>€269</strong><span data-i18n="pricing_page.k80">Fixed price · €269</span>',
    '<strong>€269</strong><span>Fixed price · €269</span>'
)
p.write_text(html, encoding="utf-8")

# Common navigation links in all existing top-level pages
nav_files = [
    "index.html", "services.html", "pricing.html", "demos.html",
    "barber.html", "beauty.html", "massage.html", "restaurant.html", "tattoo.html"
]
for filename in nav_files:
    path = ROOT / filename
    if not path.exists():
        continue
    source = path.read_text(encoding="utf-8")
    if 'data-i18n="nav.about"' not in source:
        marker = '<a href="pricing.html" data-i18n="nav.pricing">Pricing</a>'
        if marker in source:
            source = source.replace(
                marker,
                marker + '\n  <a href="about.html" data-i18n="nav.about">About</a>\n'
                '  <a href="faq.html" data-i18n="nav.faq">FAQ</a>',
                1
            )
        else:
            marker = '<a href="pricing.html" data-i18n="nav.pricing">Çmimet</a>'
            if marker in source:
                source = source.replace(
                    marker,
                    marker + '\n  <a href="about.html" data-i18n="nav.about">Rreth nesh</a>\n'
                    '  <a href="faq.html" data-i18n="nav.faq">Pyetje</a>',
                    1
                )
    path.write_text(source, encoding="utf-8")

# Shared page template
def page(title, description, kicker, heading, intro, content, filename):
    return f'''<!DOCTYPE html>
<html lang="sq">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#101114">
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<title>{title}</title>
<link rel="icon" href="assets/images/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/style.css">
<style>
.page-hero{{padding:100px 7% 70px;border-bottom:1px solid var(--border);}}
.page-hero .eyebrow{{margin-bottom:22px;}}
.page-hero h1{{font-size:clamp(42px,6vw,76px);max-width:900px;line-height:1.04;letter-spacing:-3px;}}
.page-hero>p{{max-width:720px;color:var(--muted);font-size:17px;line-height:1.85;margin-top:25px;}}
.page-content{{padding:70px 7%;max-width:1200px;margin:auto;}}
.page-grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;}}
.page-panel{{background:var(--panel);border:1px solid var(--border);padding:28px;border-radius:8px;}}
.page-panel h2,.page-panel h3{{font-size:21px;margin-bottom:14px;letter-spacing:-.5px;}}
.page-panel p,.page-panel li{{color:var(--muted);line-height:1.85;font-size:14px;}}
.page-panel ul{{padding-left:20px;}}
.page-section-title{{font-size:clamp(27px,4vw,42px);letter-spacing:-1.5px;margin:0 0 25px;}}
.page-cta{{margin-top:24px;padding:35px;background:#1d2020;border:1px solid var(--border);border-radius:8px;}}
.page-cta h2{{font-size:30px;margin-bottom:14px;}}
.page-cta p{{color:var(--muted);margin-bottom:22px;}}
.faq-list{{display:grid;gap:12px;}}
.faq-list details{{background:var(--panel);border:1px solid var(--border);border-radius:7px;padding:21px 24px;}}
.faq-list summary{{font-weight:bold;cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:15px;}}
.faq-list summary:after{{content:"+";color:var(--accent);font-size:22px;}}
.faq-list details[open] summary:after{{content:"−";}}
.faq-list details p{{color:var(--muted);line-height:1.8;margin-top:15px;font-size:14px;}}
.contact-layout{{display:grid;grid-template-columns:1.1fr .9fr;gap:22px;}}
.contact-form{{display:grid;gap:15px;}}
.contact-form label{{display:grid;gap:7px;font-size:13px;color:#ddd;}}
.contact-form input,.contact-form textarea{{width:100%;background:#111216;border:1px solid var(--border);border-radius:5px;padding:14px;color:var(--text);font:inherit;}}
.contact-form textarea{{min-height:150px;resize:vertical;}}
.contact-form button{{border:0;cursor:pointer;font:inherit;}}
.contact-links{{display:grid;gap:13px;margin-top:18px;}}
.contact-links a{{display:block;padding:17px;border:1px solid var(--border);border-radius:6px;}}
.contact-links strong{{display:block;margin-bottom:4px;}}
.contact-links span{{font-size:13px;color:var(--muted);}}
.contact-note{{font-size:12px;color:var(--muted);line-height:1.7;margin-top:18px;}}
@media(max-width:760px){{.page-grid,.contact-layout{{grid-template-columns:1fr;}}.page-hero{{padding-top:65px;}}.page-content{{padding-top:45px;}}}}
</style>
</head>
<body id="top">
<header class="header">
<a class="logo" href="index.html">ZenTR<span>.</span></a>
<button class="menu-toggle" type="button" aria-label="Open navigation" aria-controls="site-navigation" aria-expanded="false"><span></span><span></span><span></span></button>
<nav class="primary-nav" id="site-navigation" aria-label="Main navigation">
<a href="demos.html" data-i18n="nav.demos">Designs</a>
<a href="services.html" data-i18n="nav.services">Services</a>
<a href="pricing.html" data-i18n="nav.pricing">Pricing</a>
<a href="about.html" data-i18n="nav.about">About</a>
<a href="faq.html" data-i18n="nav.faq">FAQ</a>
</nav>
<div class="header-actions">
<div class="language-menu">
<button id="language-button" type="button" aria-label="Choose language">🇦🇱</button>
<div id="language-options" class="language-options">
<button type="button" data-lang="sq">🇦🇱 Shqip</button>
<button type="button" data-lang="en">🇬🇧 English</button>
<button type="button" data-lang="tr">🇹🇷 Türkçe</button>
<button type="button" data-lang="sr">🇷🇸 Српски</button>
<button type="button" data-lang="ru">🇷🇺 Русский</button>
</div></div>
<a class="nav-button" href="contact.html" data-i18n="nav.contactPage">Contact</a>
</div></header>
<main>
{content}
</main>
<footer>
<a class="logo" href="index.html">ZenTR<span>.</span></a>
<span data-i18n="footer.copyright">© 2026 ZenTR Studio. All rights reserved.</span>
<a href="#top" data-i18n="footer.top">Back to top ↑</a>
</footer>
<script src="assets/js/app.js"></script>
</body></html>'''

about_content = '''
<section class="page-hero">
<div class="eyebrow" data-i18n="about.kicker">ABOUT ZENTR</div>
<h1 data-i18n="about.title">Digital ideas. Built with purpose.</h1>
<p data-i18n="about.intro">ZenTR Studio creates custom digital experiences for businesses and independent professionals across the Balkans.</p>
</section>
<section class="page-content">
<div class="page-grid">
<article class="page-panel"><h2 data-i18n="about.storyTitle">A name with a history. A studio with a direction.</h2><p data-i18n="about.story"></p></article>
<article class="page-panel"><h2 data-i18n="about.approachTitle">No generic templates. No unnecessary complexity.</h2><p data-i18n="about.approach"></p></article>
</div>
<div style="margin-top:55px">
<h2 class="page-section-title" data-i18n="about.servicesTitle">What we do</h2>
<div class="page-panel"><ul id="about-services"></ul></div>
</div>
<div class="page-grid" style="margin-top:18px">
<article class="page-panel"><h2 data-i18n="about.founderTitle">Creative and technical direction</h2><p data-i18n="about.founder"></p></article>
<article class="page-panel"><h2>01 / DELIVERY</h2><p data-i18n="about.delivery"></p></article>
</div>
<div class="page-cta"><h2 data-i18n="about.cta">Have a project in mind?</h2><a class="button primary" href="contact.html">Contact ZenTR ↗</a></div>
</section>
<script>
document.addEventListener("DOMContentLoaded", async () => {
 const lang = localStorage.getItem("nova-language") || "sq";
 try {
  const data = await fetch("locales/"+lang+".json").then(r=>r.json());
  const raw = data.about.services || "";
  document.getElementById("about-services").innerHTML = raw.split("|").map(x=>"<li>"+x.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]))+"</li>").join("");
 } catch(e) { console.error(e); }
});
</script>'''

faq_content = '''
<section class="page-hero">
<div class="eyebrow" data-i18n="faq.kicker">HELP & INFORMATION</div>
<h1 data-i18n="faq.title">Frequently asked questions</h1>
<p data-i18n="faq.intro">Straight answers about our services, pricing and process.</p>
</section>
<section class="page-content">
<div class="faq-list">
''' + "\n".join(
    f'<details><summary data-i18n="faq.q{i}"></summary><p data-i18n="faq.a{i}"></p></details>'
    for i in range(1,16)
) + '''
</div></section>'''

contact_content = '''
<section class="page-hero">
<div class="eyebrow" data-i18n="contact.kicker">GET IN TOUCH</div>
<h1 data-i18n="contact.title">Let's talk about your project.</h1>
<p data-i18n="contact.intro">Tell us what you are building. We will get back to you through WhatsApp.</p>
</section>
<section class="page-content">
<div class="contact-layout">
<div class="page-panel">
<form class="contact-form" id="contact-form">
<label><span data-i18n="contact.name">Full name</span><input name="name" required maxlength="100" autocomplete="name"></label>
<label><span data-i18n="contact.email">Email address</span><input name="email" type="email" required maxlength="150" autocomplete="email"></label>
<label><span data-i18n="contact.subject">Subject</span><input name="subject" required maxlength="150"></label>
<label><span data-i18n="contact.message">Your message</span><textarea name="message" required maxlength="3000"></textarea></label>
<button class="button primary" type="submit" data-i18n="contact.send">Continue to WhatsApp</button>
<p class="contact-note" data-i18n="contact.formNote">This form opens WhatsApp with your message. It does not store or email submissions.</p>
</form></div>
<aside class="page-panel">
<h2>ZenTR Studio</h2>
<p data-i18n="contact.intro">Tell us what you are building.</p>
<div class="contact-links">
<a href="https://wa.me/38349317381" target="_blank" rel="noopener noreferrer"><strong data-i18n="contact.whatsapp">WhatsApp</strong><span>+383 49 317 381</span></a>
<a href="https://instagram.com/mertx.rat" target="_blank" rel="noopener noreferrer"><strong data-i18n="contact.instagram">Instagram</strong><span>@mertx.rat</span></a>
<a href="mailto:info@zentrstudio.com"><strong>Email</strong><span>info@zentrstudio.com</span></a>
</div>
<p class="contact-note" data-i18n="contact.emailNote">Email contact will be activated when the domain goes live.</p>
<p class="contact-note" data-i18n="contact.office">No walk-in office. Contact us online.</p>
</aside>
</div></section>
<script>
document.addEventListener("DOMContentLoaded", () => {
 const form = document.getElementById("contact-form");
 if (!form) return;
 form.addEventListener("submit", event => {
  event.preventDefault();
  if (!form.reportValidity()) return;
  const d = new FormData(form);
  const body = [
   "ZenTR Studio — Project enquiry",
   "Name: "+d.get("name"),
   "Email: "+d.get("email"),
   "Subject: "+d.get("subject"),
   "",
   String(d.get("message"))
  ].join("\\n");
  const url = "https://wa.me/38349317381?text="+encodeURIComponent(body);
  window.open(url, "_blank", "noopener,noreferrer");
 });
});
</script>'''

pages = {
    "about.html": page("About ZenTR Studio", "Meet ZenTR Studio and discover our digital services across the Balkans.", "ABOUT ZENTR", "Digital ideas. Built with purpose.", "Custom digital experiences.", about_content, "about"),
    "faq.html": page("Frequently Asked Questions | ZenTR Studio", "Answers about services, pricing, payments and delivery.", "HELP & INFORMATION", "Frequently asked questions", "Straight answers about our services.", faq_content, "faq"),
    "contact.html": page("Contact ZenTR Studio", "Contact ZenTR Studio about web design and digital solutions.", "GET IN TOUCH", "Let's talk about your project.", "Tell us what you are building.", contact_content, "contact")
}
for filename, source in pages.items():
    (ROOT / filename).write_text(source, encoding="utf-8")

# Update navigation on the newly generated pages already contains all links.
# Add contact link to existing navs beside the main nav, only if missing.
for filename in nav_files:
    path = ROOT / filename
    if not path.exists():
        continue
    source = path.read_text(encoding="utf-8")
    if 'data-i18n="nav.contactPage"' not in source:
        source = source.replace(
            '</nav>',
            '<a href="contact.html" data-i18n="nav.contactPage">Contact</a>\n </nav>',
            1
        )
    path.write_text(source, encoding="utf-8")

# Tests
errors = []
for lang in LOCALES:
    try:
        json.loads((ROOT / f"locales/{lang}.json").read_text(encoding="utf-8"))
    except Exception as e:
        errors.append(f"{lang}.json: {e}")

for filename in pages:
    source = (ROOT / filename).read_text(encoding="utf-8")
    if source.count("<html") != 1 or "</html>" not in source:
        errors.append(f"{filename}: HTML document structure issue")
    if 'src="assets/js/app.js"' not in source:
        errors.append(f"{filename}: app.js missing")

pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
if "<strong>+€29</strong>" in pricing:
    errors.append("Pricing still contains old +€29 booking price")
if "<strong>+€19</strong>" not in pricing:
    errors.append("New +€19 booking price not found")

if errors:
    print("\nTEST FAILURES:")
    print("\n".join(errors))
    print("\nBackup:", BACKUP)
    sys.exit(1)

print("\nPHASE 1 COMPLETED")
print("Backup:", BACKUP)
print("Created:", ", ".join(pages))
print("Updated locale files:", ", ".join(LOCALES))
print("JSON validation: OK")
print("Page structure checks: OK")
print("Pricing check: OK")
print("\nNow run:")
print("git diff --check")
print("git status --short")
print("git diff --stat")
