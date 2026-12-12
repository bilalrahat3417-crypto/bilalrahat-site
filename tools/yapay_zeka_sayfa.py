"""Yapay Zekâ Danışmanlığı (Aralık 2026):
  /tr/yapay-zeka/   danışmanlık sayfası: 4 aşama (ücretsiz ön görüşme → teşhis → aylık destek → dönüşüm),
                    fiyat yazılmaz; ücretsiz görüşme talep formu WhatsApp'a gider.
  /tr/              ana sayfada hero'nun hemen altına "Yapay Zekâ Danışmanlığı" alanı + hizmet seçeneği.
Tekrar çalıştırılabilir. Sonra: python3 tools/site_ekler.py
Kullanım: python3 tools/yapay_zeka_sayfa.py"""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://bilalrahat.com.tr"
URL = BASE + "/tr/yapay-zeka/"
WA = "https://wa.me/905306264363"
IMG = "/assets/yz/danismanlik.jpg"
e = lambda s: html.escape(s, quote=True)
WA_MSG = WA + "?text=" + "Merhaba%20Bilal%2C%20i%C5%9Fletmem%20i%C3%A7in%20%C3%BCcretsiz%20yapay%20zek%C3%A2%20g%C3%B6r%C3%BC%C5%9Fmesi%20istiyorum."

ICON = lambda d, s=18: f'<svg class="ic" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I_BOT = '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9.5 16.5h5"/><circle cx="12" cy="3.5" r="1"/>'
I_CHAT = '<path d="M4 20l1.3-4A8 8 0 1 1 8 19z"/>'
I_PEN = '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13.5 6.5 4 4"/>'
I_IMG = '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>'
I_CLOCK = '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
I_CHECK = '<path d="m5 12 5 5L20 7"/>'

# --------------------------------------------------------------------------- içerik
ASAMALAR = [
    ("ucretsiz", "1", "Ücretsiz ön görüşme", "Ücretsiz", "30–45 dk · işletmenizde, online ya da telefonla",
     "İşletmenize gelir ya da online görüşürüz. İşinizi dinler, en çok zaman alan işleri birlikte not alırız.",
     ["İşletmenizin günlük akışını dinleriz", "Zaman kaybettiren işleri birlikte listeleriz",
      "Hemen uygulanabilecek 3 fikir bırakırız", "Bir şey satın alma zorunluluğu yok"]),
    ("teshis", "2", "Teşhis ve yol haritası", "Ücretli · tek seferlik", "1 gün inceleme · 1 haftada teslim",
     "İşletmenizi bir gün boyunca inceleriz. Hangi işin yapay zekâya devredileceğini ve nasıl yapılacağını yazılı bir planla teslim ederiz.",
     ["En çok zaman alan 5 iş ve her biri için doğru araç", "90 günlük yol haritası (PDF)",
      "3 hazır komut kurulmuş ve çalışır halde", "Ekibinize 1 saatlik tanıtım"]),
    ("destek", "3", "Aylık yapay zekâ desteği", "Aylık", "Ayda 2 seans · en az 3 ay",
     "Yol haritasını birlikte uygularız. Her ay yeni bir iş akışı kurulur, ekibiniz yalnız kalmaz.",
     ["Her ay 1 yeni iş akışı ya da otomasyon", "Ayda 2 seans, yerinde ya da online",
      "İş günleri WhatsApp destek hattı", "Aylık kısa rapor: ne kuruldu, ne kadar zaman kazanıldı"]),
    ("donusum", "4", "Kapsamlı dönüşüm projesi", "Proje bazlı", "6–8 hafta",
     "Tüm süreçler baştan ele alınır. İşletmenize özel bir yapay zekâ sistemi kurulur ve ekibiniz eğitilir.",
     ["5–8 iş akışı: mesajlar, teklif, içerik, sosyal medya, raporlama", "İşletmenize özel komut ve skill kütüphanesi",
      "Ekibe kurumsal eğitim", "3 ay aylık destek dahil"]),
]

SEKTORLER = [
    ("Restoran, kafe", "Menü açıklamaları, kampanya metinleri, Google yorumlarına cevap"),
    ("Otomotiv, galeri", "Araç ilan metinleri, teklif taslakları, müşteri takip mesajları"),
    ("Emlak", "İlan metni, ev tanıtım videosu metni, müşteriye uygun portföy listesi"),
    ("Klinik, sağlık", "Randevu hatırlatma mesajları, sık sorulan sorulara hazır cevaplar"),
    ("Mağaza, e-ticaret", "Ürün açıklamaları, ürün görselleri, sosyal medya paylaşımları"),
    ("Okul, kreş", "Veli duyuruları, etkinlik metinleri, bülten hazırlığı"),
]

