"""/tr/egitimler/ sayfasını üretir (taslak: noindex, menüde yok).
Katalog verisi tools/egitim_katalog.py içindeki KATALOG'dan gelir.
Kullanım: python3 tools/egitim_sayfa.py"""
import html, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from egitim_katalog import KATALOG, CSS as PK_CSS

ROOT = pathlib.Path(__file__).resolve().parent.parent
e = lambda s: html.escape(s, quote=True)
DRAFT = True  # ortakla görüşme bitene kadar: Google'a kapalı

def add_btn(id_, name):
    return f'<button type="button" class="pk-add" data-id="{e(id_)}" data-name="{e(name)}">Sepete ekle <span aria-hidden="true">+</span></button>'

def main_html():
    n_l = sum(len(c[3]) for c in KATALOG); n_m = sum(len(c[4]) for c in KATALOG)
    ov, nav, secs = [], [], []
    for i, (cid, cname, cdesc, levels, mods) in enumerate(KATALOG, 1):
        ov.append(f'<a class="ek-card" href="#{cid}"><img src="/assets/egitim/{cid}.jpg" alt="" loading="lazy"><span class="ek-n">{i:02d}</span><b>{e(cname)}</b><small>3 seviye · {len(mods)} uzmanlık</small></a>')
        nav.append(f'<a href="#{cid}">{e(cname)}</a>')
        lv = []
        for j, (lname, who, items) in enumerate(levels):
            lis = "".join(f"<li>{e(x)}</li>" for x in items)
            lv.append(f'<article class="pack pk{" hi" if j == 1 else ""}"><span class="pk-step">Seviye {j + 1}</span><h3>{e(lname)}</h3><p class="price">{e(who)}</p><ul>{lis}</ul>{add_btn(cid + "-l" + str(j + 1), cname + " · " + lname)}</article>')
        md = "".join(f'<article class="pk-mod"><h4>{e(mt)}</h4><p>{e(mdsc)}</p>{add_btn(mid, mt + " eğitimi")}</article>' for mid, mt, mdsc in mods)
        secs.append(f'''<section class="band ek-cat" id="{cid}">
  <div class="wrap">
    <div class="ek-head">
      <div class="ek-cover"><img src="/assets/egitim/{cid}.jpg" alt="{e(cname)} eğitimi" loading="lazy"></div>
      <div class="ek-intro">
        <p class="eyebrow">{i:02d} · Alan</p>
        <h2>{e(cname)}<span class="sub">{e(cdesc)}</span></h2>
        <p class="ek-meta"><span>3 seviye</span><span>{len(mods)} uzmanlık eğitimi</span><span>Video · Birebir · Kurumsal</span></p>
      </div>
    </div>
    <h3 class="pk-h">Seviyeler <span>Başlangıçtan ileriye</span></h3>
    <div class="packs">{"".join(lv)}</div>
    <h3 class="pk-h">Uzmanlık eğitimleri <span>Konuya göre, ayrı ayrı</span></h3>
    <div class="pk-mods">{md}</div>
  </div>
</section>''')
    return f'''<main>
<section class="phero chero ek-hero">
  <div class="wrap">
    <div class="ctext">
      <p class="crumbs"><a href="/tr/">Bilal Rahat</a> / <a href="/tr/claude/">Claude Eğitimi</a> / Eğitimler</p>
      <p class="eyebrow">Eğitim kataloğu</p>
      <h1>{len(KATALOG)} alan, {n_m} uzmanlık eğitimi.<span class="sub">Her alanda 3 seviye. Hepsi Claude ve yapay zekâ ile.</span></h1>
      <p class="lead">Grafikten kurguya, 3D'den dijital pazarlamaya: alanını seç, seviyeni belirle, ihtiyacın olan uzmanlık eğitimini ekle. Sepetini WhatsApp'tan tek mesajla gönder.</p>
      <div class="ctas"><a class="box solid" href="#alanlar">Alanlara göz at →</a><a class="box" href="#sekiller">Eğitim şekilleri →</a></div>
    </div>
  </div>
</section>
<section class="band" id="alanlar">
  <div class="wrap">
    <p class="eyebrow">Alanlar</p>
    <h2>Neyi öğrenmek istiyorsun?<span class="sub">Her alanda 3 seviye ve ayrı alınabilen uzmanlık eğitimleri.</span></h2>
    <div class="ek-grid">{"".join(ov)}</div>
  </div>
</section>
<nav class="ek-nav" aria-label="Alanlar">{"".join(nav)}<a href="#sekiller">Eğitim şekli</a></nav>
{chr(10).join(secs)}
<section class="band" id="sekiller">
  <div class="wrap">
    <p class="eyebrow">Eğitim şekli</p>
    <h2>Her eğitim dört şekilde.<span class="sub">Fiyat seçtiğin şekle göre değişir.</span></h2>
    <div class="pk-tiers">
      <article><b class="pk-lvl">₺ · En uygun</b><h4>Video eğitim</h4><p>Kayıtlı dersler, kendi hızında. Hazır skill dosyaları dahil.</p></article>
      <article><b class="pk-lvl">₺₺</b><h4>Online birebir</h4><p>Canlı görüntülü seans, kendi işin üzerinde. Sorularına anında cevap.</p></article>
      <article><b class="pk-lvl">₺₺₺</b><h4>Yüz yüze birebir</h4><p>İstanbul veya Şanlıurfa'da, bilgisayarının başında.</p></article>
      <article><b class="pk-lvl">Teklifle</b><h4>Kurumsal</h4><p>Ekibine özel program, yarım ya da tam gün, sonrasında destek.</p></article>
    </div>
    <p class="note">Kesin fiyat konuya, şekle ve kapsama göre belirlenir. Sepetini WhatsApp'tan gönder, bir iş günü içinde teklif al. Aradığın konu listede yoksa sepette not olarak yaz.</p>
  </div>
</section>
<section class="band" id="start">
  <div class="wrap cta">
    <div>
      <p class="eyebrow">Başla</p>
      <h2>Sepetini oluştur, WhatsApp'tan gönder.</h2>
    </div>
    <div class="ctas" style="margin-top:0">
      <a class="box solid" href="https://wa.me/905306264363?text=Merhaba%20Bilal%2C%20e%C4%9Fitimleriniz%20hakk%C4%B1nda%20bilgi%20almak%20istiyorum.">WhatsApp ↗</a>
      <a class="box" href="/tr/claude/">Claude eğitimi sayfası →</a>
    </div>
  </div>
</section>
</main>'''

