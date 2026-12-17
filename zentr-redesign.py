from pathlib import Path
from datetime import datetime
import re
import shutil
import sys

ROOT = Path.home() / "web-studio"
INDEX = ROOT / "index.html"
DEMOS = ROOT / "demos.html"
CSS = ROOT / "assets/css/style.css"

for file in (INDEX, DEMOS, CSS):
    if not file.exists():
        sys.exit(f"HATA: Dosya bulunamadı: {file}")

index = INDEX.read_text(encoding="utf-8")
demos = DEMOS.read_text(encoding="utf-8")
css = CSS.read_text(encoding="utf-8")

# Önce mevcut dosyaları yedekle
backup = ROOT / "backup" / datetime.now().strftime("%Y%m%d-%H%M%S")
backup.mkdir(parents=True, exist_ok=True)

for file in (INDEX, DEMOS, CSS):
    shutil.copy2(file, backup / file.name)

print("Yedek oluşturuldu:", backup)

# ANASAYFA: Yeni hero
new_hero = """
<section class="home-hero">
  <div class="home-hero-overlay"></div>

  <div class="home-hero-content">
    <div class="eyebrow">
      <span class="dot"></span>
      <span data-i18n="hero.eyebrow">WEB DESIGN STUDIO · ZENTR</span>
    </div>

    <h1 data-i18n-html="hero.title">
      Your business.<br>Our <span>digital</span><br>touch.
    </h1>

    <p data-i18n="hero.description">
      We create modern, professional websites that help businesses stand out, attract customers and grow online.
    </p>

    <div class="hero-actions">
      <a class="button primary" href="demos.html" data-i18n="hero.button1">Explore designs ↗</a>
      <a class="button secondary" href="#contact" data-i18n="hero.button2">Contact</a>
    </div>

    <div class="home-hero-bottom">
      <span data-i18n="hero.note">DESIGNED FOR BUSINESSES THAT AIM HIGHER.</span>
      <span>01 — ZENTR STUDIO</span>
    </div>
  </div>

  <div class="home-hero-index">ZENTR<span>.</span></div>
</section>
"""

hero_pattern = re.compile(
    r'<section class="hero">.*?</section>',
    re.DOTALL
)

if len(hero_pattern.findall(index)) != 1:
    sys.exit("HATA: Anasayfadaki eski hero bölümü tam olarak bulunamadı. Dosyalar değiştirilmedi.")

index = hero_pattern.sub(new_hero, index, count=1)

# ANASAYFA: Eski portföy bölümünü kaldır
portfolio_pattern = re.compile(
    r'<section class="section" id="demos">.*?</section>',
    re.DOTALL
)

if len(portfolio_pattern.findall(index)) != 1:
    sys.exit("HATA: Anasayfadaki portföy bölümü bulunamadı. Dosyalar değiştirilmedi.")

index = portfolio_pattern.sub("", index, count=1)

