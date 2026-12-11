#!/usr/bin/env python3
"""Builds index.html (English), tr.html (Turkish) and the facet field SVGs. Run: python3 build.py"""
import html, math, random, re
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://tnfx1.github.io/"
CWS = "https://chromewebstore.google.com/detail/privablock/bphhhdflmnbnjefjdhmicpcbgigiolhf"
AMO = "https://addons.mozilla.org/firefox/addon/privablock/"
GH = "https://github.com/TNFX1/"

# ---------------------------------------------------------------- facet fields
def field(name, tones, w=1600, h=1000, side=150, seed=1):
    """Triangles on one 60-degree lattice, lit from the top left; tones run light to dark."""
    rnd, rh, out = random.Random(seed), side * math.sqrt(3) / 2, []
    for r in range(int(h / rh) + 2):
        off = -side / 2 if r % 2 else 0
        for c in range(int(w / side) + 3):
            x0, y0, y1 = off + c * side, r * rh, (r + 1) * rh
            for pts in (((x0, y1), (x0 + side / 2, y0), (x0 + side, y1)),
                        ((x0 + side / 2, y0), (x0 + side * 1.5, y0), (x0 + side, y1))):
                cx, cy = sum(p[0] for p in pts) / 3, sum(p[1] for p in pts) / 3
                t = 0.45 * cx / w + 0.55 * cy / h + rnd.uniform(-0.22, 0.22)
                tone = tones[max(0, min(len(tones) - 1, int(t * len(tones))))]
                out.append('<path d="M%s Z" fill="%s"/>' % (" L".join("%.0f %.0f" % p for p in pts), tone))
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" shape-rendering="crispEdges">%s</svg>' % (w, h, "".join(out))
    (ROOT / "img" / ("field-%s.svg" % name)).write_text(svg)

field("blue", ["#3f6af2", "#3864ee", "#325eeb", "#2d58e4", "#2951d8", "#254bcc"], seed=3)
field("navy", ["#1f2d48", "#1b2841", "#18243a", "#152034", "#121c2e"], seed=7)

# The emblem in paper and ink, for the hero.
logo = (ROOT / "img/logo.svg").read_text()
g = re.search(r"<g transform.*</g>", logo).group(0)
g = g.replace('fill="#172238"', 'fill="#101a2e"').replace('fill="#2f5bea"', 'fill="#f4f6fb"')
EMBLEM = '<svg class="hog" viewBox="60 60 392 392" aria-hidden="true" focusable="false">%s</svg>' % g

