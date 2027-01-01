"""Portföy sayfası (/tr/portfoy/), kısa adres (/portfoy/), Türkçe sol menü ve stüdyo bağlantısı.
tr/film/index.html kabuğunu kullanır; site.py, site_ekler.py ve yapay_zeka_film.py'den sonra çalışır, tekrar çalıştırılabilir.
Görseller ve PDF: assets/portfoy/
Kullanım: python3 tools/portfoy.py"""
import datetime, html, pathlib, re, struct

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://bilalrahat.com.tr"
URL = "/tr/portfoy/"
G = "/assets/portfoy/"
PDF = G + "Bilal_Rahat_portfolyo.pdf"
V = "/assets/video/yapay-zeka-film/"
A, B = "<!--pf:basla-->", "<!--pf:bitir-->"
TITLE = "Portföy · Bilal Rahat"
DESC = "Bilal Rahat'ın seçili işleri: konut projesi satış sayfaları, şantiye filmleri, 3D Balıklıgöl, yapay zekâ filmleri, ürün CGI ve kurumsal filmler."
IC = '<svg class="ic" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V4h8v3M3 12h18"/></svg>'
e = html.escape


def olcu(path):
    """JPEG genişlik ve yüksekliği (sayfa yüklenirken zıplamasın diye)."""
    b = path.read_bytes(); i = 2
    while i < len(b):
        m, n = b[i + 1], struct.unpack(">H", b[i + 2:i + 4])[0]
        if m in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", b[i + 5:i + 9]); return w, h
        i += 2 + n
    raise ValueError(path)


def img(name, alt, oran="", hemen=False):
    w, h = olcu(ROOT / f"assets/portfoy/{name}.jpg")
    st = f' style="aspect-ratio:{oran}"' if oran else ""
    return f'<img src="{G}{name}.jpg" alt="{e(alt)}" width="{w}" height="{h}"{st}{"" if hemen else " loading=lazy"}>'


def fig(name, alt, b, p="", oran="16/9"):
    return f'<figure>{img(name, alt, oran)}<figcaption><b>{b}</b>{f"<span>{p}</span>" if p else ""}</figcaption></figure>'


def film(src, poster, ad, oran="16/9"):
    return f'<video class="pf-v" src="{src}" poster="{poster}" controls playsinline preload="none" aria-label="{e(ad)}" style="aspect-ratio:{oran}"></video>'


def cift(ad, a1, a2, b, p):
    return f'<figure>{img(ad + "1", a1, "36/25")}{img(ad + "2", a2, "36/25")}<figcaption><b>{b}</b><span>{p}</span></figcaption></figure>'


def bolum(id, tag, h, p, ic):
    return f"""
<section class="band" id="{id}">
  <div class="wrap">
    <p class="eyebrow">{tag}</p>
    <div class="pf-h"><h2>{h}</h2><p>{p}</p></div>
    {ic}
  </div>
</section>"""


def izgara(n, *x):
    return f'<div class="pf-g g{n}">' + "".join(x) + "</div>"


CSS = """<style>
.pf-hero{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,.65fr);gap:clamp(24px,5vw,72px);align-items:center}
.pf-hero>img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:24px}
.pf-b{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}.pf-b .btn{min-height:46px;padding:0 20px;font-size:14px}
.pf-h{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:16px clamp(24px,5vw,72px);align-items:end;margin-bottom:32px}
.pf-h h2{margin:0}.pf-h p{margin:0;color:#b9bbc2;font-size:17px;max-width:56ch}
.pf-g{display:grid;gap:24px 14px}.pf-g+.pf-g,.pf-v+.pf-g,.pf-w+.pf-g{margin-top:24px}
.g2{grid-template-columns:repeat(2,minmax(0,1fr))}.g3{grid-template-columns:repeat(3,minmax(0,1fr))}.g4{grid-template-columns:repeat(4,minmax(0,1fr))}
.pf-g figure{margin:0}.pf-g img,.pf-w{display:block;width:100%;height:auto;object-fit:cover;border-radius:16px}
.pf-g figcaption{margin-top:12px;display:grid;gap:2px}.pf-g figcaption b{font-weight:600;font-size:16px}.pf-g figcaption span{color:#a9abb2;font-size:15px;line-height:1.5}
.pf-v{display:block;width:100%;height:auto;border-radius:16px;background:#000;object-fit:cover}
.pf-t{width:100%;border-collapse:collapse}.pf-t th{text-align:start;font-weight:600;font-size:17px;width:30%}.pf-t td{color:#b9bbc2}.pf-t td:last-child{color:var(--ink)}
.pf-t th,.pf-t td{padding:18px 20px 18px 0;border-top:1px solid var(--line);vertical-align:top}
.pf-y{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:clamp(24px,5vw,72px);align-items:center}.pf-y h2{margin:0}.pf-y p:not(.eyebrow){color:#b9bbc2;font-size:17px;max-width:56ch}
.pf-y div>p+p{margin-top:16px}.pf-g img+img{margin-top:10px}
@media(max-width:820px){.pf-hero,.pf-h,.pf-y{grid-template-columns:minmax(0,1fr)}.pf-hero>img{aspect-ratio:1;object-position:50% 20%}.g3,.g4{grid-template-columns:repeat(2,minmax(0,1fr))}
.pf-t tr{display:block;padding:16px 0;border-top:1px solid var(--line)}.pf-t th,.pf-t td{display:block;width:auto;padding:0;border:0}.pf-t td{margin-top:4px}}
@media(max-width:480px){.g2,.g3{grid-template-columns:minmax(0,1fr)}}
</style>"""