EK_CSS_BODY = '''
.ek-hero .ctext{max-width:760px}
.ek-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:48px}
.ek-card{position:relative;display:flex;flex-direction:column;gap:6px;text-decoration:none;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;padding:0 0 18px;transition:border-color .2s,transform .2s}
.ek-card:hover{border-color:var(--accent);transform:translateY(-3px)}
.ek-card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;margin-bottom:10px}
.ek-card .ek-n{position:absolute;top:12px;inset-inline-start:12px;background:rgba(0,0,0,.6);backdrop-filter:blur(6px);border-radius:999px;padding:6px 10px;font:600 12px/1 var(--sans);letter-spacing:.1em;color:var(--accent)}
.ek-card b{font:600 19px/1.25 var(--serif);padding:0 18px}
.ek-card small{color:var(--mute);font-size:13px;padding:0 18px}
.ek-nav{position:sticky;top:64px;z-index:15;display:flex;gap:8px;overflow-x:auto;padding:12px max(20px,calc((100% - 1200px)/2));background:rgba(9,10,10,.86);backdrop-filter:blur(12px);border-block:1px solid var(--line);scrollbar-width:none}
.ek-nav a{flex:0 0 auto;white-space:nowrap;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.04);border-radius:999px;padding:10px 15px;font:600 13px/1 var(--sans);color:#d8d8d8;text-decoration:none}
.ek-nav a:hover,.ek-nav a.on{color:#111;background:var(--accent);border-color:var(--accent)}
.ek-cat{scroll-margin-top:120px}
.ek-head{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:44px;align-items:center}
.ek-cover{border-radius:22px;overflow:hidden;border:1px solid var(--line)}
.ek-cover img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.ek-meta{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.ek-meta span{border:1px solid var(--line);border-radius:999px;padding:7px 12px;font-size:13px;color:#d4d4d4}
#sekiller{scroll-margin-top:120px}
@media (max-width:900px){.ek-grid{grid-template-columns:1fr 1fr}.ek-head{grid-template-columns:1fr;gap:26px}}
@media (max-width:520px){.ek-grid{grid-template-columns:1fr}}
'''
EK_CSS = '<style>\n' + PK_CSS + EK_CSS_BODY + '''</style>
<script>
{
  const links=[...document.querySelectorAll('.ek-nav a')], secs=links.map(a=>document.querySelector(a.getAttribute('href')));
  const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){const i=secs.indexOf(x.target);links.forEach((a,k)=>a.classList.toggle('on',k===i));links[i]&&links[i].scrollIntoView({block:'nearest',inline:'center'});}}),{rootMargin:'-45% 0px -50% 0px'});
  secs.forEach(s=>s&&io.observe(s));
}
</script>
'''

def build():
    src = (ROOT / "tr/claude/index.html").read_text(encoding="utf-8")
    head_end = src.index("</head>")
    head = src[:head_end]
    desc = "Claude ve yapay zekâ ile 8 alanda eğitim: grafik tasarım, kurgu ve montaj, 3D, yapay zekâ ile görsel ve avatar, web, dijital pazarlama ve ofis. Seviyeni seç, sepete ekle, WhatsApp'tan talep et."
    head = re.sub(r"<title>.*?</title>", "<title>Eğitimler · Bilal Rahat</title>", head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + desc, head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', r"\g<1>Eğitimler · Bilal Rahat", head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', r"\g<1>" + desc, head)
    head = head.replace("https://bilalrahat.com.tr/assets/og.jpg", "https://bilalrahat.com.tr/assets/egitim/claude.jpg")
    head = head.replace('content="https://bilalrahat.com.tr/tr/claude/"', 'content="https://bilalrahat.com.tr/tr/egitimler/"')
    head = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', "", head)
    head = head.replace('<link rel="canonical" href="https://bilalrahat.com.tr/tr/claude/">', '<link rel="canonical" href="https://bilalrahat.com.tr/tr/egitimler/">')
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", head, flags=re.S)
    if DRAFT:
        head = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, nofollow">', head)
    body = src[head_end:]
    a = body.index("<main>"); b = body.index("</main>") + len("</main>")
    body = body[:a] + main_html() + body[b:]
    body = body.replace("</body>", EK_CSS + "</body>", 1)
    out = ROOT / "tr/egitimler/index.html"; out.parent.mkdir(exist_ok=True)
    out.write_text(head + body, encoding="utf-8")
    print("yazıldı:", out)

if __name__ == "__main__":
    build()
