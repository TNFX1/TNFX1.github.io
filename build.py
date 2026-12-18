#!/usr/bin/env python3
"""Builds index.html (English), tr.html (Turkish). Run: python3 build.py"""
import html, json, math, random, re, urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://tnfx1.github.io/"
CWS = "https://chromewebstore.google.com/detail/privablock/bphhhdflmnbnjefjdhmicpcbgigiolhf"
AMO = "https://addons.mozilla.org/firefox/addon/privablock/"
GH = "https://github.com/TNFX1/"

# ---------------------------------------------------------------- facet fields
def field(name, tones, glint, w=1600, h=1000, side=150, seed=1):
    """Triangles on one 60-degree lattice, lit from the top left; tones run light to dark.
    About one facet in nine catches the light now and then (CSS inside the SVG, off for reduced motion)."""
    rnd, rh, out, tw = random.Random(seed), side * math.sqrt(3) / 2, [], []
    for r in range(int(h / rh) + 2):
        off = -side / 2 if r % 2 else 0
        for c in range(int(w / side) + 3):
            x0, y0, y1 = off + c * side, r * rh, (r + 1) * rh
            for pts in (((x0, y1), (x0 + side / 2, y0), (x0 + side, y1)),
                        ((x0 + side / 2, y0), (x0 + side * 1.5, y0), (x0 + side, y1))):
                cx, cy = sum(p[0] for p in pts) / 3, sum(p[1] for p in pts) / 3
                t = 0.45 * cx / w + 0.55 * cy / h + rnd.uniform(-0.22, 0.22)
                tone = tones[max(0, min(len(tones) - 1, int(t * len(tones))))]
                d = "M%s Z" % " L".join("%.0f %.0f" % p for p in pts)
                out.append('<path d="%s" fill="%s"/>' % (d, tone))
                if rnd.random() < 0.11:
                    tw.append('<path class="g" d="%s" style="animation-delay:-%.1fs;animation-duration:%.1fs"/>' % (d, rnd.uniform(0, 9), rnd.uniform(5, 9)))
    css = ("<style>.g{fill:%s;opacity:0}@media (prefers-reduced-motion:no-preference){.g{animation:g 7s ease-in-out infinite}}"
           "@keyframes g{0%%,100%%{opacity:0}50%%{opacity:1}}</style>" % glint)
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" shape-rendering="crispEdges">%s%s%s</svg>' % (w, h, css, "".join(out), "".join(tw))
    (ROOT / "img" / ("field-%s.svg" % name)).write_text(svg)

field("blue", ["#3f6af2", "#3864ee", "#325eeb", "#2d58e4", "#2951d8", "#254bcc"], "#4b75f6", seed=3)
field("navy", ["#1d2a44", "#1a263e", "#172238", "#152033", "#131c2e"], "#22314f", seed=7)

# The emblem, lightened for the blue hero.
logo = (ROOT / "img/logo.svg").read_text()
g = re.search(r"<g transform.*</g>", logo).group(0)
g = g.replace('fill="#2f5bea"', 'fill="#8aa6ff"')  # navy and light blue facets, white face, on the blue hero
EMBLEM = '<svg class="hog" viewBox="60 60 392 392" aria-hidden="true" focusable="false">%s</svg>' % g

