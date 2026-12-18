import json
import re
import shutil
from pathlib import Path
from datetime import datetime

ROOT = Path(".")
LOCALES = ["sq", "en", "tr", "sr", "ru"]
BACKUP = ROOT / "backups" / ("v4.8-how-we-work-" + datetime.now().strftime("%Y%m%d-%H%M%S"))

translations = {
    "sq": {
        "nav.process": "Si punojmë",
        "seo.how-we-work": [
            "Si Punojmë | ZenTR Studio",
            "Njihuni me procesin e krijimit të faqes suaj: planifikimi, dizajni, zhvillimi, miratimi dhe publikimi."
        ],
        "how_work": {
            "eyebrow": "PROCESI YNË",
            "title": "Një proces i qartë.<br><span>Një rezultat i menduar.</span>",
            "intro": "Nga ideja juaj deri te publikimi i faqes, çdo projekt zhvillohet me komunikim të qartë, çmime fikse dhe hapa të përcaktuar.",
            "duration": "DERI NË 1 JAVË",
            "duration_desc": "Afati fillon pas pagesës fillestare prej 30%.",
            "fixed": "ÇMIM FIKS",
            "fixed_desc": "Çmimi përcaktohet sipas paketës së zgjedhur.",
            "steps_label": "HAPAT E PROJEKTIT",
            "steps_title": "Nga ideja deri te publikimi.",
            "step1_title": "Na tregoni idenë tuaj",
            "step1_desc": "Na shpjegoni çfarë lloj faqeje dëshironi, cilat funksione ju nevojiten dhe çfarë synoni të arrini me faqen tuaj.",
            "step2_title": "Planifikimi dhe dizajni",
            "step2_desc": "Diskutojmë strukturën, pamjen vizuale dhe drejtimin e dizajnit. Çdo detaj kryesor përcaktohet së bashku para fillimit të punës.",
            "step3_title": "Ofertë me çmim fiks",
            "step3_desc": "Sipas paketës dhe funksioneve të dakorduara, ju prezantojmë një çmim të qartë dhe fiks, pa paqartësi për koston e projektit.",
            "step4_title": "Mbledhja e materialeve",
            "step4_desc": "Para fillimit mbledhim tekstet, fotografitë, logon dhe informacionet e nevojshme për ndërtimin e faqes.",
            "step5_title": "Fillimi i projektit",
            "step5_desc": "Pas pranimit të materialeve dhe pagesës fillestare prej 30%, fillon zhvillimi. Afati ynë i punës është deri në një javë.",
            "step6_title": "Dizajni dhe zhvillimi",
            "step6_desc": "Përgatisim të gjithë faqen sipas marrëveshjes. Ju informojmë rregullisht gjatë fazave të dizajnit dhe zhvillimit.",
            "step7_title": "Prezantimi dhe ndryshimet",
            "step7_desc": "Ju prezantojmë faqen e përfunduar. Ndryshimet e dizajnit në projektin fillestar janë pa pagesë. Funksionet e reja dhe integrimet jashtë marrëveshjes tarifohen veçmas.",
            "step8_title": "Miratimi dhe pagesa përfundimtare",
            "step8_desc": "Pasi ta shqyrtoni dhe miratoni faqen, pagesa e mbetur prej 70% kryhet para publikimit online.",
            "step9_title": "Publikimi dhe dorëzimi",
            "step9_desc": "Lidhim domenin tuaj, konfigurojmë hostingun, SSL dhe parametrat e nevojshëm. Domeni regjistrohet në emrin tuaj, ndërsa konfigurimi dhe menaxhimi teknik i vitit të parë kryhen nga ZenTR.",
            "payment_title": "Pagesa e projektit",
            "payment_desc": "30% pagesë fillestare pas mbledhjes së materialeve. 70% e mbetur pas miratimit të faqes dhe para publikimit.",
            "revision_title": "Ndryshimet dhe funksionet shtesë",
            "revision_desc": "Ndryshimet e dizajnit gjatë krijimit fillestar janë pa pagesë. Funksione të reja, integrime shtesë dhe kërkesa jashtë paketës së dakorduar kanë kosto shtesë.",
            "support_title": "Mbështetja pas dorëzimit",
            "support_desc": "Gjatë vitit të parë, gabimet teknike, korrigjimet dhe ndryshimet e vogla janë pa pagesë. Kërkesat e mëdha dhe funksionet e reja tarifohen veçmas.",
            "domain_title": "Domeni dhe hosting",
            "domain_desc": "Domeni është pronë e klientit dhe regjistrohet në emrin e tij. ZenTR kujdeset për konfigurimin dhe menaxhimin teknik gjatë vitit të parë.",
            "cta_title": "Gati për të filluar projektin tuaj?",
            "cta_desc": "Na tregoni idenë tuaj dhe le të diskutojmë zgjidhjen e duhur për biznesin tuaj.",
            "cta_button": "Diskutoni projektin ↗",
            "footer_note": "DIZAJN I PERSONALIZUAR · PROCES TRANSPARENT"
        }
    },
    "en": {
        "nav.process": "How We Work",
        "seo.how-we-work": [
            "How We Work | ZenTR Studio",
            "Discover our website creation process: planning, design, development, approval and launch."
        ],
        "how_work": {
            "eyebrow": "OUR PROCESS",
            "title": "A clear process.<br><span>A considered result.</span>",
            "intro": "From your first idea to the website launch, every project follows a clear process built around communication, fixed pricing and defined steps.",
            "duration": "UP TO 1 WEEK",
            "duration_desc": "The timeline starts after the 30% initial payment.",
            "fixed": "FIXED PRICING",
            "fixed_desc": "Your price is determined by the package you choose.",
            "steps_label": "PROJECT WORKFLOW",
            "steps_title": "From idea to launch.",
            "step1_title": "Tell us about your idea",
            "step1_desc": "Describe the type of website you need, the features you want and what you aim to achieve with your online presence.",
            "step2_title": "Planning and design",
            "step2_desc": "We discuss the structure, visual direction and overall design. The key details are agreed together before development begins.",
            "step3_title": "A fixed-price proposal",
            "step3_desc": "Based on the selected package and agreed features, we provide a clear fixed price so you know the project cost in advance.",
            "step4_title": "Collecting your materials",
            "step4_desc": "Before work begins, we collect the required text, photographs, logo and business information needed to build your website.",
            "step5_title": "Project kickoff",
            "step5_desc": "Once all materials are received and the initial 30% payment is made, development begins. Our delivery timeline is up to one week.",
            "step6_title": "Design and development",
            "step6_desc": "We build the complete website according to the agreed scope. You receive regular updates throughout the design and development stages.",
            "step7_title": "Presentation and revisions",
            "step7_desc": "We present the completed website. Design revisions within the original project are free. New features and integrations outside the agreed scope are charged separately.",
            "step8_title": "Approval and final payment",
            "step8_desc": "After you review and approve the website, the remaining 70% payment is due before the website goes live.",
            "step9_title": "Launch and handover",
            "step9_desc": "We connect your domain and configure hosting, SSL and the required settings. The domain is registered in your name, while ZenTR handles the first year's technical setup and management.",
            "payment_title": "Project payment",
            "payment_desc": "30% initial payment after all materials are collected. The remaining 70% is paid after website approval and before launch.",
            "revision_title": "Revisions and additional features",
            "revision_desc": "Design changes during the initial build are free. New features, additional integrations and requests outside the agreed package may involve extra charges.",
            "support_title": "Support after delivery",
            "support_desc": "During the first year, technical errors, corrections and minor changes are free. Larger requests and new features are charged separately.",
            "domain_title": "Domain and hosting",
            "domain_desc": "The domain belongs to the client and is registered in their name. ZenTR handles the technical setup and management during the first year.",
            "cta_title": "Ready to start your project?",
            "cta_desc": "Tell us your idea and let's discuss the right solution for your business.",
            "cta_button": "Discuss your project ↗",
            "footer_note": "CUSTOM DESIGN · TRANSPARENT PROCESS"
        }
    },
    "tr": {
        "nav.process": "Nasıl Çalışıyoruz",
        "seo.how-we-work": [
            "Nasıl Çalışıyoruz | ZenTR Studio",
            "Web sitesi yapım sürecimizi keşfedin: planlama, tasarım, geliştirme, onay ve yayına alma."
        ],
        "how_work": {
            "eyebrow": "ÇALIŞMA SÜRECİMİZ",
            "title": "Net bir süreç.<br><span>Özenle hazırlanmış bir sonuç.</span>",
            "intro": "İlk fikrinizden web sitenizin yayına alınmasına kadar her proje; açık iletişim, sabit fiyatlandırma ve belirli aşamalarla ilerler.",
            "duration": "EN FAZLA 1 HAFTA",
            "duration_desc": "Süreç %30 ön ödeme yapıldığında başlar.",
            "fixed": "SABİT FİYAT",
            "fixed_desc": "Fiyat, seçtiğiniz pakete göre belirlenir.",
            "steps_label": "PROJE AŞAMALARI",
            "steps_title": "Fikirden yayına.",
            "step1_title": "Bize fikrinizi anlatın",
            "step1_desc": "Nasıl bir web sitesi istediğinizi, hangi özelliklere ihtiyaç duyduğunuzu ve internet üzerindeki hedeflerinizi bize anlatın.",
            "step2_title": "Planlama ve tasarım",
            "step2_desc": "Site yapısını, görsel tarzı ve tasarım yönünü birlikte belirleriz. Geliştirme başlamadan önce temel detaylar netleştirilir.",
            "step3_title": "Sabit fiyat teklifi",
            "step3_desc": "Seçilen pakete ve üzerinde anlaşılan özelliklere göre size net ve sabit bir fiyat sunarız. Böylece proje maliyetini önceden bilirsiniz.",
            "step4_title": "Gerekli materyallerin toplanması",
            "step4_desc": "Çalışmaya başlamadan önce site için gerekli metinleri, fotoğrafları, logoyu ve işletme bilgilerini toplarız.",
            "step5_title": "Projenin başlaması",
            "step5_desc": "Gerekli materyaller tamamlanıp %30 ön ödeme alındığında geliştirme başlar. Teslim süremiz en fazla bir haftadır.",
            "step6_title": "Tasarım ve geliştirme",
            "step6_desc": "Anlaşılan kapsam doğrultusunda sitenin tamamını hazırlarız. Tasarım ve geliştirme aşamalarında sizi düzenli olarak bilgilendiririz.",
            "step7_title": "Sunum ve revizyonlar",
            "step7_desc": "Tamamlanan siteyi size sunarız. İlk yapım kapsamındaki tasarım değişiklikleri ücretsizdir. Yeni özellikler ve anlaşma dışındaki entegrasyonlar ayrıca ücretlendirilir.",
            "step8_title": "Onay ve son ödeme",
            "step8_desc": "Siteyi inceleyip onayladıktan sonra kalan %70 ödeme, site yayına alınmadan önce yapılır.",
            "step9_title": "Yayına alma ve teslim",
            "step9_desc": "Domain bağlantısını yapar, hosting, SSL ve gerekli ayarları kurarız. Domain sizin adınıza kayıt edilir; ilk yılın teknik kurulum ve yönetimini ZenTR üstlenir.",
            "payment_title": "Proje ödemesi",
            "payment_desc": "Gerekli materyaller toplandıktan sonra %30 ön ödeme alınır. Kalan %70, site onaylandıktan sonra ve yayına alınmadan önce ödenir.",
            "revision_title": "Revizyonlar ve ek özellikler",
            "revision_desc": "İlk yapım sürecindeki tasarım değişiklikleri ücretsizdir. Yeni özellikler, ek entegrasyonlar ve anlaşılan paketin dışındaki talepler ek ücrete tabidir.",
            "support_title": "Teslim sonrası destek",
            "support_desc": "İlk yıl teknik hatalar, düzeltmeler ve basit değişiklikler ücretsizdir. Kapsamlı talepler ve yeni özellikler ayrıca ücretlendirilir.",
            "domain_title": "Domain ve hosting",
            "domain_desc": "Domain müşterinin mülkiyetindedir ve kendi adına kayıt edilir. İlk yıl teknik kurulum ve yönetim ZenTR tarafından yapılır.",
            "cta_title": "Projenize başlamaya hazır mısınız?",
            "cta_desc": "Bize fikrinizi anlatın, işletmeniz için doğru çözümü birlikte belirleyelim.",
            "cta_button": "Projenizi konuşalım ↗",
            "footer_note": "ÖZEL TASARIM · ŞEFFAF SÜREÇ"
        }
    },
    "sr": {
        "nav.process": "Kako radimo",
        "seo.how-we-work": [
            "Kako radimo | ZenTR Studio",
            "Upoznajte proces izrade vašeg sajta: planiranje, dizajn, razvoj, odobrenje i objavljivanje."
        ],
        "how_work": {
            "eyebrow": "NAŠ PROCES",
            "title": "Jasan proces.<br><span>Pažljivo osmišljen rezultat.</span>",
            "intro": "Od vaše prve ideje do objavljivanja sajta, svaki projekat prati jasan proces zasnovan na komunikaciji, fiksnim cenama i definisanim koracima.",
            "duration": "DO 1 NEDELJE",
            "duration_desc": "Rok počinje nakon uplate početnih 30%.",
            "fixed": "FIKSNA CENA",
            "fixed_desc": "Cena se određuje prema izabranom paketu.",
            "steps_label": "TOK PROJEKTA",
            "steps_title": "Od ideje do objavljivanja.",
            "step1_title": "Predstavite nam svoju ideju",
            "step1_desc": "Objasnite kakav sajt želite, koje funkcije su vam potrebne i šta želite da postignete svojim prisustvom na internetu.",
            "step2_title": "Planiranje i dizajn",
            "step2_desc": "Zajedno dogovaramo strukturu, vizuelni pravac i izgled sajta. Glavni detalji se definišu pre početka razvoja.",
            "step3_title": "Ponuda sa fiksnom cenom",
            "step3_desc": "Na osnovu izabranog paketa i dogovorenih funkcija predstavljamo jasnu fiksnu cenu projekta.",
            "step4_title": "Prikupljanje materijala",
            "step4_desc": "Pre početka rada prikupljamo tekstove, fotografije, logo i poslovne informacije potrebne za izradu sajta.",
            "step5_title": "Početak projekta",
            "step5_desc": "Kada su svi materijali prikupljeni i uplaćeno početnih 30%, razvoj počinje. Rok za izradu je do jedne nedelje.",
            "step6_title": "Dizajn i razvoj",
            "step6_desc": "Izrađujemo ceo sajt prema dogovorenom obimu. Redovno vas obaveštavamo tokom dizajna i razvoja.",
            "step7_title": "Predstavljanje i izmene",
            "step7_desc": "Predstavljamo vam završen sajt. Izmene dizajna u okviru početnog projekta su besplatne. Nove funkcije i integracije van dogovorenog obima dodatno se naplaćuju.",
            "step8_title": "Odobrenje i završna uplata",
            "step8_desc": "Nakon što pregledate i odobrite sajt, preostalih 70% plaća se pre objavljivanja.",
            "step9_title": "Objavljivanje i predaja",
            "step9_desc": "Povezujemo domen i podešavamo hosting, SSL i potrebne postavke. Domen se registruje na vaše ime, a ZenTR obavlja tehničko podešavanje i upravljanje tokom prve godine.",
            "payment_title": "Plaćanje projekta",
            "payment_desc": "Početnih 30% plaća se nakon prikupljanja svih materijala. Preostalih 70% nakon odobrenja sajta, pre objavljivanja.",
            "revision_title": "Izmene i dodatne funkcije",
            "revision_desc": "Izmene dizajna tokom početne izrade su besplatne. Nove funkcije, dodatne integracije i zahtevi van dogovorenog paketa dodatno se naplaćuju.",
            "support_title": "Podrška nakon isporuke",
            "support_desc": "Tokom prve godine, tehničke greške, ispravke i manje izmene su besplatne. Veći zahtevi i nove funkcije dodatno se naplaćuju.",
            "domain_title": "Domen i hosting",
            "domain_desc": "Domen pripada klijentu i registruje se na njegovo ime. ZenTR obavlja tehničko podešavanje i upravljanje tokom prve godine.",
            "cta_title": "Spremni da započnete projekat?",
            "cta_desc": "Predstavite nam svoju ideju i zajedno ćemo pronaći pravo rešenje za vaše poslovanje.",
            "cta_button": "Razgovarajmo o projektu ↗",
            "footer_note": "JEDINSTVEN DIZAJN · TRANSPARENTAN PROCES"
        }
    },
    "ru": {
        "nav.process": "Как мы работаем",
        "seo.how-we-work": [
            "Как мы работаем | ZenTR Studio",
            "Узнайте о процессе создания сайта: планирование, дизайн, разработка, согласование и запуск."
        ],
        "how_work": {
            "eyebrow": "НАШ ПРОЦЕСС",
            "title": "Понятный процесс.<br><span>Продуманный результат.</span>",
            "intro": "От первой идеи до запуска сайта каждый проект проходит по чётким этапам с прозрачной коммуникацией и фиксированной стоимостью.",
            "duration": "ДО 1 НЕДЕЛИ",
            "duration_desc": "Срок начинается после внесения первоначальных 30%.",
            "fixed": "ФИКСИРОВАННАЯ ЦЕНА",
            "fixed_desc": "Стоимость зависит от выбранного пакета.",
            "steps_label": "ЭТАПЫ ПРОЕКТА",
            "steps_title": "От идеи до запуска.",
            "step1_title": "Расскажите о своей идее",
            "step1_desc": "Опишите, какой сайт вам нужен, какие функции необходимы и каких целей вы хотите достичь в интернете.",
            "step2_title": "Планирование и дизайн",
            "step2_desc": "Вместе определяем структуру, визуальное направление и стиль сайта. Основные детали согласовываются до начала разработки.",
            "step3_title": "Предложение с фиксированной ценой",
            "step3_desc": "На основе выбранного пакета и согласованных функций мы предлагаем понятную фиксированную стоимость проекта.",
            "step4_title": "Сбор материалов",
            "step4_desc": "До начала работы собираем необходимые тексты, фотографии, логотип и информацию о вашем бизнесе.",
            "step5_title": "Начало проекта",
            "step5_desc": "После получения всех материалов и первоначальной оплаты 30% начинается разработка. Срок выполнения — до одной недели.",
            "step6_title": "Дизайн и разработка",
            "step6_desc": "Мы создаём весь сайт в соответствии с согласованным объёмом работ. Регулярно информируем вас о ходе дизайна и разработки.",
            "step7_title": "Презентация и правки",
            "step7_desc": "Представляем готовый сайт. Изменения дизайна в рамках первоначального проекта бесплатны. Новые функции и интеграции вне согласованного объёма оплачиваются отдельно.",
            "step8_title": "Согласование и окончательный платёж",
            "step8_desc": "После проверки и утверждения сайта оставшиеся 70% оплачиваются до его публикации.",
            "step9_title": "Запуск и передача",
            "step9_desc": "Подключаем домен, настраиваем хостинг, SSL и необходимые параметры. Домен регистрируется на ваше имя, а ZenTR выполняет техническую настройку и управление в течение первого года.",
            "payment_title": "Оплата проекта",
            "payment_desc": "Первоначальные 30% оплачиваются после сбора всех материалов. Оставшиеся 70% — после утверждения сайта и до публикации.",
            "revision_title": "Правки и дополнительные функции",
            "revision_desc": "Изменения дизайна в процессе первоначальной разработки бесплатны. Новые функции, дополнительные интеграции и запросы вне согласованного пакета оплачиваются отдельно.",
            "support_title": "Поддержка после передачи",
            "support_desc": "В течение первого года технические ошибки, исправления и небольшие изменения бесплатны. Масштабные запросы и новые функции оплачиваются отдельно.",
            "domain_title": "Домен и хостинг",
            "domain_desc": "Домен принадлежит клиенту и регистрируется на его имя. ZenTR выполняет техническую настройку и управление в течение первого года.",
            "cta_title": "Готовы начать свой проект?",
            "cta_desc": "Расскажите нам о своей идее, и мы вместе подберём подходящее решение для вашего бизнеса.",
            "cta_button": "Обсудить проект ↗",
            "footer_note": "ИНДИВИДУАЛЬНЫЙ ДИЗАЙН · ПРОЗРАЧНЫЙ ПРОЦЕСС"
        }
    }
}