# ---------------------------------------------------------------- copy
T = {
 "en": dict(
  lang="en", file="index.html", path="", other="tr.html", olang="tr", oname="Türkçe",
  title="PrivaApps: privacy apps that run on your own computer",
  desc="PrivaVault encrypts files, PrivaClean removes hidden data from photos and documents, PrivaBlock blocks ads and trackers. Free, open source, no account.",
  skip="Skip to content", menu="Main", faqnav="Questions", get="Get the apps",
  h1="Privacy apps that run on your own computer",
  lead="Lock your files away, wipe the hidden location from your photos, block ads and trackers. Free, open source and no account.",
  dl="Download", sys="Linux · Windows", ff="Add to Firefox", cr="Add to Chrome", browsers="Firefox · Chrome · Brave · Edge",
  vault_job="Locks files in an encrypted vault", clean_job="Removes hidden data from photos and files", block_job="Blocks ads and trackers in your browser",
  leaflet="Pick an app",
  vault_v="Version 2.6 · Linux and Windows", vault_h="PrivaVault locks files in an encrypted vault",
  vault_p="Put files and folders into one .pvault file. Without the password nobody can see what is inside, not even the file names.",
  vault_f=["AES-256-GCM encryption with a key derived by scrypt", "Share a vault with a person’s key instead of a password", "A 4 MB download, written in Rust and Tauri"],
  vault_a1="An open vault in PrivaVault: the file list and the lock button", vault_a2="PrivaVault asking for the password of a locked vault",
  clean_v="Version 1.0 · Linux and Windows", clean_h="PrivaClean removes hidden data from photos",
  clean_p="A photo remembers where it was taken, which phone took it and when. PrivaClean shows you that data and wipes it before you share the file.",
  clean_f=["Photos, PDFs and Word, Excel and PowerPoint files", "Right-click a file and clean it from the menu", "Your files never leave your computer"],
  clean_btn="Remove the hidden data", clean_undo="Show it again",
  clean_a1="PrivaClean showing the GPS location and device details of a photo", clean_a2="PrivaClean after cleaning: the hidden data is gone",
  block_v="Version 3.4 · Firefox and Chromium", block_h="PrivaBlock blocks ads and trackers",
  block_p="It runs on well-known filter lists and shows you, page by page, which companies tried to follow you.",
  block_f=["Firefox, Chrome, Brave, Edge and Helium", "Turn it off for one site with one click", "Add your own rules and read the request log"],
  block_a="The PrivaBlock popup on a sample page: 47 requests blocked, from 5 companies",
  src="Source code", promise_h="What the apps never ask for",
  promise=["No account.", "No cloud.", "No tracking.", "Free and open source."],
  faq_h="Questions about PrivaApps", faq_p="Anything else? Open an issue on GitHub.", faq_a="Go to GitHub",
  faq=[("Do the apps cost anything?", "No. All three are free and open source: PrivaVault and PrivaClean under MIT, PrivaBlock under MPL-2.0."),
       ("Do I need an account?", "No. None of them has an account, a cloud or usage statistics."),
       ("Do they work offline?", "PrivaVault and PrivaClean work fully offline. PrivaBlock only downloads the filter lists you turn on."),
       ("Can you open my vault if I forget the password?", "No, nobody can: the password is never sent anywhere. You can also lock a vault with a key file; keep it somewhere else."),
       ("Is there a Mac or phone version?", "Not yet. PrivaBlock works in Firefox on Android.")],
  close_h="Get all three for free", close_p="Setup takes a few minutes and asks for no sign-up.",
  tagline="Privacy apps that run on your own computer.",
  f_apps="Apps", f_dl="Download", f_src="Source", f_help="Help", f_all="All releases", f_ff="Firefox add-on", f_cr="Chrome extension",
 ),
 "tr": dict(
  lang="tr", file="tr.html", path="tr.html", other="./", olang="en", oname="English",
  title="PrivaApps: kendi bilgisayarında çalışan gizlilik uygulamaları",
  desc="PrivaVault dosya şifreler, PrivaClean fotoğraf ve belgelerdeki gizli bilgiyi siler, PrivaBlock reklam ve izleyicileri engeller. Ücretsiz, açık kaynak, hesapsız.",
  skip="İçeriğe geç", menu="Ana menü", faqnav="Sorular", get="Uygulamaları al",
  h1="Kendi bilgisayarında çalışan gizlilik uygulamaları",
  lead="Dosyalarını kilitle, fotoğraflardaki gizli konumu sil, reklam ve izleyicileri engelle. Ücretsiz, açık kaynak ve hesapsız.",
  dl="İndir", sys="Linux · Windows", ff="Firefox'a ekle", cr="Chrome'a ekle", browsers="Firefox · Chrome · Brave · Edge",
  vault_job="Dosyaları şifreli kasaya kilitler", clean_job="Fotoğraf ve dosyalardaki gizli bilgiyi siler", block_job="Tarayıcında reklam ve izleyicileri engeller",
  leaflet="Bir uygulama seç",
  vault_v="Sürüm 2.6 · Linux ve Windows", vault_h="PrivaVault dosyaları şifreli kasaya kilitler",
  vault_p="Dosya ve klasörleri tek bir .pvault dosyasına koy. Parolayı bilmeyen içini göremez, dosya adlarını bile.",
  vault_f=["AES-256-GCM şifreleme, scrypt ile türetilen anahtar", "Kasayı parola yerine kişinin anahtarıyla paylaş", "Kurulum dosyası 4 MB, Rust ve Tauri ile yazıldı"],
  vault_a1="PrivaVault'ta açık bir kasa: dosya listesi ve kilitle düğmesi", vault_a2="PrivaVault kilitli bir kasanın parolasını istiyor",
  clean_v="Sürüm 1.0 · Linux ve Windows", clean_h="PrivaClean fotoğraflardaki gizli bilgiyi siler",
  clean_p="Bir fotoğraf çekildiği yeri, hangi telefonla ve ne zaman çekildiğini saklar. PrivaClean bunları sana gösterir ve paylaşmadan önce siler.",
  clean_f=["Fotoğraf, PDF, Word, Excel ve PowerPoint dosyaları", "Dosyaya sağ tıkla, menüden temizle", "Dosyaların bilgisayarından hiç çıkmaz"],
  clean_btn="Gizli bilgiyi sil", clean_undo="Tekrar göster",
  clean_a1="PrivaClean bir fotoğrafın GPS konumunu ve cihaz bilgisini gösteriyor", clean_a2="Temizlikten sonra PrivaClean: gizli bilgi silinmiş",
  block_v="Sürüm 3.4 · Firefox ve Chromium", block_h="PrivaBlock reklam ve izleyicileri engeller",
  block_p="Bilinen filtre listeleriyle çalışır ve hangi şirketin seni izlemeye çalıştığını sayfa sayfa gösterir.",
  block_f=["Firefox, Chrome, Brave, Edge ve Helium", "Tek tıkla bir sitede kapatıp açabilirsin", "Kendi kurallarını ekle, istek kaydını oku"],
  block_a="Örnek bir sayfada PrivaBlock penceresi: 5 şirketten 47 istek engellendi",
  src="Kaynak kodu", promise_h="Uygulamaların asla istemediği şeyler",
  promise=["Hesap yok.", "Bulut yok.", "Takip yok.", "Ücretsiz ve açık kaynak."],
  faq_h="PrivaApps hakkında sorular", faq_p="Başka bir sorun mu var? GitHub'da bir kayıt aç.", faq_a="GitHub'a git",
  faq=[("Ücretli mi?", "Hayır. Üçü de ücretsiz ve açık kaynak: PrivaVault ile PrivaClean MIT, PrivaBlock MPL-2.0 lisanslı."),
       ("Hesap açmam gerekiyor mu?", "Hayır. Hiçbirinde hesap, bulut ya da kullanım istatistiği yok."),
       ("İnternet olmadan çalışır mı?", "PrivaVault ve PrivaClean tamamen çevrimdışı çalışır. PrivaBlock sadece açtığın filtre listelerini indirir."),
       ("Parolamı unutursam kasayı açabilir misin?", "Hayır, kimse açamaz: parola hiçbir yere gönderilmez. Kasayı bir anahtar dosyasıyla da kilitleyebilirsin; onu ayrı bir yerde sakla."),
       ("Mac ya da telefon sürümü var mı?", "Şimdilik yok. PrivaBlock Android'de Firefox ile çalışır.")],
  close_h="Üçü de ücretsiz", close_p="Kurulum birkaç dakika sürer, kayıt istemez.",
  tagline="Kendi bilgisayarında çalışan gizlilik uygulamaları.",
  f_apps="Uygulamalar", f_dl="İndir", f_src="Kaynak", f_help="Yardım", f_all="Tüm sürümler", f_ff="Firefox eklentisi", f_cr="Chrome eklentisi",
 ),
}

