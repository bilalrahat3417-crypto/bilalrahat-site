"""Tüm sayfalara ortak ekler (site.py'den sonra çalışır, tekrar çalıştırılabilir):
  1) Siteye girişte (/) stüdyo açılır: dil seçmemiş ziyaretçi /studyo/'ya gider (EN seçen ana sayfada, AR seçen /ar/'de kalır).
  2) Türkçe sayfalarda ilk açılışta ortada Claude eğitimi duyurusu (oturumda bir kez).
  3) Üst barda "Stüdyoya dön" düğmesi: /studyo/ sayfasına gider (üç dilde).
  4) Türkçe sol menüde "Danışmanlık > Yapay Zekâ Danışmanlığı" (/tr/yapay-zeka/), Eğitim grubunun üstünde.
Kullanım: python3 tools/site_ekler.py"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
A, B = "<!--ek:basla-->", "<!--ek:bitir-->"

YONLENDIR = """<script>try{var l=localStorage.getItem('br_lang');if(!/bot|crawl|spider|slurp|lighthouse|facebookexternalhit|whatsapp/i.test(navigator.userAgent)&&l!=='en'){location.replace(l==='ar'?'/ar/':'/studyo/')}}catch(e){location.replace('/studyo/')}</script>"""

DUYURU = """<dialog class="duyuru" id="duyuru" aria-labelledby="duyuruH">
  <button type="button" class="dx" aria-label="Kapat">✕</button>
  <img src="/assets/egitim/claude.jpg" alt="" width="1200" height="670">
  <div class="dbody">
    <p class="dey"><span>Yeni</span> Claude ve yapay zekâ eğitimi</p>
    <h2 id="duyuruH">Web sitesi, grafik, Reels ve reklamı <em>kendin üret.</em></h2>
    <p class="dlead">Başlangıçtan ileri seviyeye; kurgu, colorist, fotoğrafçılık, 3D, sosyal medya ve daha fazlası. Video, online birebir ve kurumsal.</p>
    <div class="dbtn"><a class="dgo" href="/tr/egitimler/">Eğitimleri incele →</a><a class="dwa" href="https://wa.me/905306264363?text=Merhaba%20Bilal%2C%20e%C4%9Fitim%20hakk%C4%B1nda%20bilgi%20almak%20istiyorum.">WhatsApp'tan sor</a></div>
  </div>