# DEMOS SAYFASI: Baştan oluştur
new_demos = """<!DOCTYPE html>
<html lang="sq">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#101114">
<title>Demos | ZenTR Studio</title>
<meta name="description" content="Explore website design concepts by ZenTR Studio.">
<link rel="stylesheet" href="assets/css/style.css">
</head>

<body id="top" class="demos-page">

<header class="header">
  <a class="logo" href="index.html">ZenTR<span>.</span></a>

  <nav>
    <a href="demos.html" data-i18n="nav.demos">Demos</a>
    <a href="services.html" data-i18n="nav.services">Services</a>
    <a href="pricing.html" data-i18n="nav.pricing">Pricing</a>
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
      </div>
    </div>

    <a class="nav-button" href="index.html#contact" data-i18n="nav.contact">Let's talk ↗</a>
  </div>
</header>

<main>

<section class="demos-hero">
  <div class="demos-hero-background"></div>

  <div class="demos-hero-content">
    <div class="eyebrow">ZENTR STUDIO · <span data-i18n="demos_page.k0">DEMOS</span></div>

    <h1>
      <span data-i18n="demos_page.k1">Ideas designed</span><br>
      <span class="accent-text" data-i18n="demos_page.k2">for your business.</span>
    </h1>

    <p data-i18n="demos_page.k3">
      Explore website concepts for different types of businesses.
      Every design can be adapted to your brand.
    </p>

    <a class="button primary" href="#concepts" data-i18n="demos_page.k17">Start your project</a>
  </div>

  <div class="demos-hero-number">04 <span>CONCEPTS</span></div>
</section>

<section class="demos-content section" id="concepts">

  <div class="demos-section-heading">
    <div>
      <div class="eyebrow">01 / ZENTR SHOWCASE</div>
      <h2 data-i18n="demos_page.k4">Website concepts.</h2>
      <p data-i18n="demos_page.k5">
        Examples of what your business website could look like.
      </p>
    </div>
    <span class="demos-total">01 — 04</span>
  </div>

  <div class="demo-showcase">

    <article class="showcase-card">
      <div class="showcase-preview restaurant-preview">
        <div class="mock-nav"><b>CASA.</b><span>MENU　 ABOUT　 CONTACT</span></div>
        <div class="mock-content">
          <small>FRESH · LOCAL · SEASONAL</small>
          <strong>Good food.<br>Good moments.</strong>
          <i>EXPLORE MENU</i>
        </div>
        <span class="preview-number">01</span>
      </div>
      <div class="showcase-info">
        <span>01 / FOOD & HOSPITALITY</span>
        <h3 data-i18n="demos_page.k6">Restaurant</h3>
        <p data-i18n="demos_page.k7">A modern restaurant website with menu and contact information.</p>
        <div class="showcase-bottom"><span>WEB DESIGN</span><span>↗</span></div>
      </div>
    </article>

    <article class="showcase-card">
      <div class="showcase-preview barber-preview">
        <div class="mock-nav"><b>GENTLEMAN.</b><span>MENU　 ABOUT　 CONTACT</span></div>
        <div class="mock-content">
          <small>THE ART OF GROOMING</small>
          <strong>Look sharp.<br>Feel confident.</strong>
          <i>BOOK AN APPOINTMENT</i>
        </div>
        <span class="preview-number">02</span>
      </div>
      <div class="showcase-info">
        <span>02 / PERSONAL CARE</span>
        <h3 data-i18n="demos_page.k8">Barbershop</h3>
        <p data-i18n="demos_page.k9">A stylish website for barbers and grooming studios.</p>
        <div class="showcase-bottom"><span>WEB DESIGN</span><span>↗</span></div>
      </div>
    </article>

    <article class="showcase-card">
      <div class="showcase-preview business-preview">
        <div class="mock-nav"><b>ATELIER.</b><span>MENU　 ABOUT　 CONTACT</span></div>
        <div class="mock-content">
          <small>BUILT AROUND YOUR NEEDS</small>
          <strong>Ideas into<br>results.</strong>
          <i>DISCOVER MORE</i>
        </div>
        <span class="preview-number">03</span>
      </div>
      <div class="showcase-info">
        <span>03 / PROFESSIONAL SERVICES</span>
        <h3 data-i18n="demos_page.k10">Local Business</h3>
        <p data-i18n="demos_page.k11">A professional website to showcase your services.</p>
        <div class="showcase-bottom"><span>WEB DESIGN</span><span>↗</span></div>
      </div>
    </article>

    <article class="showcase-card">
      <div class="showcase-preview cafe-preview">
        <div class="mock-nav"><b>DAILY CUP.</b><span>MENU　 ABOUT　 CONTACT</span></div>
        <div class="mock-content">
          <small>YOUR DAILY RITUAL</small>
          <strong>Take a break.<br>Stay a while.</strong>
          <i>OUR MENU</i>
        </div>
        <span class="preview-number">04</span>
      </div>
      <div class="showcase-info">
        <span>04 / CAFE & COFFEE</span>
        <h3 data-i18n="demos_page.k12">Cafe & Coffee</h3>
        <p data-i18n="demos_page.k13">A welcoming digital presence for cafes and coffee shops.</p>
        <div class="showcase-bottom"><span>WEB DESIGN</span><span>↗</span></div>
      </div>
    </article>

  </div>

  <p class="demo-disclaimer" data-i18n="demos_page.k14">
    These are visual concepts, not actual customer websites.
  </p>
</section>

<section class="demos-final">
  <div class="eyebrow">02 / YOUR BUSINESS</div>
  <h2 data-i18n="demos_page.k15">Have an idea in mind?</h2>
  <p data-i18n="demos_page.k16">Let's create a website that fits your business.</p>
  <a class="button primary" href="index.html#contact" data-i18n="demos_page.k17">Start your project</a>
  <span class="demos-final-mark">Z.</span>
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
"""