ARROW = '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2v9M4 7.5 8 11.5 12 7.5M3 14h10"/></svg>'
PLUS = '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 3v10M3 8h10"/></svg>'

def e(s): return html.escape(s, quote=True)

def leaflet(c, hid):
    return f'''<div class="leaflet" role="group" aria-labelledby="{hid}">
  <h2 class="sr" id="{hid}">{e(c["leaflet"])}</h2>
  <article class="panel panel--l">
    <img src="img/privavault.svg" alt="" width="52" height="52">
    <h3><a href="#vault">PrivaVault</a></h3><p>{e(c["vault_job"])}</p>
    <div class="panel__go"><a class="btn" href="{GH}PrivaVault/releases/latest">{ARROW}{e(c["dl"])}</a><span>{e(c["sys"])}</span></div>
  </article>
  <article class="panel panel--m">
    <img src="img/privaclean.svg" alt="" width="52" height="52">
    <h3><a href="#clean">PrivaClean</a></h3><p>{e(c["clean_job"])}</p>
    <div class="panel__go"><a class="btn" href="{GH}PrivaClean/releases/latest">{ARROW}{e(c["dl"])}</a><span>{e(c["sys"])}</span></div>
  </article>
  <article class="panel panel--r">
    <img src="img/privablock.svg" alt="" width="52" height="52">
    <h3><a href="#block">PrivaBlock</a></h3><p>{e(c["block_job"])}</p>
    <div class="panel__go" data-browser><a class="btn" data-for="chrome" href="{CWS}">{PLUS}{e(c["cr"])}</a><a class="btn btn--ghost" data-for="firefox" href="{AMO}">{PLUS}{e(c["ff"])}</a></div>
  </article>
</div>'''

