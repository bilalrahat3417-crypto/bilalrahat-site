"""Eğitim sayfalarını üretir:
  /tr/egitimler/            katalog (9 alan kartı)
  /tr/egitimler/<alan>/     alan sayfası: alt gruplar → eğitimler → 3 seviye
Taslak: noindex. Kullanım: python3 tools/egitim_sayfa.py"""
import html, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from egitim_katalog import KATALOG, CSS as PK_CSS
from egitim_data import GRUPLAR, EK_EGITIM, DERS

ROOT = pathlib.Path(__file__).resolve().parent.parent
DRAFT = False
SEV = ["Başlangıç", "Orta", "İleri"]
e = lambda s: html.escape(s, quote=True)

EGITIM = dict(EK_EGITIM)
for c in KATALOG:
    for mid, mt, md in c[4]:
        EGITIM[mid] = (mt, md)
for cid, groups in GRUPLAR.items():
    for g, ids in groups:
        for i in ids:
            assert i in EGITIM, i
            assert i in DERS and len(DERS[i]) == 3, i
N_EG = sum(len(ids) for g in GRUPLAR.values() for _, ids in g)

def add_btn(id_, name, small=False):
    return f'<button type="button" class="pk-add{" sm" if small else ""}" data-id="{e(id_)}" data-name="{e(name)}">Sepete ekle <span aria-hidden="true">+</span></button>'

TIERS = '''<section class="band" id="sekiller">
  <div class="wrap">
    <p class="eyebrow">Eğitim şekli</p>
    <h2>Her eğitim dört şekilde.<span class="sub">Fiyat seçtiğin şekle göre değişir.</span></h2>
    <div class="pk-tiers">
      <article><b class="pk-lvl">₺ · En uygun</b><h4>Video eğitim</h4><p>Kayıtlı dersler, kendi hızında. Hazır skill dosyaları dahil.</p></article>
      <article><b class="pk-lvl">₺₺</b><h4>Online birebir</h4><p>Canlı görüntülü seans, kendi işin üzerinde. Sorularına anında cevap.</p></article>
      <article><b class="pk-lvl">₺₺₺</b><h4>Yüz yüze birebir</h4><p>İstanbul veya Şanlıurfa'da, bilgisayarının başında.</p></article>
      <article><b class="pk-lvl">Teklifle</b><h4>Kurumsal</h4><p>Ekibine özel program, yarım ya da tam gün, sonrasında destek.</p></article>
    </div>
    <p class="note">Kesin fiyat konuya, seviyeye, şekle ve kapsama göre belirlenir. Sepetini WhatsApp'tan gönder, bir iş günü içinde teklif al. Aradığın konu listede yoksa sepette not olarak yaz.</p>
  </div>
</section>'''

def cta(extra=""):
    return f'''<section class="band" id="start">
  <div class="wrap cta">
    <div><p class="eyebrow">Başla</p><h2>Sepetini oluştur, WhatsApp'tan gönder.</h2></div>
    <div class="ctas" style="margin-top:0">
      <a class="box solid" href="https://wa.me/905306264363?text=Merhaba%20Bilal%2C%20e%C4%9Fitimleriniz%20hakk%C4%B1nda%20bilgi%20almak%20istiyorum.">WhatsApp ↗</a>{extra}
    </div>
  </div>
</section>'''

def tr_block(tid, cid):
    title, desc = EGITIM[tid]
    cols = []
    for s, ders in enumerate(DERS[tid]):
        lis = "".join(f"<li>{e(x)}</li>" for x in ders)
        cols.append(f'<div class="ek-lv{" mid" if s == 1 else ""}"><span class="ek-lvn">{s + 1}</span><h4>{SEV[s]}</h4><ul>{lis}</ul>{add_btn(tid + "-s" + str(s + 1), title + " · " + SEV[s], True)}</div>')
    img = f"/assets/egitim/t/{tid}.jpg" if (ROOT / f"assets/egitim/t/{tid}.jpg").exists() else f"/assets/egitim/{cid}.jpg?v=2"
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if s == 0 else "false"}" data-s="{s}">{SEV[s]}</button>' for s in range(3))
    return f'<article class="ek-tr" id="{tid}"><div class="ek-trh"><img src="{img}" alt="{e(title)} eğitimi" loading="lazy" width="800" height="450"><div class="ek-trt"><h3>{e(title)}</h3><p>{e(desc)}</p><div class="ek-tabs" role="tablist" aria-label="Seviye">{tabs}</div></div></div><div class="ek-lvs" data-s="0">{"".join(cols)}</div></article>'