</dialog>
<style>
.duyuru{width:min(560px,calc(100% - 32px));max-height:calc(100svh - 32px);padding:0;border:1px solid rgba(255,255,255,.14);border-radius:24px;background:#0d0d0f;color:#fff;overflow:auto;box-shadow:0 40px 120px rgba(0,0,0,.7),0 0 0 1px rgba(94,30,42,.15)}
.duyuru::backdrop{background:rgba(0,0,0,.72);backdrop-filter:blur(6px)}
.duyuru[open]{animation:dIn .45s cubic-bezier(.2,.8,.2,1)}
@keyframes dIn{from{opacity:0;transform:translateY(18px) scale(.96)}to{opacity:1;transform:none}}
.duyuru img{display:block;width:100%;height:auto!important;max-height:34svh;aspect-ratio:16/8.4;object-fit:cover}
.duyuru .dx{position:absolute;top:12px;inset-inline-end:12px;width:38px;height:38px;border-radius:999px;border:0;background:rgba(0,0,0,.6);backdrop-filter:blur(6px);color:#fff;font-size:15px;cursor:pointer}
.duyuru .dbody{padding:24px 28px 28px}
.duyuru .dey{margin:0 0 10px;font:600 12px/1 var(--sans,Inter,sans-serif);letter-spacing:.12em;text-transform:uppercase;color:#d6a1ab;display:flex;align-items:center;gap:10px}
.duyuru .dey span{background:#5e1e2a;color:#fff;border-radius:999px;padding:5px 9px;letter-spacing:.08em}
.duyuru h2{margin:0;font:700 clamp(26px,5.4vw,34px)/1.1 var(--serif,'Bricolage Grotesque',sans-serif);letter-spacing:-.02em}
.duyuru h2 em{font-style:normal;color:#8f4d59}
.duyuru .dlead{margin:12px 0 0;color:#b9b9be;font-size:15px;line-height:1.5}
.duyuru .dbtn{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
.duyuru .dbtn a{flex:1 1 auto;text-align:center;text-decoration:none;border-radius:999px;padding:15px 20px;font:600 15px/1 var(--sans,Inter,sans-serif)}
.duyuru .dgo{background:linear-gradient(135deg,#2f0d14 0%,#4d1822 30%,#7a3a46 46%,#b07884 50%,#7a3a46 54%,#4d1822 72%,#2a0b12 100%);color:#fff}.duyuru .dgo:hover{background:#8f4d59}
.duyuru .dwa{border:1px solid rgba(255,255,255,.22);color:#fff}.duyuru .dwa:hover{border-color:#fff}
@media (prefers-reduced-motion:reduce){.duyuru[open]{animation:none}}
</style>
<script>
{
  const d=document.getElementById('duyuru');
  let seen=false;try{seen=sessionStorage.getItem('br_duyuru')==='1'}catch(e){}
  if(d&&!seen&&d.showModal){setTimeout(()=>{d.showModal();try{sessionStorage.setItem('br_duyuru','1')}catch(e){}},700);}
  if(d){d.addEventListener('click',e=>{if(e.target===d||e.target.closest('.dx'))d.close();});}
}
</script>"""

DIL = """<script>document.addEventListener('click',e=>{const a=e.target.closest('a[hreflang]');if(a)try{localStorage.setItem('br_lang',a.getAttribute('hreflang'))}catch(x){}});</script>"""


STUDYO_AD = {"tr": "Stüdyoya dön", "en": "Back to studio", "ar": "العودة إلى الاستوديو"}
STUDYO_CSS = """<style>.stdy{display:inline-flex;align-items:center;gap:8px;margin-inline-end:auto;padding:9px 15px;border-radius:999px;border:1px solid rgba(214,161,171,.45);background:rgba(94,30,42,.38);color:#fff;font:600 13px/1 var(--sans,Inter,sans-serif);text-decoration:none;white-space:nowrap;transition:border-color .2s,background .2s}.stdy:hover{border-color:#d6a1ab;background:rgba(94,30,42,.6)}.stdy img{width:22px;height:auto;flex:none}.brand-m+.stdy,.brand-m+* .stdy{margin-inline-start:0}@media (max-width:900px){.stdy{margin-inline-end:0;padding:8px 11px}.stdy span{display:none}}</style>"""


def studyo_btn(lang):
    return (A + f'<a class="stdy" href="/studyo/" aria-label="{STUDYO_AD[lang]}"><img src="/assets/logo.svg?v=5" alt="" width="22" height="16"><span>‹ {STUDYO_AD[lang]}</span></a>' + B)


def clean(s):
    return re.sub(re.escape(A) + r".*?" + re.escape(B) + r"\n?", "", s, flags=re.S)


def isle(f):
    """Tek bir sayfaya ekleri uygular; site kabuğu dışındaki sayfalarda False döner."""
    rel = "/" + f.parent.relative_to(ROOT).as_posix() + "/"
    rel = "/" if rel == "/./" else rel
    s = f.read_text(encoding="utf-8")
    if "<header class=\"top\">" not in s:
        return False  # site kabuğu dışındaki sayfalar (form, wifi, ornek...)
    if True:
        s = clean(s)
        if rel == "/":
            s = s.replace("<meta charset=\"utf-8\">", "<meta charset=\"utf-8\">\n" + A + YONLENDIR + B, 1)
        if rel.startswith("/tr/"):
            on = " on" if rel.startswith("/tr/egitimler/") else ""
            link = (A + f'<a class="si{on}" href="/tr/egitimler/"><span class="fi"><svg class="ic" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg></span><span>Tüm Eğitimler</span></a>' + B)
            s = re.sub(r'(<a class="si feat[^"]*" href="/tr/claude/"[^>]*>.*?</a>)', lambda m: m.group(1) + link, s, flags=re.S)
            yon = " on" if rel.startswith("/tr/yapay-zeka/") else ""
            yz = (A + '<p class="sg">Danışmanlık</p>\n  ' + f'<a class="si feat{yon}" href="/tr/yapay-zeka/"' + (' aria-current="page"' if yon else '') + '><span class="fi"><svg class="ic" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9.5 16.5h5"/><circle cx="12" cy="3.5" r="1"/></svg></span><span style="flex:1 1 auto;min-width:0;line-height:1.2">Yapay Zekâ Danışmanlığı</span><em style="flex:none">Yeni</em></a>\n  ' + B)
            s = s.replace('<p class="sg">Eğitim</p>', yz + '<p class="sg">Eğitim</p>')
        lang = "tr" if rel.startswith("/tr/") else "ar" if rel.startswith("/ar/") else "en"
        s = re.sub(r'(<a class="brand-m"[^>]*>.*?</a>)', lambda m: m.group(1) + studyo_btn(lang), s, count=1, flags=re.S)
        tail = DIL + STUDYO_CSS
        if rel.startswith("/tr/") and not rel.startswith(("/tr/claude/", "/tr/egitimler/", "/tr/yapay-zeka/", "/tr/portfoy/")):
            tail += "\n" + DUYURU
        s = s.replace("</body>", A + tail + B + "\n</body>", 1)
        f.write_text(s, encoding="utf-8")
    return True


def main():
    n = sum(1 for f in ROOT.rglob("index.html") if isle(f))
    print(f"ekler: {n} sayfa")


if __name__ == "__main__":
    main()
