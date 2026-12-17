from pathlib import Path
from datetime import datetime
import json
import re
import shutil
import subprocess
import sys

ROOT = Path.cwd()

LANGS = ["sq", "en", "tr", "sr", "ru"]

FILES = [
    "index.html",
    "services.html",
    "pricing.html",
    "contact.html",
    "about.html",
    "assets/js/app.js",
    "assets/css/style.css",
    *[f"locales/{lang}.json" for lang in LANGS],
]

def stop(message):
    raise RuntimeError(message)

def replace_once(content, old, new, label):
    count = content.count(old)
    if count != 1:
        stop(
            f"{label}: Beklenen metin 1 kez bulunmalıydı, "
            f"bulunan: {count}"
        )
    return content.replace(old, new, 1)

def replace_exact_count(content, old, new, expected, label):
    count = content.count(old)
    if count != expected:
        stop(
            f"{label}: Beklenen {expected}, bulunan {count}"
        )
    return content.replace(old, new)

def bump_translation_keys(content, first, last):
    counts = {n: 0 for n in range(first, last + 1)}

    pattern = re.compile(
        r'data-i18n="services_page\.k(\d+)"'
    )

    def convert(match):
        number = int(match.group(1))

        if first <= number <= last:
            counts[number] += 1
            return f'data-i18n="services_page.k{number + 1}"'

        return match.group(0)

    updated = pattern.sub(convert, content)

    for number, count in counts.items():
        if count != 1:
            stop(
                f"Services anahtarı k{number}: "
                f"1 kullanım bekleniyordu, {count} bulundu."
            )

    return updated

def flatten_keys(data, prefix=""):
    result = set()

    for key, value in data.items():
        path = f"{prefix}.{key}" if prefix else key

        if isinstance(value, dict):
            result.update(flatten_keys(value, path))
        else:
            result.add(path)

    return result