# Yeni CSS
new_css = r"""

/* ==================================================
   ZENTR STUDIO - HOMEPAGE & DEMOS REDESIGN
================================================== */

.home-hero {
  min-height: 690px;
  position: relative;
  isolation: isolate;
  display: flex;
  align-items: center;
  padding: 95px 7%;
  overflow: hidden;
  background:
    url("https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=2200&q=85")
    center 48% / cover no-repeat;
}

.home-hero-overlay {
  position: absolute;
  inset: 0;
  z-index: -1;
  background:
    linear-gradient(90deg, rgba(10,11,13,.97) 0%, rgba(10,11,13,.86) 48%, rgba(10,11,13,.32) 100%),
    linear-gradient(0deg, rgba(10,11,13,.65), transparent 55%);
}

.home-hero-content {
  width: min(760px, 100%);
  position: relative;
  z-index: 2;
}

.home-hero h1 {
  max-width: 760px;
  font-size: clamp(55px, 7.5vw, 94px);
  line-height: .98;
  letter-spacing: -5px;
}

.home-hero-content > p {
  max-width: 520px;
  color: #c0c0c0;
  margin: 28px 0;
  font-size: 16px;
  line-height: 1.85;
}

.home-hero .secondary {
  background: rgba(15,16,18,.35);
  border-color: rgba(255,255,255,.45);
}

.home-hero-bottom {
  display: flex;
  justify-content: space-between;
  gap: 20px;
  flex-wrap: wrap;
  margin-top: 90px;
  color: #aaa;
  font-size: 9px;
  letter-spacing: 2px;
}

.home-hero-index {
  position: absolute;
  right: 7%;
  bottom: 55px;
  color: rgba(255,255,255,.15);
  font-size: clamp(55px, 9vw, 120px);
  font-weight: 900;
  letter-spacing: -8px;
  pointer-events: none;
}

.home-hero-index span {
  color: var(--accent);
}

/* DEMOS HERO */

.demos-page {
  background: var(--bg);
}

.demos-hero {
  min-height: 540px;
  padding: 100px 7%;
  display: flex;
  align-items: center;
  position: relative;
  isolation: isolate;
  overflow: hidden;
  border-bottom: 1px solid var(--border);
  background: #151619;
}

.demos-hero-background {
  position: absolute;
  inset: 0;
  z-index: -1;
  background:
    linear-gradient(90deg, rgba(16,17,20,.98), rgba(16,17,20,.78) 60%, rgba(16,17,20,.45)),
    url("https://images.unsplash.com/photo-1497366811353-6870744d04b2?auto=format&fit=crop&w=2000&q=85")
    center / cover no-repeat;
  opacity: .9;
}

.demos-hero-content {
  max-width: 760px;
}

.demos-hero h1 {
  font-size: clamp(48px, 7vw, 82px);
  line-height: 1.02;
  letter-spacing: -4px;
}

.demos-hero h1 .accent-text {
  color: var(--accent);
}

.demos-hero-content > p {
  max-width: 540px;
  color: #b4b4ba;
  line-height: 1.8;
  margin: 24px 0 30px;
  font-size: 15px;
}

.demos-hero-number {
  position: absolute;
  right: 7%;
  bottom: 48px;
  color: var(--accent);
  font-size: 48px;
  font-weight: 800;
  letter-spacing: -3px;
}

.demos-hero-number span {
  display: block;
  color: #999;
  font-size: 9px;
  letter-spacing: 3px;
  text-align: right;
}

.demos-content {
  padding-top: 95px;
  padding-bottom: 100px;
}

.demos-section-heading {
  display: flex;
  align-items: end;
  justify-content: space-between;
  gap: 25px;
  margin-bottom: 42px;
}

.demos-section-heading p {
  color: var(--muted);
  font-size: 14px;
  margin-top: 13px;
}

.demos-total {
  color: var(--accent);
  font-size: 11px;
  letter-spacing: 2px;
  white-space: nowrap;
  padding-bottom: 7px;
}

.demo-showcase {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 25px;
}

.demo-showcase .showcase-card {
  min-width: 0;
  overflow: hidden;
  background: var(--panel);
  border: 1px solid var(--border);
  border-radius: 7px;
  transition: transform .25s, border-color .25s;
}

.demo-showcase .showcase-card:hover {
  transform: translateY(-5px);
  border-color: #666;
}

.demo-showcase .showcase-preview {
  height: 300px;
  padding: 20px;
  position: relative;
  overflow: hidden;
  display: block;
}

.demo-showcase .mock-nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  position: relative;
  z-index: 1;
}

.demo-showcase .mock-nav b {
  font-size: 14px;
  letter-spacing: 1px;
}

.demo-showcase .mock-nav span {
  font-size: 7px;
  letter-spacing: 1px;
}

.demo-showcase .mock-content {
  position: relative;
  z-index: 1;
  margin: 62px 0 0 8%;
  color: white;
}

.demo-showcase .mock-content small {
  font-size: 8px;
  letter-spacing: 2px;
}

.demo-showcase .mock-content strong {
  display: block;
  font-family: Georgia, serif;
  font-size: clamp(30px, 4vw, 48px);
  line-height: 1.05;
  margin: 17px 0;
  letter-spacing: -1px;
}

.demo-showcase .mock-content i {
  display: inline-block;
  font-size: 8px;
  font-style: normal;
  letter-spacing: 1px;
  border: 1px solid rgba(255,255,255,.7);
  padding: 9px 13px;
}

.demo-showcase .restaurant-preview {
  background:
    linear-gradient(90deg, rgba(24,22,18,.88), rgba(24,22,18,.18)),
    url("https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&w=1000&q=80") center / cover;
}

.demo-showcase .barber-preview {
  background:
    linear-gradient(90deg, rgba(18,18,18,.9), rgba(18,18,18,.18)),
    url("https://images.unsplash.com/photo-1503951914875-452162b0f3f1?auto=format&fit=crop&w=1000&q=80") center / cover;
}

.demo-showcase .business-preview {
  background:
    linear-gradient(90deg, rgba(20,22,23,.9), rgba(20,22,23,.2)),
    url("https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=1000&q=80") center / cover;
}

.demo-showcase .cafe-preview {
  background:
    linear-gradient(90deg, rgba(25,20,17,.88), rgba(25,20,17,.18)),
    url("https://images.unsplash.com/photo-1442512595331-e89e73853f31?auto=format&fit=crop&w=1000&q=80") center / cover;
}

.preview-number {
  position: absolute;
  right: 20px;
  bottom: 10px;
  font-size: 65px;
  font-weight: 900;
  color: rgba(255,255,255,.22);
  letter-spacing: -5px;
}

.demo-showcase .showcase-info {
  padding: 23px 24px 18px;
}

.demo-showcase .showcase-info > span {
  color: var(--accent);
  font-size: 9px;
  letter-spacing: 1.8px;
}

.demo-showcase .showcase-info h3 {
  font-size: 23px;
  margin: 10px 0 7px;
}

.demo-showcase .showcase-info p {
  color: var(--muted);
  font-size: 13px;
  line-height: 1.7;
  min-height: 44px;
}

.showcase-bottom {
  border-top: 1px solid var(--border);
  margin-top: 20px;
  padding-top: 15px;
  display: flex;
  justify-content: space-between;
  color: #8c8d94;
  font-size: 9px;
  letter-spacing: 2px;
}

.showcase-bottom span:last-child {
  color: var(--accent);
  font-size: 16px;
}

.demo-disclaimer {
  margin-top: 28px;
  color: #777982;
  font-size: 11px;
  text-align: center;
}

.demos-final {
  position: relative;
  overflow: hidden;
  padding: 85px 7%;
  background: var(--accent);
  color: #151712;
}

.demos-final .eyebrow {
  color: #354b24;
}

.demos-final h2 {
  max-width: 650px;
  font-size: clamp(38px, 5vw, 58px);
}

.demos-final p {
  color: #35452b;
  margin: 15px 0 25px;
  font-size: 14px;
}

.demos-final .primary {
  background: #151712;
  color: white;
}

.demos-final-mark {
  position: absolute;
  right: 8%;
  bottom: -55px;
  font-size: 220px;
  font-weight: 900;
  line-height: 1;
  color: rgba(0,0,0,.08);
  pointer-events: none;
}

/* RESPONSIVE */

@media(max-width:850px) {
  .home-hero {
    min-height: 630px;
    padding: 80px 6%;
  }

  .home-hero-overlay {
    background: linear-gradient(90deg, rgba(10,11,13,.96), rgba(10,11,13,.65));
  }

  .demo-showcase .showcase-preview {
    height: 260px;
  }
}

@media(max-width:620px) {
  .home-hero {
    min-height: 650px;
    padding: 75px 6%;
    background-position: 58% center;
  }

  .home-hero h1 {
    font-size: clamp(48px, 12vw, 68px);
    letter-spacing: -3px;
  }

  .home-hero-content > p {
    font-size: 14px;
  }

  .home-hero-bottom {
    margin-top: 65px;
    font-size: 8px;
  }

  .home-hero-index {
    right: 6%;
    bottom: 20px;
    font-size: 70px;
  }

  .demos-hero {
    min-height: 520px;
    padding: 75px 6%;
  }

  .demos-hero h1 {
    font-size: clamp(43px, 11vw, 62px);
    letter-spacing: -3px;
  }

  .demos-hero-number {
    right: 6%;
    bottom: 25px;
    font-size: 35px;
  }

  .demos-content {
    padding: 70px 6%;
  }

  .demos-section-heading {
    align-items: flex-start;
    flex-direction: column;
  }

  .demo-showcase {
    grid-template-columns: 1fr;
    gap: 20px;
  }

  .demo-showcase .showcase-preview {
    height: 250px;
  }

  .demo-showcase .mock-content {
    margin-top: 48px;
  }

  .demo-showcase .mock-content strong {
    font-size: 38px;
  }

  .demos-final {
    padding: 70px 6%;
  }

  .demos-final-mark {
    font-size: 130px;
    bottom: -30px;
  }
}
"""

# Değişiklikleri yaz
INDEX.write_text(index, encoding="utf-8")
DEMOS.write_text(new_demos, encoding="utf-8")

if "ZENTR STUDIO - HOMEPAGE & DEMOS REDESIGN" not in css:
    CSS.write_text(css + "\n" + new_css, encoding="utf-8")

print()
print("BAŞARILI: Anasayfa güncellendi.")
print("BAŞARILI: Anasayfadaki portföy bölümü kaldırıldı.")
print("BAŞARILI: Demos sayfası yeniden oluşturuldu.")
print("BAŞARILI: Responsive tasarım CSS'i eklendi.")
print("BAŞARILI: Mevcut beş dil dosyasına dokunulmadı.")
print("Yedek klasörü:", backup)