SSS = [
    ("Ücretsiz görüşme gerçekten ücretsiz mi?",
     "Evet. İşletmenizi dinler, hemen uygulayabileceğiniz 3 fikir bırakırız. Sonrasında devam edip etmemek tamamen size kalır."),
    ("Teknik bilgim yok, kullanabilir miyim?",
     "Evet. Kurulumu biz yapıyoruz; kullanımı telefondan mesaj yazmak kadar basit hale getiriyoruz."),
    ("Çalışanımın yerini mi alacak?",
     "Hayır. Çalışanınızın tekrar eden işini alır; ona müşteriye ve satışa ayıracak zaman kalır."),
    ("Teşhis ve sonraki aşamaların ücreti ne kadar?",
     "İşletmenin büyüklüğüne ve kapsama göre değişir. Ücretsiz görüşmenin sonunda size yazılı teklif veririz. Teşhisten sonra 30 gün içinde aylık desteğe ya da dönüşüm projesine geçerseniz, teşhis ücreti ilk faturadan düşülür."),
    ("Verilerim güvende mi?",
     "Hesaplar işletmenizin adına açılır, veriler sizde kalır. Hangi bilginin araçlara verilmeyeceğini de baştan birlikte belirleriz."),
    ("Yapay zekâ araçlarının abonelik ücreti dahil mi?",
     "Hayır. ChatGPT, Claude gibi araçların aboneliği işletmenin adına açılır ve ayrıca ödenir. Çoğunun ücretsiz sürümü de var; size uygun olanı birlikte seçeriz."),
    ("Hangi şehirlerde çalışıyorsunuz?",
     "Şanlıurfa ve İstanbul'da işletmenize geliyoruz. Diğer şehirlerde görüşme ve destek online yapılır."),
    ("Ne kadar sürede sonuç alırım?",
     "Teşhisin sonunda 3 hazır komut çalışır halde teslim edilir; ilk haftadan itibaren kullanmaya başlarsınız."),
]