# ---------------------------------------------------------------- copy
T = {
 "en": dict(
  lang="en", file="index.html", path="", other="tr.html", olang="tr", oname="Türkçe",
  title="PrivaApps: privacy apps that run on your own computer",
  desc="PrivaVault encrypts files, PrivaClean removes hidden data from photos, videos and documents, PrivaBlock blocks ads and trackers. Free, open source, no account.",
  skip="Skip to content", menu="Main", faqnav="Questions", get="Download",
  h1="Three small privacy apps. Your data stays with you.",
  lead="Lock your files away, wipe the hidden location from your photos, block ads and trackers. Free, open source and no account.",
  dl="Download", sys="Linux, Windows", ff="Add to Firefox", cr="Add to Chrome", browsers="Firefox, Chrome, Brave, Edge",
  vault_job="Locks files in an encrypted vault", clean_job="Removes hidden data from photos and files", block_job="Blocks ads and trackers in your browser",
  leaflet="Pick an app",
  vault_v="Version 2.6 for Linux and Windows", vault_h="PrivaVault locks files in an encrypted vault",
  vault_p="Put files and folders into one .pvault file. Without the password nobody can see what is inside, not even the file names.",
  vault_f=["Forget the password and nobody can open the vault, not even us", "Share a vault with a person’s key instead of a password", "Strong encryption (AES-256-GCM) that never goes online"],
  vault_a1="An open vault in PrivaVault: the file list and the lock button", vault_a2="PrivaVault asking for the password of a locked vault",
  clean_v="Version 1.1 for Linux and Windows", clean_h="PrivaClean removes hidden data from photos and videos",
  clean_p="A photo or a phone video remembers where it was taken, which phone took it and when. PrivaClean shows you that data and wipes it before you share the file.",
  clean_f=["Photos (iPhone HEIC too), MP4 and MOV videos, PDFs, Word, Excel and PowerPoint files", "Right-click a file and clean it from the menu", "Your files never leave your computer"],
  clean_before="Before", clean_after="After",
  clean_a1="PrivaClean showing the GPS location and device details of a photo", clean_a2="PrivaClean after cleaning: the hidden data is gone",
  block_v="Version 3.4 for Firefox and Chromium", block_h="PrivaBlock blocks ads and trackers",
  block_p="It runs on well-known filter lists, stops fake bank and shop sites before they open, and grades every page from A to F by how hard it tried to track you.",
  block_f=["Firefox, Chrome, Brave, Edge and Helium", "Presses Reject all on cookie banners for you", "Turn it off for one site with one click"],
  block_a="The PrivaBlock popup on a sample page: 46 requests blocked, 6 companies named",
  src="Source code", promise_h="The PrivaApps promise",
  promise=["No account.", "No cloud.", "No tracking.", "Free.", "Open source."],
  faq_h="Questions about PrivaApps", faq_p="Anything else?", faq_a="Write to us on GitHub",
  faq=[("Do the apps cost anything?", "No. All three are free and open source: PrivaVault and PrivaClean under MIT, PrivaBlock under MPL-2.0."),
       ("Do I need an account?", "No. None of them has an account, a cloud or usage statistics."),
       ("Do they work offline?", "PrivaVault and PrivaClean work fully offline. PrivaBlock only downloads the filter lists you turn on."),
       ("Can you open my vault if I forget the password?", "No, nobody can: the password is never sent anywhere. You can also lock a vault with a key file; keep it somewhere else."),
       ("Is it safe? Why does Windows warn me?", "The apps are open source and the files come straight from GitHub. Windows shows a “Windows protected your PC” warning for every new program that is not signed with a paid certificate. Click “More info”, then “Run anyway”."),
       ("Is there a Mac or phone version?", "Not yet. PrivaVault and PrivaClean run on Windows and Linux computers. PrivaBlock also works in Firefox on Android.")],
  close_h="Install on your computer", close_p="Setup takes a few minutes and asks for no sign-up.",
  tagline="Your data stays with you.",
  f_apps="Apps", f_dl="Download", f_src="Source", f_help="Help", f_all="All releases", f_ff="Firefox add-on", f_cr="Chrome extension",
 ),
 "tr": dict(
  lang="tr", file="tr.html", path="tr.html", other="./", olang="en", oname="English",
  title="PrivaApps: kendi bilgisayarında çalışan gizlilik uygulamaları",
  desc="PrivaVault dosya şifreler, PrivaClean fotoğraf, video ve belgelerdeki gizli bilgiyi siler, PrivaBlock reklam ve izleyicileri engeller. Ücretsiz, açık kaynak, hesapsız.",
  skip="İçeriğe geç", menu="Ana menü", faqnav="Sorular", get="İndir",
  h1="Üç küçük gizlilik uygulaması. Verilerin sende kalır.",
  lead="Dosyalarını kilitle, fotoğraflardaki gizli konumu sil, reklam ve izleyicileri engelle. Ücretsiz, açık kaynak, hesap gerektirmez.",
  dl="İndir", sys="Linux, Windows", ff="Firefox'a ekle", cr="Chrome'a ekle", browsers="Firefox, Chrome, Brave, Edge",
  vault_job="Dosyaları şifreli kasaya kilitler", clean_job="Fotoğraf ve dosyalardaki gizli bilgiyi siler", block_job="Tarayıcında reklam ve izleyicileri engeller",
  leaflet="Bir uygulama seç",
  vault_v="Sürüm 2.6, Linux ve Windows", vault_h="PrivaVault dosyaları şifreli kasaya kilitler",
  vault_p="Dosya ve klasörleri tek bir .pvault dosyasına koy. Parolayı bilmeyen içini göremez, dosya adlarını bile.",
  vault_f=["Parolanı unutursan kasayı kimse açamaz, biz de", "Kasayı parola yerine kişinin anahtarıyla paylaş", "Güçlü şifreleme (AES-256-GCM), internete hiç bağlanmaz"],
  vault_a1="PrivaVault'ta açık bir kasa: dosya listesi ve kilitle düğmesi", vault_a2="PrivaVault kilitli bir kasanın parolasını istiyor",
  clean_v="Sürüm 1.1, Linux ve Windows", clean_h="PrivaClean fotoğraf ve videolardaki gizli bilgiyi siler",
  clean_p="Bir fotoğraf ya da telefon videosu çekildiği yeri, hangi telefonla ve ne zaman çekildiğini saklar. PrivaClean bunları sana gösterir ve paylaşmadan önce siler.",
  clean_f=["Fotoğraflar (iPhone HEIC dahil), MP4 ve MOV videolar, PDF, Word, Excel ve PowerPoint dosyaları", "Dosyaya sağ tıkla, menüden temizle", "Dosyaların bilgisayarından hiç çıkmaz"],
  clean_before="Önce", clean_after="Sonra",
  clean_a1="PrivaClean bir fotoğrafın GPS konumunu ve cihaz bilgisini gösteriyor", clean_a2="Temizlikten sonra PrivaClean: gizli bilgi silinmiş",
  block_v="Sürüm 3.4, Firefox ve Chromium", block_h="PrivaBlock reklam ve izleyicileri engeller",
  block_p="Bilinen filtre listeleriyle çalışır, sahte banka ve mağaza sitelerini açılmadan durdurur, her sayfaya seni ne kadar izlemeye çalıştığına göre A’dan F’ye not verir.",
  block_f=["Firefox, Chrome, Brave, Edge ve Helium", "Çerez uyarılarında senin yerine Tümünü reddet’e basar", "Tek tıkla bir sitede kapatıp açabilirsin"],
  block_a="Örnek bir sayfada PrivaBlock penceresi: 46 istek engellendi, 6 şirket listelendi",
  src="Kaynak kodu", promise_h="PrivaApps’in sözü",
  promise=["Hesap yok.", "Bulut yok.", "Takip yok.", "Ücretsiz.", "Açık kaynak."],
  faq_h="PrivaApps hakkında sorular", faq_p="Başka bir sorun mu var?", faq_a="GitHub’da bize yaz",
  faq=[("Ücretli mi?", "Hayır. Üçü de ücretsiz ve açık kaynak: PrivaVault ile PrivaClean MIT, PrivaBlock MPL-2.0 lisanslı."),
       ("Hesap açmam gerekiyor mu?", "Hayır. Hiçbirinde hesap, bulut ya da kullanım istatistiği yok."),
       ("İnternet olmadan çalışır mı?", "PrivaVault ve PrivaClean tamamen çevrimdışı çalışır. PrivaBlock sadece açtığın filtre listelerini indirir."),
       ("Parolamı unutursam kasayı açabilir misin?", "Hayır, kimse açamaz: parola hiçbir yere gönderilmez. Kasayı bir anahtar dosyasıyla da kilitleyebilirsin; onu ayrı bir yerde sakla."),
       ("Güvenli mi? Windows neden uyarı veriyor?", "Uygulamalar açık kaynak ve dosyalar doğrudan GitHub’dan gelir. Windows, ücretli bir sertifikayla imzalanmamış her yeni programda “Bilgisayarınız korundu” uyarısı gösterir. “Ek bilgi”ye, sonra “Yine de çalıştır”a bas."),
       ("Mac ya da telefon sürümü var mı?", "Şimdilik yok. PrivaVault ve PrivaClean Windows ve Linux bilgisayarlarda çalışır. PrivaBlock Android’de Firefox ile de çalışır.")],
  close_h="Bilgisayarına kur", close_p="Kurulum birkaç dakika sürer, kayıt istemez.",
  tagline="Verilerin sende kalır.",
  f_apps="Uygulamalar", f_dl="İndir", f_src="Kaynak", f_help="Yardım", f_all="Tüm sürümler", f_ff="Firefox eklentisi", f_cr="Chrome eklentisi",
 ),
}

