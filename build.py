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
                if rnd.random() < 0.16:
                    tw.append('<path class="g" d="%s" style="animation-delay:-%.1fs;animation-duration:%.1fs"/>' % (d, rnd.uniform(0, 4), rnd.uniform(2.4, 4.2)))
    css = ("<style>.g{fill:%s;opacity:0}@media (prefers-reduced-motion:no-preference){.g{animation:g 7s ease-in-out infinite}}"
           "@keyframes g{0%%,100%%{opacity:0}50%%{opacity:1}}</style>" % glint)
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" shape-rendering="crispEdges">%s%s%s</svg>' % (w, h, css, "".join(out), "".join(tw))
    (ROOT / "img" / ("field-%s.svg" % name)).write_text(svg)

field("blue", ["#3f6af2", "#3864ee", "#325eeb", "#2d58e4", "#2951d8", "#254bcc"], "#6189ff", seed=3)
field("navy", ["#1d2a44", "#1a263e", "#172238", "#152033", "#131c2e"], "#2b3d63", seed=7)
# Each app spread sits on its own emblem colour, dark enough for white text (#dde6ff secondary stays above 5:1 on the lightest tone).
field("vault", ["#26395f", "#22345a", "#1f2f52", "#1b2a4a", "#18253f"], "#3a5490", seed=11)
field("clean", ["#12665e", "#106058", "#0e5852", "#0c504b", "#0a4743"], "#21907f", seed=5)
field("block", ["#1f3c9e", "#1c3793", "#193288", "#162d7d", "#132872"], "#3459d2", seed=9)

# PrivaVault's quills are blue like its ground; lighten them the way PrivaBlock's and PrivaClean's already are.
LIGHT = {"privavault": {"#2348c8": "#c3d1ff", "#4c78ff": "#ffffff"}}

def mark(app):
    g = re.search(r"<g transform.*</g>", (ROOT / f"img/{app}.svg").read_text()).group(0)
    for a, b in LIGHT.get(app, {}).items(): g = g.replace(f'fill="{a}"', f'fill="{b}"')
    return f'<svg class="mark" viewBox="40 40 432 432" aria-hidden="true" focusable="false">{g}</svg>'

# The PrivaApps hedgehog in the logo's own colours, without its white tile, for the hero.
# A navy contour (the logo's own navy) behind it, so the blue quills never melt into the blue field.
_g = re.search(r"<g transform.*</g>", (ROOT / "img/logo.svg").read_text()).group(0)
_edge = '<g fill="#172238" stroke="#172238" stroke-width="16" stroke-linejoin="round">%s</g>' % re.sub(r' fill="#[0-9a-fA-F]+"', "", _g)
def fly(g):
    """Each quill facet gets its own start (offset, turn, delay); CSS flies them together into the hedgehog on load.
    The contour and the coloured copy draw the same facets in the same order, so the same seed keeps each pair together."""
    rnd = random.Random(4)
    def one(m):
        p = [float(v) for v in re.split(r"[ ,]+", m[1])]
        a = math.atan2(sum(p[1::2]) / 3 - 236, sum(p[::2]) / 3 - 256) + rnd.uniform(-.5, .5)
        d = rnd.uniform(140, 420)
        return '<polygon style="--x:%dpx;--y:%dpx;--r:%ddeg;--d:%.2fs" points="%s"' % (math.cos(a) * d * 1.3, math.sin(a) * d, rnd.uniform(-200, 200), rnd.uniform(0, .5), m[1])
    return re.sub(r'<polygon points="([^"]+)"', one, g)
EMBLEM = '<svg class="hog" viewBox="48 48 416 416" aria-hidden="true" focusable="false">%s%s</svg>' % (fly(_edge), fly(_g))

# ---------------------------------------------------------------- moving parts laid over the home screenshots
# Drawn in the screenshot's own pixels, so they scale with it. Positions were measured on the .webp files:
# after recapturing a home screenshot, measure again. CSS and site.js play them; the shot alone is the resting state.
CIPHER = ["x7Kq9fZ2mR", "Hs3vNc6pYd", "Qe8uWk2nBz7h", "r5Tj9oVy3sGf", "Lm1cAx8wEb", "u4RgPz6tQn2a", "Vb7eKy1mXs", "j9DwFh3cLo5T", "Zt2iGn8rUa4v"]
def fx(kind, w, h, body): return f'<svg class="fx fx--{kind}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false">{body}</svg>'
def fx_vault(lang):
    def rows(y0, step, end, xs, size):
        return "".join(f'<g class="fx__r" style="--i:{i}"><rect x="{x - 4}" y="{y0 + i * step - 21:.0f}" width="{end - x}" height="42" fill="#162034"/><text x="{x}" y="{y0 + i * step + size * .35:.0f}" font-size="{size}">{CIPHER[i]}</text></g>' for i, x in enumerate(xs))
    y = 460 if lang == "tr" else 376
    return fx("wide", 1400, 1043, rows(y, 61.5, 700, (451, 479, 507, 507, 451, 479, 479, 450, 450), 21)) \
         + fx("phone", 780, 1137, rows(581, 60.7, 570, (131, 163, 194, 194, 131, 161, 161, 129, 129), 24))
