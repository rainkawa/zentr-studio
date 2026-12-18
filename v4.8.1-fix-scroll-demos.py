import json
import re
import shutil
from pathlib import Path
from datetime import datetime

ROOT = Path(".")
LANGS = ["sq", "en", "tr", "sr", "ru"]
STAMP = datetime.now().strftime("%Y%m%d-%H%M%S")
BACKUP = ROOT / "backups" / f"v4.8.1-{STAMP}"

FILES = [
    Path("how-we-work.html"),
    Path("demos.html"),
    *[Path("locales") / f"{lang}.json" for lang in LANGS]
]

translations = {
    "sq": {
        "descriptions": [
            "CASA OLIVA ndërthur një identitet elegant gastronomik me një përvojë të qartë digjitale. Koncepti përqendrohet te prezantimi i ambientit, menusë dhe karakterit të restorantit, duke i udhëhequr vizitorët drejt rezervimit ose kontaktit.",
            "NOIR është një koncept modern për berberë dhe studio të kujdesit personal. Tipografia e fortë, fotografia atmosferike dhe paraqitja e strukturuar e shërbimeve krijojnë një identitet premium dhe e bëjnë informacionin të lehtë për t'u gjetur.",
            "INK THEORY është konceptuar për studio tatuazhesh dhe piercing me identitet artistik të dallueshëm. Galeria vizuale vendos punën e artistëve në qendër, ndërsa informacioni për shërbimet dhe kontaktin e bën komunikimin me studion më të drejtpërdrejtë.",
            "SŌMA paraqet një atmosferë të qetë dhe të rafinuar për studio masazhi dhe mirëqenieje. Dizajni përdor hapësirë vizuale, fotografi të buta dhe strukturë të qartë për të prezantuar trajtimet dhe përvojën e klientit.",
            "AURA BEAUTY ATELIER është një koncept elegant për qendra bukurie dhe profesionistë të estetikës. Pamja e rafinuar, prezantimi i shërbimeve dhe fotografia e kuruar krijojnë një përvojë vizuale që pasqyron kujdesin dhe identitetin e markës."
        ],
        "features": [
            "Menu dhe prezantim i restorantit|Galeria e ambientit|Informacion kontakti dhe rezervimi",
            "Lista e shërbimeve|Prezantimi i berberëve|Informacion dhe kontakt",
            "Galeri artistike|Prezantimi i artistëve|Shërbime dhe kontakt",
            "Prezantimi i trajtimeve|Atmosferë wellness|Informacion rezervimi",
            "Shërbime bukurie|Prezantimi i studios|Galeria vizuale"
        ]
    },
    "en": {
        "descriptions": [
            "CASA OLIVA combines an elegant dining identity with a clear digital experience. The concept focuses on presenting the restaurant's atmosphere, menu and character, guiding visitors towards reservations or direct contact.",
            "NOIR is a modern website concept for barbershops and grooming studios. Strong typography, atmospheric photography and a structured service layout create a premium identity while keeping essential information easy to find.",
            "INK THEORY is designed for tattoo and piercing studios with a distinctive artistic identity. A visual portfolio puts the artists' work first, while clear service and contact information makes reaching the studio straightforward.",
            "SŌMA creates a calm and refined digital atmosphere for massage and wellness studios. Spacious layouts, soft imagery and clear content structure introduce treatments and communicate the overall client experience.",
            "AURA BEAUTY ATELIER is an elegant concept for beauty centers and aesthetic professionals. Refined visual direction, service presentation and carefully selected imagery create an experience that reflects the brand's attention to detail."
        ],
        "features": [
            "Restaurant and menu presentation|Interior and atmosphere gallery|Contact and reservation information",
            "Service overview|Barber profiles|Contact information",
            "Artist portfolio|Artist introductions|Services and contact",
            "Treatment presentation|Wellness atmosphere|Reservation information",
            "Beauty services|Studio presentation|Visual gallery"
        ]
    },
    "tr": {
        "descriptions": [
            "CASA OLIVA, zarif bir gastronomi kimliğini anlaşılır bir dijital deneyimle birleştirir. Konsept; restoranın atmosferini, menüsünü ve karakterini öne çıkarırken ziyaretçileri rezervasyona veya doğrudan iletişime yönlendirir.",
            "NOIR, berberler ve kişisel bakım stüdyoları için hazırlanmış modern bir web sitesi konseptidir. Güçlü tipografi, atmosferik fotoğraflar ve düzenli hizmet sunumu premium bir kimlik oluştururken gerekli bilgilerin kolay bulunmasını sağlar.",
            "INK THEORY, kendine özgü sanatsal kimliği olan tattoo ve piercing stüdyoları için tasarlanmıştır. Görsel portföy sanatçıların çalışmalarını merkeze alır; hizmet ve iletişim bilgileri ise stüdyoya ulaşmayı kolaylaştırır.",
            "SŌMA, masaj ve wellness stüdyoları için sakin ve rafine bir dijital atmosfer sunar. Ferah yerleşim, yumuşak görseller ve anlaşılır içerik düzeni uygulamaları tanıtır ve müşteri deneyimini yansıtır.",
            "AURA BEAUTY ATELIER, güzellik merkezleri ve estetik uzmanları için zarif bir konsepttir. Rafine görsel yaklaşım, hizmet sunumu ve özenle seçilmiş fotoğraflar markanın detaylara verdiği önemi yansıtan bir deneyim oluşturur."
        ],
        "features": [
            "Restoran ve menü sunumu|Mekân ve atmosfer galerisi|İletişim ve rezervasyon bilgileri",
            "Hizmetlerin tanıtımı|Berber profilleri|İletişim bilgileri",
            "Sanatçı portföyü|Sanatçı tanıtımları|Hizmet ve iletişim",
            "Uygulama ve masaj tanıtımları|Wellness atmosferi|Rezervasyon bilgileri",
            "Güzellik hizmetleri|Stüdyo tanıtımı|Görsel galeri"
        ]
    },
    "sr": {
        "descriptions": [
            "CASA OLIVA spaja elegantan gastronomski identitet sa jasnim digitalnim iskustvom. Koncept ističe atmosferu restorana, meni i njegov karakter, usmeravajući posetioce ka rezervaciji ili direktnom kontaktu.",
            "NOIR je moderan koncept sajta za berbernice i studije za negu. Izražajna tipografija, atmosferične fotografije i pregledno predstavljene usluge stvaraju premium identitet i olakšavaju pronalaženje važnih informacija.",
            "INK THEORY je namenjen tattoo i piercing studijima sa prepoznatljivim umetničkim identitetom. Vizuelni portfolio stavlja radove umetnika u prvi plan, dok jasne informacije o uslugama i kontaktu olakšavaju komunikaciju sa studiom.",
            "SŌMA donosi mirnu i prefinjenu digitalnu atmosferu za masažne i wellness studije. Prostran raspored, nežne fotografije i jasna struktura sadržaja predstavljaju tretmane i iskustvo klijenata.",
            "AURA BEAUTY ATELIER je elegantan koncept za beauty centre i stručnjake za estetiku. Prefinjen vizuelni pravac, predstavljanje usluga i pažljivo odabrane fotografije odražavaju pažnju brenda prema detaljima."
        ],
        "features": [
            "Predstavljanje restorana i menija|Galerija enterijera i atmosfere|Kontakt i informacije o rezervacijama",
            "Pregled usluga|Profili berbera|Kontakt informacije",
            "Portfolio umetnika|Predstavljanje umetnika|Usluge i kontakt",
            "Predstavljanje tretmana|Wellness atmosfera|Informacije o rezervacijama",
            "Beauty usluge|Predstavljanje studija|Vizuelna galerija"
        ]
    },
    "ru": {
        "descriptions": [
            "CASA OLIVA объединяет элегантную гастрономическую айдентику и понятный цифровой опыт. Концепция раскрывает атмосферу ресторана, меню и его характер, помогая посетителям перейти к бронированию или связаться напрямую.",
            "NOIR — современная концепция сайта для барбершопов и студий ухода. Выразительная типографика, атмосферные фотографии и структурированная презентация услуг создают премиальный образ и упрощают поиск информации.",
            "INK THEORY создан для тату- и пирсинг-студий с яркой художественной индивидуальностью. Визуальное портфолио ставит работы мастеров на первый план, а информация об услугах и контактах упрощает связь со студией.",
            "SŌMA создаёт спокойную и изысканную цифровую атмосферу для массажных и wellness-студий. Просторная композиция, мягкие изображения и понятная структура знакомят посетителей с процедурами и клиентским опытом.",
            "AURA BEAUTY ATELIER — элегантная концепция для салонов красоты и специалистов эстетики. Утончённый визуальный стиль, презентация услуг и тщательно подобранные фотографии подчёркивают внимание бренда к деталям."
        ],
        "features": [
            "Презентация ресторана и меню|Галерея интерьера и атмосферы|Контакты и информация о бронировании",
            "Обзор услуг|Профили барберов|Контактная информация",
            "Портфолио мастеров|Знакомство с художниками|Услуги и контакты",
            "Презентация процедур|Атмосфера wellness|Информация о бронировании",
            "Услуги красоты|Презентация студии|Визуальная галерея"
        ]
    }
}