X = {
 "en": dict(ver_word="Version", dl_win="Download for Windows", pick="Pick your distribution", pick_browser="Pick your browser", more_files="Other files", f_appimage="AppImage, any distribution", f_portable="Portable, no install (.exe)", f_setup="Installer (.exe)", f_cr_store="Add to Chrome", f_ff_store="Add to Firefox", dl_note="Files come straight from the GitHub releases. Older versions and checksums:", rel_and="and", how="How to install", how_steps=["Open the downloaded .exe file.", "If Windows says “Windows protected your PC”, click “More info”, then “Run anyway”. The file is not signed because signing certificates cost money; the code is open.", "When setup is done, open the app from the Start menu."], on_phone="This app runs on Windows and Linux computers. Send yourself the link below and download it there.", on_ios="On iPhone there is no add-on for Safari. Add it on your computer, or in Firefox on Android.", on_mac="There is no Mac version yet. You can install it on a Windows or Linux computer.", share="Send the link to my computer", shared="Link copied", phone_note="On your phone? The apps run on Windows and Linux computers. Send yourself the link:"),
 "tr": dict(ver_word="Sürüm", dl_win="Windows için indir", pick="Dağıtımını seç", pick_browser="Tarayıcını seç", more_files="Diğer dosyalar", f_appimage="AppImage, her dağıtımda", f_portable="Taşınabilir, kurulumsuz (.exe)", f_setup="Kurulum (.exe)", f_cr_store="Chrome'a ekle", f_ff_store="Firefox'a ekle", dl_note="Dosyalar doğrudan GitHub sürümlerinden gelir. Eski sürümler ve sağlama toplamları:", rel_and="ve", how="Kurulum nasıl yapılır?", how_steps=["İndirilen .exe dosyasını aç.", "Windows “Bilgisayarınız korundu” derse “Ek bilgi”ye, sonra “Yine de çalıştır”a bas. Dosya imzalı değil, çünkü imza sertifikası ücretli; kodun tamamı açık.", "Kurulum bitince uygulamayı Başlat menüsünden aç."], on_phone="Bu uygulama Windows ve Linux bilgisayarlarda çalışır. Bağlantıyı kendine gönder, bilgisayardan indir.", on_ios="iPhone’da Safari için eklenti yok. Bilgisayarında ya da Android’de Firefox ile kurabilirsin.", on_mac="Mac sürümü henüz yok. Windows ya da Linux bir bilgisayara kurabilirsin.", share="Bağlantıyı bilgisayarıma gönder", shared="Bağlantı kopyalandı", phone_note="Telefondan mı bakıyorsun? Uygulamalar Windows ve Linux bilgisayarlarda çalışır. Bağlantıyı kendine gönder:"),
}
for k in T: T[k].update(X[k])

