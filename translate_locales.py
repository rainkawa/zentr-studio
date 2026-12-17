import json
from pathlib import Path

translations = {
"en": {
"nav": {
"demos":"Designs","services":"Services","pricing":"Pricing","contact":"Get in touch ↗"
},
"hero": {
"eyebrow":"WEB DESIGN STUDIO · ZENTR",
"title":"Your business.<br>Our <span>digital</span><br>touch.",
"description":"We create modern, professional websites that help businesses stand out, attract customers and grow online.",
"button1":"Explore designs ↗","button2":"Contact",
"note":"DESIGNED FOR BUSINESSES THAT AIM HIGHER."
},
"trust": {
"design":"MODERN DESIGN","mobile":"MOBILE FRIENDLY",
"kosovo":"MADE FOR EVERY BUSINESS","pricing":"AFFORDABLE PRICES"
},
"demos": {
"eyebrow":"OUR PORTFOLIO","title":"Find your style.",
"description":"Explore our website designs. Every design can be customized for your business.",
"count":"08 DESIGNS"
},
"services": {
"eyebrow":"WHAT WE DO",
"title":"Everything your business needs<br>to move online.",
"website":{"title":"Website design","description":"Websites tailored to your brand and business."},
"booking":{"title":"Online booking","description":"Your customers can request appointments directly through your website."},
"orders":{"title":"Online ordering","description":"Your customers can browse products and place orders online."},
"support":{"title":"Technical support","description":"Technical assistance for the website we create for you."}
},
"pricing": {
"eyebrow":"SIMPLE PRICING",
"title":"Professional websites.<br>Affordable prices.",
"label":"STANDARD WEBSITE","oneTime":" / one-time payment",
"description":"A professional online presence for your business.",
"feature1":"✓ Custom website design","feature2":"✓ Mobile-friendly design",
"feature3":"✓ Contact and WhatsApp integration",
"feature4":"✓ Google Maps integration",
"feature5":"✓ Domain and hosting for 1 year",
"feature6":"✓ Ongoing technical support",
"button":"Get started ↗",
"note":"Additional services and renewal fees are priced separately.",
"booking":"Online booking","orders":"WhatsApp ordering system",
"store":"Full online store","storePrice":"Total prices starting from €269"
},
"contact": {
"eyebrow":"LET'S WORK TOGETHER",
"title":"Your new website<br>starts here.",
"description":"Tell us about your business. We'll help you find the design that suits you best.",
"button":"Contact via WhatsApp ↗",
"note":"ZENTR · WE WORK WITH BUSINESSES OF ALL TYPES"
},
"footer": {
"copyright":"© 2026 ZenTR Studio. All rights reserved.",
"top":"Back to top ↑"
},
"services_page": {
"k0":"Services","k1":"Digital solutions","k2":"for your business.",
"k3":"Everything you need to build a stronger online presence and attract more customers.",
"k4":"WHAT WE OFFER","k5":"Our services.",
"k6":"Business Websites","k7":"Modern websites tailored to your brand and customers.",
"k8":"Booking Systems","k9":"Let your customers request appointments online.",
"k10":"WhatsApp Ordering","k11":"Let customers browse products and order through WhatsApp.",
"k12":"Online Stores","k13":"Showcase and sell your products online.",
"k14":"Responsive Design","k15":"Websites optimized for phones, tablets and computers.",
"k16":"Technical Support","k17":"Technical support for your website.",
"k18":"HAVE A PROJECT IN MIND?","k19":"Let's build something great together.",
"k20":"Tell us about your business and what you need.",
"k21":"Contact ZenTR"
},
"pricing_page": {
"k0":"Pricing","k1":"Clear prices.","k2":"No surprises.",
"k3":"Professional websites and digital solutions at transparent prices.",
"k4":"OUR PRICES","k5":"Choose the solution that suits you.",
"k6":"One-time project fees. No monthly design charges.",
"k7":"Business Website","k8":"A professional online presence for your business.",
"k9":"START HERE","k10":"Custom website design","k11":"Mobile-friendly design",
"k12":"Domain and hosting for the first year","k13":"Contact and business information",
"k14":"Lifetime technical support","k15":"Online Booking",
"k16":"Let customers request appointments through your website.",
"k17":"Booking form","k18":"Customer contact details",
"k19":"WhatsApp Ordering","k20":"Make it easier for your customers to order products.",
"k21":"Product presentation","k22":"Orders sent through WhatsApp",
"k23":"Online Store","k24":"An online store to showcase and sell your products.",
"k25":"Online product catalogue","k26":"Product pages","k27":"Shopping experience",
"k28":"Custom project requirements","k29":"Choose this plan",
"k30":"Add to website","k31":"Discuss your project",
"k32":"Project scope and additional costs are confirmed before work begins.",
"k33":"READY TO GET STARTED?","k34":"Your business deserves a better website.",
"k35":"Contact ZenTR"
},
"demos_page": {
"k0":"Demos","k1":"Ideas designed","k2":"for your business.",
"k3":"Explore website concepts for different types of businesses. Every design can be adapted to your brand.",
"k4":"Website concepts.","k5":"Examples of what your business website could look like.",
"k6":"Restaurant","k7":"A modern restaurant website with menu and contact information.",
"k8":"Barbershop","k9":"A stylish website for barbers and grooming studios.",
"k10":"Local Business","k11":"A professional website to showcase your services.",
"k12":"Cafe & Coffee","k13":"A welcoming digital presence for cafes and coffee shops.",
"k14":"These are visual concepts, not actual customer websites.",
"k15":"Have an idea in mind?","k16":"Let's create a website that fits your business.",
"k17":"Start your project"
}
},

"sq": {
"nav": {
"demos":"Dizajnet","services":"Shërbimet","pricing":"Çmimet","contact":"Na kontaktoni ↗"
},
"hero": {
"eyebrow":"STUDIO E DIZAJNIT TË FAQEVE · ZENTR",
"title":"Biznesi juaj.<br>Prekja jonë <span>digjitale</span><br>për ju.",
"description":"Krijojmë uebfaqe moderne dhe profesionale që ndihmojnë bizneset të dallohen, të fitojnë klientë dhe të rriten në internet.",
"button1":"Eksploroni dizajnet ↗","button2":"Kontakt",
"note":"KRIJUAR PËR BIZNESE QË SYNOJNË MË SHUMË."
},
"trust": {
"design":"DIZAJN MODERN","mobile":"I PËRSHTATSHËM PËR TELEFONA",
"kosovo":"PËR TË GJITHA BIZNESET","pricing":"ÇMIME TË ARSYESHME"
},
"demos": {
"eyebrow":"PORTOFOLI YNË","title":"Gjeni stilin tuaj.",
"description":"Eksploroni dizajnet tona të uebfaqeve. Çdo dizajn mund të përshtatet për biznesin tuaj.",
"count":"08 DIZAJNE"
},
"services": {
"eyebrow":"ÇFARË BËJMË",
"title":"Gjithçka që i duhet biznesit tuaj<br>për të kaluar në internet.",
"website":{"title":"Dizajn i uebfaqeve","description":"Uebfaqe të përshtatura për markën dhe biznesin tuaj."},
"booking":{"title":"Rezervime online","description":"Klientët tuaj mund të kërkojnë termine drejtpërdrejt në uebfaqen tuaj."},
"orders":{"title":"Porosi online","description":"Klientët tuaj mund të shfletojnë produktet dhe të porosisin online."},
"support":{"title":"Mbështetje teknike","description":"Ndihmë teknike për uebfaqen që krijojmë për ju."}
},
"pricing": {
"eyebrow":"ÇMIME TË THJESHTA",
"title":"Uebfaqe profesionale.<br>Çmime të arsyeshme.",
"label":"UEBFAQE STANDARDE","oneTime":" / pagesë njëherëshe",
"description":"Prani profesionale në internet për biznesin tuaj.",
"feature1":"✓ Dizajn i personalizuar i uebfaqes",
"feature2":"✓ Dizajn i përshtatshëm për telefona",
"feature3":"✓ Integrim i kontaktit dhe WhatsApp",
"feature4":"✓ Integrim me Google Maps",
"feature5":"✓ Domen dhe hosting për 1 vit",
"feature6":"✓ Mbështetje teknike pa afat",
"button":"Filloni tani ↗",
"note":"Shërbimet shtesë dhe tarifat e rinovimit llogariten veçmas.",
"booking":"Rezervime online","orders":"Sistem porosish në WhatsApp",
"store":"Dyqan online i plotë","storePrice":"Çmimet totale fillojnë nga €269"
},
"contact": {
"eyebrow":"LE TË PUNOJMË SË BASHKU",
"title":"Uebfaqja juaj e re<br>fillon këtu.",
"description":"Na tregoni për biznesin tuaj. Ne do t'ju ndihmojmë të gjeni dizajnin më të përshtatshëm.",
"button":"Na kontaktoni në WhatsApp ↗",
"note":"ZENTR · PUNOJMË ME BIZNESE TË TË GJITHA LLOJEVE"
},
"footer": {
"copyright":"© 2026 ZenTR Studio. Të gjitha të drejtat e rezervuara.",
"top":"Kthehu në fillim ↑"
},
"services_page": {
"k0":"Shërbimet","k1":"Zgjidhje digjitale","k2":"për biznesin tuaj.",
"k3":"Gjithçka që ju nevojitet për një prani më të fortë në internet dhe për të tërhequr më shumë klientë.",
"k4":"ÇFARË OFROJMË","k5":"Shërbimet tona.",
"k6":"Uebfaqe për biznese","k7":"Uebfaqe moderne të përshtatura për markën dhe klientët tuaj.",
"k8":"Sisteme rezervimi","k9":"Lejoni klientët të kërkojnë termine online.",
"k10":"Porosi në WhatsApp","k11":"Lejoni klientët të shfletojnë produktet dhe të porosisin përmes WhatsApp.",
"k12":"Dyqane online","k13":"Prezantoni dhe shisni produktet tuaja online.",
"k14":"Dizajn responsive","k15":"Uebfaqe të përshtatura për telefona, tableta dhe kompjuterë.",
"k16":"Mbështetje teknike","k17":"Mbështetje teknike për uebfaqen tuaj.",
"k18":"KENI NJË PROJEKT NË MENDJE?","k19":"Le të krijojmë diçka të shkëlqyer së bashku.",
"k20":"Na tregoni për biznesin dhe nevojat tuaja.",
"k21":"Kontaktoni ZenTR"
},
"pricing_page": {
"k0":"Çmimet","k1":"Çmime të qarta.","k2":"Pa surpriza.",
"k3":"Uebfaqe profesionale dhe zgjidhje digjitale me çmime transparente.",
"k4":"ÇMIMET TONA","k5":"Zgjidhni zgjidhjen që ju përshtatet.",
"k6":"Pagesë njëherëshe për projektin. Pa tarifa mujore për dizajnin.",
"k7":"Uebfaqe për biznes","k8":"Prani profesionale në internet për biznesin tuaj.",
"k9":"FILLONI KËTU","k10":"Dizajn i personalizuar i uebfaqes",
"k11":"Dizajn i përshtatshëm për telefona",
"k12":"Domen dhe hosting për vitin e parë",
"k13":"Informacionet e kontaktit dhe biznesit",
"k14":"Mbështetje teknike gjatë gjithë jetës",
"k15":"Rezervime online",
"k16":"Lejoni klientët të kërkojnë termine përmes uebfaqes.",
"k17":"Formular rezervimi","k18":"Të dhënat e kontaktit të klientit",
"k19":"Porosi në WhatsApp","k20":"Lehtësoni porositjen e produkteve për klientët tuaj.",
"k21":"Prezantimi i produkteve","k22":"Porositë dërgohen përmes WhatsApp",
"k23":"Dyqan online","k24":"Dyqan online për prezantimin dhe shitjen e produkteve.",
"k25":"Katalog produktesh online","k26":"Faqe produktesh","k27":"Përvojë blerjeje",
"k28":"Kërkesa të personalizuara për projektin",
"k29":"Zgjidhni këtë plan","k30":"Shtojeni në uebfaqe",
"k31":"Diskutoni projektin tuaj",
"k32":"Përmbajtja e projektit dhe kostot shtesë konfirmohen para fillimit të punës.",
"k33":"GATI PËR TË FILLUAR?","k34":"Biznesi juaj meriton një uebfaqe më të mirë.",
"k35":"Kontaktoni ZenTR"
},
"demos_page": {
"k0":"Demo","k1":"Ide të krijuara","k2":"për biznesin tuaj.",
"k3":"Eksploroni konceptet e uebfaqeve për lloje të ndryshme biznesesh. Çdo dizajn mund të përshtatet me markën tuaj.",
"k4":"Konceptet e uebfaqeve.","k5":"Shembuj se si mund të duket uebfaqja e biznesit tuaj.",
"k6":"Restorant","k7":"Uebfaqe moderne restoranti me menu dhe informacione kontakti.",
"k8":"Berberhane","k9":"Uebfaqe elegante për berberë dhe studio kujdesi.",
"k10":"Biznes lokal","k11":"Uebfaqe profesionale për prezantimin e shërbimeve tuaja.",
"k12":"Kafene dhe kafe","k13":"Prani digjitale mikpritëse për kafene dhe dyqane kafeje.",
"k14":"Këto janë koncepte vizuale, jo uebfaqe reale të klientëve.",
"k15":"Keni një ide në mendje?","k16":"Le të krijojmë një uebfaqe që i përshtatet biznesit tuaj.",
"k17":"Filloni projektin"
}
},

"sr": {
"nav": {
"demos":"Primeri dizajna","services":"Usluge","pricing":"Cene","contact":"Kontaktirajte nas ↗"
},
"hero": {
"eyebrow":"STUDIO ZA WEB DIZAJN · ZENTR",
"title":"Vaš biznis.<br>Naš <span>digitalni</span><br>dodir.",
"description":"Kreiramo moderne i profesionalne sajtove koji pomažu preduzećima da se istaknu, privuku klijente i rastu na internetu.",
"button1":"Pogledajte dizajne ↗","button2":"Kontakt",
"note":"KREIRANO ZA BIZNISE KOJI ŽELE VIŠE."
},
"trust": {
"design":"MODERAN DIZAJN","mobile":"PRILAGOĐENO MOBILNIM UREĐAJIMA",
"kosovo":"ZA SVE VRSTE BIZNISA","pricing":"PRISTUPAČNE CENE"
},
"demos": {
"eyebrow":"NAŠ PORTFOLIO","title":"Pronađite svoj stil.",
"description":"Pogledajte naše dizajne sajtova. Svaki dizajn može biti prilagođen vašem poslovanju.",
"count":"08 DIZAJNA"
},
"services": {
"eyebrow":"ČIME SE BAVIMO",
"title":"Sve što je vašem biznisu potrebno<br>za prelazak na internet.",
"website":{"title":"Dizajn sajta","description":"Sajtovi prilagođeni vašem brendu i poslovanju."},
"booking":{"title":"Online zakazivanje","description":"Klijenti mogu direktno preko vašeg sajta da zatraže termin."},
"orders":{"title":"Online poručivanje","description":"Klijenti mogu pregledati proizvode i naručivati putem interneta."},
"support":{"title":"Tehnička podrška","description":"Tehnička pomoć za sajt koji izrađujemo za vas."}
},
"pricing": {
"eyebrow":"JEDNOSTAVNE CENE",
"title":"Profesionalni sajtovi.<br>Pristupačne cene.",
"label":"STANDARDNI SAJT","oneTime":" / jednokratno",
"description":"Profesionalno prisustvo vašeg poslovanja na internetu.",
"feature1":"✓ Dizajn sajta po meri","feature2":"✓ Prilagođeno mobilnim uređajima",
"feature3":"✓ Integracija kontakta i WhatsApp-a",
"feature4":"✓ Integracija Google mapa",
"feature5":"✓ Domen i hosting za 1 godinu",
"feature6":"✓ Doživotna tehnička podrška",
"button":"Započnite odmah ↗",
"note":"Dodatne usluge i naknade za obnovu naplaćuju se posebno.",
"booking":"Online zakazivanje","orders":"Sistem poručivanja putem WhatsApp-a",
"store":"Kompletna online prodavnica",
"storePrice":"Ukupne cene počinju od €269"
},
"contact": {
"eyebrow":"HAJDE DA SARAĐUJEMO",
"title":"Vaš novi sajt<br>počinje ovde.",
"description":"Recite nam nešto o svom poslovanju. Pomoći ćemo vam da pronađete dizajn koji vam najviše odgovara.",
"button":"Kontakt putem WhatsApp-a ↗",
"note":"ZENTR · SARAĐUJEMO SA SVIM VRSTAMA BIZNISA"
},
"footer": {
"copyright":"© 2026 ZenTR Studio. Sva prava zadržana.",
"top":"Nazad na vrh ↑"
},
"services_page": {
"k0":"Usluge","k1":"Digitalna rešenja","k2":"za vaš biznis.",
"k3":"Sve što vam je potrebno za snažnije prisustvo na internetu i privlačenje novih klijenata.",
"k4":"ŠTA NUDIMO","k5":"Naše usluge.",
"k6":"Poslovni sajtovi","k7":"Moderni sajtovi prilagođeni vašem brendu i klijentima.",
"k8":"Sistem rezervacija","k9":"Omogućite klijentima da zatraže termine online.",
"k10":"WhatsApp poručivanje","k11":"Klijenti mogu pregledati proizvode i poručivati putem WhatsApp-a.",
"k12":"Online prodavnice","k13":"Predstavite i prodajte svoje proizvode na internetu.",
"k14":"Responsive dizajn","k15":"Sajtovi prilagođeni telefonima, tabletima i računarima.",
"k16":"Tehnička podrška","k17":"Tehnička podrška za vaš sajt.",
"k18":"IMATE IDEJU ZA PROJEKAT?","k19":"Hajde da zajedno napravimo nešto sjajno.",
"k20":"Recite nam nešto o svom poslovanju i potrebama.",
"k21":"Kontaktirajte ZenTR"
},
"pricing_page": {
"k0":"Cene","k1":"Jasne cene.","k2":"Bez iznenađenja.",
"k3":"Profesionalni sajtovi i digitalna rešenja po transparentnim cenama.",
"k4":"NAŠE CENE","k5":"Izaberite rešenje koje vam odgovara.",
"k6":"Jednokratna cena projekta. Bez mesečnih naknada za dizajn.",
"k7":"Poslovni sajt","k8":"Profesionalno prisustvo vašeg poslovanja na internetu.",
"k9":"POČNITE OVDE","k10":"Dizajn sajta po meri",
"k11":"Dizajn prilagođen mobilnim uređajima",
"k12":"Domen i hosting za prvu godinu",
"k13":"Kontakt i poslovne informacije",
"k14":"Doživotna tehnička podrška",
"k15":"Online rezervacije",
"k16":"Omogućite klijentima da zatraže termine preko vašeg sajta.",
"k17":"Forma za rezervacije","k18":"Kontakt podaci klijenata",
"k19":"WhatsApp poručivanje","k20":"Olakšajte klijentima naručivanje proizvoda.",
"k21":"Predstavljanje proizvoda","k22":"Porudžbine putem WhatsApp-a",
"k23":"Online prodavnica","k24":"Online prodavnica za predstavljanje i prodaju proizvoda.",
"k25":"Online katalog proizvoda","k26":"Stranice proizvoda","k27":"Iskustvo kupovine",
"k28":"Posebni zahtevi projekta","k29":"Izaberite ovaj paket",
"k30":"Dodajte na sajt","k31":"Razgovarajmo o vašem projektu",
"k32":"Obim projekta i dodatni troškovi potvrđuju se pre početka rada.",
"k33":"SPREMNI DA POČNETE?","k34":"Vašem biznisu je potreban bolji sajt.",
"k35":"Kontaktirajte ZenTR"
},
"demos_page": {
"k0":"Demo","k1":"Ideje kreirane","k2":"za vaš biznis.",
"k3":"Pogledajte koncepte sajtova za različite vrste poslovanja. Svaki dizajn može se prilagoditi vašem brendu.",
"k4":"Koncepti sajtova.","k5":"Primeri kako bi sajt vašeg poslovanja mogao da izgleda.",
"k6":"Restoran","k7":"Moderan sajt restorana sa menijem i kontakt informacijama.",
"k8":"Berbernica","k9":"Moderan sajt za berbere i studije za negu.",
"k10":"Lokalni biznis","k11":"Profesionalan sajt za predstavljanje vaših usluga.",
"k12":"Kafić i kafa","k13":"Prijatan digitalni izgled za kafiće i prodavnice kafe.",
"k14":"Ovo su vizuelni koncepti, a ne stvarni sajtovi klijenata.",
"k15":"Imate ideju?","k16":"Napravimo sajt koji odgovara vašem poslovanju.",
"k17":"Pokrenite projekat"
}
},

"ru": {
"nav": {
"demos":"Примеры дизайна","services":"Услуги","pricing":"Цены","contact":"Связаться ↗"
},
"hero": {
"eyebrow":"СТУДИЯ ВЕБ-ДИЗАЙНА · ZENTR",
"title":"Ваш бизнес.<br>Наше <span>цифровое</span><br>решение.",
"description":"Мы создаём современные профессиональные сайты, которые помогают бизнесу выделяться, привлекать клиентов и развиваться в интернете.",
"button1":"Посмотреть дизайны ↗","button2":"Контакты",
"note":"СОЗДАНО ДЛЯ БИЗНЕСА, КОТОРЫЙ СТРЕМИТСЯ К БОЛЬШЕМУ."
},
"trust": {
"design":"СОВРЕМЕННЫЙ ДИЗАЙН","mobile":"АДАПТАЦИЯ ДЛЯ МОБИЛЬНЫХ",
"kosovo":"ДЛЯ ЛЮБОГО БИЗНЕСА","pricing":"ДОСТУПНЫЕ ЦЕНЫ"
},
"demos": {
"eyebrow":"НАШЕ ПОРТФОЛИО","title":"Найдите свой стиль.",
"description":"Ознакомьтесь с нашими дизайнами сайтов. Каждый вариант можно адаптировать под ваш бизнес.",
"count":"08 ДИЗАЙНОВ"
},
"services": {
"eyebrow":"ЧТО МЫ ДЕЛАЕМ",
"title":"Всё необходимое вашему бизнесу<br>для выхода в интернет.",
"website":{"title":"Дизайн сайтов","description":"Сайты, созданные с учётом вашего бренда и бизнеса."},
"booking":{"title":"Онлайн-запись","description":"Клиенты могут отправлять запросы на запись прямо через ваш сайт."},
"orders":{"title":"Онлайн-заказы","description":"Клиенты могут просматривать товары и оформлять заказы онлайн."},
"support":{"title":"Техническая поддержка","description":"Техническая помощь для сайта, который мы создаём для вас."}
},
"pricing": {
"eyebrow":"ПРОСТЫЕ ЦЕНЫ",
"title":"Профессиональные сайты.<br>Доступные цены.",
"label":"СТАНДАРТНЫЙ САЙТ","oneTime":" / разовый платёж",
"description":"Профессиональное присутствие вашего бизнеса в интернете.",
"feature1":"✓ Индивидуальный дизайн сайта",
"feature2":"✓ Адаптация для мобильных устройств",
"feature3":"✓ Интеграция контактов и WhatsApp",
"feature4":"✓ Интеграция Google Maps",
"feature5":"✓ Домен и хостинг на 1 год",
"feature6":"✓ Пожизненная техническая поддержка",
"button":"Начать сейчас ↗",
"note":"Дополнительные услуги и продление оплачиваются отдельно.",
"booking":"Онлайн-запись","orders":"Система заказов через WhatsApp",
"store":"Полноценный интернет-магазин",
"storePrice":"Общая стоимость начинается от €269"
},
"contact": {
"eyebrow":"ДАВАЙТЕ СОТРУДНИЧАТЬ",
"title":"Ваш новый сайт<br>начинается здесь.",
"description":"Расскажите нам о своём бизнесе. Мы поможем подобрать наиболее подходящий дизайн.",
"button":"Связаться через WhatsApp ↗",
"note":"ZENTR · МЫ РАБОТАЕМ С БИЗНЕСОМ ЛЮБОГО ТИПА"
},
"footer": {
"copyright":"© 2026 ZenTR Studio. Все права защищены.",
"top":"Наверх ↑"
},
"services_page": {
"k0":"Услуги","k1":"Цифровые решения","k2":"для вашего бизнеса.",
"k3":"Всё необходимое для сильного присутствия в интернете и привлечения новых клиентов.",
"k4":"ЧТО МЫ ПРЕДЛАГАЕМ","k5":"Наши услуги.",
"k6":"Сайты для бизнеса","k7":"Современные сайты с учётом вашего бренда и потребностей клиентов.",
"k8":"Системы бронирования","k9":"Позвольте клиентам записываться онлайн.",
"k10":"Заказы через WhatsApp","k11":"Клиенты смогут просматривать товары и заказывать через WhatsApp.",
"k12":"Интернет-магазины","k13":"Представляйте и продавайте свои товары онлайн.",
"k14":"Адаптивный дизайн","k15":"Сайты для телефонов, планшетов и компьютеров.",
"k16":"Техническая поддержка","k17":"Техническая поддержка вашего сайта.",
"k18":"ЕСТЬ ИДЕЯ ДЛЯ ПРОЕКТА?","k19":"Давайте создадим что-то отличное вместе.",
"k20":"Расскажите о вашем бизнесе и потребностях.",
"k21":"Связаться с ZenTR"
},
"pricing_page": {
"k0":"Цены","k1":"Понятные цены.","k2":"Без сюрпризов.",
"k3":"Профессиональные сайты и цифровые решения по прозрачным ценам.",
"k4":"НАШИ ЦЕНЫ","k5":"Выберите подходящее решение.",
"k6":"Разовая оплата проекта. Без ежемесячной платы за дизайн.",
"k7":"Сайт для бизнеса","k8":"Профессиональное присутствие вашего бизнеса в интернете.",
"k9":"НАЧНИТЕ ЗДЕСЬ","k10":"Индивидуальный дизайн сайта",
"k11":"Адаптация для мобильных устройств",
"k12":"Домен и хостинг на первый год",
"k13":"Контактная информация и данные бизнеса",
"k14":"Пожизненная техническая поддержка",
"k15":"Онлайн-бронирование",
"k16":"Позвольте клиентам записываться через ваш сайт.",
"k17":"Форма бронирования","k18":"Контактные данные клиентов",
"k19":"Заказы через WhatsApp","k20":"Упростите для клиентов заказ товаров.",
"k21":"Представление товаров","k22":"Отправка заказов через WhatsApp",
"k23":"Интернет-магазин","k24":"Магазин для представления и продажи ваших товаров.",
"k25":"Онлайн-каталог товаров","k26":"Страницы товаров","k27":"Удобный процесс покупки",
"k28":"Индивидуальные требования проекта","k29":"Выбрать этот план",
"k30":"Добавить к сайту","k31":"Обсудить ваш проект",
"k32":"Объём проекта и дополнительные расходы согласовываются до начала работы.",
"k33":"ГОТОВЫ НАЧАТЬ?","k34":"Ваш бизнес заслуживает лучшего сайта.",
"k35":"Связаться с ZenTR"
},
"demos_page": {
"k0":"Демо","k1":"Идеи, созданные","k2":"для вашего бизнеса.",
"k3":"Изучите концепции сайтов для разных типов бизнеса. Каждый дизайн можно адаптировать под ваш бренд.",
"k4":"Концепции сайтов.","k5":"Примеры того, как может выглядеть сайт вашего бизнеса.",
"k6":"Ресторан","k7":"Современный сайт ресторана с меню и контактной информацией.",
"k8":"Барбершоп","k9":"Стильный сайт для барбершопов и студий ухода.",
"k10":"Местный бизнес","k11":"Профессиональный сайт для презентации ваших услуг.",
"k12":"Кафе и кофе","k13":"Уютное цифровое представление кафе и кофеен.",
"k14":"Это визуальные концепции, а не реальные сайты клиентов.",
"k15":"У вас есть идея?","k16":"Создадим сайт, который подойдёт вашему бизнесу.",
"k17":"Начать проект"
}
}
}

def merge(target, source, prefix=""):
    for key, value in source.items():
        if key not in target:
            raise KeyError(f"Missing key: {prefix}{key}")
        if isinstance(value, dict):
            if not isinstance(target[key], dict):
                raise TypeError(f"Expected object: {prefix}{key}")
            merge(target[key], value, prefix + key + ".")
        else:
            target[key] = value

base_path = Path("locales/tr.json")
base = json.loads(base_path.read_text(encoding="utf-8"))

for lang, translated in translations.items():
    data = json.loads(json.dumps(base))
    merge(data, translated)
    output = Path("locales") / f"{lang}.json"
    output.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )
    print(f"{lang}.json güncellendi.")

print("Dört dil dosyası Türkçe yapısıyla eşitlendi.")