try:
    if not (ROOT / ".git").exists():
        stop("Git deposu bulunamadı. ~/web-studio içinde çalıştır.")

    for name in FILES:
        if not (ROOT / name).is_file():
            stop(f"Eksik dosya: {name}")

    original = {
        name: (ROOT / name).read_text(encoding="utf-8")
        for name in FILES
    }

    updated = dict(original)

    locales = {
        lang: json.loads(original[f"locales/{lang}.json"])
        for lang in LANGS
    }

    # --------------------------------------------------
    # 1. INDEX.HTML — FALLBACK METİNLERİ
    # --------------------------------------------------

    index = updated["index.html"]

    index_replacements = [
        (
            'data-i18n="nav.demos">Demos</a>',
            'data-i18n="nav.demos">Designs</a>'
        ),
        (
            'data-i18n="nav.contact">Let\'s talk ↗</a>',
            'data-i18n="nav.contact">Get in touch ↗</a>'
        ),
        (
            '<span data-i18n="trust.kosovo">MADE FOR KOSOVO</span>',
            '<span data-i18n="trust.kosovo">MADE FOR EVERY BUSINESS</span>'
        ),
        (
            '<span data-i18n="trust.pricing">FAIR PRICING</span>',
            '<span data-i18n="trust.pricing">AFFORDABLE PRICES</span>'
        ),
        (
            'needs to go online.',
            'to move online.'
        ),
        (
            '<p data-i18n="services.website.description">Custom websites built around your brand and business.</p>',
            '<p data-i18n="services.website.description">Websites tailored to your brand and business.</p>'
        ),
        (
            '<p data-i18n="services.booking.description">Let customers request appointments directly from your website.</p>',
            '<p data-i18n="services.booking.description">Your customers can request appointments directly through your website.</p>'
        ),
        (
            '<h3 data-i18n="services.orders.title">Online orders</h3>',
            '<h3 data-i18n="services.orders.title">Online ordering</h3>'
        ),
        (
            '<p data-i18n="services.orders.description">Let customers browse products and place orders online.</p>',
            '<p data-i18n="services.orders.description">Your customers can browse products and place orders online.</p>'
        ),
        (
            '<p data-i18n="services.support.description">Technical assistance for the website we build for you.</p>',
            '<p data-i18n="services.support.description">Technical assistance for the website we create for you.</p>'
        ),
        (
            'Fair prices.',
            'Affordable prices.'
        ),
        (
            '<span class="price-label" data-i18n="pricing.label">STANDARD WEBSITE</span>',
            '<span class="price-label" data-i18n="pricing.label">BUSINESS WEBSITE</span>'
        ),
        (
            'data-i18n="pricing.oneTime"> / one-time</span>',
            'data-i18n="pricing.oneTime"> / one-time payment</span>'
        ),
        (
            '<p data-i18n="pricing.description">A professional online presence for your business.</p>',
            '<p data-i18n="pricing.description">A professional presentation website for your business.</p>'
        ),
        (
            '<li data-i18n="pricing.feature1">✓ Custom website design</li>',
            '<li data-i18n="pricing.feature1">✓ Custom design tailored to your business</li>'
        ),
        (
            '<li data-i18n="pricing.feature2">✓ Mobile responsive</li>',
            '<li data-i18n="pricing.feature2">✓ Responsive design for all screens</li>'
        ),
        (
            '<li data-i18n="pricing.feature3">✓ Contact and WhatsApp integration</li>',
            '<li data-i18n="pricing.feature3">✓ Albanian and English (2 languages)</li>'
        ),
        (
            '<li data-i18n="pricing.feature4">✓ Google Maps integration</li>',
            '<li data-i18n="pricing.feature4">✓ SEO, WhatsApp and contact integration</li>'
        ),
        (
            '<li data-i18n="pricing.feature5">✓ Domain and hosting for 1 year</li>',
            '<li data-i18n="pricing.feature5">✓ Google Maps integration</li>'
        ),
        (
            '<small data-i18n="pricing.note"></small>',
            '<small data-i18n="pricing.note">First-year domain, hosting, SSL and technical support included. Renewals are paid separately from year two.</small>'
        ),
        (
            '<span data-i18n="pricing.booking">Online booking</span>',
            '<span data-i18n="pricing.booking">Online booking system</span>'
        ),
        (
            '<span data-i18n="pricing.orders">WhatsApp ordering</span>',
            '<span data-i18n="pricing.orders">WhatsApp ordering system</span>'
        ),
        (
            '<h2 data-i18n-html="contact.title">Your next website<br>starts here.</h2>',
            '<h2 data-i18n-html="contact.title">Let\'s talk about your project.</h2>'
        ),
        (
            'Contact us on WhatsApp ↗',
            'Contact via WhatsApp ↗'
        ),
        (
            '<div class="contact-note" data-i18n="contact.note">\n    KOSOVO · WORKING WITH LOCAL BUSINESSES\n  </div>',
            '<div class="contact-note" data-i18n="contact.note">\n    ZENTR · WE WORK WITH BUSINESSES OF ALL TYPES\n  </div>'
        ),
    ]

    for old, new in index_replacements:
        index = replace_once(index, old, new, "index.html")

    updated["index.html"] = index

    # --------------------------------------------------
    # 2. SERVICES.HTML — ANAHTAR EŞLEŞTİRMELERİ
    # --------------------------------------------------

    services = updated["services.html"]

    services = replace_once(
        services,
        '<h1 data-i18n-html="services_page.k1">More than a website.<br><span>A digital experience.</span></h1>',
        '<h1><span class="services-hero-heading-main" data-i18n="services_page.k1">Digital solutions</span><br><span data-i18n="services_page.k2">for your business.</span></h1>',
        "Services hero başlığı"
    )

    services = replace_once(
        services,
        'We create digital experiences that help businesses present themselves, connect with customers and grow online.',
        'Everything you need to build a stronger online presence and attract more customers.',
        "Services hero açıklaması"
    )

    services = replace_once(
        services,
        'data-i18n="services_page.k4">WHAT WE DO',
        'data-i18n="services_page.k4">WHAT WE OFFER',
        "Services section eyebrow"
    )

    services = replace_once(
        services,
        'data-i18n="services_page.k5">Everything your business needs online.',
        'data-i18n="services_page.k5">Our services.',
        "Services section heading"
    )

    # k25-k60 anahtarlarının her biri bir sonraki karşılığına taşınır.
    services = bump_translation_keys(services, 25, 60)

    # Teknik destek metnini doğru çeviriyle eşleştir.
    services = replace_once(
        services,
        '<p data-i18n="services_page.k62">We help prepare your website for launch and provide technical support for the website we deliver.</p>',
        '<p data-i18n="services_page.k62">First-year technical support covers technical issues with the delivered website and its installed features.</p>\n'
        '      <p data-i18n="services_page.k63">After the first year, technical support is available for a one-time fee when needed. New features and major changes are quoted separately.</p>',
        "Technical support açıklaması"
    )

    # HOW WE WORK etiketi k68 olarak kalır.
    # Ana başlık k69 olarak ayrı bir HTML çevirisi kullanır.
    services = replace_once(
        services,
        '<h2 data-i18n="services_page.k68">A clear process.<br><span>A considered result.</span></h2>',
        '<h2 data-i18n-html="services_page.k69">A clear process.<br><span>A considered result.</span></h2>',
        "Services process heading"
    )

    # Süreç kartları k70-k77 aralığına taşınır.
    services = bump_translation_keys(services, 69, 76)

    if services.count('data-i18n="services_page.k68"') != 1:
        stop("Services k68 etiketi tekil değil.")

    if services.count('data-i18n-html="services_page.k69"') != 1:
        stop("Services process başlığı k69 olarak bulunamadı.")

    if services.count('data-i18n="services_page.k63"') != 1:
        stop("Services k63 destek açıklaması eksik.")

    updated["services.html"] = services

    # --------------------------------------------------
    # 3. SERVICES CSS — BAŞLIK VURGUSU
    # --------------------------------------------------

    css = updated["assets/css/style.css"]

    css = replace_once(
        css,
        '.services-hero h1 span,.services-process h2 span { color:var(--accent); }',
        '.services-hero h1 span,.services-process h2 span { color:var(--accent); }\n'
        '.services-hero h1 .services-hero-heading-main { color:var(--text); }',
        "Services heading CSS"
    )

    updated["assets/css/style.css"] = css

    # --------------------------------------------------
    # 4. PRICING.HTML — ETİKETLER VE FALLBACK METİNLERİ
    # --------------------------------------------------

    pricing = updated["pricing.html"]

    pricing_replacements = [
        (
            'data-i18n="pricing_page.k72">ONE-TIME<br>PROJECT PRICING</span>',
            'data-i18n="pricing_page.k72">ONE-TIME PAYMENT</span>'
        ),
        (
            'data-i18n="pricing_page.k9">START HERE</span>',
            'data-i18n="pricing_page.k9">BUSINESS FOUNDATION</span>'
        ),
        (
            'data-i18n="pricing_page.k8">A professional online presence for your business.</p>',
            'data-i18n="pricing_page.k8">A professional presentation website that builds trust, explains your services and makes it easy for customers to contact your business.</p>'
        ),
        (
            'data-i18n="pricing_page.k81">A strong, professional starting point for your online presence.</p>',
            'data-i18n="pricing_page.k81">A professional digital identity for your business, built to present your services and earn customer confidence.</p>'
        ),
        (
            'data-i18n="pricing_page.k15">Online Booking</h3>',
            'data-i18n="pricing_page.k15">Online Booking System</h3>'
        ),
        (
            'data-i18n="pricing_page.k16">Let customers request appointments through your website.</p>',
            'data-i18n="pricing_page.k16">Let customers send appointment or reservation requests directly from your website.</p>'
        ),
        (
            'Added to your business website package',
            'Added to the €119 business website package'
        ),
        (
            'data-i18n="pricing_page.k17">Booking form</li>',
            'data-i18n="pricing_page.k17">Online appointment request form</li>'
        ),
        (
            'data-i18n="pricing_page.k18">Customer contact details</li>',
            'data-i18n="pricing_page.k18">Customer contact and appointment details</li>'
        ),
        (
            'data-i18n="pricing_page.k85">Appointment request details</li>',
            'data-i18n="pricing_page.k85">Appointment date, time and customer details</li>'
        ),
        (
            'data-i18n="pricing_page.k86">Direct enquiry flow</li>',
            'data-i18n="pricing_page.k86">Appointment request delivered to your chosen contact channel</li>'
        ),
        (
            'data-i18n="pricing_page.k19">WhatsApp Ordering</h3>',
            'data-i18n="pricing_page.k19">WhatsApp Order Redirect</h3>'
        ),
        (
            'data-i18n="pricing_page.k20">Make it easier for your customers to order products.</p>',
            'data-i18n="pricing_page.k20">Display products or menu items and send the customer\'s prepared order to your WhatsApp chat.</p>'
        ),
        (
            'data-i18n="pricing_page.k21">Product presentation</li>',
            'data-i18n="pricing_page.k21">Product or menu presentation</li>'
        ),
        (
            'data-i18n="pricing_page.k22">Orders sent through WhatsApp</li>',
            'data-i18n="pricing_page.k22">Prepared order message sent to WhatsApp</li>'
        ),
        (
            'data-i18n="pricing_page.k87">Clear product and order details</li>',
            'data-i18n="pricing_page.k87">Customer\'s selected products and order details</li>'
        ),
        (
            'data-i18n="pricing_page.k88">Direct customer contact</li>',
            'data-i18n="pricing_page.k88">WhatsApp redirection with a prepared order message</li>'
        ),
        (
            'data-i18n="pricing_page.k82">Ideal for salons, barbershops, studios and service businesses.</p>',
            'data-i18n="pricing_page.k82">Suitable for salons, barbershops, clinics, studios and service businesses.</p>'
        ),
        (
            'data-i18n="pricing_page.k83">A practical option for cafés, restaurants and product-based businesses.</p>',
            'data-i18n="pricing_page.k83">Suitable for restaurants, cafés and businesses that accept orders through WhatsApp.</p>'
        ),
        (
            'data-i18n="pricing_page.k24">An online store to showcase and sell your products.</p>',
            'data-i18n="pricing_page.k24">A dedicated online shop for businesses that want customers to browse products and place orders through a store experience.</p>'
        ),
        (
            'data-i18n="pricing_page.k80">Fixed price · First year included</small>',
            'data-i18n="pricing_page.k80">Fixed price · €269</small>'
        ),
    ]

    for old, new in pricing_replacements:
        if old == 'Added to your business website package':
            pricing = replace_exact_count(
                pricing, old, new, 2, "Pricing package note"
            )
        else:
            pricing = replace_once(pricing, old, new, "pricing.html")

    # İkinci eklenti kartının etiketi de dil değiştirir.
    pricing = replace_once(
        pricing,
        '<span class="pricing-label">OPTIONAL ADD-ON</span>',
        '<span class="pricing-label" data-i18n="pricing_page.k90">OPTIONAL ADD-ON</span>',
        "WhatsApp add-on label"
    )

    updated["pricing.html"] = pricing

    # --------------------------------------------------
    # 5. CONTACT.HTML — AYRI INTRO ANAHTARI
    # --------------------------------------------------

    contact = updated["contact.html"]

    contact = replace_once(
        contact,
        '<p data-i18n="contact.intro">Tell us what you are building.</p>',
        '<p data-i18n="contact.introShort">Tell us what you are building.</p>',
        "Contact short intro"
    )

    updated["contact.html"] = contact

    # --------------------------------------------------
    # 6. ABOUT.HTML — DİL DEĞİŞİNCE LİSTEYİ GÜNCELLE
    # --------------------------------------------------

    about = updated["about.html"]

    about = replace_once(
        about,
        '<ul id="about-services"></ul>',
        '<ul id="about-services" data-i18n-list="about.services"></ul>',
        "About services list"
    )

    about_script = re.compile(
        r'<script>\s*document\.addEventListener\("DOMContentLoaded", async \(\) => \{'
        r'[\s\S]*?document\.getElementById\("about-services"\)[\s\S]*?'
        r'\}\);\s*</script>'
    )

    about, removed = about_script.subn("", about)

    if removed != 1:
        stop(
            "About sayfasındaki eski tek seferlik dil yükleme scripti "
            "tam olarak bir kez bulunmalıydı."
        )

    updated["about.html"] = about

    # --------------------------------------------------
    # 7. APP.JS — DATA-I18N-LIST DESTEĞİ
    # --------------------------------------------------

    app = updated["assets/js/app.js"]

    marker = '      if (languageButton) {\n        languageButton.textContent = flags[language];'

    handler = '''      // Render pipe-separated translation values as safe list items.
      document.querySelectorAll("[data-i18n-list]").forEach(element => {
        const value = getTranslation(
          translations,
          element.dataset.i18nList
        );

        if (typeof value !== "string") return;

        const fragment = document.createDocumentFragment();

        value.split("|")
          .map(item => item.trim())
          .filter(Boolean)
          .forEach(item => {
            const li = document.createElement("li");
            li.textContent = item;
            fragment.appendChild(li);
          });

        element.replaceChildren(fragment);
      });

'''

    app = replace_once(
        app,
        marker,
        handler + marker,
        "app.js translation list handler"
    )

    updated["assets/js/app.js"] = app

    # --------------------------------------------------
    # 8. BEŞ DİL — ÇEVİRİ DÜZELTMELERİ
    # --------------------------------------------------

    translations = {
        "sq": {
            "service_process": "Një proces i qartë.<br><span>Një rezultat i menduar.</span>",
            "addon": "SHTESË OPSIONALE",
            "intro_short": "Na tregoni çfarë dëshironi të ndërtoni."
        },
        "en": {
            "service_process": "A clear process.<br><span>A considered result.</span>",
            "addon": "OPTIONAL ADD-ON",
            "intro_short": "Tell us what you are building."
        },
        "tr": {
            "service_process": "Net bir süreç.<br><span>Özenle düşünülmüş bir sonuç.</span>",
            "addon": "İSTEĞE BAĞLI EK HİZMET",
            "intro_short": "Ne oluşturmak istediğinizi bize anlatın."
        },
        "sr": {
            "service_process": "Jasan proces.<br><span>Pažljivo osmišljen rezultat.</span>",
            "addon": "OPCIONI DODATAK",
            "intro_short": "Recite nam šta želite da izgradite."
        },
        "ru": {
            "service_process": "Понятный процесс.<br><span>Продуманный результат.</span>",
            "addon": "ДОПОЛНИТЕЛЬНАЯ ОПЦИЯ",
            "intro_short": "Расскажите, что вы хотите создать."
        }
    }

    for lang in LANGS:
        data = locales[lang]

        data["services_page"]["k69"] = translations[lang]["service_process"]
        data["pricing_page"]["k90"] = translations[lang]["addon"]
        data["contact"]["introShort"] = translations[lang]["intro_short"]

        updated[f"locales/{lang}.json"] = (
            json.dumps(data, ensure_ascii=False, indent=2) + "\n"
        )

    # --------------------------------------------------
    # 9. YEDEK AL VE DOSYALARI YAZ
    # --------------------------------------------------

    backup_dir = (
        ROOT / "backup" /
        ("v4.3-" + datetime.now().strftime("%Y%m%d-%H%M%S"))
    )

    backup_dir.mkdir(parents=True, exist_ok=False)

    for name in FILES:
        destination = backup_dir / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, destination)

    for name, content in updated.items():
        (ROOT / name).write_text(content, encoding="utf-8")

    # --------------------------------------------------
    # 10. JSON VE ÇEVİRİ KONTROLLERİ
    # --------------------------------------------------

    loaded = {
        lang: json.loads(
            (ROOT / f"locales/{lang}.json").read_text(encoding="utf-8")
        )
        for lang in LANGS
    }

    key_sets = {
        lang: flatten_keys(loaded[lang])
        for lang in LANGS
    }

    reference_keys = key_sets["sq"]

    for lang in LANGS:
        if key_sets[lang] != reference_keys:
            stop(f"{lang}: Çeviri anahtarı yapısı diğer dillerle eşleşmiyor.")

    main_pages = [
        "index.html",
        "services.html",
        "pricing.html",
        "contact.html",
        "about.html",
        "faq.html",
        "demos.html",
    ]

    for page in main_pages:
        path = ROOT / page

        if not path.is_file():
            stop(f"Çeviri kontrolü için sayfa eksik: {page}")

        html = path.read_text(encoding="utf-8")

        refs = re.findall(
            r'data-i18n(?:-html)?="([^"]+)"',
            html
        )

        refs += re.findall(
            r'data-i18n-list="([^"]+)"',
            html
        )

        for key in refs:
            for lang in LANGS:
                value = loaded[lang]

                for part in key.split("."):
                    if not isinstance(value, dict) or part not in value:
                        stop(f"{page}: {lang} dilinde eksik anahtar: {key}")
                    value = value[part]

                if not isinstance(value, str):
                    stop(f"{page}: {lang} dilinde metin olmayan anahtar: {key}")

    # Services süreç anahtarları.
    services_check = (ROOT / "services.html").read_text(encoding="utf-8")

    if services_check.count('data-i18n="services_page.k68"') != 1:
        stop("Services k68 eyebrow kontrolü başarısız.")

    if services_check.count('data-i18n-html="services_page.k69"') != 1:
        stop("Services k69 başlık kontrolü başarısız.")

    for number in range(70, 78):
        key = f'data-i18n="services_page.k{number}"'
        if services_check.count(key) != 1:
            stop(f"Services k{number} kontrolü başarısız.")

    # Pricing etiketleri.
    pricing_check = (ROOT / "pricing.html").read_text(encoding="utf-8")

    if pricing_check.count('data-i18n="pricing_page.k90"') != 2:
        stop("Pricing iki eklenti etiketi kontrolü başarısız.")

    # Contact ve About.
    contact_check = (ROOT / "contact.html").read_text(encoding="utf-8")
    about_check = (ROOT / "about.html").read_text(encoding="utf-8")
    app_check = (ROOT / "assets/js/app.js").read_text(encoding="utf-8")

    if contact_check.count('data-i18n="contact.introShort"') != 1:
        stop("Contact introShort kontrolü başarısız.")

    if about_check.count('data-i18n-list="about.services"') != 1:
        stop("About dinamik liste kontrolü başarısız.")

    if "data-i18n-list" not in app_check:
        stop("app.js liste çeviri sistemi bulunamadı.")

    if "localStorage.getItem(\"nova-language\")" in about_check:
        stop("About sayfasında eski tek seferlik dil scripti kaldı.")

    # --------------------------------------------------
    # 11. GIT DIFF KONTROLÜ
    # --------------------------------------------------

    check = subprocess.run(
        ["git", "diff", "--check"],
        cwd=ROOT,
        capture_output=True,
        text=True
    )

    if check.returncode != 0:
        stop(
            "git diff --check başarısız:\n" +
            check.stdout + "\n" + check.stderr
        )

    print("\n" + "=" * 48)
    print("ZenTR Studio — V4.3 TAMAMLANDI")
    print("=" * 48)
    print("✓ Ana sayfa fiyat özellikleri ve fallback metinleri")
    print("✓ Services sayfası k25-k61 anahtar eşleştirmeleri")
    print("✓ Services süreç başlığı ve k70-k77 kartları")
    print("✓ İlk yıl teknik destek ve yenileme açıklaması")
    print("✓ Pricing eklenti etiketleri ve fiyat metinleri")
    print("✓ Beş dilde OPTIONAL ADD-ON çevirileri")
    print("✓ Contact sayfasında ayrı intro anahtarı")
    print("✓ About hizmet listesi dil değişiminde güncelleniyor")
    print("✓ Beş JSON dosyası geçerli")
    print("✓ Beş dilin anahtar yapısı eşleşiyor")
    print("✓ Ana sayfaların çeviri anahtarları kontrol edildi")
    print("✓ git diff --check başarılı")
    print("\nYedek:", backup_dir)
    print("Commit veya push yapılmadı.")

except Exception as error:
    if "backup_dir" in locals() and backup_dir.exists():
        print("\nHATA: Değişiklikler geri yükleniyor...")

        for name in FILES:
            backup_file = backup_dir / name

            if backup_file.is_file():
                shutil.copy2(backup_file, ROOT / name)

        print("Önceki dosyalar yedekten geri yüklendi.")

    print("\nV4.3 DURDURULDU")
    print(str(error))
    sys.exit(1)
