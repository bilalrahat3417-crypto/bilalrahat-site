"""Doğukent Meztek işini ana sayfalara ve "Seçili İşler" sayfalarına en başa sabitler.
site.py / site_ekler.py / yapay_zeka_film.py'den sonra çalıştırılır; tekrar çalıştırılabilir."""
import datetime, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
A, B = "<!--mz:basla-->", "<!--mz:bitir-->"
URL = "/dogukent-meztek/"
T = {
 "tr": dict(home="tr/index.html", work="tr/isler/index.html", tag="3D daire seçici", nav="Doğukent Meztek",
   h="Doğukent Meztek", sub="Binayı çevirin, dairenizi seçin", p="Meztek İnşaat'ın Şanlıurfa'daki 10 katlı, 20 daireli konut projesi için hazırladığımız etkileşimli satış sayfası. Ziyaretçi binayı 360 derece çeviriyor, katını ve dairesini seçiyor, odaları geziyor.", b="Daireleri gezin", alt="Doğukent Meztek daire seçici sayfasının ekran görüntüsü"),
 "en": dict(home="index.html", work="work/index.html", tag="3D apartment selector", nav="Doğukent Meztek",
   h="Doğukent Meztek", sub="Turn the building, pick your apartment", p="An interactive sales page for Meztek İnşaat's 10-storey, 20-apartment housing project in Şanlıurfa. Visitors turn the building 360 degrees, choose a floor and an apartment, and walk through the rooms. The page is in Turkish.", b="Explore the apartments", alt="Screenshot of the Doğukent Meztek apartment selector"),
 "ar": dict(home="ar/index.html", work="ar/work/index.html", tag="اختيار الشقق ثلاثي الأبعاد", nav="Doğukent Meztek",
   h="Doğukent Meztek", sub="أدِر المبنى واختر شقتك", p="صفحة مبيعات تفاعلية لمشروع سكني من 10 طوابق و20 شقة لشركة Meztek İnşaat في شانلي أورفا. يدير الزائر المبنى 360 درجة، ويختار الطابق والشقة، ويتجول بين الغرف. الصفحة باللغة التركية.", b="تصفّح الشقق", alt="لقطة شاشة لصفحة اختيار الشقق في مشروع Doğukent Meztek"),
}
CSS = """<style>.mzc{display:block;border-radius:24px;overflow:hidden;background:var(--card);color:#fff;text-decoration:none;border:1px solid var(--line);transition:border-color .2s}.mzc:hover{border-color:rgba(240,186,198,.5)}.mzc img{display:block;width:100%;height:auto}.mzc .mzt{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:18px clamp(20px,4vw,56px);align-items:center;padding:clamp(20px,2.6vw,34px)}.mzc .tag{margin:0 0 10px;font:700 12px/1 var(--sans);color:var(--lime)}.mzc h2{margin:0;font:600 clamp(28px,3.2vw,44px)/1.1 var(--serif);letter-spacing:-.02em}.mzc .s{display:block;margin:6px 0 10px;font:500 clamp(17px,1.6vw,20px)/1.3 var(--sans);color:#f0c3cc}.mzc p{margin:0;color:#d5d6da;font-size:16px;line-height:1.55;max-width:70ch}.mzc .btn{white-space:nowrap}.mzc:focus-visible{outline:2px solid #fff;outline-offset:3px}@media (max-width:760px){.mzc .mzt{grid-template-columns:minmax(0,1fr)}.mzc .btn{justify-self:start}}</style>"""

def card(t):
    # Gorsel, sayfanin dugmeleriyle birlikte gercek ekran goruntusudur; kirpilmadan gosterilir, yazi altinda durur.
    return (CSS + f'<a class="mzc" href="{URL}"><picture><source media="(max-width:640px)" srcset="{URL}img/site-mobil.jpg" width="780" height="1440">'
            f'<img src="{URL}img/site.jpg" alt="{t["alt"]}" width="1920" height="1080" loading="lazy"></picture>'
            f'<div class="mzt"><div><p class="tag">{t["tag"]}</p><h2>{t["h"]}</h2><span class="s">{t["sub"]}</span><p>{t["p"]}</p></div>'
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