def fx_block(): return fx("count", 580, 1520, '<rect x="20" y="126" width="200" height="106" fill="#2e5cea"/><text x="25" y="224" font-size="129">0</text>')
def fx_clean(lang, gone):
    def rows(x, right, size, data):
        out = ""
        for i, (y1, x1, y2, x2) in enumerate(data):
            bw = size * (len(gone) * .56 + 1.3)
            out += (f'<g class="fx__s" style="--i:{i}"><rect class="fx__dim" x="{x - 3}" y="{y1 - size}" width="{max(x1, x2) - x + 8}" height="{y2 - y1 + 2 * size}" fill="#162034"/>'
                    f'<rect class="fx__line" x="{x}" y="{y1}" width="{x1 - x}" height="2.5"/><rect class="fx__line" x="{x}" y="{y2}" width="{x2 - x}" height="2"/>'
                    f'<g class="fx__gone"><rect x="{right - bw:.0f}" y="{(y1 + y2) / 2 - size * .85:.0f}" width="{bw:.0f}" height="{size * 1.7:.0f}" rx="{size * .85:.0f}"/><text x="{right - bw / 2:.0f}" y="{(y1 + y2) / 2 + size * .35:.0f}" font-size="{size}" text-anchor="middle">{e(gone)}</text></g></g>')
        return out
    tr = lang == "tr"
    a = (993, 1041, 1011, 1008, 1152, 936, 1141, 1004, 1089, 1044) if tr else (1016, 1040, 1003, 1008, 1107, 936, 1106, 1004, 1129, 1044)
    b = (228, 295, 253, 249, 451, 148, 436, 244, 362, 300, 376, 134) if tr else (260, 295, 243, 249, 388, 148, 387, 244, 419, 300, 224, 134)
    ya, yb = (202, 234, 289, 318, 435, 465, 522, 551, 668, 697), (283, 328, 406, 446, 610, 652, 732, 771, 936, 976, 1140, 1180)
    pack = lambda y, x: [(y[i], x[i], y[i + 1], x[i + 1]) for i in range(0, len(y), 2)]
    # The struck list stays put to the end. Only the file row and the button, which sit in the same place on the "after" shot, change to it (CSS clips the rest away);
    # the phone crop has neither, so it gets the app's own closing line in its empty space.
    done = "Yeniden kontrol edildi: hiçbir şey kalmadı" if tr else "Checked again: nothing left"
    note = f'<g class="fx__done"><rect x="58" y="1400" width="682" height="84" rx="12" fill="#12382c"/><path d="M90 1442l10 10 18-20" fill="none" stroke="#58d39a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><text x="138" y="1451" font-size="26" fill="#58d39a">{e(done)}</text></g>'
    return (fx("wide", 1400, 1043, rows(889, 1340, 18, pack(ya, a))) + fx("phone", 798, 1666, rows(84, 718, 24, pack(yb, b)) + note)
            + '<img class="fx fx--wide fx--after" src="img/clean-wide-after.webp" alt="" width="1400" height="1043" loading="lazy">')