ISLER = [
    ("Konut projesi satışı", "3D bina, tanıtım filmi ve satış sayfası hazırlarım", "Meztek İnşaat, Başyapıt"),
    ("Şantiye ve proje filmi", "Projeyi drone ile havadan, süreç boyunca çekerim", "Uluyıl İnşaat"),
    ("Kurumsal film ve reklam", "Fikir, çekim, kurgu, renk ve sesi yönetirim", "Transfomax, Gapsan"),
    ("Yapay zekâ filmi", "Çekimi zor ya da pahalı sahneleri üretirim", "Nissan · Erik Otomotiv"),
    ("3D modelleme", "Mekânı ve ürünü modeller, ışıklar, film yaparım", "Balıklıgöl, Ceramo Seramik"),
    ("Sosyal medya ve web", "İçerik planı, Reels, yayın ve tanıtım sitesi", "Taşsaray, Zarifzade Baklava"),
    ("Ekibe yapay zekâ eğitimi", "Tasarım, video ve web üretimini öğretirim", "Birebir ve kurumsal program"),
]


def govde():
    satir = "".join(f"<tr><th scope=row>{a}</th><td>{b}</td><td>{c}</td></tr>" for a, b, c in ISLER)
    return f"""{CSS}
<section class="phero">
  <div class="wrap pf-hero">
    <div>
      <p class="crumbs"><a href="/tr/">Bilal Rahat</a> / Portföy</p>
      <h1>Portföy<span class="sub">Film, 3D ve yapay zekâ ile seçili işler.</span></h1>
      <p class="lead">Ayrı ayrı kişilere dağılan işleri tek elden yürütürüm: fikir, 3D, çekim, kurgu, web sayfası ve yayın. 2009'dan beri Mozaik Film ekibiyle.</p>
      <div class="pf-b"><a class="btn pink" href="{PDF}">Portföyü indir (PDF)</a><a class="btn soft" href="#insaat">İşlere bak</a></div>
    </div>
    {img("portre", "Bilal Rahat portresi", hemen=True)}
  </div>
</section>""" + bolum("isler", "Neler yapıyorum", "Şirketinizde hangi işleri üstlenebilirim?", "Bir ihtiyaç, benim yaptığım ve örneği.",
        f'<table class="pf-t">{satir}</table>'
    ) + bolum("insaat", "Konut projesi · Meztek İnşaat", "Bina bitmeden dairesini gezdiren satış sayfası", "Müşteri binayı çevirir, katını seçer, odaları gezer ve WhatsApp'tan daireyi sorar. 10 kat, 20 daire, brüt 177 m² 3+1.",
        izgara(2, fig("mdrone", "Meztek binasının havadan görselleştirmesi", "Dış cephe", oran="3/2"), fig("mkat", "Meztek binasının kat kesiti: iki daire üstten, mobilyalı", "Kata dokununca açılan kesit", oran="3/2"))
        + izgara(3, fig("msalon", "Salon görselleştirmesi", "Salon", oran="3/2"), fig("mmutfak", "Mutfak görselleştirmesi", "Mutfak", oran="3/2"), fig("myatak", "Yatak odası görselleştirmesi", "Yatak odası", oran="3/2"))
        + '<p style="margin-top:28px"><a class="tlink" href="/dogukent-meztek/">Satış sayfasını açın ↗</a></p>'
    ) + bolum("basyapit", "Konut projesi · Başyapıt", "Şantiyeden bitmiş eve tek uçuş", "İnşaat sürerken projeyi anlatan 45 saniyelik üç yapay zekâ filminden biri.",
        film(V + "basyapit-film-3.mp4", V + "basyapit-film-3.jpg", "Başyapıt konut projesi filmi")
    ) + bolum("santiye", "Uluyıl İnşaat", "Büyük projelerin şantiye ve süreç filmleri", "Projenin havadan ve sahada, süreç boyunca çekilen filmleri.",
        izgara(3, *(fig(a, b, b) for a, b in [("kirikkale", "Kırıkkale 340 Konut"), ("hastane", "Harran Üniversitesi Hastanesi"), ("maxima", "Maxima Paradise Resort"), ("tunektepe", "Antalya Tünektepe Teleferiği"), ("davraz", "Davraz Dağı Teleferiği"), ("kampus", "Harran Üniversitesi Kampüsü")]))
    ) + bolum("balikligol", "3D modelleme", "Balıklıgöl'ü 3D kurdum", "Kale, camiler, göl, bahçe ve çevredeki sokaklar tek bir sahnede. Kamera istenen her noktadan geçebiliyor.",
        img("balik1", "3D Balıklıgöl sahnesi: gün batımında Rızvaniye Camii, minare ve Urfa Kalesi").replace("<img ", '<img class="pf-w" ')
        + izgara(2, fig("balik4", "3D Balıklıgöl sahnesinin havadan görünümü", "Havadan"), fig("balik3", "Göl kenarından Rızvaniye cephesi", "Göl kenarından"))
    ) + bolum("sahne", "3D modelden gerçekçi filme", "Üstte 3D model, altta gerçekçi film", "Rızvaniye Camii'ni 3D kurup eski Bağdat havasında bir filme dönüştürdüm. Kamera açısı ve mimari aynı kalıyor.",
        izgara(3, cift("riza", "Rızvaniye Camii göl cephesinin 3D modeli", "Aynı açının eski Bağdat havasındaki gerçekçi film karesi", "Göl cephesi", "Açı ve mimari aynı kalıyor."),
               cift("rizb", "Revak önünde renkli figürlerle işaretlenmiş 3D yerleşim", "Aynı yerde yürüyen, eski dönem kıyafetli üç kişi", "Yerleşim", "Renkli figürler gerçekçi insanlara dönüşüyor."),
               cift("rizc", "Kubbeler, minare ve kalenin 3D modeli", "Aynı kubbeler akşam ışığında ve sis içinde", "Atmosfer", "Işık, taş dokusu ve hava filmde geliyor."))
    ) + f"""
<section class="band" id="nissan">
  <div class="wrap pf-y">
    {img("nissan", "Nissan Şanlıurfa filminden kare: bir çift, kale sütunları arasından şehre bakıyor", "9/16").replace("<img ", '<img class="pf-w" ')}
    <div><p class="eyebrow">Yapay zekâ filmi · Erik Otomotiv</p><h2>Nissan · Şanlıurfa yol filmi</h2>
    <p style="margin-top:20px">Kırmızı bir Qashqai, Şanlıurfa'nın bilinen yerlerinden tek bir kesintisiz yolculuk gibi geçer. 60 saniye, dikey 4K.</p>
    <p>Aynı müşteri için Juke, Townstar, Qashqai ve X-Trail modellerine sahne sahne yazılmış Reels kampanyaları da hazırladık.</p>
    <p><a class="tlink" href="/tr/yapay-zeka-film/#urfa">Filmin sahnelerini izleyin ↗</a></p></div>
  </div>
</section>""" + bolum("the-rope", "Yapay zekâ kısa filmi · 2026", "THE ROPE", "Göbeklitepe'de bir çocuğun oyuncağı, topluluğun ilk taş sütunu kaldırmasına yardım eder. 11 sahne, 84 saniye. Runtime Hackathon için yazıp yönettim.",
        film(V + "the-rope.mp4", V + "the-rope.jpg", "THE ROPE kısa filmi", "2206/946")
    ) + bolum("belesgiller", "Yapay zekâ komedi dizisi · 2026", "Beleşgiller", "1988'de Almanya'dan köyüne dönen, her şeyi ucuza getiren bir ailenin özgün dizisi. Hikâyeyi, karakterleri ve köyü sıfırdan tasarladım.",
        izgara(4, *(f'<figure><img src="/assets/img/work-yeni/belesgiller-{n}.jpg" alt="{a}" width="720" height="900" loading=lazy></figure>' for n, a in [(1, "Beleşgiller başlık kartı"), (2, "Beleşgil ailesi"), (4, "Dede Satılmış"), (5, "Nene Döne")]))
        + '<p style="margin-top:28px"><a class="tlink" href="/tr/isler/#belesgiller">Kısa bölümü ve bütün karakterleri görün ↗</a></p>'
    ) + bolum("zarifzade", "Yapay zekâ reklam filmi · 2026", "Zarifzade Baklava · Yılbaşı Filmi", "Karlı bir yılbaşı akşamı baklava kutusu boşalır, baba İstanbul'u bir uçtan öbür uca geçer. Eve vardığında ailesi çoktan sipariş vermiştir. 64 saniye, dikey.",
        izgara(4, *(f'<figure><img src="/assets/img/work-yeni/zarifzade-{n}.jpg" alt="{a}" width="720" height="1280" loading=lazy></figure>' for n, a in [(1, "Baba binadan çıkarken üzerine kar düşüyor"), (4, "Kar altında Zarifzade dükkânı"), (6, "Kutuyu havada tutarak buzlu yokuştan kayış"), (7, "Vapurda, kucağında kutuyla donmuş hâlde")]))
        + '<p style="margin-top:28px"><a class="tlink" href="/tr/isler/#zarifzade">Filmi izleyin ↗</a></p>'
    ) + bolum("urun", "3D ürün", "Çekim yapmadan ürün filmi", "Ürünü Blender'da modelleyip ışıklandırıyorum. Renk, açı ya da ambalaj değişince yeniden çekim gerekmez.",
        izgara(3, *(fig(a, b, c, oran="8/5") for a, b, c in [("parfum", "3D parfüm şişesi", "Parfüm"), ("saat", "3D kol saati", "Kol saati"), ("kutu", "Buz küpleri arasında 3D içecek kutusu", "İçecek"), ("krem", "3D cilt bakım kavanozları", "Cilt bakımı"), ("bardak", "3D cam bardaklar", "Cam bardak"), ("drone3d", "Parçalarına ayrılmış 3D drone", "Drone")]))
    ) + bolum("kurumsal", "Kurumsal film", "Fabrikayı, ürünü ve ekibi anlatan filmler", "Aynı alanda: Korkmaz Süt, İmbo Boru, Canoğlu Grup, Yetimoğlu Grup, Rima Grup, IYGO Lojistik.",
        izgara(3, fig("transfomax", "Transfomax toplantı odası", "Transfomax, 2019", "Transformatör üreticisi. Türkçe, İngilizce, Fransızca ve Arapça teslim."), fig("ferat", "Ferat Dalgıç Pompa tesisinin havadan görünümü", "Ferat Dalgıç Pompa, 2020", "Üç dilde kurumsal film ve reklam filmleri."), fig("gapsan", "Gapsan Tekstil iplik hattı", "Gapsan Tekstil, 2020", "Tekstil üreticisi için kurumsal tanıtım filmi."))
    ) + bolum("kamu", "Kamu · Şanlıurfa Büyükşehir Belediyesi", "Kamu kampanyaları", "Ulaşım, turizm, festival, spor ve bayram kampanyaları için 30'dan fazla film.",
        img("belediye", "Şanlıurfa Büyükşehir Belediyesi otobüsü", "16/9").replace("<img ", '<img class="pf-w" ')
    ) + bolum("sosyal", "Sosyal medya", "İzlenen kısa içerik", "Minik Dehalar için gerçek sınıf görüntüsünü illüstrasyonla birleştiren 7 bölümlük Reels serisi de bu işlerden.",
        izgara(2, fig("tassaray", "Taşsaray Restaurant masası", "39.000+ izlenme", "Taşsaray lahmacun filmi"), fig("miroglu", "Miroğlu tabağında fıstıklı kadayıf", "22.000 izlenme", "Miroğlu Künefe'nin en çok izlenen filmi"))
    ) + f"""
<section class="band" id="start">
  <div class="wrap cta">
    <div><p class="eyebrow">İletişim</p><h2>Ekibinizde hangi işi hızlandırmamı istersiniz?</h2>
    <p class="lead" style="margin-top:22px">Bir örnek iş verin, nasıl çalıştığımı onun üzerinden gösterelim.</p></div>
    <div class="ctas" style="margin-top:0"><a class="box solid" href="mailto:studio@bilalrahat.com.tr">E-posta gönderin ↗</a><a class="box" href="https://wa.me/905306264363">WhatsApp ↗</a><a class="box" href="{PDF}">Portföyü indir (PDF)</a></div>
  </div>
</section>"""


