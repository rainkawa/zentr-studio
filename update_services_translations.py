import json
from pathlib import Path

data = {
"tr": [
"Projenizi konuşalım ↗","Hizmetlerimizi keşfedin ↓","TASARIM · GELİŞTİRME · DİJİTAL VARLIK",
"İşletmeniz için internette gereken her şey.","İlk izlenimden müşterinin sizinle iletişime geçtiği ana kadar her detayın bir amacı var.",
"Markanıza özel","Her ekrana uyumlu","Müşterilerinize odaklı","Hedeflerinize göre",
"Özel Web Sitesi Tasarımı","İşletmenizin kimliğini yansıtan ve ziyaretçileri potansiyel müşterilere dönüştürmeye yardımcı olan profesyonel dijital alan.",
"Kurumsal web siteleri","Tanıtım sayfaları","Hizmet sayfaları","Fotoğraf galerileri",
"Responsive Web Deneyimi","Telefon, tablet ve bilgisayarlarda tutarlı ve rahat bir kullanım deneyimi.",
"Mobil öncelikli tasarım","Kolay gezinme","Okunabilir içerik",
"İletişim ve WhatsApp Entegrasyonu","Ziyaretçilerin soru sormasını, işletmenizi bulmasını ve sizinle iletişime geçmesini kolaylaştırın.",
"WhatsApp iletişimi","İletişim bölümleri","Google Haritalar",
"Online Rezervasyon Çözümleri","Müşterilerinize randevu taleplerini ve tercih ettikleri tarihleri kolayca iletebilecekleri bir sistem sunun.",
"Rezervasyon formları","Randevu bilgileri","Doğrudan iletişim",
"Online Sipariş","Ürünlerinizi veya menünüzü internette sergileyin ve müşterilerinizin WhatsApp üzerinden sipariş vermesini sağlayın.",
"Ürün sunumu","Dijital menüler","WhatsApp siparişleri",
"E-ticaret ve Online Mağazalar","Ürünlerinizi düzenli bir online mağazada sergileyin ve müşterilerinize özel bir alışveriş deneyimi sunun.",
"Ürün katalogları","Ürün sayfaları","Online mağaza",
"Web Sitesi Kurulumu ve Teknik Destek","Web sitenizin yayına hazırlanmasına yardımcı oluyor ve teslim ettiğimiz site için teknik destek sağlıyoruz.",
"Web sitesini yayına alma","Domain ve hosting kurulumu","Teknik yardım","Web sitesi sorunlarının çözümü",
"NASIL ÇALIŞIYORUZ","Net bir süreç. Özenli bir sonuç.","Keşif","İşletmenizi, hedef kitlenizi ve amaçlarınızı tanıyoruz.",
"Planlama ve Tasarım","Site yapısını, görsel yönünü ve içeriğini oluşturuyoruz.",
"Geliştirme","Web sitenizi farklı cihazlar için hazırlıyor ve geliştiriyoruz.",
"Yayınlama","Web sitenizi internette yayınlanmaya hazırlıyoruz."
],
"en": [
"Discuss your project ↗","Explore our services ↓","DESIGN · DEVELOPMENT · DIGITAL PRESENCE",
"Everything your business needs online.","From the first impression to the moment a customer contacts you, every detail has a purpose.",
"Made for your brand","Designed for every screen","Focused on your customers","Built around your goals",
"Custom Website Design","A professional digital home for your business, designed to communicate your identity and turn visitors into potential customers.",
"Business websites","Landing pages","Service pages","Image galleries",
"Responsive Web Experience","A consistent and comfortable experience across smartphones, tablets and desktop screens.",
"Mobile-first layouts","Easy navigation","Readable content",
"Contact & WhatsApp Integration","Make it easier for visitors to ask questions, find your business and start a conversation.",
"WhatsApp contact","Contact sections","Google Maps",
"Online Booking Solutions","Give customers a convenient way to send appointment requests and share their preferred dates and details.",
"Booking request forms","Appointment details","Direct contact",
"Online Ordering","Present your products or menu online and let customers send their orders directly through WhatsApp.",
"Product presentation","Digital menus","WhatsApp orders",
"E-commerce & Online Stores","Showcase your products in a structured online store and give customers a dedicated shopping experience.",
"Product catalogues","Product pages","Online storefronts",
"Website Setup & Technical Support","We help prepare your website for launch and provide technical support for the website we deliver.",
"Website publishing","Domain & hosting setup","Technical assistance","Website troubleshooting",
"HOW WE WORK","A clear process. A considered result.","Discovery","We learn about your business, audience and goals.",
"Planning & Design","We shape the structure, visual direction and content.",
"Development","We build and refine your website for different devices.",
"Launch","We prepare your website for its online launch."
],
"sq": [
"Diskuto projektin tuaj ↗","Eksploroni shërbimet ↓","DIZAJN · ZHVILLIM · PRANI DIGJITALE",
"Gjithçka që i duhet biznesit tuaj në internet.","Nga përshtypja e parë deri te kontakti me klientin, çdo detaj ka një qëllim.",
"Krijuar për markën tuaj","Për çdo ekran","Të fokusuar te klientët","Sipas objektivave tuaja",
"Dizajn i personalizuar i faqeve","Një prezencë profesionale digjitale që prezanton identitetin e biznesit tuaj dhe tërheq klientë potencialë.",
"Faqe biznesi","Faqe prezantuese","Faqe shërbimesh","Galeri fotografish",
"Përvojë responsive","Përvojë e përshtatshme në telefona, tableta dhe kompjuterë.",
"Dizajn për celularë","Navigim i lehtë","Përmbajtje e lexueshme",
"Kontakt dhe integrim WhatsApp","Lehtësoni pyetjet, gjetjen e biznesit dhe komunikimin me klientët.",
"Kontakt WhatsApp","Seksione kontakti","Google Maps",
"Rezervime online","Klientët mund të dërgojnë kërkesa për termine dhe datat e tyre të preferuara.",
"Formularë rezervimi","Detaje të termineve","Kontakt i drejtpërdrejtë",
"Porosi online","Paraqitni produktet ose menunë dhe pranoni porosi përmes WhatsApp.",
"Prezantim produktesh","Menu digjitale","Porosi WhatsApp",
"E-commerce dhe dyqane online","Paraqitni produktet në një dyqan online të organizuar.",
"Katalogë produktesh","Faqe produktesh","Dyqane online",
"Publikim faqeje dhe mbështetje teknike","Ndihmojmë në publikimin e faqes dhe ofrojmë mbështetje teknike për faqen e dorëzuar.",
"Publikimi i faqes","Konfigurimi domain dhe hosting","Ndihmë teknike","Zgjidhje problemesh",
"SI PUNOJMË","Proces i qartë. Rezultat i menduar.","Konsultimi","Mësojmë për biznesin, audiencën dhe qëllimet tuaja.",
"Planifikimi dhe dizajni","Përcaktojmë strukturën, pamjen dhe përmbajtjen.",
"Zhvillimi","Ndërtojmë faqen për pajisje të ndryshme.",
"Publikimi","Përgatisim faqen për publikim në internet."
],
"sr": [
"Razgovarajmo o projektu ↗","Pogledajte naše usluge ↓","DIZAJN · RAZVOJ · DIGITALNO PRISUSTVO",
"Sve što je vašem poslovanju potrebno na internetu.","Od prvog utiska do trenutka kada vas kupac kontaktira, svaki detalj ima svoju svrhu.",
"Kreirano za vaš brend","Prilagođeno svakom ekranu","Usmereno na kupce","U skladu sa vašim ciljevima",
"Prilagođen dizajn sajta","Profesionalno digitalno mesto koje predstavlja vaš identitet i pomaže da posetioci postanu potencijalni klijenti.",
"Poslovni sajtovi","Promotivne stranice","Stranice usluga","Galerije fotografija",
"Prilagodljivo korisničko iskustvo","Ujednačeno iskustvo na telefonima, tabletima i računarima.",
"Dizajn za mobilne uređaje","Jednostavna navigacija","Čitljiv sadržaj",
"Kontakt i WhatsApp integracija","Olakšajte posetiocima da postave pitanja, pronađu vaš posao i započnu razgovor.",
"WhatsApp kontakt","Kontakt sekcije","Google Maps",
"Online rezervacije","Omogućite kupcima da pošalju zahtev za termin i željeni datum.",
"Formulari za rezervacije","Detalji termina","Direktan kontakt",
"Online poručivanje","Predstavite proizvode ili meni i omogućite poručivanje putem WhatsApp-a.",
"Predstavljanje proizvoda","Digitalni meniji","WhatsApp porudžbine",
"E-trgovina i online prodavnice","Predstavite proizvode u organizovanoj online prodavnici.",
"Kompleti proizvoda","Stranice proizvoda","Online prodavnice",
"Postavljanje sajta i tehnička podrška","Pomažemo pri objavljivanju sajta i pružamo tehničku podršku za isporučeni sajt.",
"Objavljivanje sajta","Podešavanje domena i hostinga","Tehnička pomoć","Rešavanje problema",
"KAKO RADIMO","Jasan proces. Promišljen rezultat.","Upoznavanje","Upoznajemo vaše poslovanje, publiku i ciljeve.",
"Planiranje i dizajn","Oblikujemo strukturu, vizuelni pravac i sadržaj.",
"Razvoj","Izrađujemo i prilagođavamo sajt različitim uređajima.",
"Objavljivanje","Pripremamo sajt za objavljivanje na internetu."
],
"ru": [
"Обсудить ваш проект ↗","Посмотреть услуги ↓","ДИЗАЙН · РАЗРАБОТКА · ЦИФРОВОЕ ПРИСУТСТВИЕ",
"Всё необходимое вашему бизнесу в интернете.","От первого впечатления до обращения клиента — каждая деталь имеет значение.",
"Для вашего бренда","Для любого экрана","Для ваших клиентов","Для ваших целей",
"Индивидуальный дизайн сайта","Профессиональное цифровое пространство, которое представляет ваш бизнес и помогает превращать посетителей в потенциальных клиентов.",
"Сайты компаний","Презентационные страницы","Страницы услуг","Фотогалереи",
"Адаптивный веб-дизайн","Удобный интерфейс на смартфонах, планшетах и компьютерах.",
"Дизайн для мобильных устройств","Простая навигация","Удобный текст",
"Контакты и интеграция WhatsApp","Помогаем посетителям задавать вопросы, находить ваш бизнес и связываться с вами.",
"Связь через WhatsApp","Контактные разделы","Google Maps",
"Онлайн-бронирование","Клиенты могут отправлять запросы на запись и выбирать удобные даты.",
"Формы бронирования","Детали записи","Прямая связь",
"Онлайн-заказы","Представьте товары или меню и принимайте заказы через WhatsApp.",
"Представление товаров","Цифровые меню","Заказы WhatsApp",
"Электронная коммерция и интернет-магазины","Представьте товары в структурированном интернет-магазине.",
"Каталоги товаров","Страницы товаров","Интернет-магазины",
"Запуск сайта и техническая поддержка","Помогаем подготовить сайт к запуску и оказываем техническую поддержку созданного сайта.",
"Публикация сайта","Настройка домена и хостинга","Техническая помощь","Устранение неполадок",
"КАК МЫ РАБОТАЕМ","Понятный процесс. Продуманный результат.","Знакомство","Изучаем ваш бизнес, аудиторию и цели.",
"Планирование и дизайн","Разрабатываем структуру, визуальный стиль и содержание.",
"Разработка","Создаём и адаптируем сайт для разных устройств.",
"Запуск","Готовим сайт к публикации в интернете."
]
}

for lang, values in data.items():
    path = Path(f"locales/{lang}.json")
    obj = json.loads(path.read_text(encoding="utf-8"))
    page = obj.setdefault("services_page", {})
    for i, value in enumerate(values, start=22):
        page[f"k{i}"] = value
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{lang}: {len(values)} yeni çeviri eklendi.")

print("Tüm dil dosyaları güncellendi.")