# --------------------------------------------------------------------------- stil (yz- öneki)
CSS = """<style>
.yz-hero{margin-top:-64px;padding:calc(64px + clamp(48px,7vw,104px)) 0 clamp(44px,6vw,80px);border-radius:0 0 28px 28px;background:var(--glow);position:relative;isolation:isolate;overflow:hidden}
.yz-hero::after{content:"";position:absolute;inset:auto 0 0 0;height:78%;z-index:-1;pointer-events:none;background:url(/assets/led.svg?v=1) center bottom/cover no-repeat;opacity:.8;mix-blend-mode:screen}
.yz-hero .wrap{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(28px,4vw,64px);align-items:center}
.yz-hero h1{font-size:clamp(40px,5.4vw,78px);line-height:1.02;letter-spacing:-.02em;margin:0}
.yz-hero h1 em{font-style:normal;background:linear-gradient(90deg,#fff,#e9b7c1);-webkit-background-clip:text;background-clip:text;color:transparent}
.yz-hero .lead{margin:24px 0 0;color:#dcdce0;font-size:clamp(17px,1.35vw,20px);max-width:48ch}
.yz-acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.yz-acts .box{border-radius:999px}
.yz-badges{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}
.yz-badges span{display:inline-flex;align-items:center;gap:7px;font:600 12.5px/1 var(--sans);padding:9px 12px;border-radius:999px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);color:#e7e7ea}
.yz-badges span svg{color:#f0b9c4}
.yz-hcard{border-radius:24px;overflow:hidden;border:1px solid rgba(240,186,198,.22);background:#121314;box-shadow:inset 0 1px 0 rgba(240,186,198,.16),0 30px 80px rgba(0,0,0,.5)}
.yz-hcard img{width:100%;height:auto;aspect-ratio:16/10;object-fit:cover}
.yz-hcard div{padding:18px 20px 20px}
.yz-hcard b{display:block;font:600 18px/1.25 var(--serif)}
.yz-hcard p{margin:6px 0 0;color:var(--mute);font-size:14px}
.yz-free{display:inline-block;font:700 11px/1 var(--sans);letter-spacing:.06em;text-transform:uppercase;background:var(--lime);color:#111;border-radius:6px;padding:5px 7px;margin-bottom:10px}
.yz-sec{padding-block:clamp(64px,8vw,120px);border-top:1px solid var(--line)}
.yz-sec h2{font-size:clamp(32px,3.6vw,54px);line-height:1.05;letter-spacing:-.02em;margin:0;max-width:18em}
.yz-sec h2 .sub{display:block;font-size:.42em;line-height:1.4;color:var(--mute);letter-spacing:0;margin-top:14px;font-family:var(--sans);font-weight:400;max-width:44em}
.yz-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:40px}
.yz-card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:24px;box-shadow:inset 0 1px 0 rgba(240,186,198,.14)}
.yz-card .yi{display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:var(--metal);color:#ffd9e0;margin-bottom:16px}
.yz-card h3{font-size:21px;margin:0 0 8px}
.yz-card p{margin:0;color:var(--mute);font-size:15px}
.yz-why{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:40px}
.yz-why div{border-top:1px solid rgba(240,186,198,.4);padding-top:20px}
.yz-why b{display:block;font:600 clamp(22px,2vw,28px)/1.15 var(--serif);margin-bottom:10px}
.yz-why p{margin:0;color:var(--mute);font-size:15px}
.yz-sek{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:40px}
.yz-sek div{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 20px}
.yz-sek b{display:block;font:600 17px/1.2 var(--serif);margin-bottom:6px}
.yz-sek span{color:var(--mute);font-size:14.5px}
.yz-steps{list-style:none;margin:44px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;position:relative}
.yz-step{position:relative;display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:22px;padding:24px 22px 22px;box-shadow:inset 0 1px 0 rgba(240,186,198,.14)}
.yz-step::after{content:"";position:absolute;top:44px;inset-inline-end:-15px;width:16px;height:2px;background:linear-gradient(90deg,rgba(240,185,196,.7),rgba(240,185,196,.1))}
.yz-step:last-child::after{display:none}
.yz-step.hi{border-color:rgba(200,245,74,.55);background:radial-gradient(90% 70% at 50% 0%,rgba(200,245,74,.1),transparent 70%),var(--card);box-shadow:0 0 0 3px rgba(200,245,74,.12),inset 0 1px 0 rgba(240,186,198,.14)}
.yz-step .n{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--metal);font:700 16px/1 var(--serif);color:#fff;box-shadow:0 0 18px rgba(222,96,128,.5);margin-bottom:16px}
.yz-step.hi .n{background:var(--lime);color:#111;box-shadow:0 0 22px rgba(200,245,74,.5)}
.yz-step .t{display:inline-block;align-self:flex-start;font:700 11px/1 var(--sans);letter-spacing:.04em;text-transform:uppercase;border-radius:6px;padding:5px 7px;background:rgba(214,161,171,.16);color:#f0c3cc;margin-bottom:10px}
.yz-step.hi .t{background:var(--lime);color:#111}
.yz-step h3{font-size:22px;line-height:1.15;margin:0 0 6px}
.yz-step .d{font-size:12.5px;color:#c9a9b0;margin:0 0 12px}
.yz-step p{margin:0 0 14px;color:var(--mute);font-size:14.5px}
.yz-step ul{list-style:none;margin:0 0 18px;padding:0;display:grid;gap:8px;font-size:14px;color:#dcdce0}
.yz-step li{position:relative;padding-inline-start:22px}
.yz-step li svg{position:absolute;inset-inline-start:0;top:3px;color:#f0b9c4}
.yz-step.hi li svg{color:var(--lime)}
.yz-step .go{margin-top:auto}
.yz-step .go .box{width:100%;justify-content:center;border-radius:999px;min-height:44px;font-size:13.5px}
.yz-step .go small{display:block;color:var(--mute);font-size:12.5px;line-height:1.4}
.yz-note{margin-top:22px;color:var(--mute);font-size:14px;max-width:70ch}
.yz-flow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;margin:40px 0 0;padding:0;list-style:none;counter-reset:f}
.yz-flow li{border-top:1px solid var(--ink);padding-top:18px;counter-increment:f}
.yz-flow li::before{content:counter(f,decimal-leading-zero);font:500 13px/1 var(--sans);letter-spacing:.12em;color:var(--accent)}
.yz-flow h3{font-size:21px;margin:12px 0 8px}
.yz-flow p{margin:0;color:var(--mute);font-size:15px}
.yz-form{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(28px,4vw,64px);align-items:start}
.yz-form form{background:var(--card);border:1px solid rgba(240,186,198,.22);border-radius:24px;padding:clamp(20px,2.6vw,32px);display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;box-shadow:inset 0 1px 0 rgba(240,186,198,.16),0 0 60px rgba(122,40,58,.25)}
.yz-form label{display:grid;gap:7px;font:600 13px/1.2 var(--sans);color:#d9d9de}
.yz-form label.w{grid-column:1/-1}
.yz-form input,.yz-form select,.yz-form textarea{width:100%;font:15px/1.4 var(--sans);color:var(--ink);background:#0c0d0d;border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:12px 13px}
.yz-form textarea{min-height:92px;resize:vertical}
.yz-form input:focus,.yz-form select:focus,.yz-form textarea:focus{outline:0;border-color:#d6a1ab;box-shadow:0 0 0 3px rgba(214,161,171,.2)}
.yz-form fieldset{grid-column:1/-1;border:0;margin:0;padding:0;display:grid;gap:8px}
.yz-form legend{font:600 13px/1.2 var(--sans);color:#d9d9de;margin-bottom:8px;padding:0}
.yz-seg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.yz-seg label{display:block;cursor:pointer;position:relative}
.yz-seg input{position:absolute;opacity:0;pointer-events:none}
.yz-seg span{display:block;text-align:center;font:600 13.5px/1.2 var(--sans);padding:12px 8px;border-radius:12px;border:1px solid rgba(255,255,255,.14);background:#0c0d0d;transition:border-color .2s,background .2s}
.yz-seg input:checked+span{border-color:#d6a1ab;background:rgba(94,30,42,.55);color:#fff}
.yz-seg input:focus-visible+span{box-shadow:0 0 0 3px rgba(214,161,171,.3)}
.yz-form .send-row{grid-column:1/-1;display:flex;flex-wrap:wrap;align-items:center;gap:14px;margin-top:4px}
.yz-form button.box{border-radius:999px;cursor:pointer;font:600 15px/1 var(--sans);min-height:50px;padding:0 26px}
.yz-form .send-row small{color:var(--mute);font-size:12.5px;flex:1 1 200px}
.yz-err{grid-column:1/-1;color:#ffb3c1;font-size:13.5px;margin:0}
.yz-promise{list-style:none;margin:28px 0 0;padding:0;display:grid;gap:12px}
.yz-promise li{display:flex;gap:12px;align-items:flex-start;color:#dcdce0}
.yz-promise li svg{flex:none;color:var(--lime);margin-top:3px}
.yz-faq{margin-top:36px;display:grid;gap:10px;max-width:900px}
.yz-faq details{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:0 20px}
.yz-faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;align-items:center;font:600 16.5px/1.35 var(--sans);padding:18px 0}
.yz-faq summary::-webkit-details-marker{display:none}
.yz-faq summary::after{content:"+";font:400 24px/1 var(--sans);color:#f0b9c4;transition:transform .2s}
.yz-faq details[open] summary::after{transform:rotate(45deg)}
.yz-faq p{margin:0 0 18px;color:var(--mute);font-size:15px;max-width:72ch}
@media (max-width:1180px){.yz-steps{grid-template-columns:repeat(2,minmax(0,1fr))}.yz-step::after{display:none}}
@media (max-width:980px){.yz-hero .wrap,.yz-form{grid-template-columns:minmax(0,1fr)}.yz-3,.yz-why{grid-template-columns:minmax(0,1fr)}.yz-sek{grid-template-columns:repeat(2,minmax(0,1fr))}.yz-flow{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:600px){.yz-steps,.yz-sek,.yz-flow{grid-template-columns:minmax(0,1fr)}.yz-form form{grid-template-columns:minmax(0,1fr)}.yz-seg{grid-template-columns:minmax(0,1fr)}.yz-hero{padding-top:calc(64px + 36px)}}
</style>
"""