def temiz(s):
    return re.sub(re.escape(A) + r".*?" + re.escape(B), "", s, flags=re.S)


def sayfa():
    s = temiz((ROOT / "tr/film/index.html").read_text(encoding="utf-8"))
    s = re.sub(r'<dialog class="duyuru".*?</dialog>\s*<style>.*?</style>\s*<script>.*?</script>', "", s, flags=re.S)  # başvuru okuyan kişiye eğitim duyurusu çıkmasın
    ot = re.search(r"<title>(.*?)</title>", s).group(1)
    od = re.search(r'<meta name="description" content="(.*?)">', s).group(1)
    s = s.replace(ot, TITLE).replace(od, e(DESC, quote=True))
    s = re.sub(r"<main>.*?</main>", lambda m: "<main>" + govde() + "\n</main>", s, count=1, flags=re.S)
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', "", s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    s = s.replace(BASE + "/tr/film/", BASE + URL).replace(BASE + "/assets/og.jpg", BASE + G + "balik1.jpg")
    return s.replace('<a class="tool on" href="/tr/film/" aria-current="page">', '<a class="tool" href="/tr/film/">')


def build():
    out = ROOT / URL.strip("/") / "index.html"; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(sayfa(), encoding="utf-8")
    kisa = ROOT / "portfoy/index.html"; kisa.parent.mkdir(exist_ok=True)
    kisa.write_text(f'<!DOCTYPE html>\n<html lang="tr"><head><meta charset="utf-8"><title>{TITLE}</title><meta name="description" content="{e(DESC, quote=True)}"><meta property="og:title" content="{TITLE}"><meta property="og:description" content="{e(DESC, quote=True)}"><meta property="og:image" content="{BASE}{G}balik1.jpg"><link rel="canonical" href="{BASE}{URL}"><meta http-equiv="refresh" content="0;url={URL}"></head><body><a href="{URL}">Portföyü açın</a></body></html>\n', encoding="utf-8")
    n = 0
    for f in (ROOT / "tr").rglob("index.html"):
        s = f.read_text(encoding="utf-8")
        if '<header class="top">' not in s or '<div class="tools">' not in s:
            continue
        own = f == out
        s = temiz(s)
        link = A + f'<a class="si{" on" if own else ""}" href="{URL}"{" aria-current=page" if own else ""}>{IC}<span>Portföy</span></a>' + B
        s = re.sub(r'(<a class="si[^"]*" href="/tr/"[^>]*>.*?</a>)', lambda m: m.group(1) + link, s, flags=re.S)
        f.write_text(s, encoding="utf-8"); n += 1
    st = ROOT / "studyo/index.html"; s = temiz(st.read_text(encoding="utf-8"))
    s = re.sub(r'(<div class="top">\s*<a class="brand".*?</a>)', lambda m: m.group(1) + A + f'<style>.top .pfs{{padding:9px 16px;margin:0;font-size:13.5px}}.top .brand small{{white-space:nowrap}}@media(max-width:480px){{.top{{padding-inline:14px}}.top .brand{{gap:9px}}.top .brand small{{font-size:9px;letter-spacing:.02em}}}}</style><a class="btn g pfs" href="{URL}">Portföy</a>' + B, s, count=1, flags=re.S)
    st.write_text(s, encoding="utf-8")
    sm = ROOT / "sitemap.xml"; x = sm.read_text(encoding="utf-8")
    if f"<loc>{BASE}{URL}</loc>" not in x:
        x = x.replace("</urlset>", f"  <url>\n    <loc>{BASE}{URL}</loc>\n    <lastmod>{datetime.date.today().isoformat()}</lastmod>\n    <priority>0.9</priority>\n  </url>\n</urlset>")
        sm.write_text(x, encoding="utf-8")
    print(f"portföy: 1 sayfa, menü {n} sayfada")


if __name__ == "__main__":
    build()