def area_cards():
    cards = []
    for i, (cid, cname, cdesc, levels, mods) in enumerate(KATALOG, 1):
        n = sum(len(ids) for _, ids in GRUPLAR[cid])
        gl = "".join(f"<li>{e(g)}</li>" for g, _ in GRUPLAR[cid])
        cards.append(f'<a class="ek-card" href="/tr/egitimler/{cid}/"><img src="/assets/egitim/{cid}.jpg?v=2" alt="" loading="lazy"><span class="ek-n">{i:02d}</span><b>{e(cname)}</b><small>{n} eğitim · her biri 3 seviye</small><ul class="ek-gl">{gl}</ul><span class="ek-go">Alanı incele →</span></a>')
    return "".join(cards)

ONE_CIKAN = [("kr-dav", "kurgu"), ("kr-col", "kurgu"), ("3d-bl", "uc")]

def katalog_main():
    return f'''<main>
<section class="phero chero ek-hero">
  <div class="wrap"><div class="ctext">
    <p class="crumbs"><a href="/tr/">Bilal Rahat</a> / <a href="/tr/claude/">Claude Eğitimi</a> / Eğitimler</p>
    <p class="eyebrow">Eğitim kataloğu</p>
    <h1>{len(KATALOG)} alan, {N_EG} eğitim.<span class="sub">Her eğitim 3 seviye. Hepsi Claude ve yapay zekâ ile.</span></h1>
    <p class="lead">Alanını seç, içindeki eğitimi bul, seviyeni belirle. Sepetine ekle ve WhatsApp'tan tek mesajla teklif iste.</p>
    <div class="ctas"><a class="box solid" href="#alanlar">Alanlara göz at →</a><a class="box" href="#sekiller">Eğitim şekilleri →</a></div>
  </div></div>
</section>
<section class="band" id="alanlar">
  <div class="wrap">
    <p class="eyebrow">Alanlar</p>
    <h2>Neyi öğrenmek istiyorsun?<span class="sub">Her alan kendi içinde gruplara, her eğitim seviyelere ayrılır.</span></h2>
    <div class="ek-grid">{area_cards()}</div>
  </div>
</section>
{TIERS}
{cta()}
</main>'''