JS = """<script>
{
  const f = document.getElementById('yzform');
  if (f) f.addEventListener('submit', ev => {
    ev.preventDefault();
    const v = n => (f.elements[n] && f.elements[n].value || '').trim();
    const err = document.getElementById('yzerr');
    if (!v('ad') || !v('isletme')) { err.hidden = false; (v('ad') ? f.elements.isletme : f.elements.ad).focus(); return; }
    err.hidden = true;
    const satir = [
      'Merhaba Bilal, işletmem için ücretsiz yapay zekâ ön görüşmesi istiyorum.',
      '',
      'Ad soyad: ' + v('ad'),
      'İşletme: ' + v('isletme'),
      v('sektor') ? 'Sektör: ' + v('sektor') : '',
      v('sehir') ? 'Şehir: ' + v('sehir') : '',
      'Görüşme şekli: ' + v('sekil'),
      v('is') ? 'En çok zamanımızı alan iş: ' + v('is') : ''
    ].filter((s, i) => s || i === 1);
    window.open('""" + WA + """?text=' + encodeURIComponent(satir.join('\\n')), '_blank', 'noopener');
  });
}
</script>
"""


def li(x, s=16):
    return f'<li>{ICON(I_CHECK, s)}{e(x)}</li>'


def asamalar_html():
    out = []
    for key, n, h, tag, dur, p, items in ASAMALAR:
        hi = key == "ucretsiz"
        if hi:
            go = f'<div class="go"><a class="box solid" href="#basvuru">Ücretsiz görüşme iste ›</a></div>'
        else:
            go = '<div class="go"><small>Ücret, işletmenizin büyüklüğüne göre ön görüşmede netleşir.</small></div>'
        out.append(f'''
      <li class="yz-step{" hi" if hi else ""}" id="asama-{key}">
        <span class="n">{n}</span><span class="t">{e(tag)}</span>
        <h3>{e(h)}</h3><p class="d">{e(dur)}</p>
        <p>{e(p)}</p>
        <ul>{"".join(li(x) for x in items)}</ul>{go}
      </li>''')
    return "".join(out)