ARROW = '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2v9M4 7.5 8 11.5 12 7.5M3 14h10"/></svg>'
PLUS = '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 3v10M3 8h10"/></svg>'

def e(s): return html.escape(s, quote=True)

# Cache-busting: the pages ask for site.css/site.js by content hash, so a browser never pairs new HTML with an old cached script.
import hashlib
ASSET_V = hashlib.sha1((ROOT / "site.css").read_bytes() + (ROOT / "site.js").read_bytes()).hexdigest()[:8]

def leaflet(c, hid):
    return f'''<div class="leaflet" role="group" aria-labelledby="{hid}">
  <h2 class="sr" id="{hid}">{e(c["leaflet"])}</h2>
  <article class="panel panel--l">
    <img src="img/privavault.svg" alt="" width="52" height="52">
    <h3><a href="#vault">PrivaVault</a></h3><p>{e(c["vault_job"])}</p>
    <div class="panel__go"><a class="btn" href="#get-vault">{ARROW}{e(c["dl"])}</a><span>{e(c["sys"])}</span></div>
  </article>
  <article class="panel panel--m">
    <img src="img/privaclean.svg" alt="" width="52" height="52">
    <h3><a href="#clean">PrivaClean</a></h3><p>{e(c["clean_job"])}</p>
    <div class="panel__go"><a class="btn" href="#get-clean">{ARROW}{e(c["dl"])}</a><span>{e(c["sys"])}</span></div>
  </article>
  <article class="panel panel--r">
    <img src="img/privablock.svg" alt="" width="52" height="52">
    <h3><a href="#block">PrivaBlock</a></h3><p>{e(c["block_job"])}</p>
    <div class="panel__go" data-browser><a class="btn" data-for="chrome" href="{CWS}">{PLUS}{e(c["cr"])}</a><a class="btn btn--ghost" data-for="firefox" href="{AMO}">{PLUS}{e(c["ff"])}</a></div>
  </article>
</div>'''