def alan_main(idx):
    cid, cname, cdesc, levels, mods = KATALOG[idx]
    groups = GRUPLAR[cid]; n = sum(len(ids) for _, ids in groups)
    nav = "".join(f'<a href="#g{k}">{e(g)}</a>' for k, (g, _) in enumerate(groups, 1))
    lv = []
    for j, (lname, who, items) in enumerate(levels):
        lis = "".join(f"<li>{e(x)}</li>" for x in items)
        lv.append(f'<article class="pack pk{" hi" if j == 1 else ""}"><span class="pk-step">Alan paketi · {j + 1}/3</span><h3>{e(lname)}</h3><p class="price">{e(who)}</p><ul>{lis}</ul>{add_btn(cid + "-l" + str(j + 1), cname + " alan paketi · " + lname)}</article>')
    secs = []
    for k, (g, ids) in enumerate(groups, 1):
        trs = [tr_block(tid, cid) for tid in ids]
        secs.append(f'''<section class="band ek-grp" id="g{k}">
  <div class="wrap">
    <p class="eyebrow">{k:02d} · Alt grup</p>
    <h2>{e(g)}<span class="sub">{len(ids)} eğitim, her biri 3 seviye</span></h2>
    {"".join(trs)}
  </div>
</section>''')
    prev = KATALOG[idx - 1] if idx > 0 else None
    nxt = KATALOG[idx + 1] if idx + 1 < len(KATALOG) else None
    pn = '<nav class="ek-pn">'
    pn += f'<a href="/tr/egitimler/{prev[0]}/"><small>← Önceki alan</small><b>{e(prev[1])}</b></a>' if prev else '<span></span>'
    pn += f'<a class="r" href="/tr/egitimler/{nxt[0]}/"><small>Sonraki alan →</small><b>{e(nxt[1])}</b></a>' if nxt else '<a class="r" href="/tr/egitimler/"><small>Tüm alanlar →</small><b>Eğitim kataloğu</b></a>'
    pn += '</nav>'
    return f'''<main>
<section class="phero chero ek-ahero">
  <div class="wrap ek-ah">
    <div class="ctext">
      <p class="crumbs"><a href="/tr/">Bilal Rahat</a> / <a href="/tr/egitimler/">Eğitimler</a> / {e(cname)}</p>
      <p class="eyebrow">{idx + 1:02d} · Alan</p>
      <h1>{e(cname)}<span class="sub">{e(cdesc)}</span></h1>
      <p class="ek-meta"><span>{len(groups)} alt grup</span><span>{n} eğitim</span><span>Her eğitim 3 seviye</span><span>Video · Birebir · Kurumsal</span></p>
      <div class="ctas"><a class="box solid" href="#g1">Eğitimlere göz at →</a><a class="box" href="#paket">Alan paketi →</a></div>
    </div>
    <div class="ek-cover"><img src="/assets/egitim/{cid}.jpg?v=2" alt="{e(cname)} eğitimi"></div>
  </div>
</section>
<nav class="ek-nav" aria-label="Alt gruplar"><a href="#paket">Alan paketi</a>{nav}<a href="#sekiller">Eğitim şekli</a></nav>
<section class="band" id="paket">
  <div class="wrap">
    <p class="eyebrow">Alan paketi</p>
    <h2>Tüm alanı seviye seviye öğren.<span class="sub">Tek tek eğitim yerine alanın tamamını isteyenler için.</span></h2>
    <div class="packs">{"".join(lv)}</div>
  </div>
</section>
{chr(10).join(secs)}
{TIERS}
<section class="band"><div class="wrap">{pn}</div></section>
{cta('<a class="box" href="/tr/egitimler/">Tüm alanlar →</a>')}
</main>'''