# ---------------------------------------------------------------- copy
T = {
 "en": dict(
  lang="en", file="index.html", path="", other="tr.html", olang="tr", oname="Türkçe",
  title="PrivaApps: privacy apps that run on your own computer",
  desc="PrivaVault encrypts files, PrivaClean removes hidden data from photos, videos and documents, PrivaBlock blocks ads and trackers. Free, open source, no account.",
  skip="Skip to content", menu="Main", faqnav="Questions", get="Download",
  h1="Easy privacy for everyone.",
  lead="Lock your files away, wipe the hidden location from your photos, block ads and trackers. Free, open source and no account.",
  dl="Download", sys="Linux, Windows", ff="Add to Firefox", cr="Add to Chrome", browsers="Firefox, Chrome, Brave, Edge",
  vault_job="Locks files in an encrypted vault", clean_job="Removes hidden data from photos and files", block_job="Blocks ads and trackers in your browser",
  leaflet="Pick an app",
  vault_v="Version 2.6 for Linux and Windows", vault_h="PrivaVault locks files in an encrypted vault",
  vault_p="Put files and folders into one .pvault file. Without the password nobody can see what is inside, not even the file names.",
  vault_f=["Forget the password and nobody can open the vault, not even us", "Share a vault with a person’s key instead of a password", "Strong encryption (AES-256-GCM) that never goes online"],
  vault_a1="An open vault in PrivaVault and the files inside it", vault_a2="PrivaVault asking for the password of a locked vault",
  clean_v="Version 1.1 for Linux and Windows", clean_h="PrivaClean removes hidden data from photos and videos",
  clean_p="A photo or a phone video remembers where it was taken, which phone took it and when. PrivaClean shows you that data and wipes it before you share the file.",
  clean_f=["Photos (iPhone HEIC too), MP4 and MOV videos, PDFs, Word, Excel and PowerPoint files", "Right-click a file and clean it from the menu", "Your files never leave your computer"],
  clean_before="Before", clean_after="After",
  clean_a1="PrivaClean showing the GPS location and device details of a photo", clean_a2="PrivaClean after cleaning: the hidden data is gone",
  block_v="Version 3.4 for Firefox and Chromium", block_h="PrivaBlock blocks ads and trackers",
  block_p="It runs on well-known filter lists, stops fake bank and shop sites before they open, and grades every page from A to F by how hard it tried to track you.",
  block_f=["Firefox, Chrome, Brave, Edge and Helium", "Presses Reject all on cookie banners for you", "Turn it off for one site with one click"],
  block_a="The PrivaBlock popup on a sample page: 46 requests blocked, tracking grade E, the six companies listed",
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
  h1="Herkes için kolay gizlilik.",
  lead="Dosyalarını kilitle, fotoğraflardaki gizli konumu sil, reklam ve izleyicileri engelle. Ücretsiz, açık kaynak, hesap gerektirmez.",
  dl="İndir", sys="Linux, Windows", ff="Firefox'a ekle", cr="Chrome'a ekle", browsers="Firefox, Chrome, Brave, Edge",
  vault_job="Dosyaları şifreli kasaya kilitler", clean_job="Fotoğraf ve dosyalardaki gizli bilgiyi siler", block_job="Tarayıcında reklam ve izleyicileri engeller",
  leaflet="Bir uygulama seç",
  vault_v="Sürüm 2.6, Linux ve Windows", vault_h="PrivaVault dosyaları şifreli kasaya kilitler",
  vault_p="Dosya ve klasörleri tek bir .pvault dosyasına koy. Parolayı bilmeyen içini göremez, dosya adlarını bile.",
  vault_f=["Parolanı unutursan kasayı kimse açamaz, biz de", "Kasayı parola yerine kişinin anahtarıyla paylaş", "Güçlü şifreleme (AES-256-GCM), internete hiç bağlanmaz"],
  vault_a1="PrivaVault'ta açık bir kasa ve içindeki dosyalar", vault_a2="PrivaVault kilitli bir kasanın parolasını istiyor",
  clean_v="Sürüm 1.1, Linux ve Windows", clean_h="PrivaClean fotoğraf ve videolardaki gizli bilgiyi siler",
  clean_p="Bir fotoğraf ya da telefon videosu çekildiği yeri, hangi telefonla ve ne zaman çekildiğini saklar. PrivaClean bunları sana gösterir ve paylaşmadan önce siler.",
  clean_f=["Fotoğraflar (iPhone HEIC dahil), MP4 ve MOV videolar, PDF, Word, Excel ve PowerPoint dosyaları", "Dosyaya sağ tıkla, menüden temizle", "Dosyaların bilgisayarından hiç çıkmaz"],
  clean_before="Önce", clean_after="Sonra",
  clean_a1="PrivaClean bir fotoğrafın GPS konumunu ve cihaz bilgisini gösteriyor", clean_a2="Temizlikten sonra PrivaClean: gizli bilgi silinmiş",
  block_v="Sürüm 3.4, Firefox ve Chromium", block_h="PrivaBlock reklam ve izleyicileri engeller",
  block_p="Bilinen filtre listeleriyle çalışır, sahte banka ve mağaza sitelerini açılmadan durdurur, her sayfaya seni ne kadar izlemeye çalıştığına göre A’dan F’ye not verir.",
  block_f=["Firefox, Chrome, Brave, Edge ve Helium", "Çerez uyarılarında senin yerine Tümünü reddet’e basar", "Tek tıkla bir sitede kapatıp açabilirsin"],
  block_a="Örnek bir sayfada PrivaBlock penceresi: 46 istek engellendi, izleme notu E, altı şirket listelendi",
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
# App pages (/privavault/ …): their own copy.
P = {
 "en": dict(more="Learn more", home="Home", demo_h="Before and after", steps_h="How it works", feat_h="What it does",
  vault_lbl=("Unlocked", "Locked"), block_lbl=("Without PrivaBlock", "With PrivaBlock"), clean_lbl=("Before", "After"),
  vault_demo="Unlocked, you see your files. Locked, nobody does.", block_demo="The same page, without and with PrivaBlock.", clean_demo="The same photo, before and after cleaning.",
  vault_d1="An open vault: the files inside are visible", vault_d2="The same vault locked: it asks for the password",
  block_d1="A news page with three ads and a cookie banner", block_d2="The same page with PrivaBlock: no ads, no banner",
  vault_alts=["PrivaVault’s Lock files screen with two folders and a file added", "The password typed twice in PrivaVault, rated strong", "PrivaVault says the vault was created and shows where the .pvault file is"],
  clean_alt1="PrivaClean waiting for files, with the kinds of hidden data it looks for",
  vault_steps=["Pick files or folders.", "Choose a password, or a person’s key.", "You get one .pvault file. Only the password opens it."],
  block_steps=["Add it to your browser.", "Browse as usual: ads and trackers stop before they load.", "Open its window to see what was blocked and the page’s A–F grade."],
  clean_steps=["Drop in photos, videos or documents.", "See what they hide: where, which device, when.", "Clean them. A clean copy is saved next to the original."],
  qa_h="Common questions", qa_p="Something else?", qa_a="Ask on GitHub",
  vault_qa=[("What if I forget the password?", "Then nobody can open the vault, us included: the password never leaves your computer. If you locked it with your own key too, your key still opens it."),
            ("How do I share a vault without sharing a password?", "Each person creates their key in Settings → My key and sends you their public key. Paste those keys on the Lock screen; each of them opens the vault with their own key."),
            ("Are file names hidden too?", "Yes. Without the password nobody can see what is inside, not even the names of the files."),
            ("Do my old vaults still open?", "Yes, every older vault opens in 2.6. A vault made by 2.6 uses a new format and does not open in older versions.")],
  block_qa=[("What does the A–F grade mean?", "It shows how hard a page tries to track you. The more tracking companies and requests on a page, the lower the grade. PrivaBlock blocks them either way."),
            ("A site doesn’t work. What do I do?", "Open PrivaBlock’s window and turn it off for that site with one click. “Something broken on this site?” lets you tell us."),
            ("What does it do with cookie banners?", "Where a site asks about cookies, PrivaBlock presses “Reject all” for you."),
            ("Which browsers does it work in?", "Firefox, Chrome, Brave, Edge and Helium on computers, and Firefox on Android.")],
  clean_qa=[("Does it change my original file?", "No. PrivaClean saves a clean copy next to it, named like photo.clean.jpg, and leaves the original as it was."),
            ("Which files can it clean?", "Photos (iPhone HEIC too), MP4 and MOV videos, PDFs, and Word, Excel and PowerPoint files."),
            ("Why won’t it clean a signed PDF?", "Cleaning rewrites the file, which would break its digital signature (e-Devlet documents, signed contracts). PrivaClean still shows what such a PDF holds, but leaves it alone.")]),
 "tr": dict(more="Daha fazlası", home="Ana sayfa", demo_h="Önce ve sonra", steps_h="Nasıl çalışır?", feat_h="Neler yapar?",
  vault_lbl=("Açık", "Kilitli"), block_lbl=("PrivaBlock yokken", "PrivaBlock ile"), clean_lbl=("Önce", "Sonra"),
  vault_demo="Açıkken dosyalarını görürsün. Kilitliyken kimse göremez.", block_demo="Aynı sayfa, PrivaBlock yokken ve varken.", clean_demo="Aynı fotoğraf, temizlikten önce ve sonra.",
  vault_d1="Açık bir kasa: içindeki dosyalar görünüyor", vault_d2="Aynı kasa kilitli: parola istiyor",
  block_d1="Üç reklam ve çerez uyarısı olan bir haber sayfası", block_d2="Aynı sayfa PrivaBlock ile: reklam yok, uyarı yok",
  vault_alts=["PrivaVault’un Dosyaları kilitle ekranı: iki klasör ve bir dosya eklenmiş", "PrivaVault’ta iki kez yazılmış, güçlü bulunan parola", "PrivaVault kasanın oluştuğunu ve .pvault dosyasının yerini gösteriyor"],
  clean_alt1="Dosya bekleyen PrivaClean ve aradığı gizli bilgi türleri",
  vault_steps=["Dosya ya da klasör seç.", "Bir parola ya da bir kişinin anahtarını seç.", "Tek bir .pvault dosyası çıkar. Onu yalnızca parola açar."],
  block_steps=["Tarayıcına ekle.", "Her zamanki gibi gez: reklam ve izleyiciler yüklenmeden durur.", "Penceresini aç, neyin engellendiğini ve sayfanın A–F notunu gör."],
  clean_steps=["Fotoğraf, video ya da belgeleri bırak.", "Neyi sakladıklarını gör: nerede, hangi cihazla, ne zaman.", "Temizle. Temiz kopya orijinalin yanına kaydedilir."],
  qa_h="Sık sorulanlar", qa_p="Başka bir sorun mu var?", qa_a="GitHub’da sor",
  vault_qa=[("Parolamı unutursam ne olur?", "Kasayı kimse açamaz, biz de: parola bilgisayarından hiç çıkmaz. Kasayı kendi anahtarınla da kilitlediysen, anahtarın onu yine açar."),
            ("Kasayı parola vermeden nasıl paylaşırım?", "Her kişi Ayarlar → Anahtarım’dan kendi anahtarını oluşturur ve açık anahtarını sana gönderir. O anahtarları Kilitle ekranına yapıştır; her biri kasayı kendi anahtarıyla açar."),
            ("Dosya adları da gizli mi?", "Evet. Parola olmadan içinde ne olduğu, dosyaların adları bile görünmez."),
            ("Eski kasalarım açılır mı?", "Evet, eski kasaların hepsi 2.6’da açılır. 2.6 ile yapılan bir kasa yeni biçimdedir ve eski sürümlerde açılmaz.")],
  block_qa=[("A–F notu ne demek?", "Bir sayfanın seni ne kadar izlemeye çalıştığını gösterir. Sayfada izleyen şirket ve istek arttıkça not düşer. PrivaBlock hepsini yine de engeller."),
            ("Bir site çalışmıyor, ne yapayım?", "PrivaBlock’un penceresini aç, o sitede tek tıkla kapat. “Bu sitede bir şey mi bozuk?” ile bize de haber verebilirsin."),
            ("Çerez uyarılarında ne yapar?", "Bir site çerez sorduğunda senin yerine “Tümünü reddet”e basar."),
            ("Hangi tarayıcılarda çalışır?", "Bilgisayarda Firefox, Chrome, Brave, Edge ve Helium’da; Android’de Firefox’ta.")],
  clean_qa=[("Orijinal dosyam değişir mi?", "Hayır. PrivaClean yanına foto.clean.jpg gibi adlı temiz bir kopya kaydeder, orijinal olduğu gibi kalır."),
            ("Hangi dosyaları temizler?", "Fotoğraflar (iPhone HEIC dahil), MP4 ve MOV videolar, PDF, Word, Excel ve PowerPoint dosyaları."),
            ("İmzalı PDF’leri neden temizlemiyor?", "Temizlik dosyayı yeniden yazar, bu da dijital imzayı bozar (e-Devlet belgeleri, imzalı sözleşmeler). PrivaClean böyle bir PDF’te ne olduğunu yine gösterir ama ona dokunmaz.")]),
}
for k in T: T[k].update(X[k]); T[k].update(P[k])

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
    <h3><a href="privavault/{c["path"]}">PrivaVault</a></h3><p>{e(c["vault_job"])}</p>
    <div class="panel__go"><a class="btn" href="#get-vault">{ARROW}{e(c["dl"])}</a><span>{e(c["sys"])}</span></div>
  </article>
  <article class="panel panel--m">
    <img src="img/privablock.svg" alt="" width="52" height="52">
    <h3><a href="privablock/{c["path"]}">PrivaBlock</a></h3><p>{e(c["block_job"])}</p>
    <div class="panel__go" data-browser><a class="btn" data-for="chrome" href="{CWS}">{PLUS}{e(c["cr"])}</a><a class="btn btn--ghost" data-for="firefox" href="{AMO}">{PLUS}{e(c["ff"])}</a></div>
  </article>
  <article class="panel panel--r">
    <img src="img/privaclean.svg" alt="" width="52" height="52">
    <h3><a href="privaclean/{c["path"]}">PrivaClean</a></h3><p>{e(c["clean_job"])}</p>
    <div class="panel__go"><a class="btn" href="#get-clean">{ARROW}{e(c["dl"])}</a><span>{e(c["sys"])}</span></div>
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
BLOCK_VER = "3.4.8"  # PrivaBlock store version (no GitHub release assets to read); bump with each release
assert all(REL[r][1]["setup"] and REL[r][1]["deb"] and REL[r][1]["rpm"] and REL[r][1]["arch"] for r in REL), REL

def mb(x): return f"{x['size'] / 1e6:.0f} MB" if x["size"] > 2e7 else f"{x['size'] / 1e6:.1f} MB"

def dlrow(c, repo):
    ver, a = REL[repo]
    def lin(k, label):
        return f'<a class="btn btn--ghost" href="{a[k]["browser_download_url"]}" download>{ARROW}{e(label)}<small>{mb(a[k])}</small></a>'
    def f(k, label):
        x = a.get(k)
        return f'<li><a class="file" href="{x["browser_download_url"]}" download>{ARROW}<span>{e(label)}</span><small>{mb(x)}</small></a></li>' if x else ""
    return f'''<div class="dl" id="get-{repo[5:].lower()}" style="--n:{0 if repo == "PrivaVault" else 2}">
  <div class="dl__app"><img src="img/{repo.lower()}.svg" alt="" width="48" height="48"><div><h3>{repo}</h3><p>{e(c["ver_word"])} {ver}</p></div></div>
  <div data-os="win"><p class="dl__btns"><a class="btn" href="{a["setup"]["browser_download_url"]}" download>{ARROW}{e(c["dl_win"])}<small>{mb(a["setup"])}</small></a></p>
  <details class="dl__more dl__how"><summary>{e(c["how"])}</summary><ol>{"".join(f"<li>{e(s)}</li>" for s in c["how_steps"])}</ol></details></div>
  <p class="dl__say" data-os="mobile">{e(c["on_phone"])}</p><p class="dl__say" data-os="mac">{e(c["on_mac"])}</p>
  <div data-os="linux"><p class="dl__pick">{e(c["pick"])}</p><p class="dl__btns">{lin("deb", "Ubuntu, Debian")}{lin("rpm", "Fedora, openSUSE")}{lin("arch", "Arch, CachyOS")}</p></div>
  <details class="dl__more"><summary>{e(c["more_files"])}</summary><ul>{f("appimage", c["f_appimage"])}{f("portable", c["f_portable"])}{f("setup", c["f_setup"])}{f("deb", "Ubuntu, Debian (.deb)")}{f("rpm", "Fedora, openSUSE (.rpm)")}{f("arch", "Arch, CachyOS (.pkg.tar.zst)")}</ul></details>
</div>'''

def blockcard(c):
    return f'''<div class="dl" id="get-block" style="--n:1">
  <div class="dl__app"><img src="img/privablock.svg" alt="" width="48" height="48"><div><h3>PrivaBlock</h3><p>{e(c["ver_word"])} 3.4</p></div></div>
  <div><p class="dl__pick">{e(c["pick_browser"])}</p><p class="dl__btns" data-browser><a class="btn" data-for="chrome" href="{CWS}">{PLUS}{e(c["f_cr_store"])}<small>Chrome, Brave, Edge</small></a><a class="btn btn--ghost" data-for="firefox" href="{AMO}">{PLUS}{e(c["f_ff_store"])}<small>Firefox</small></a></p></div>
  <p class="dl__say" data-os="ios">{e(c["on_ios"])}</p>
</div>'''

def downloads(c):
    return f'''<div class="dls" id="get">
{dlrow(c, "PrivaVault")}
{blockcard(c)}
{dlrow(c, "PrivaClean")}
</div>
<p class="dls__note">{e(c["dl_note"])} <a class="link" href="{GH}PrivaVault/releases">PrivaVault</a> {e(c["rel_and"])} <a class="link" href="{GH}PrivaClean/releases">PrivaClean</a></p>'''

def localize(html_, lang):
    """Use img/<lang>/<file> where a translated screenshot exists, and version each .webp by content so a browser never shows an old cached shot."""
    def pick(m):
        f = f"{lang}/{m[3]}" if (ROOT / "img" / lang / m[3]).exists() else m[3]
        v = "?v=" + hashlib.sha1((ROOT / "img" / f).read_bytes()).hexdigest()[:8] if f.endswith(".webp") else ""
        return f'{m[1]}="{m[2]}img/{f}{v}"'
    return re.sub(r'(src|srcset)="(/?)img/([^"/]+)"', pick, html_)

def facts(items): return '<ul class="facts">' + "".join("<li>%s</li>" % e(i) for i in items) + "</ul>"

def ld(c, only=None):
    """schema.org SoftwareApplication for each app: free, open source, systems, version."""
    def app(name, desc, cat, os_, ver, lic, dl):
        return {"@type": "SoftwareApplication", "name": name, "description": desc, "applicationCategory": cat, "operatingSystem": os_,
                "softwareVersion": ver, "isAccessibleForFree": True, "license": lic, "url": SITE + name.lower() + "/" + c["path"],
                "downloadUrl": dl, "codeRepository": GH + name, "image": SITE + f"img/{name.lower()}.svg",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": "PrivaApps", "url": SITE}}
    graph = [app("PrivaVault", c["vault_p"], "SecurityApplication", "Windows, Linux", REL["PrivaVault"][0], "https://opensource.org/licenses/MIT", GH + "PrivaVault/releases/latest"),
             app("PrivaClean", c["clean_p"], "SecurityApplication", "Windows, Linux", REL["PrivaClean"][0], "https://opensource.org/licenses/MIT", GH + "PrivaClean/releases/latest"),
             app("PrivaBlock", c["block_p"], "BrowserApplication", "Firefox, Chrome, Edge, Brave", BLOCK_VER, "https://www.mozilla.org/MPL/2.0/", AMO)]
    graph = [g for g in graph if not only or g["name"] == only]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")

def home_main(c, faq, promise):
    return f'''<section class="hero field field--blue" id="top" aria-labelledby="hero-h">
  {EMBLEM}
  <div class="hero__copy">
    <h1 id="hero-h">{e(c["h1"])}</h1>
    <p class="lead">{e(c["lead"])}</p>
  </div>
  {leaflet(c, "pick-1")}
</section>

<section class="app app--vault field" id="vault" aria-labelledby="vault-h">
  {mark("privavault")}
  <div class="app__text">
    <p class="ver"><img src="img/privavault.svg" alt="" width="36" height="36">{e(c["vault_v"])}</p>
    <h2 id="vault-h">{e(c["vault_h"])}</h2>
    <p class="lead">{e(c["vault_p"])}</p>
    {facts(c["vault_f"])}
    <p class="actions"><a class="btn" href="#get-vault">{ARROW}{e(c["dl"])}</a><a class="link" href="privavault/{c["path"]}">{e(c["more"])}</a></p>
  </div>
  <div class="app__art">
    <figure class="sheet" data-fx="vault"><picture><source media="(max-width: 640px)" srcset="img/vault-phone.webp" width="780" height="1137"><img src="img/vault-wide.webp" alt="{e(c["vault_a1"])}" width="1400" height="1043" loading="lazy"></picture>{fx_vault(c["lang"])}</figure>
  </div>
</section>

<section class="app app--block field" id="block" aria-labelledby="block-h">
  {mark("privablock")}
  <div class="app__art">
    <figure class="sheet sheet--tall" data-fx="block"><img src="img/privablock-popup.webp" alt="{e(c["block_a"])}" width="580" height="1520" loading="lazy">{fx_block()}</figure>
  </div>
  <div class="app__text">
    <p class="ver"><img src="img/privablock.svg" alt="" width="36" height="36">{e(c["block_v"])}</p>
    <h2 id="block-h">{e(c["block_h"])}</h2>
    <p class="lead">{e(c["block_p"])}</p>
    {facts(c["block_f"])}
    <p class="actions" data-browser><a class="btn" data-for="chrome" href="{CWS}">{PLUS}{e(c["cr"])}</a><a class="btn btn--ghost" data-for="firefox" href="{AMO}">{PLUS}{e(c["ff"])}</a><a class="link" href="privablock/{c["path"]}">{e(c["more"])}</a></p>
  </div>
</section>

<section class="app app--clean field" id="clean" aria-labelledby="clean-h">
  {mark("privaclean")}
  <div class="app__text">
    <p class="ver"><img src="img/privaclean.svg" alt="" width="36" height="36">{e(c["clean_v"])}</p>
    <h2 id="clean-h">{e(c["clean_h"])}</h2>
    <p class="lead">{e(c["clean_p"])}</p>
    {facts(c["clean_f"])}
    <p class="actions"><a class="btn" href="#get-clean">{ARROW}{e(c["dl"])}</a><a class="link" href="privaclean/{c["path"]}">{e(c["more"])}</a></p>
  </div>
  <div class="app__art">
    <figure class="sheet" data-fx="clean"><picture><source media="(max-width: 640px)" srcset="img/clean-before.webp" width="798" height="1666"><img src="img/clean-wide-before.webp" alt="{e(c["clean_a1"])}" width="1400" height="1043" loading="lazy"></picture>{fx_clean(c["lang"], "Silindi" if c["lang"] == "tr" else "Removed")}</figure>
  </div>
</section>

<section class="promise field field--blue" aria-labelledby="promise-h">
  <h2 id="promise-h" class="sr">{e(c["promise_h"])}</h2>
  <ul data-fx="promise">{promise}</ul>
</section>

<section class="faq" id="faq" aria-labelledby="faq-h">
  <div class="faq__head">
    <h2 id="faq-h">{e(c["faq_h"])}</h2>
    <p>{e(c["faq_p"])} <a class="link" href="https://github.com/TNFX1/TNFX1.github.io/issues">{e(c["faq_a"])}</a></p>
  </div>
  <div class="faq__list">{faq}</div>
</section>

<section class="close field field--navy" aria-labelledby="close-h">
  <h2 id="close-h">{e(c["close_h"])}</h2>
  <p class="lead">{e(c["close_p"])}</p>
  <div class="phone" data-os="mobile"><p>{e(c["phone_note"])}</p><p><button class="btn" type="button" data-share data-done="{e(c["shared"])}">{e(c["share"])}</button><span class="sr" role="status" data-share-status></span></p><p class="phone__url">tnfx1.github.io</p></div>
  {downloads(c)}
</section>'''

DEMO = {  # before, after, width, height
    "vault": ("vault-wide.webp", "vault-locked.webp", 1400, 1043),
    "block": ("block-before.webp", "block-after.webp", 1400, 1043),
    "clean": ("clean-wide-before.webp", "clean-wide-after.webp", 1400, 1043),
}

def demo(c, k):
    b, a, w, h = DEMO[k]
    ab, aa = (c["clean_a1"], c["clean_a2"]) if k == "clean" else (c[k + "_d1"], c[k + "_d2"])
    lb, la = c[k + "_lbl"]
    wide = " cleaner--wide" if w > h else ""
    phone = lambda f: f'<source media="(max-width: 640px)" srcset="/img/{f.replace("-wide", "")}" width="798" height="1666">' if k == "clean" else ""
    return f'''<div class="cleaner{wide}" data-cleaner>
      <figure class="sheet cleaner__after"><picture>{phone(a)}<img src="/img/{a}" alt="{e(aa)}" width="{w}" height="{h}" loading="lazy"></picture></figure>
      <figure class="sheet cleaner__before"><picture>{phone(b)}<img src="/img/{b}" alt="{e(ab)}" width="{w}" height="{h}" fetchpriority="high"></picture></figure>
    </div>
    <p class="toggle" role="group" aria-label="{e(c[k + "_demo"])}"><button type="button" class="toggle__b" data-clean="false" aria-pressed="true">{e(lb)}</button><button type="button" class="toggle__b" data-clean="true" aria-pressed="false">{e(la)}</button></p>'''

STEPS = {  # one screen per step: wide shot, phone shot with its size
    "vault": [(f"step-vault-{i}.webp", f"step-vault-{i}-phone.webp", 800, 1000) for i in (1, 2, 3)],
    "block": [("block-before.webp", "", 0, 0), ("block-after.webp", "", 0, 0), ("block-after.webp", "privablock-popup.webp", 580, 1520)],
    "clean": [("step-clean-1.webp", "step-clean-1-phone.webp", 800, 1000), ("clean-wide-before.webp", "clean-before.webp", 798, 1666), ("clean-wide-after.webp", "clean-after.webp", 798, 1666)],
}

def steps(c, k):
    """Text and screen side by side per step. Wide windows pin the section and let the scroll swap the screens (site.css, site.js)."""
    out = []
    alts = {"vault": c["vault_alts"], "block": [c["block_d1"], c["block_d2"], c["block_a"]], "clean": [c["clean_alt1"], c["clean_a1"], c["clean_a2"]]}[k]
    for i, (text, alt, (wide, phone, w, h)) in enumerate(zip(c[k + "_steps"], alts, STEPS[k])):
        src = f'<source media="(max-width: 640px)" srcset="/img/{phone}" width="{w}" height="{h}">' if phone else ""
        pop = '<img class="step__pop" src="/img/privablock-popup.webp" alt="" width="580" height="1520" loading="lazy">' if k == "block" and i == 2 else ""
        out.append(f'<li style="--i:{i}"><p>{e(text)}</p><figure class="sheet"><picture>{src}<img src="/img/{wide}" alt="{e(alt)}" width="1400" height="1043" loading="lazy"></picture>{pop}</figure></li>')
    return "".join(out)

def sub_main(c, k):
    n = f"Priva{k.capitalize()}"
    act = (f'<p class="actions" data-browser><a class="btn" data-for="chrome" href="{CWS}">{PLUS}{e(c["cr"])}</a><a class="btn btn--ghost" data-for="firefox" href="{AMO}">{PLUS}{e(c["ff"])}</a><a class="link" href="{GH}{n}">{e(c["src"])}</a></p>' if k == "block"
           else f'<p class="actions"><a class="btn" href="#get-{k}">{ARROW}{e(c["dl"])}</a><a class="link" href="{GH}{n}">{e(c["src"])}</a></p>')
    card = blockcard(c) if k == "block" else dlrow(c, n)
    qa = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in c[k + "_qa"])
    return f'''<section class="app app--{k} app--page field" id="top" aria-labelledby="{k}-h">
  {mark(n.lower())}
  <div class="app__text">
    <p class="ver"><img src="/img/{n.lower()}.svg" alt="" width="36" height="36">{e(c[k + "_v"])}</p>
    <h1 id="{k}-h">{e(c[k + "_h"])}</h1>
    <p class="lead">{e(c[k + "_p"])}</p>
    {facts(c[k + "_f"])}
    {act}
  </div>
  <div class="app__art">
    {demo(c, k)}
  </div>
</section>

<section class="steps steps--{k}" aria-labelledby="steps-h">
  <div class="steps__in"><h2 id="steps-h">{e(c["steps_h"])}</h2>
  <ol>{steps(c, k)}</ol></div>
</section>

<section class="faq" aria-labelledby="qa-h">
  <div class="faq__head">
    <h2 id="qa-h">{e(c["qa_h"])}</h2>
    <p>{e(c["qa_p"])} <a class="link" href="{GH}{n}/issues">{e(c["qa_a"])}</a></p>
  </div>
  <div class="faq__list">{qa}</div>
</section>

<section class="close field field--navy" id="get" aria-labelledby="close-h">
  <h2 id="close-h">{e(c["close_h"])}</h2>
  <p class="lead">{e(c["close_p"])}</p>
  <div class="dls dls--one">{card}</div>
</section>'''

def page(c, sub=None):
    """The home page, or with sub ("vault", "block", "clean") that app's own page at /priva<sub>/."""
    base = SITE + (f"priva{sub}/" if sub else "")
    canon = base + c["path"]
    R = "/" if sub else ""                                   # app pages sit one folder down
    home = ("/" if c["lang"] == "en" else "/tr.html") if sub else ""
    go = lambda k: f"{R}priva{k}/{c['path']}"
    name = f"Priva{sub.capitalize()}" if sub else ""
    title = f"{name}: {c[sub + '_job']} | PrivaApps" if sub else c["title"]
    desc = c[sub + "_p"] if sub else c["desc"]
    og = f"img/{'tr/' if c['lang'] == 'tr' else ''}share-{name.lower()}.jpg" if sub else "share.jpg"  # versioned below, so chat apps fetch a new card
    redirect = ("if(c==='tr'||(!c&&l.indexOf('tr')===0))location.replace('tr.html'+location.hash)" if c["lang"] == "en"
                else "if(c==='en')location.replace('./'+location.hash);else history.replaceState(null,'',location.pathname.replace(/tr\\.html$/,'')+location.search+location.hash)")
    switch = f'<a class="lang" href="{c["other"]}" hreflang="{c["olang"]}" lang="{c["olang"]}" data-set-lang="{c["olang"]}">{c["oname"]}</a>'
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in c["faq"])
    promise = "".join(f'<li style="--i:{i}">{e(p)}</li>' for i, p in enumerate(c["promise"]))
    return f'''<!DOCTYPE html>
<html lang="{c["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{base}">
<link rel="alternate" hreflang="tr" href="{base}tr.html">
<link rel="alternate" hreflang="x-default" href="{base}">
<script>try{{var n=performance.getEntriesByType("navigation")[0];if(n&&n.type==="reload"){{history.scrollRestoration="manual";if(location.hash){{history.replaceState(null,"",location.pathname+location.search);var t=function(){{scrollTo(0,0)}};addEventListener("DOMContentLoaded",t);addEventListener("load",t)}}}}}}catch(e){{}}try{{var c=localStorage.getItem("lang"),l=((navigator.languages&&navigator.languages[0])||navigator.language||"").toLowerCase();{redirect}}}catch(e){{}}var u=navigator.userAgent,d=document.documentElement,ios=/iPhone|iPad|iPod/.test(u)||(/Macintosh/.test(u)&&navigator.maxTouchPoints>1),and=/Android/.test(u);d.classList.add("js",ios?"os-mobile":and?"os-mobile":/Macintosh/.test(u)?"os-mac":/Linux|X11|CrOS/.test(u)?"os-linux":"os-win");if(ios)d.classList.add("os-ios");if(and)d.classList.add("os-android")</script>
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}{og}?v={hashlib.sha1((ROOT / og).read_bytes()).hexdigest()[:8]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2f5bea">
<link rel="icon" href="{R}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{R}fonts/ibm-plex-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{R}site.css?v={ASSET_V}">
<script type="application/ld+json">{ld(c, name)}</script>
</head>
<body>
<a class="skip" href="#main">{e(c["skip"])}</a>
<header class="nav">
  <a class="nav__brand" href="{home}#top"><img src="{R}img/logo.svg" alt="" width="32" height="32">PrivaApps</a>
  <nav aria-label="{e(c["menu"])}">{"".join(f'<a href="{go(k)}"{' aria-current="page"' if k == sub else ''}>Priva{k.capitalize()}</a>' for k in ("vault", "block", "clean"))}<a href="{home}#faq">{e(c["faqnav"])}</a></nav>
  <div class="nav__end">{switch}<a class="btn btn--paper" href="#get">{e(c["get"])}</a></div>
</header>
<main id="main">
{sub_main(c, sub) if sub else home_main(c, faq, promise)}
</main>
<footer class="foot">
  <div class="foot__brand"><a class="nav__brand" href="{home}#top"><img src="{R}img/logo.svg" alt="" width="32" height="32">PrivaApps</a><p>{e(c["tagline"])}</p></div>
  <div><h3>{e(c["f_apps"])}</h3><ul><li><a href="{go("vault")}">PrivaVault</a></li><li><a href="{go("block")}">PrivaBlock</a></li><li><a href="{go("clean")}">PrivaClean</a></li></ul></div>
  <div><h3>{e(c["f_dl"])}</h3><ul><li><a href="{GH}PrivaVault/releases">{e(c["f_all"])}</a></li><li><a href="{AMO}">{e(c["f_ff"])}</a></li><li><a href="{CWS}">{e(c["f_cr"])}</a></li></ul></div>
  <div><h3>{e(c["f_src"])}</h3><ul><li><a href="{GH}PrivaVault">PrivaVault</a></li><li><a href="{GH}PrivaBlock">PrivaBlock</a></li><li><a href="{GH}PrivaClean">PrivaClean</a></li></ul></div>
  <div><h3>{e(c["f_help"])}</h3><ul><li><a href="{home}#faq">{e(c["faqnav"])}</a></li><li>{switch}</li></ul></div>
  <p class="foot__legal">&copy; 2026 PrivaApps</p>
</footer>
<script src="{R}site.js?v={ASSET_V}" defer></script>
</body>
</html>
'''

def notfound():
    """GitHub Pages serves this for any missing path, at any depth, so every link is root-relative. Both languages on one page."""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found · Sayfa bulunamadı | PrivaApps</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#2f5bea">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/ibm-plex-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css?v={ASSET_V}">
</head>
<body>
<header class="nav"><a class="nav__brand" href="/"><img src="/img/logo.svg" alt="" width="32" height="32">PrivaApps</a></header>
<main>
<section class="hero field field--blue missing" aria-labelledby="nf-h">
  {EMBLEM}
  <div class="missing__copy">
    <div lang="en"><p class="missing__code">404</p><h1 id="nf-h">This page does not exist.</h1><p class="lead">The link may be old or mistyped.</p><p class="missing__go"><a class="btn btn--paper" href="/">Go to the home page</a></p></div>
    <div lang="tr"><h2>Bu sayfa yok.</h2><p class="lead">Bağlantı eski ya da yanlış yazılmış olabilir.</p><p class="missing__go"><a class="btn btn--paper" href="/tr.html">Ana sayfaya git</a></p></div>
  </div>
</section>
</main>
</body>
</html>
'''

import datetime
TODAY = datetime.date.today().isoformat()
alts = lambda d: "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{d}{u}"/>' for h, u in (("en", ""), ("tr", "tr.html"), ("x-default", "")))
for c in T.values():
    (ROOT / c["file"]).write_text(localize(page(c), c["lang"]))
    for k in ("vault", "block", "clean"):
        (ROOT / f"priva{k}").mkdir(exist_ok=True)
        (ROOT / f"priva{k}" / c["file"]).write_text(localize(page(c, k).replace('src="img/', 'src="/img/'), c["lang"]))
(ROOT / "404.html").write_text(notfound())
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(f"<url><loc>{SITE}{d}{u}</loc><lastmod>{TODAY}</lastmod>{alts(d)}</url>\n" for d in ("", "privavault/", "privablock/", "privaclean/") for u in ("", "tr.html")) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
print("built", ", ".join(c["file"] for c in T.values()), "privavault/ privablock/ privaclean/ 404.html sitemap.xml robots.txt")