def main_html():
    sek = "".join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in SEKTORLER)
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in SSS)
    sek_opts = "".join(f"<option>{e(a)}</option>" for a, _ in SEKTORLER) + "<option>Diğer</option>"
    return f"""<main>
<section class="yz-hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">Yapay Zekâ Danışmanlığı</p>
      <h1>Tekrar eden işleri yapay zekâ yapsın, <em>siz işinize bakın.</em></h1>
      <p class="lead">İşletmenize yapay zekâyı kuruyor, ekibinize öğretiyoruz. 15 yıllık ajans deneyimiyle; mesajdan teklife, içerikten rapora kadar. İlk görüşme ücretsiz: işletmenize gelir, dinler, hemen uygulanabilecek 3 fikir bırakırız.</p>
      <div class="yz-acts"><a class="box solid" href="#basvuru">Ücretsiz görüşme iste ›</a><a class="box" href="#asamalar">Süreç nasıl işliyor</a></div>
      <div class="yz-badges"><span>{ICON(I_CHECK, 14)}İlk görüşme ücretsiz</span><span>{ICON(I_CHECK, 14)}Şanlıurfa ve İstanbul'da yerinde</span><span>{ICON(I_CHECK, 14)}Diğer şehirlerde online</span></div>
    </div>
    <div class="yz-hcard"><img src="{IMG}" alt="Toplantı masasında açık dizüstü bilgisayarlar ve raporlar" width="1200" height="670">
      <div><span class="yz-free">Ücretsiz</span><b>30–45 dakikalık ön görüşme</b><p>İşletmenizde, online ya da telefonla. Satış baskısı yok, 3 fikir sizde kalır.</p></div>
    </div>
  </div>
</section>

<section class="yz-sec" id="nedir">
  <div class="wrap">
    <p class="eyebrow">Yapay zekâ nedir?</p>
    <h2>Ne istediğinizi yazınca ya da söyleyince işi yapan bir yardımcı.<span class="sub">Yorulmaz, gece de çalışır. Ama ne yapacağını ona doğru anlatmak gerekir. Biz o kısmı kuruyoruz.</span></h2>
    <div class="yz-3">
      <div class="yz-card"><span class="yi">{ICON(I_PEN)}</span><h3>Yazar</h3><p>Kampanya metni, ilan, teklif, menü açıklaması, duyuru. Saniyeler içinde, sizin üslubunuzla.</p></div>
      <div class="yz-card"><span class="yi">{ICON(I_CHAT)}</span><h3>Cevaplar</h3><p>Müşteri mesajlarına, Google yorumlarına ve sık sorulan sorulara hazır, düzgün cevaplar.</p></div>
      <div class="yz-card"><span class="yi">{ICON(I_IMG)}</span><h3>Hazırlar</h3><p>Ürün görseli, sosyal medya paylaşımı, video metni, tablo özeti ve aylık rapor.</p></div>
    </div>
  </div>
</section>

<section class="yz-sec" id="neden">
  <div class="wrap">
    <p class="eyebrow">Neden şimdi?</p>
    <h2>Yapay zekâ işinizi elinizden almaz. Onu kullanan rakibiniz alır.</h2>
    <div class="yz-why">
      <div><b>1 dakika mı, 1 saat mi?</b><p>Müşteri akşam fiyat soruyor. Rakibiniz 1 dakikada dönüyor, siz sabah. Müşteri kimden alır?</p></div>
      <div><b>Saatler dakikalara iniyor</b><p>Bir çalışanın gününü alan yazı ve yazışma işleri, doğru kurulumla dakikalarda bitiyor.</p></div>
      <div><b>Mesele para değil</b><p>Bu araçların çoğu ücretsiz ya da aylık bir abonelik fiyatında. Eksik olan araç değil, kurulum ve alışkanlık.</p></div>
    </div>
  </div>
</section>

<section class="yz-sec" id="sektorler">
  <div class="wrap">
    <p class="eyebrow">Nerelerde işe yarar?</p>
    <h2>Her sektörde aynı araçlar, farklı işler.<span class="sub">Sektörünüz listede yoksa görüşmede birlikte bakarız.</span></h2>
    <div class="yz-sek">{sek}</div>
  </div>
</section>

<section class="yz-sec" id="asamalar">
  <div class="wrap">
    <p class="eyebrow">Süreç</p>
    <h2>Dört aşamada yapay zekâ.<span class="sub">Ücretsiz görüşmeyle başlarsınız. Sonraki her aşama ayrıdır; istediğiniz yerde durabilirsiniz.</span></h2>
    <ol class="yz-steps">{asamalar_html()}
    </ol>
    <p class="yz-note">Teşhisten sonra 30 gün içinde aylık desteğe ya da dönüşüm projesine geçerseniz, teşhis ücreti ilk faturadan düşülür. Yapay zekâ araçlarının abonelikleri işletmenizin adına açılır ve ayrıca ödenir.</p>
  </div>
</section>

<section class="yz-sec" id="gorusme">
  <div class="wrap">
    <p class="eyebrow">Ücretsiz görüşmede ne oluyor?</p>
    <h2>Bir kahve süresinde, işletmenize özel ilk adım.</h2>
    <ol class="yz-flow">
      <li><h3>Siz anlatırsınız</h3><p>Günün nasıl geçtiğini, hangi işlerin zaman aldığını anlatırsınız.</p></li>
      <li><h3>Biz not alırız</h3><p>Yapay zekâya devredilebilecek işleri birlikte işaretleriz.</p></li>
      <li><h3>3 fikir bırakırız</h3><p>Aynı gün uygulayabileceğiniz 3 somut kullanım fikri sizde kalır.</p></li>
      <li><h3>Karar sizin</h3><p>İsterseniz teşhis için yazılı teklif veririz. İstemezseniz orada biter.</p></li>
    </ol>
  </div>
</section>

<section class="yz-sec" id="basvuru">
  <div class="wrap yz-form">
    <div>
      <p class="eyebrow">Ücretsiz ön görüşme</p>
      <h2>İşletmeniz için hangi işler yapay zekâya devredilebilir?<span class="sub">Formu doldurun, WhatsApp'tan gönderin. Bir iş günü içinde dönüp görüşme saatini birlikte belirleyelim.</span></h2>
      <ul class="yz-promise">
        <li>{ICON(I_CHECK)}Ücretsiz, bir şey satın alma zorunluluğu yok</li>
        <li>{ICON(I_CHECK)}Şanlıurfa ve İstanbul'da işletmenize geliyoruz</li>
        <li>{ICON(I_CHECK)}Diğer şehirlerde online ya da telefonla</li>
        <li>{ICON(I_CLOCK)}30–45 dakika</li>
      </ul>
    </div>
    <form id="yzform" novalidate>
      <label>Ad soyad<input name="ad" autocomplete="name" required></label>
      <label>İşletme adı<input name="isletme" autocomplete="organization" required></label>
      <label>Sektör<select name="sektor"><option value="">Seçin</option>{sek_opts}</select></label>
      <label>Şehir<input name="sehir" autocomplete="address-level2" placeholder="Ör: Şanlıurfa"></label>
      <fieldset><legend>Görüşme şekli</legend>
        <div class="yz-seg">
          <label><input type="radio" name="sekil" value="İşletmeme gelin" checked><span>İşletmeme gelin</span></label>
          <label><input type="radio" name="sekil" value="Online"><span>Online</span></label>
          <label><input type="radio" name="sekil" value="Telefon"><span>Telefon</span></label>
        </div>
      </fieldset>
      <label class="w">En çok zamanınızı alan iş ne? <textarea name="is" placeholder="Ör: Akşamları gelen WhatsApp fiyat sorularına cevap yetiştiremiyoruz."></textarea></label>
      <p class="yz-err" id="yzerr" hidden>Ad soyad ve işletme adını yazın.</p>
      <div class="send-row"><button type="submit" class="box solid">WhatsApp'tan gönder ›</button><small>Bilgileriniz sitede saklanmaz; yalnızca WhatsApp mesajı olarak bize gelir.</small></div>
    </form>
  </div>
</section>

<section class="yz-sec" id="sss">
  <div class="wrap">
    <p class="eyebrow">Sık sorulanlar</p>
    <h2>Aklınızdaki sorular.</h2>
    <div class="yz-faq">{faq}</div>
  </div>
</section>

<section class="band" id="start">
  <div class="wrap cta">
    <div>
      <p class="eyebrow">İlk adım</p>
      <h2>30 dakikada, işletmenize özel yapay zekâ fikirleri.</h2>
      <p class="lead" style="margin-top:22px">İlk görüşme ücretsiz. Teşhis ve sonraki aşamalar için görüşmenin sonunda yazılı teklif.</p>
    </div>
    <div class="ctas" style="margin-top:0">
      <a class="box solid" href="#basvuru">Ücretsiz görüşme iste ↗</a>
      <a class="box" href="{WA_MSG}">WhatsApp ↗</a>
    </div>
  </div>
</section>
</main>"""