EK_CSS_BODY = '''
.ek-hero .ctext{max-width:760px}
.ek-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:48px}
.ek-card{position:relative;display:flex;flex-direction:column;gap:6px;text-decoration:none;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;padding:0 0 20px;transition:border-color .2s,transform .2s}
.ek-card:hover{border-color:var(--accent);transform:translateY(-3px)}
.ek-card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;margin-bottom:10px}
.ek-card .ek-n{position:absolute;top:12px;inset-inline-start:12px;background:rgba(0,0,0,.6);backdrop-filter:blur(6px);border-radius:999px;padding:6px 10px;font:600 12px/1 var(--sans);letter-spacing:.1em;color:var(--accent)}
.ek-card b{font:600 21px/1.25 var(--serif);padding:0 20px}
.ek-card small{color:var(--mute);font-size:13px;padding:0 20px}
.ek-gl{list-style:none;margin:8px 0 0;padding:0 20px;display:flex;flex-wrap:wrap;gap:6px}
.ek-gl li{font-size:12px;border:1px solid rgba(255,255,255,.14);border-radius:999px;padding:5px 10px;color:#d4d4d4}
.ek-go{margin-top:auto;padding:14px 20px 0;font:600 13px/1 var(--sans);color:var(--accent)}
.ek-nav{position:sticky;top:64px;z-index:15;display:flex;gap:8px;overflow-x:auto;padding:12px max(20px,calc((100% - 1200px)/2));background:rgba(9,10,10,.86);backdrop-filter:blur(12px);border-block:1px solid var(--line);scrollbar-width:none}
.ek-nav a{flex:0 0 auto;white-space:nowrap;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.04);border-radius:999px;padding:10px 15px;font:600 13px/1 var(--sans);color:#d8d8d8;text-decoration:none}
.ek-nav a:hover,.ek-nav a.on{color:#111;background:var(--accent);border-color:var(--accent)}
.band[id]{scroll-margin-top:120px}
.ek-ah{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:48px;align-items:center}
.ek-cover{border-radius:22px;overflow:hidden;border:1px solid var(--line);box-shadow:0 30px 80px rgba(0,0,0,.45)}
.ek-cover img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.ek-meta{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.ek-meta span{border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:7px 12px;font-size:13px;color:#e2e2e2}
.ek-tr{margin-top:34px;border:1px solid var(--line);border-radius:22px;overflow:hidden;background:var(--bg)}
.ek-trh{display:grid;grid-template-columns:260px minmax(0,1fr);border-bottom:1px solid var(--line);background:var(--card)}
.ek-trh img{width:100%;height:100%;min-height:146px;aspect-ratio:16/9;object-fit:cover;display:block}
.ek-trt{padding:22px 26px;display:flex;flex-direction:column;justify-content:center;gap:8px}
.ek-tabs{display:none}
.ek-tr h3{margin:0;font:600 26px/1.2 var(--serif)}
.ek-trh p{margin:0;color:var(--mute);font-size:15px}
.ek-lvs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--line)}
.ek-lv{background:var(--bg);padding:22px 24px;display:flex;flex-direction:column;gap:10px}
.ek-lv.mid{background:#0f0d0f}
.ek-lvn{font:600 12px/1 var(--sans);letter-spacing:.16em;color:var(--accent)}
.ek-lv h4{margin:0;font:600 19px/1.2 var(--serif)}
.ek-lv ul{list-style:none;margin:0;padding:0;display:grid;gap:8px;font-size:14px;color:#d4d4d4;flex:1}
.ek-lv li{padding-inline-start:18px;position:relative}
.ek-lv li::before{content:"";position:absolute;inset-inline-start:0;top:.7em;width:8px;height:1px;background:var(--accent)}
.pk-add.sm{padding:11px 15px;font-size:12px}
.ek-pn{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ek-pn a{display:grid;gap:6px;border:1px solid var(--line);border-radius:18px;padding:22px 24px;text-decoration:none;color:var(--ink)}
.ek-pn a:hover{border-color:var(--accent)}
.ek-pn a.r{text-align:end}
.ek-pn small{color:var(--mute);font-size:13px}
.ek-pn b{font:600 22px/1.2 var(--serif)}
@media (max-width:900px){.ek-grid{grid-template-columns:1fr 1fr}.ek-ah{grid-template-columns:1fr;gap:28px}.ek-lvs{grid-template-columns:1fr}.ek-pn{grid-template-columns:1fr}
.ek-trh{grid-template-columns:1fr}.ek-trh img{min-height:0}.ek-trt{padding:18px 18px 16px}.ek-tr h3{font-size:23px}
.ek-tabs{display:flex;gap:4px;margin-top:8px;padding:4px;border-radius:999px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1)}
.ek-tabs button{flex:1;border:0;background:none;color:#bdbdc2;font:600 13px/1 var(--sans);padding:11px 6px;border-radius:999px;cursor:pointer}
.ek-tabs button[aria-selected=true]{background:#fff;color:#111}
.ek-lvs[data-s="0"] .ek-lv:not(:nth-child(1)),.ek-lvs[data-s="1"] .ek-lv:not(:nth-child(2)),.ek-lvs[data-s="2"] .ek-lv:not(:nth-child(3)){display:none}
.ek-lv,.ek-lv.mid{background:var(--bg)}}
@media (max-width:560px){.ek-grid{grid-template-columns:1fr}}
'''
EK_JS = '''<script>
{
  const links=[...document.querySelectorAll('.ek-nav a')], secs=links.map(a=>document.querySelector(a.getAttribute('href')));
  if(links.length){const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){const i=secs.indexOf(x.target);links.forEach((a,k)=>a.classList.toggle('on',k===i));links[i]&&links[i].scrollIntoView({block:'nearest',inline:'center'});}}),{rootMargin:'-40% 0px -55% 0px'});
  secs.forEach(s=>s&&io.observe(s));}
  document.addEventListener('click',ev=>{const b=ev.target.closest('.ek-tabs button');if(!b)return;const tr=b.closest('.ek-tr');tr.querySelectorAll('.ek-tabs button').forEach(x=>x.setAttribute('aria-selected',x===b));tr.querySelector('.ek-lvs').dataset.s=b.dataset.s;});
}
</script>
'''
EK_CSS = "<style>\n" + PK_CSS + EK_CSS_BODY + "</style>\n" + EK_JS