def backup(path):
    path = Path(path)
    if not path.exists():
        raise SystemExit(f"Dosya bulunamadi: {path}")
    target = BACKUP / path
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, target)

def main():
    for path in FILES:
        backup(path)

    # 1) Fix the scroll lock on How We Work.
    how_path = Path("how-we-work.html")
    how = how_path.read_text(encoding="utf-8")

    old_overflow = ".process-page{background:#101114;color:#f5f5f2;min-height:100vh;overflow:hidden}"
    new_overflow = ".process-page{background:#101114;color:#f5f5f2;min-height:100vh;overflow-x:clip}"

    if old_overflow not in how:
        if "overflow:hidden" in how and ".process-page" in how:
            how, count = re.subn(
                r"(\.process-page\s*\{[^}]*?)overflow\s*:\s*hidden\s*;",
                r"\1overflow-x:clip;",
                how,
                count=1
            )
            if count != 1:
                raise SystemExit("Scroll CSS otomatik olarak düzeltilemedi.")
        elif "overflow-x:clip" not in how:
            raise SystemExit("Beklenen process-page CSS bulunamadi; dosya degistirilmedi.")
    else:
        how = how.replace(old_overflow, new_overflow, 1)

    # Ensure the document itself can scroll vertically.
    if ".process-page" not in how or "overflow-x:clip" not in how:
        raise SystemExit("Scroll duzeltmesi dogrulanamadi.")

    how_path.write_text(how, encoding="utf-8")

    # 2) Add detailed project descriptions and feature lists to demos.
    demos_path = Path("demos.html")
    demos = demos_path.read_text(encoding="utf-8")

    css_marker = ".portfolio-card-bottom {"
    css_addition = """
.portfolio-card-details {
  padding: 23px 25px 7px;
  background: #17181d;
  border-top: 1px solid rgba(255,255,255,.055);
}
.portfolio-card-details p {
  color: #a9abb2;
  font-size: 12px;
  line-height: 1.85;
}
.portfolio-card-features {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  padding: 0;
  margin: 17px 0 13px;
  list-style: none;
}
.portfolio-card-features li {
  padding: 7px 9px;
  border: 1px solid rgba(164,240,107,.18);
  color: #c1c4bc;
  background: rgba(164,240,107,.035);
  font-size: 9px;
  line-height: 1.4;
}
@media(max-width:600px) {
  .portfolio-card-details {
    padding: 20px 19px 5px;
  }
  .portfolio-card-details p {
    font-size: 12px;
  }
}
"""

    if ".portfolio-card-details {" not in demos:
        if css_marker not in demos:
            raise SystemExit("Demo CSS ekleme noktasi bulunamadi.")
        demos = demos.replace(css_marker, css_addition + "\n" + css_marker, 1)

    projects = ["restaurant", "barber", "tattoo", "massage", "beauty"]
    for index, project in enumerate(projects):
        pattern = re.compile(
            r'(<a class="portfolio-card ' + project + r'"[\s\S]*?</a>)',
            re.IGNORECASE
        )
        match = pattern.search(demos)
        if not match:
            raise SystemExit(f"{project} demo karti bulunamadi.")

        card = match.group(1)
        if 'class="portfolio-card-details"' in card:
            raise SystemExit(f"{project} kartinda detay bolumu zaten var; guvenli durduruldu.")

        marker = '\n        <div class="portfolio-card-bottom">'
        if marker not in card:
            raise SystemExit(f"{project} kartinin alt bolumu bulunamadi.")

        details = f'''
        <div class="portfolio-card-details">
          <p data-i18n="demos_page.k{59 + index}">Project description</p>
          <ul class="portfolio-card-features" data-i18n-list="demos_page.k{64 + index}"></ul>
        </div>
'''
        card = card.replace(marker, "\n" + details + marker, 1)
        demos = demos[:match.start()] + card + demos[match.end():]

    demos_path.write_text(demos, encoding="utf-8")

    # 3) Add localized content to all five locale files.
    for lang in LANGS:
        path = Path("locales") / f"{lang}.json"
        data = json.loads(path.read_text(encoding="utf-8"))

        if "demos_page" not in data or not isinstance(data["demos_page"], dict):
            raise SystemExit(f"{lang}: demos_page ceviri bolumu bulunamadi.")

        for i, description in enumerate(translations[lang]["descriptions"]):
            data["demos_page"][f"k{59+i}"] = description

        for i, feature_list in enumerate(translations[lang]["features"]):
            data["demos_page"][f"k{64+i}"] = feature_list

        path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8"
        )

    # 4) Validate all generated content.
    how_check = how_path.read_text(encoding="utf-8")
    demos_check = demos_path.read_text(encoding="utf-8")

    assert "overflow:hidden" not in re.search(
        r"\.process-page\s*\{[^}]*\}", how_check
    ).group(0).replace(" ", ""), "Scroll kilidi hala mevcut."

    assert how_check.count("process-page") >= 1
    assert demos_check.count('class="portfolio-card-details"') == 5
    assert demos_check.count('data-i18n-list="demos_page.k') == 5

    for lang in LANGS:
        data = json.loads((Path("locales") / f"{lang}.json").read_text(encoding="utf-8"))
        for key in [f"k{i}" for i in range(59, 69)]:
            assert isinstance(data["demos_page"].get(key), str) and data["demos_page"][key]

    # Confirm each project card still points to its original demo page.
    for project in projects:
        assert f'href="{project}.html"' in demos_check

    print("\n===== V4.8.1 TAMAMLANDI =====")
    print("1. how-we-work.html: scroll kilidi duzeltildi.")
    print("2. demos.html: 5 demo icin detayli aciklama eklendi.")
    print("3. Her demo icin 3 ozellik etiketi eklendi.")
    print("4. SQ / EN / TR / SR / RU: 5 dil guncellendi.")
    print("5. JSON ve HTML icerik kontrolleri basarili.")
    print(f"Yedekler: {BACKUP}")
    print("\nGit commit veya push yapilmadi.")

if __name__ == "__main__":
    main()