def jsonld():
    import json
    faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SSS]}
    svc = {"@type": "Service", "name": "Yapay Zekâ Danışmanlığı", "serviceType": "Yapay zekâ danışmanlığı ve kurulumu",
           "provider": {"@id": BASE + "/#bilal"}, "areaServed": [{"@type": "City", "name": "Şanlıurfa"}, {"@type": "City", "name": "İstanbul"}, {"@type": "Country", "name": "Türkiye"}],
           "url": URL, "inLanguage": "tr",
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Danışmanlık aşamaları", "itemListElement": [
               {"@type": "Offer", "name": a[2], "price": "0", "priceCurrency": "TRY"} if a[0] == "ucretsiz" else {"@type": "Offer", "name": a[2]} for a in ASAMALAR]}}
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [svc, faq]}, ensure_ascii=False) + "</script>\n"


def page():
    src = (ROOT / "tr/index.html").read_text(encoding="utf-8")
    he = src.index("</head>"); head = src[:he]
    title = "Yapay Zekâ Danışmanlığı · Bilal Rahat"
    desc = "İşletmenize yapay zekâ kuruyor, ekibinize öğretiyoruz. İlk görüşme ücretsiz: Şanlıurfa ve İstanbul'da yerinde, diğer şehirlerde online."
    head = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", head)
    for prop in ('name="description"', 'property="og:description"'):
        head = re.sub(rf'(<meta {prop} content=")[^"]*', lambda m: m.group(1) + e(desc), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e(title), head)
    head = head.replace(BASE + "/assets/og.jpg", BASE + IMG)
    head = head.replace(f'content="{BASE}/tr/"', f'content="{URL}"')
    head = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', "", head)
    head = head.replace(f'<link rel="canonical" href="{BASE}/tr/">', f'<link rel="canonical" href="{URL}">')
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n', lambda m: jsonld(), head, flags=re.S)
    body = src[he:]
    a = body.index("<main>"); b = body.index("</main>") + len("</main>")
    body = body[:a] + main_html() + body[b:]
    body = body.replace('<a class="si on" href="/tr/" aria-current="page">', '<a class="si" href="/tr/">')
    body = re.sub(r'<!--yz:ana-->.*?<!--/yz:ana-->\n?', "", body, flags=re.S)
    body = body.replace('<a class="btn pink" href="#start">Projenizi anlatın', '<a class="btn pink" href="#basvuru">Ücretsiz görüşme')
    body = body.replace('placeholder="Projeni bir cümleyle anlat…"', 'placeholder="İşletmeni bir cümleyle anlat, ücretsiz görüşme iste…"')
    return head + body.replace("</body>", CSS + JS + "</body>", 1)


