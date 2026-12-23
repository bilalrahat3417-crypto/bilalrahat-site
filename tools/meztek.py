"""Doğukent Meztek işini ana sayfalara ve "Seçili İşler" sayfalarına en başa sabitler.
site.py / site_ekler.py / yapay_zeka_film.py'den sonra çalıştırılır; tekrar çalıştırılabilir."""
import datetime, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
A, B = "<!--mz:basla-->", "<!--mz:bitir-->"
URL = "/dogukent-meztek/"
T = {
 "tr": dict(home="tr/index.html", work="tr/isler/index.html", tag="3D daire seçici", nav="Doğukent Meztek",
   h="Doğukent Meztek", sub="Binayı çevirin, dairenizi seçin", p="Meztek İnşaat'ın Şanlıurfa'daki 10 katlı, 20 daireli konut projesi için hazırladığımız etkileşimli satış sayfası. Ziyaretçi binayı 360 derece çeviriyor, katını ve dairesini seçiyor, odaları geziyor.", b="Daireleri gezin", alt="Doğukent Meztek konut projesi, akşam ışığında"),
 "en": dict(home="index.html", work="work/index.html", tag="3D apartment selector", nav="Doğukent Meztek",
   h="Doğukent Meztek", sub="Turn the building, pick your apartment", p="An interactive sales page for Meztek İnşaat's 10-storey, 20-apartment housing project in Şanlıurfa. Visitors turn the building 360 degrees, choose a floor and an apartment, and walk through the rooms. The page is in Turkish.", b="Explore the apartments", alt="Doğukent Meztek housing project at dusk"),
 "ar": dict(home="ar/index.html", work="ar/work/index.html", tag="اختيار الشقق ثلاثي الأبعاد", nav="Doğukent Meztek",
   h="Doğukent Meztek", sub="أدِر المبنى واختر شقتك", p="صفحة مبيعات تفاعلية لمشروع سكني من 10 طوابق و20 شقة لشركة Meztek İnşaat في شانلي أورفا. يدير الزائر المبنى 360 درجة، ويختار الطابق والشقة، ويتجول بين الغرف. الصفحة باللغة التركية.", b="تصفّح الشقق", alt="مشروع Doğukent Meztek السكني عند الغروب"),
}
CSS = """<style>.mzc{position:relative;display:block;border-radius:24px;overflow:hidden;background:#0d0d0f;color:#fff;text-decoration:none;border:1px solid var(--line)}.mzc img{display:block;width:100%;aspect-ratio:2/1;min-height:440px;object-fit:cover;object-position:50% 40%}.mzc::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(9,10,10,.95),rgba(9,10,10,.5) 38%,transparent 68%)}.mzc div{position:absolute;z-index:1;inset-inline:clamp(20px,3vw,40px);bottom:clamp(20px,3vw,36px);max-width:760px}.mzc .tag{margin:0 0 12px;font:700 12px/1 var(--sans);color:var(--lime)}.mzc h2{margin:0;font:600 clamp(28px,3.4vw,46px)/1.1 var(--serif);letter-spacing:-.02em}.mzc .s{display:block;margin:8px 0 12px;font:500 clamp(17px,1.8vw,21px)/1.3 var(--sans);color:#f0c3cc}.mzc p{margin:0 0 18px;color:#d5d6da;font-size:16px;line-height:1.55}.mzc:focus-visible{outline:2px solid #fff;outline-offset:3px}@media (max-width:640px){.mzc img{height:560px;aspect-ratio:auto;object-position:49% 0}.mzc::after{background:linear-gradient(0deg,rgba(9,10,10,.97) 38%,rgba(9,10,10,.55) 58%,transparent 78%)}}</style>"""

def card(t):
    return (CSS + f'<a class="mzc" href="{URL}"><img src="{URL}img/kapak.jpg" alt="{t["alt"]}" width="1600" height="800" loading="lazy">'
            f'<div><p class="tag">{t["tag"]}</p><h2>{t["h"]}</h2><span class="s">{t["sub"]}</span><p>{t["p"]}</p>'
            f'<span class="btn pink">{t["b"]} <span aria-hidden="true">›</span></span></div></a>')

def put(s, i, x):
    return s[:i] + A + x + B + s[i:]

def build():
    for t in T.values():
        f = ROOT / t["home"]; s = re.sub(A + ".*?" + B, "", f.read_text(encoding="utf-8"), flags=re.S)
        k = '<!--yzf:basla-->\n<section class="osec"'
        i = s.index(k) if k in s else s.index('<section class="osec">\n  <div class="ohead">')
        f.write_text(put(s, i, f'<section class="osec" id="dogukent-meztek">{card(t)}</section>'), encoding="utf-8")
        f = ROOT / t["work"]; s = re.sub(A + ".*?" + B, "", f.read_text(encoding="utf-8"), flags=re.S)
        s = put(s, s.index('<section class="band" id="nissan">'), f'<section class="band" id="dogukent-meztek"><div class="wrap">{card(t)}</div></section>')
        s = put(s, s.index('<a href="#nissan">'), f'<a href="#dogukent-meztek">{t["nav"]}</a>')
        f.write_text(s, encoding="utf-8")
    sm = ROOT / "sitemap.xml"; x = sm.read_text(encoding="utf-8"); u = "https://bilalrahat.com.tr" + URL
    if u not in x:
        sm.write_text(x.replace("</urlset>", f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{datetime.date.today().isoformat()}</lastmod>\n    <priority>0.9</priority>\n  </url>\n</urlset>"), encoding="utf-8")

if __name__ == "__main__":
    build()