def release(repo):
    """Latest release assets from GitHub at build time; rebuild after each release so the links follow."""
    try:
        with urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/repos/TNFX1/{repo}/releases/latest", headers={"User-Agent": "site-build"}), timeout=15) as r:
            d = json.load(r)
    except Exception as ex:
        raise SystemExit(f"cannot read {repo} release: {ex}")
    pick = lambda ok: next((x for x in d["assets"] if ok(x["name"])), None)
    return d["tag_name"].lstrip("v"), {
        "setup": pick(lambda n: n.endswith("-setup.exe")), "portable": pick(lambda n: "Portable" in n and n.endswith(".exe")),
        "deb": pick(lambda n: n.endswith(".deb")), "rpm": pick(lambda n: n.endswith(".rpm")),
        "appimage": pick(lambda n: n.endswith(".AppImage")), "arch": pick(lambda n: n.endswith(".pkg.tar.zst"))}

REL = {r: release(r) for r in ("PrivaVault", "PrivaClean")}
assert all(REL[r][1]["setup"] and REL[r][1]["deb"] and REL[r][1]["rpm"] and REL[r][1]["arch"] for r in REL), REL

def mb(x): return f"{x['size'] / 1e6:.0f} MB" if x["size"] > 2e7 else f"{x['size'] / 1e6:.1f} MB"