# --------------------------------------------------------------------------- ana sayfa alanı
HOME_A, HOME_B = "<!--yz:ana-->", "<!--/yz:ana-->"
HOME_CSS = """<style>
.yzh{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:28px;align-items:center;padding:clamp(22px,3vw,40px);border-radius:28px;border:1px solid rgba(240,186,198,.24);background:radial-gradient(70% 120% at 100% 100%,rgba(94,30,42,.65),transparent 62%),radial-gradient(60% 110% at 0% 0%,rgba(77,24,34,.45),transparent 60%),var(--card);box-shadow:inset 0 1px 0 rgba(240,186,198,.18),0 0 60px rgba(122,40,58,.22)}
.yzh .tag{font:700 12px/1 var(--sans);color:var(--lime);margin:0 0 14px}
.yzh h2{font-size:clamp(26px,2.8vw,42px);line-height:1.08;letter-spacing:-.02em;margin:0}
.yzh>div>p{color:#c3c5cb;margin:14px 0 0;max-width:52ch}
.yzh ol{list-style:none;margin:22px 0 24px;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.yzh li a{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:14px;background:rgba(0,0,0,.28);border:1px solid rgba(255,255,255,.08);text-decoration:none;color:#ececef;font:600 14px/1.25 var(--sans);transition:border-color .2s,background .2s}
.yzh li a:hover{border-color:rgba(240,186,198,.5);background:rgba(94,30,42,.35)}
.yzh li b{display:grid;place-items:center;flex:none;width:26px;height:26px;border-radius:50%;background:var(--metal);font:700 12.5px/1 var(--sans);color:#fff}
.yzh li i{font-style:normal;margin-inline-start:auto;font:700 10.5px/1 var(--sans);border-radius:6px;padding:4px 6px;background:rgba(214,161,171,.16);color:#f0c3cc;white-space:nowrap}
.yzh li.f a{border-color:rgba(200,245,74,.45)}
.yzh li.f b{background:var(--lime);color:#111}.yzh li.f i{background:var(--lime);color:#111}
.yzh .acts{display:flex;flex-wrap:wrap;gap:10px}
.yzh .acts .btn{min-height:42px;padding:0 18px;border-radius:999px;font-size:14px}
.yzh figure{margin:0;position:relative}
.yzh figure img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:18px}
.yzh figcaption{position:absolute;inset-inline-start:12px;bottom:12px;display:flex;align-items:center;gap:8px;padding:9px 12px;border-radius:12px;background:rgba(9,10,10,.78);backdrop-filter:blur(8px);font:600 13px/1.2 var(--sans)}
.yzh figcaption em{font-style:normal;font:700 10.5px/1 var(--sans);background:var(--lime);color:#111;border-radius:6px;padding:4px 6px}
@media (max-width:980px){.yzh{grid-template-columns:minmax(0,1fr)}.yzh figure{order:-1}}
@media (max-width:520px){.yzh ol{grid-template-columns:minmax(0,1fr)}}
</style>"""