def backup_file(path):
    path = Path(path)
    if path.exists():
        target = BACKUP / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)

def set_nested(obj, dotted, value):
    parts = dotted.split(".")
    current = obj
    for part in parts[:-1]:
        current = current.setdefault(part, {})
    current[parts[-1]] = value

def main():
    required = [
        Path("assets/js/app.js"),
        Path("assets/css/style.css"),
        Path("index.html"),
    ]
    missing = [str(p) for p in required if not p.exists()]
    if missing:
        raise SystemExit("Eksik gerekli dosyalar: " + ", ".join(missing))

    locale_data = {}
    for lang in LOCALES:
        path = Path("locales") / f"{lang}.json"
        if not path.exists():
            raise SystemExit(f"Locale dosyası bulunamadı: {path}")
        locale_data[lang] = json.loads(path.read_text(encoding="utf-8"))

    html_path = Path("how-we-work.html")
    backup_targets = [html_path]
    backup_targets += [Path("locales") / f"{lang}.json" for lang in LOCALES]

    for path in sorted(ROOT.glob("*.html")):
        content = path.read_text(encoding="utf-8")
        if 'id="site-navigation"' in content and 'href="how-we-work.html"' not in content:
            backup_targets.append(path)

    for path in backup_targets:
        backup_file(path)

    # Update all five translation files.
    for lang in LOCALES:
        data = locale_data[lang]
        pack = translations[lang]
        data.setdefault("nav", {})["process"] = pack["nav.process"]
        data.setdefault("seo", {})["how-we-work"] = pack["seo.how-we-work"]
        data["how_work"] = pack["how_work"]

        path = Path("locales") / f"{lang}.json"
        path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8"
        )

    # Add the new navigation item to existing pages.
    nav_link = '    <a href="how-we-work.html" data-i18n="nav.process">How We Work</a>\n'
    updated_pages = 0

    for path in sorted(ROOT.glob("*.html")):
        if path.name == "how-we-work.html":
            continue
        content = path.read_text(encoding="utf-8")
        if 'id="site-navigation"' not in content:
            continue
        if 'href="how-we-work.html"' in content:
            continue

        pattern = r'(\s*</nav>)'
        new_content, count = re.subn(pattern, "\n" + nav_link + r"\1", content, count=1)
        if count:
            path.write_text(new_content, encoding="utf-8")
            updated_pages += 1

    page = r'''<!DOCTYPE html>
<html lang="sq">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#101114">
<title>How We Work | ZenTR Studio</title>
<meta name="description" content="Discover our website creation process: planning, design, development, approval and launch.">
<meta name="robots" content="index,follow">
<meta name="author" content="ZenTR Studio">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="canonical" href="https://zentrstudio.com/how-we-work.html">
<link rel="icon" type="image/svg+xml" href="assets/images/favicon.svg">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ZenTR Studio">
<meta property="og:url" content="https://zentrstudio.com/how-we-work.html">
<meta property="og:title" content="How We Work | ZenTR Studio">
<meta property="og:description" content="Discover our website creation process from planning to launch.">
<meta property="og:image" content="https://zentrstudio.com/assets/images/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="assets/css/style.css">
<style>
.process-page{background:#101114;color:#f5f5f2;min-height:100vh;overflow:hidden}
.process-hero{position:relative;padding:112px 7% 78px;border-bottom:1px solid rgba(255,255,255,.09);background:radial-gradient(ellipse at 83% 28%,rgba(164,240,107,.10),transparent 34%),#101114}
.process-hero-inner,.process-content{max-width:1180px;margin:auto}
.process-eyebrow{display:flex;align-items:center;gap:12px;color:#a4f06b;font-size:10px;font-weight:700;letter-spacing:2.8px;margin-bottom:28px}
.process-eyebrow:before{content:"";width:27px;height:1px;background:#a4f06b}
.process-hero h1{font-size:clamp(46px,7vw,88px);line-height:1.04;letter-spacing:-4px;max-width:950px}
.process-hero h1 span{color:#a4f06b}
.process-intro{max-width:680px;color:#a5a6ad;font-size:16px;line-height:1.9;margin-top:25px}
.process-highlights{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;max-width:650px;margin-top:42px}
.process-highlight{border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.025);padding:20px 22px}
.process-highlight strong{display:block;color:#a4f06b;font-size:12px;letter-spacing:1.5px;margin-bottom:8px}
.process-highlight span{display:block;color:#aaaeb5;font-size:13px;line-height:1.7}
.process-content{padding:82px 7% 90px}
.process-section-label{color:#a4f06b;font-size:10px;font-weight:700;letter-spacing:2.5px;margin-bottom:17px}
.process-section-title{font-size:clamp(32px,4.5vw,52px);letter-spacing:-2px;margin-bottom:42px}
.process-timeline{position:relative;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.process-step{position:relative;min-height:190px;padding:27px 27px 25px;background:#17181d;border:1px solid rgba(255,255,255,.09);border-radius:7px;transition:border-color .25s,transform .25s}
.process-step:hover{border-color:rgba(164,240,107,.45);transform:translateY(-3px)}
.process-step-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:22px}
.process-step-number{font-size:12px;font-weight:700;color:#a4f06b;letter-spacing:1.5px}
.process-step-mark{width:30px;height:1px;background:rgba(164,240,107,.55)}
.process-step h3{font-size:19px;letter-spacing:-.4px;margin-bottom:11px}
.process-step p{font-size:13px;line-height:1.85;color:#a4a6ae}
.process-details{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:65px}
.process-detail{padding:26px;background:#17181d;border:1px solid rgba(255,255,255,.09);border-radius:7px}
.process-detail h3{font-size:17px;margin-bottom:11px}
.process-detail p{color:#a4a6ae;font-size:13px;line-height:1.85}
.process-cta{margin:0 7% 85px;padding:55px 7%;text-align:center;border:1px solid rgba(164,240,107,.2);background:radial-gradient(ellipse at 50% 0%,rgba(164,240,107,.10),transparent 65%),#15171a}
.process-cta h2{font-size:clamp(28px,4vw,43px);letter-spacing:-1.5px;margin-bottom:14px}
.process-cta p{max-width:570px;margin:0 auto 25px;color:#a4a6ae;font-size:14px;line-height:1.8}
.process-cta .button{display:inline-flex}
.process-bottom-note{display:block;margin-top:25px;color:#777d82;font-size:9px;letter-spacing:2px}
@media(max-width:760px){
 .process-hero{padding:78px 6% 55px}
 .process-hero h1{letter-spacing:-2.5px}
 .process-content{padding:58px 6% 65px}
 .process-timeline,.process-details{grid-template-columns:1fr}
 .process-step{min-height:0}
 .process-highlights{gap:9px}
 .process-highlight{padding:16px}
 .process-cta{margin:0 6% 60px;padding:40px 22px}
}
@media(max-width:420px){
 .process-highlights{grid-template-columns:1fr}
}
</style>
</head>
<body id="top" class="process-page">
<a class="skip-link" href="#main-content" data-i18n="accessibility.skipToContent">Skip to main content</a>
<header class="header">
  <a class="logo" href="index.html">ZenTR<span>.</span></a>
  <button class="menu-toggle" type="button" aria-label="Open navigation" aria-controls="site-navigation" aria-expanded="false">
    <span></span><span></span><span></span>
  </button>
  <nav class="primary-nav" id="site-navigation" aria-label="Main navigation">
    <a href="demos.html" data-i18n="nav.demos">Designs</a>
    <a href="services.html" data-i18n="nav.services">Services</a>
    <a href="pricing.html" data-i18n="nav.pricing">Pricing</a>
    <a href="about.html" data-i18n="nav.about">About</a>
    <a href="faq.html" data-i18n="nav.faq">FAQ</a>
    <a href="contact.html" data-i18n="nav.contactPage">Contact</a>
    <a href="how-we-work.html" data-i18n="nav.process" aria-current="page">How We Work</a>
  </nav>
  <div class="header-actions">
    <div class="language-menu">
      <button id="language-button" type="button" aria-label="Choose language" aria-controls="language-options" aria-haspopup="menu" aria-expanded="false">🇦🇱</button>
      <div id="language-options" class="language-options" role="menu" aria-label="Choose language" hidden="hidden">
        <button type="button" data-lang="sq" role="menuitem" tabindex="-1">🇦🇱 Shqip</button>
        <button type="button" data-lang="en" role="menuitem" tabindex="-1">🇬🇧 English</button>
        <button type="button" data-lang="tr" role="menuitem" tabindex="-1">🇹🇷 Türkçe</button>
        <button type="button" data-lang="sr" role="menuitem" tabindex="-1">🇷🇸 Српски</button>
        <button type="button" data-lang="ru" role="menuitem" tabindex="-1">🇷🇺 Русский</button>
      </div>
    </div>
    <a class="nav-button" href="https://wa.me/38349317381" target="_blank" rel="noopener noreferrer" data-i18n="nav.contact">Get in touch ↗</a>
  </div>
</header>

<main id="main-content" tabindex="-1">
<section class="process-hero">
  <div class="process-hero-inner">
    <div class="process-eyebrow" data-i18n="how_work.eyebrow">OUR PROCESS</div>
    <h1 data-i18n-html="how_work.title">A clear process.<br><span>A considered result.</span></h1>
    <p class="process-intro" data-i18n="how_work.intro">From your first idea to the website launch, every project follows a clear process.</p>
    <div class="process-highlights">
      <div class="process-highlight">
        <strong data-i18n="how_work.duration">UP TO 1 WEEK</strong>
        <span data-i18n="how_work.duration_desc">The timeline starts after the 30% initial payment.</span>
      </div>
      <div class="process-highlight">
        <strong data-i18n="how_work.fixed">FIXED PRICING</strong>
        <span data-i18n="how_work.fixed_desc">Your price is determined by the package you choose.</span>
      </div>
    </div>
  </div>
</section>

<section class="process-content">
  <div class="process-section-label" data-i18n="how_work.steps_label">PROJECT WORKFLOW</div>
  <h2 class="process-section-title" data-i18n="how_work.steps_title">From idea to launch.</h2>

  <div class="process-timeline">
    <article class="process-step">
      <div class="process-step-top"><span class="process-step-number">01</span><span class="process-step-mark"></span></div>
      <h3 data-i18n="how_work.step1_title">Tell us about your idea</h3>
      <p data-i18n="how_work.step1_desc">Describe the type of website you need.</p>
    </article>
    <article class="process-step">
      <div class="process-step-top"><span class="process-step-number">02</span><span class="process-step-mark"></span></div>
      <h3 data-i18n="how_work.step2_title">Planning and design</h3>
      <p data-i18n="how_work.step2_desc">We discuss the structure and visual direction.</p>
    </article>
    <article class="process-step">
      <div class="process-step-top"><span class="process-step-number">03</span><span class="process-step-mark"></span></div>
      <h3 data-i18n="how_work.step3_title">A fixed-price proposal</h3>
      <p data-i18n="how_work.step3_desc">We provide a clear fixed price.</p>
    </article>
    <article class="process-step">
      <div class="process-step-top"><span class="process-step-number">04</span><span class="process-step-mark"></span></div>
      <h3 data-i18n="how_work.step4_title">Collecting your materials</h3>
      <p data-i18n="how_work.step4_desc">We collect the required content and information.</p>
    </article>
    <article class="process-step">
      <div class="process-step-top"><span class="process-step-number">05</span><span class="process-step-mark"></span></div>
      <h3 data-i18n="how_work.step5_title">Project kickoff</h3>
      <p data-i18n="how_work.step5_desc">Development begins after the materials and 30% payment.</p>
    </article>
    <article class="process-step">
      <div class="process-step-top"><span class="process-step-number">06</span><span class="process-step-mark"></span></div>
      <h3 data-i18n="how_work.step6_title">Design and development</h3>
      <p data-i18n="how_work.step6_desc">We build the website and keep you updated.</p>
    </article>
    <article class="process-step">
      <div class="process-step-top"><span class="process-step-number">07</span><span class="process-step-mark"></span></div>
      <h3 data-i18n="how_work.step7_title">Presentation and revisions</h3>
      <p data-i18n="how_work.step7_desc">We present the completed website and make agreed revisions.</p>
    </article>
    <article class="process-step">
      <div class="process-step-top"><span class="process-step-number">08</span><span class="process-step-mark"></span></div>
      <h3 data-i18n="how_work.step8_title">Approval and final payment</h3>
      <p data-i18n="how_work.step8_desc">The remaining payment is made before launch.</p>
    </article>
    <article class="process-step">
      <div class="process-step-top"><span class="process-step-number">09</span><span class="process-step-mark"></span></div>
      <h3 data-i18n="how_work.step9_title">Launch and handover</h3>
      <p data-i18n="how_work.step9_desc">We configure your domain, hosting and SSL.</p>
    </article>
  </div>

  <div class="process-details">
    <article class="process-detail">
      <h3 data-i18n="how_work.payment_title">Project payment</h3>
      <p data-i18n="how_work.payment_desc">30% initial payment and 70% before launch.</p>
    </article>
    <article class="process-detail">
      <h3 data-i18n="how_work.revision_title">Revisions and additional features</h3>
      <p data-i18n="how_work.revision_desc">Initial design revisions are free. New features are charged separately.</p>
    </article>
    <article class="process-detail">
      <h3 data-i18n="how_work.support_title">Support after delivery</h3>
      <p data-i18n="how_work.support_desc">Technical errors and minor changes are free during the first year.</p>
    </article>
    <article class="process-detail">
      <h3 data-i18n="how_work.domain_title">Domain and hosting</h3>
      <p data-i18n="how_work.domain_desc">The domain belongs to the client. ZenTR handles first-year setup.</p>
    </article>
  </div>
</section>

<section class="process-cta">
  <h2 data-i18n="how_work.cta_title">Ready to start your project?</h2>
  <p data-i18n="how_work.cta_desc">Tell us your idea and let's discuss the right solution for your business.</p>
  <a class="button primary" href="https://wa.me/38349317381" target="_blank" rel="noopener noreferrer" data-i18n="how_work.cta_button">Discuss your project ↗</a>
  <span class="process-bottom-note" data-i18n="how_work.footer_note">CUSTOM DESIGN · TRANSPARENT PROCESS</span>
</section>
</main>

<footer>
  <a class="logo" href="index.html">ZenTR<span>.</span></a>
  <span data-i18n="footer.copyright">© 2026 ZenTR Studio. All rights reserved.</span>
  <a href="#top" data-i18n="footer.top">Back to top ↑</a>
</footer>
<script src="assets/js/app.js"></script>
</body>
</html>
'''

    html_path.write_text(page, encoding="utf-8")

    # Validate all translation keys and generated page references.
    for lang in LOCALES:
        data = json.loads((Path("locales") / f"{lang}.json").read_text(encoding="utf-8"))
        assert data["nav"]["process"]
        assert data["how_work"]["step9_desc"]
        assert len(data["seo"]["how-we-work"]) == 2

    check = html_path.read_text(encoding="utf-8")
    assert check.count('data-i18n="how_work.') >= 20
    assert 'src="assets/js/app.js"' in check
    assert 'id="language-options"' in check
    assert 'id="site-navigation"' in check

    print("\n===== V4.8 HOW WE WORK =====")
    print("Yeni sayfa: how-we-work.html")
    print("Dil dosyalari: 5/5 guncellendi")
    print(f"Mevcut sayfalara navigasyon eklendi: {updated_pages}")
    print("SEO: title, description, canonical, OG")
    print("Mobil tasarim: eklendi")
    print("Yedek klasoru:", BACKUP)
    print("\nTum JSON ve temel HTML kontrolleri basarili.")
    print("Git commit veya push yapilmadi.")

if __name__ == "__main__":
    main()