def facts(items): return '<ul class="facts">' + "".join("<li>%s</li>" % e(i) for i in items) + "</ul>"

def page(c):
    canon = SITE + c["path"]
    redirect = ("if(c==='tr'||(!c&&l.indexOf('tr')===0))location.replace('tr.html'+location.hash)" if c["lang"] == "en"
                else "if(c==='en')location.replace('./'+location.hash)")
    switch = f'<a class="lang" href="{c["other"]}" hreflang="{c["olang"]}" lang="{c["olang"]}" data-set-lang="{c["olang"]}">{c["oname"]}</a>'
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in c["faq"])
    promise = "".join(f'<li style="--i:{i}">{e(p)}</li>' for i, p in enumerate(c["promise"]))
    return f'''<!DOCTYPE html>
<html lang="{c["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c["title"])}</title>
<meta name="description" content="{e(c["desc"])}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{SITE}">
<link rel="alternate" hreflang="tr" href="{SITE}tr.html">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<script>try{{var c=localStorage.getItem("lang"),l=((navigator.languages&&navigator.languages[0])||navigator.language||"").toLowerCase();{redirect}}}catch(e){{}}document.documentElement.classList.add("js")</script>
<meta property="og:type" content="website">
<meta property="og:title" content="{e(c["title"])}">
<meta property="og:description" content="{e(c["desc"])}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2f5bea">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/ibm-plex-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css">
</head>
<body>
<a class="skip" href="#main">{e(c["skip"])}</a>
<header class="nav">
  <a class="nav__brand" href="#top"><img src="img/logo.svg" alt="" width="32" height="32">PrivaApps</a>
  <nav aria-label="{e(c["menu"])}"><a href="#vault">PrivaVault</a><a href="#clean">PrivaClean</a><a href="#block">PrivaBlock</a><a href="#faq">{e(c["faqnav"])}</a></nav>
  <div class="nav__end">{switch}<a class="btn btn--paper" href="#get">{e(c["get"])}</a></div>
</header>
<main id="main">
<section class="hero field field--blue" id="top" aria-labelledby="hero-h">
  {EMBLEM}
  <div class="hero__copy">
    <h1 id="hero-h">{e(c["h1"])}</h1>
    <p class="lead">{e(c["lead"])}</p>
  </div>
  <div id="get">{leaflet(c, "pick-1")}</div>
</section>

<section class="app app--vault paper" id="vault" aria-labelledby="vault-h">
  <div class="app__text">
    <p class="ver"><img src="img/privavault.svg" alt="" width="36" height="36">{e(c["vault_v"])}</p>
    <h2 id="vault-h">{e(c["vault_h"])}</h2>
    <p class="lead">{e(c["vault_p"])}</p>
    {facts(c["vault_f"])}
    <p class="actions"><a class="btn" href="{GH}PrivaVault/releases/latest">{ARROW}{e(c["dl"])}</a><a class="link" href="{GH}PrivaVault">{e(c["src"])}</a></p>
  </div>
  <div class="app__art stack">
    <figure class="sheet sheet--back"><img src="img/lock-dark-2.6.0.webp" alt="{e(c["vault_a2"])}" width="1040" height="760" loading="lazy"></figure>
    <figure class="sheet sheet--front"><img src="img/vault-dark-2.6.0.webp" alt="{e(c["vault_a1"])}" width="1040" height="760" loading="lazy"></figure>
  </div>
</section>

<section class="app app--clean field field--navy" id="clean" aria-labelledby="clean-h">
  <div class="app__art">
    <div class="cleaner" data-cleaner>
      <figure class="sheet cleaner__after"><img src="img/cleaned-dark-1.0.0.webp" alt="{e(c["clean_a2"])}" width="1280" height="800" loading="lazy"></figure>
      <figure class="sheet cleaner__before"><img src="img/check-light-1.0.0.webp" alt="{e(c["clean_a1"])}" width="1280" height="800" loading="lazy"></figure>
    </div>
    <button class="btn btn--paper cleaner__btn" type="button" aria-pressed="false" data-on="{e(c["clean_undo"])}" data-off="{e(c["clean_btn"])}">{e(c["clean_btn"])}</button>
  </div>
  <div class="app__text">
    <p class="ver"><img src="img/privaclean.svg" alt="" width="36" height="36">{e(c["clean_v"])}</p>
    <h2 id="clean-h">{e(c["clean_h"])}</h2>
    <p class="lead">{e(c["clean_p"])}</p>
    {facts(c["clean_f"])}
    <p class="actions"><a class="btn btn--paper" href="{GH}PrivaClean/releases/latest">{ARROW}{e(c["dl"])}</a><a class="link" href="{GH}PrivaClean">{e(c["src"])}</a></p>
  </div>
</section>

<section class="app app--block paper" id="block" aria-labelledby="block-h">
  <div class="app__text">
    <p class="ver"><img src="img/privablock.svg" alt="" width="36" height="36">{e(c["block_v"])}</p>
    <h2 id="block-h">{e(c["block_h"])}</h2>
    <p class="lead">{e(c["block_p"])}</p>
    {facts(c["block_f"])}
    <p class="actions" data-browser><a class="btn" data-for="chrome" href="{CWS}">{PLUS}{e(c["cr"])}</a><a class="btn btn--ghost" data-for="firefox" href="{AMO}">{PLUS}{e(c["ff"])}</a><a class="link" href="{GH}PrivaBlock">{e(c["src"])}</a></p>
  </div>
  <div class="app__art">
    <figure class="sheet sheet--tall"><img src="img/privablock-popup.webp" alt="{e(c["block_a"])}" width="580" height="758" loading="lazy"></figure>
  </div>
</section>

<section class="promise field field--blue" aria-labelledby="promise-h">
  <h2 id="promise-h" class="sr">{e(c["promise_h"])}</h2>
  <ul>{promise}</ul>
</section>

<section class="faq paper" id="faq" aria-labelledby="faq-h">
  <div class="faq__head">
    <h2 id="faq-h">{e(c["faq_h"])}</h2>
    <p>{e(c["faq_p"])} <a class="link" href="https://github.com/TNFX1">{e(c["faq_a"])}</a></p>
  </div>
  <div class="faq__list">{faq}</div>
</section>

<section class="close field field--navy" aria-labelledby="close-h">
  <h2 id="close-h">{e(c["close_h"])}</h2>
  <p class="lead">{e(c["close_p"])}</p>
  {leaflet(c, "pick-2")}
</section>
</main>
<footer class="foot">
  <div class="foot__brand"><a class="nav__brand" href="#top"><img src="img/logo.svg" alt="" width="32" height="32">PrivaApps</a><p>{e(c["tagline"])}</p></div>
  <div><h3>{e(c["f_apps"])}</h3><ul><li><a href="#vault">PrivaVault</a></li><li><a href="#clean">PrivaClean</a></li><li><a href="#block">PrivaBlock</a></li></ul></div>
  <div><h3>{e(c["f_dl"])}</h3><ul><li><a href="{GH}PrivaVault/releases">{e(c["f_all"])}</a></li><li><a href="{AMO}">{e(c["f_ff"])}</a></li><li><a href="{CWS}">{e(c["f_cr"])}</a></li></ul></div>
  <div><h3>{e(c["f_src"])}</h3><ul><li><a href="{GH}PrivaVault">PrivaVault</a></li><li><a href="{GH}PrivaClean">PrivaClean</a></li><li><a href="{GH}PrivaBlock">PrivaBlock</a></li></ul></div>
  <div><h3>{e(c["f_help"])}</h3><ul><li><a href="#faq">{e(c["faqnav"])}</a></li><li>{switch}</li></ul></div>
  <p class="foot__legal">&copy; 2026 PrivaApps</p>
</footer>
<script src="site.js" defer></script>
</body>
</html>
'''

for c in T.values():
    (ROOT / c["file"]).write_text(page(c))
print("built", ", ".join(c["file"] for c in T.values()))