def page(main, title, desc, url, og_img):
    src = (ROOT / "tr/claude/index.html").read_text(encoding="utf-8")
    he = src.index("</head>"); head = src[:he]
    head = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", head)
    for prop in ('name="description"', 'property="og:description"'):
        head = re.sub(rf'(<meta {prop} content=")[^"]*', lambda m: m.group(1) + e(desc), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e(title), head)
    head = head.replace("https://bilalrahat.com.tr/assets/og.jpg", og_img)
    head = head.replace('content="https://bilalrahat.com.tr/tr/claude/"', f'content="{url}"')
    head = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', "", head)
    head = head.replace('<link rel="canonical" href="https://bilalrahat.com.tr/tr/claude/">', f'<link rel="canonical" href="{url}">')
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", head, flags=re.S)
    if DRAFT:
        head = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, nofollow">', head)
    body = src[he:]
    a = body.index("<main>"); b = body.index("</main>") + len("</main>")
    body = body[:a] + main + body[b:]
    body = re.sub(r'<a class="si feat on" href="/tr/claude/"[^>]*>', '<a class="si feat" href="/tr/claude/">', body)
    return head + body.replace("</body>", EK_CSS + "</body>", 1)

CM_A, CM_B = "<!--egitim:uzmanlik-->", "<!--/egitim:uzmanlik-->"

def claude_patch():
    f = ROOT / "tr/claude/index.html"; t = f.read_text(encoding="utf-8")
    js = ("<script>document.addEventListener('click',ev=>{const b=ev.target.closest('.ek-tabs button');if(!b)return;"
          "const tr=b.closest('.ek-tr');tr.querySelectorAll('.ek-tabs button').forEach(x=>x.setAttribute('aria-selected',x===b));"
          "tr.querySelector('.ek-lvs').dataset.s=b.dataset.s;});</script>")
    block = (CM_A
        + '<h3 class="pk-h">Uzmanlık eğitimleri <span>Alana göre, her biri 3 seviye</span></h3>\n'
        + f'<div class="ek-grid cl-grid">{area_cards()}</div>\n'
        + '<h3 class="pk-h">Öne çıkanlar <span>Seviyeni seç, sepete ekle</span></h3>\n'
        + "".join(tr_block(t_, c_) for t_, c_ in ONE_CIKAN)
        + f'\n<p class="cl-all"><a class="box solid" href="/tr/egitimler/">Tüm {N_EG} eğitimi gör →</a></p>\n'
        + "<style>" + EK_CSS_BODY + ".cl-grid{margin-top:18px}.cl-all{margin:28px 0 8px}</style>\n" + js + CM_B)
    if CM_A in t:
        t = re.sub(re.escape(CM_A) + r".*?" + re.escape(CM_B), lambda m: block, t, flags=re.S)
    else:
        a = t.index('<h3 class="pk-h">Uzmanlık eğitimleri'); b = t.index('<h3 class="pk-h">Eğitim şekli', a)
        t = t[:a] + block + "\n    " + t[b:]
    f.write_text(t, encoding="utf-8")

def build():
    claude_patch()
    base = "https://bilalrahat.com.tr"
    out = ROOT / "tr/egitimler/index.html"; out.parent.mkdir(exist_ok=True)
    out.write_text(page(katalog_main(), "Eğitimler · Bilal Rahat",
        f"Claude ve yapay zekâ ile {len(KATALOG)} alanda {N_EG} eğitim; her biri başlangıç, orta ve ileri seviye. Sepete ekle, WhatsApp'tan teklif iste.",
        base + "/tr/egitimler/", base + "/assets/egitim/claude.jpg?v=2"), encoding="utf-8")
    for i, c in enumerate(KATALOG):
        o = ROOT / f"tr/egitimler/{c[0]}/index.html"; o.parent.mkdir(exist_ok=True)
        o.write_text(page(alan_main(i), f"{c[1]} eğitimi · Bilal Rahat", f"{c[1]}: {c[2]}. Her eğitim başlangıç, orta ve ileri seviye; Claude ve yapay zekâ ile.",
            base + f"/tr/egitimler/{c[0]}/", base + f"/assets/egitim/{c[0]}.jpg"), encoding="utf-8")
    print(f"katalog + {len(KATALOG)} alan sayfası, {N_EG} eğitim")

if __name__ == "__main__":
    build()