def dlrow(c, repo):
    ver, a = REL[repo]
    def lin(k, label):
        return f'<a class="btn btn--ghost" href="{a[k]["browser_download_url"]}" download>{ARROW}{e(label)}<small>{mb(a[k])}</small></a>'
    def f(k, label):
        x = a.get(k)
        return f'<li><a class="file" href="{x["browser_download_url"]}" download>{ARROW}<span>{e(label)}</span><small>{mb(x)}</small></a></li>' if x else ""
    return f'''<div class="dl" id="get-{repo[5:].lower()}" style="--n:{0 if repo == "PrivaVault" else 1}">
  <div class="dl__app"><img src="img/{repo.lower()}.svg" alt="" width="48" height="48"><div><h3>{repo}</h3><p>{e(c["ver_word"])} {ver}</p></div></div>
  <div data-os="win"><p class="dl__btns"><a class="btn" href="{a["setup"]["browser_download_url"]}" download>{ARROW}{e(c["dl_win"])}<small>{mb(a["setup"])}</small></a></p>
  <details class="dl__more dl__how"><summary>{e(c["how"])}</summary><ol>{"".join(f"<li>{e(s)}</li>" for s in c["how_steps"])}</ol></details></div>
  <p class="dl__say" data-os="mobile">{e(c["on_phone"])}</p><p class="dl__say" data-os="mac">{e(c["on_mac"])}</p>
  <div data-os="linux"><p class="dl__pick">{e(c["pick"])}</p><p class="dl__btns">{lin("deb", "Ubuntu, Debian")}{lin("rpm", "Fedora, openSUSE")}{lin("arch", "Arch, CachyOS")}</p></div>
  <details class="dl__more"><summary>{e(c["more_files"])}</summary><ul>{f("appimage", c["f_appimage"])}{f("portable", c["f_portable"])}{f("setup", c["f_setup"])}{f("deb", "Ubuntu, Debian (.deb)")}{f("rpm", "Fedora, openSUSE (.rpm)")}{f("arch", "Arch, CachyOS (.pkg.tar.zst)")}</ul></details>
</div>'''

def downloads(c):
    return f'''<div class="dls" id="get">
{dlrow(c, "PrivaVault")}
{dlrow(c, "PrivaClean")}
<div class="dl" id="get-block" style="--n:2">
  <div class="dl__app"><img src="img/privablock.svg" alt="" width="48" height="48"><div><h3>PrivaBlock</h3><p>{e(c["ver_word"])} 3.4</p></div></div>
  <div><p class="dl__pick">{e(c["pick_browser"])}</p><p class="dl__btns" data-browser><a class="btn" data-for="chrome" href="{CWS}">{PLUS}{e(c["f_cr_store"])}<small>Chrome, Brave, Edge</small></a><a class="btn btn--ghost" data-for="firefox" href="{AMO}">{PLUS}{e(c["f_ff_store"])}<small>Firefox</small></a></p></div>
  <p class="dl__say" data-os="ios">{e(c["on_ios"])}</p>
</div>
</div>
<p class="dls__note">{e(c["dl_note"])} <a class="link" href="{GH}PrivaVault/releases">PrivaVault</a> {e(c["rel_and"])} <a class="link" href="{GH}PrivaClean/releases">PrivaClean</a></p>'''

def localize(html_, lang):
    """Use img/<lang>/<file> where a translated screenshot exists."""
    return re.sub(r'src="img/([^"/]+)"', lambda m: f'src="img/{lang}/{m[1]}"' if (ROOT / "img" / lang / m[1]).exists() else m[0], html_)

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
<script>try{{var c=localStorage.getItem("lang"),l=((navigator.languages&&navigator.languages[0])||navigator.language||"").toLowerCase();{redirect}}}catch(e){{}}var u=navigator.userAgent,d=document.documentElement,ios=/iPhone|iPad|iPod/.test(u)||(/Macintosh/.test(u)&&navigator.maxTouchPoints>1),and=/Android/.test(u);d.classList.add("js",ios?"os-mobile":and?"os-mobile":/Macintosh/.test(u)?"os-mac":/Linux|X11|CrOS/.test(u)?"os-linux":"os-win");if(ios)d.classList.add("os-ios");if(and)d.classList.add("os-android")</script>
<meta property="og:type" content="website">
<meta property="og:title" content="{e(c["title"])}">
<meta property="og:description" content="{e(c["desc"])}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2f5bea">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/ibm-plex-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css?v={ASSET_V}">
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
  {leaflet(c, "pick-1")}