def home_block():
    steps = "".join(
        f'<li{" class=f" if a[0] == "ucretsiz" else ""}><a href="/tr/yapay-zeka/#asama-{a[0]}"><b>{a[1]}</b>{e(a[2])}<i>{e(a[3].split(" · ")[0])}</i></a></li>'
        for a in ASAMALAR)
    return (HOME_A + f"""
<section class="osec" id="yapay-zeka">
  <article class="yzh">
    <div>
      <p class="tag">Yeni · Yapay Zekâ Danışmanlığı</p>
      <h2>İşletmenize yapay zekâ kuruyoruz. İlk görüşme ücretsiz.</h2>
      <p>Mesajlar, teklifler, içerik ve raporlar: tekrar eden işleri yapay zekâya devredin. İşletmenize gelir, dinler, hemen uygulanabilecek 3 fikir bırakırız.</p>
      <ol>{steps}</ol>
      <div class="acts"><a class="btn pink" href="/tr/yapay-zeka/#basvuru">Ücretsiz görüşme iste <span aria-hidden="true">›</span></a><a class="btn soft" href="/tr/yapay-zeka/">Nasıl çalışıyor</a></div>
    </div>
    <figure><img src="{IMG}" alt="" loading="lazy" width="1200" height="670"><figcaption><em>Ücretsiz</em>30–45 dk ön görüşme</figcaption></figure>
  </article>
</section>
""" + HOME_CSS + HOME_B + "\n")


def home_patch():
    f = ROOT / "tr/index.html"; t = f.read_text(encoding="utf-8")
    t = re.sub(re.escape(HOME_A) + r".*?" + re.escape(HOME_B) + r"\n?", "", t, flags=re.S)
    i = t.index("</section>", t.index('<section class="ohero">')) + len("</section>\n")
    t = t[:i] + "\n" + home_block() + t[i:]
    opt = "<option>Yapay zekâ danışmanlığı</option>"
    if opt not in t:
        t = t.replace("<option>Claude Eğitimi</option></select>", "<option>Claude Eğitimi</option>" + opt + "</select>", 1)
    sug = '<button type="button" data-fill="İşletmeme yapay zekâ kur" data-svc="Yapay zekâ danışmanlığı">'
    if sug not in t:
        t = t.replace('<div class="sugg">', '<div class="sugg">' + sug + 'İşletmeme yapay zekâ kur <span aria-hidden="true">↖</span></button>', 1)
    f.write_text(t, encoding="utf-8")


def sitemap_patch():
    f = ROOT / "sitemap.xml"; t = f.read_text(encoding="utf-8")
    if URL in t:
        return
    import datetime
    row = f"  <url>\n    <loc>{URL}</loc>\n    <lastmod>{datetime.date.today().isoformat()}</lastmod>\n    <priority>0.9</priority>\n  </url>\n"
    f.write_text(t.replace("</urlset>", row + "</urlset>"), encoding="utf-8")


def build():
    out = ROOT / "tr/yapay-zeka/index.html"; out.parent.mkdir(exist_ok=True)
    out.write_text(page(), encoding="utf-8")
    home_patch()
    sitemap_patch()
    print("yapay-zeka sayfası + ana sayfa alanı + sitemap")


if __name__ == "__main__":
    build()