</section>

<section class="app app--vault paper" id="vault" aria-labelledby="vault-h">
  <div class="app__text">
    <p class="ver"><img src="img/privavault.svg" alt="" width="36" height="36">{e(c["vault_v"])}</p>
    <h2 id="vault-h">{e(c["vault_h"])}</h2>
    <p class="lead">{e(c["vault_p"])}</p>
    {facts(c["vault_f"])}
    <p class="actions"><a class="btn" href="#get-vault">{ARROW}{e(c["dl"])}</a><a class="link" href="{GH}PrivaVault">{e(c["src"])}</a></p>
  </div>
  <div class="app__art">
    <figure class="sheet"><img src="img/vault-dark-2.6.0.webp" alt="{e(c["vault_a1"])}" width="1040" height="760" loading="lazy"></figure>
  </div>
</section>

<section class="app app--clean field field--navy" id="clean" aria-labelledby="clean-h">
  <div class="app__art">
    <div class="cleaner" data-cleaner>
      <figure class="sheet cleaner__after"><img src="img/clean-after.webp" alt="{e(c["clean_a2"])}" width="384" height="540" loading="lazy"></figure>
      <figure class="sheet cleaner__before"><img src="img/clean-before.webp" alt="{e(c["clean_a1"])}" width="384" height="540" loading="lazy"></figure>
    </div>
    <p class="toggle" role="group"><button type="button" class="toggle__b" data-clean="false" aria-pressed="true">{e(c["clean_before"])}</button><button type="button" class="toggle__b" data-clean="true" aria-pressed="false">{e(c["clean_after"])}</button></p>
  </div>
  <div class="app__text">
    <p class="ver"><img src="img/privaclean.svg" alt="" width="36" height="36">{e(c["clean_v"])}</p>
    <h2 id="clean-h">{e(c["clean_h"])}</h2>
    <p class="lead">{e(c["clean_p"])}</p>
    {facts(c["clean_f"])}
    <p class="actions"><a class="btn" href="#get-clean">{ARROW}{e(c["dl"])}</a><a class="link" href="{GH}PrivaClean">{e(c["src"])}</a></p>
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
    <figure class="sheet sheet--tall"><img src="img/privablock-popup.webp" alt="{e(c["block_a"])}" width="580" height="1070" loading="lazy"></figure>
  </div>
</section>

<section class="promise field field--blue" aria-labelledby="promise-h">
  <h2 id="promise-h" class="sr">{e(c["promise_h"])}</h2>
  <ul>{promise}</ul>
</section>

<section class="faq paper" id="faq" aria-labelledby="faq-h">
  <div class="faq__head">
    <h2 id="faq-h">{e(c["faq_h"])}</h2>
    <p>{e(c["faq_p"])} <a class="link" href="https://github.com/TNFX1/TNFX1.github.io/issues">{e(c["faq_a"])}</a></p>
  </div>
  <div class="faq__list">{faq}</div>
</section>

<section class="close field field--navy" aria-labelledby="close-h">
  <h2 id="close-h">{e(c["close_h"])}</h2>
  <p class="lead">{e(c["close_p"])}</p>
  <div class="phone" data-os="mobile"><p>{e(c["phone_note"])}</p><p><button class="btn" type="button" data-share data-done="{e(c["shared"])}">{e(c["share"])}</button></p><p class="phone__url">tnfx1.github.io</p></div>
  {downloads(c)}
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
<script src="site.js?v={ASSET_V}" defer></script>
</body>
</html>
'''

for c in T.values():
    (ROOT / c["file"]).write_text(localize(page(c), c["lang"]))
print("built", ", ".join(c["file"] for c in T.values()))
