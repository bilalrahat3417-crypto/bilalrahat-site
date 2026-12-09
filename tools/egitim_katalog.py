"""Eğitim kataloğu: tr/claude/index.html içindeki #paketler bölümünü bu veriden üretir.
Yeni eğitim eklemek için KATALOG'a satır ekle ve `python3 tools/egitim_katalog.py` çalıştır."""
import html, re, pathlib

# (id, kategori adı, kısa açıklama, seviyeler[(seviye, kimin için, [maddeler])], uzmanlık[(id, başlık, açıklama)])
KATALOG = [
    ("claude", "Claude temelleri", "Yapay zekâyı işine katmanın temeli",
     [("Başlangıç", "Hiç kullanmamış olanlar", ["Claude'u tanıma ve hesap kurulumu", "İyi brief yazma: hedef, kitle, ton", "Metin, e-posta ve sosyal medya içeriği"]),
      ("Orta", "İçeriğini kendi üretmek isteyenler", ["Projeler ve dosyalarla çalışma", "Hazır skill'lerle tutarlı üretim", "Görsel, sayfa ve doküman çıktıları"]),
      ("İleri", "Profesyoneller ve ekipler", ["Claude Code ile bilgisayarda iş yaptırma", "Kendi skill'ini yazma", "Bağlantılar ve otomasyonlar"])],
     [("cl-skill", "Skill yazma", "Kendi işine özel, tekrar kullanılabilir Claude yetenekleri"),
      ("cl-code", "Claude Code", "Dosya, klasör ve komutlarla bilgisayarında iş yaptırma"),
      ("cl-oto", "Otomasyon ve bağlantılar", "Uygulamalarını Claude'a bağla, işleri zincirle")]),

    ("grafik", "Grafik tasarım", "Claude ve yapay zekâ destekli tasarım",
     [("Başlangıç", "Tasarıma yeni başlayanlar", ["Renk, yazı ve kompozisyon temelleri", "Claude ile sosyal medya postu", "Hazır şablonla hızlı üretim"]),
      ("Orta", "Düzenli içerik üretenler", ["Kampanya ve reklam görseli setleri", "Afiş, menü ve broşür", "Marka renk ve yazı düzeni"]),
      ("İleri", "Profesyonel grafikerler", ["Logo ve kurumsal kimlik", "Ambalaj ve baskıya hazırlık", "Marka sistemi ve şablon kütüphanesi"])],
     [("gr-ps", "Photoshop", "Fotoğraf düzenleme, kompozit ve rötuş; yapay zekâ araçlarıyla"),
      ("gr-ai", "Illustrator", "Vektör çizim, ikon ve logo; Claude ile hızlandırılmış"),
      ("gr-tipo", "Özel yazı ve tipografi", "Başlık tasarımı, kinetik yazı, yazıyla vurgu"),
      ("gr-logo", "Logo ve kurumsal kimlik", "Logo, kartvizit, antetli; marka kılavuzu"),
      ("gr-baski", "Baskı ve ambalaj", "Afiş, broşür, ambalaj; baskıya hazır dosya"),
      ("gr-qr", "QR menü tasarımı", "Kafe ve restoran için QR menü; Claude ile")]),

    ("kurgu", "Kurgu ve montaj", "Videonu baştan sona kendin bitir",
     [("Başlangıç", "Montaja yeni başlayanlar", ["Kesme, birleştirme, müzik", "Telefon ve bilgisayarda temel kurgu", "Instagram için dışa aktarma"]),
      ("Orta", "Düzenli video üretenler", ["Profesyonel kurgu akışı", "Ses dengesi ve seslendirme", "Altyazı, geçiş, hız efektleri"]),
      ("İleri", "Prodüksiyon seviyesi", ["Renk düzenleme (colorist)", "Özel efekt ve motion graphics", "Reklam filmi kurgusu"])],
     [("kr-dav", "DaVinci Resolve", "Kurgu, ses ve dışa aktarma; uçtan uca"),
      ("kr-pr", "Adobe Premiere Pro", "Profesyonel kurgu akışı ve kısayollar"),
      ("kr-mobil", "Mobil montaj", "CapCut ile telefonda hızlı ve temiz kurgu"),
      ("kr-col", "Colorist: renk düzenleme", "Node ağacı, LUT, kamera bazlı renk (DJI, Sony, GoPro)"),
      ("kr-vfx", "Özel efekt (VFX)", "After Effects ve Fusion ile efekt, kompozit, takip"),
      ("kr-mg", "Motion graphics ve kinetik yazı", "Hareketli yazı, logo animasyonu, geçiş paketleri"),
      ("kr-ses", "Ses ve seslendirme", "Ses temizleme, müzik, yapay zekâ seslendirme"),
      ("kr-altyazi", "Altyazı ve çeviri", "Otomatik altyazı, çok dilli video"),
      ("kr-youtube", "YouTube video kurgusu", "Uzun video, bölümler ve kapak düzeni")]),

    ("produksiyon", "Fotoğraf, kamera ve prodüksiyon", "Fotoğraf, kamera, ışık ve video çekimi; Claude ile planlı prodüksiyon",
     [("Başlangıç", "Telefonla çekim yapanlar", ["Fotoğraf ve pozlama temelleri", "Telefonla profesyonel çekim", "Işık ve ses temelleri"]),
      ("Orta", "Kamera ile çalışanlar", ["Profesyonel kamera ve lens kullanımı", "Stüdyo ışığı kurulumu", "Senaryo ve çekim planı"]),
      ("İleri", "Reklam ve kurumsal film", ["Reklam filmi prodüksiyonu", "Drone ve FPV tek plan çekim", "Ekip ve set yönetimi"])],
     [("pr-tel", "Telefonla profesyonel çekim", "Reels ve ürün videosu için telefon tekniği"),
      ("pr-isik", "Işık kullanımı", "Doğal ışıktan stüdyoya; portre, ürün ve video ışığı"),
      ("pr-drone", "Drone ve FPV çekim", "Mekân tanıtımı ve tek plan FPV film"),
      ("pr-urun", "Ürün fotoğrafçılığı", "Katalog ve e-ticaret için ürün çekimi"),
      ("pr-senaryo", "Senaryo ve çekim planı", "Claude ile senaryo, storyboard ve çekim listesi"),
      ("pr-sunucu", "Sunucu ve röportaj çekimi", "Kameraya konuşma, teleprompter, ses")]),

    ("uc", "3D ve animasyon", "Blender ve yapay zekâ ile 3D üretim",
     [("Başlangıç", "3D'ye yeni başlayanlar", ["Arayüz ve temel modelleme", "Malzeme ve ışık", "İlk render"]),
      ("Orta", "Ürün ve tanıtım görseli yapanlar", ["Claude ile Blender (Python ile otomasyon)", "Ürün sahnesi ve stüdyo ışığı", "Kamera hareketli kısa animasyon"]),
      ("İleri", "Animasyon ve CGI", ["Karakter ve rig temelleri", "CGI reklam filmi", "Çizgi film yapım akışı"])],
     [("3d-model", "3D modelleme", "Sıfırdan model, düzgün topoloji"),
      ("3d-bl", "Claude ile Blender", "Sahneleri Claude'a kurdur, Python ile hızlan"),
      ("3d-urun", "3D ürün görseli (CGI)", "Stüdyo kalitesinde ürün render'ı"),
      ("3d-logo", "Logo animasyonu", "Markan için 3D logo açılışı"),
      ("3d-cizgi", "Çizgi film yapımı", "Karakter, sahne, seslendirme ve kurgu"),
      ("3d-mimari", "Mimari görselleştirme", "Bina, iç mekân ve emlak tanıtım görseli")]),

    ("aigorsel", "Yapay zekâ ile görsel, video ve avatar", "Çekim yapmadan profesyonel içerik",
     [("Başlangıç", "Yapay zekâyı merak edenler", ["Doğru prompt yazma", "Referans görselle üretim", "Görselden kısa video"]),
      ("Orta", "İçerik üreticileri", ["Tutarlı karakter ve maskot", "Ürün ve kampanya görselleri", "Yapay zekâ seslendirme"]),
      ("İleri", "Reklam ve prodüksiyon", ["Avatar ve dijital ikiz", "Ses klonlama", "Yapay zekâ reklam filmi"])],
     [("ai-avatar", "Avatar eğitimi", "Konuşan avatar ve dijital ikiz ile video"),
      ("ai-karakter", "Karakter ve maskot", "Markana tutarlı bir karakter yarat"),
      ("ai-urun", "Ürün görseli ve reklam", "Stüdyo çekimi olmadan ürün fotoğrafı"),
      ("ai-video", "Yapay zekâ ile video", "Görselden videoya, sahne sahne reklam"),
      ("ai-ses", "Ses klonlama ve seslendirme", "Kendi sesinle ya da hazır seslerle anlatım"),
      ("ai-muzik", "Yapay zekâ ile müzik", "Reklam ve Reels için telifsiz müzik üretimi")]),

    ("web", "Web ve uygulama", "Claude ile site ve uygulama kur, yayına al",
     [("Başlangıç", "İlk sitesini kuracaklar", ["Tek sayfalık tanıtım sitesi", "QR menü sayfası", "Alan adı ve yayına alma"]),
      ("Orta", "İşletme sahipleri", ["Kurumsal site ve landing page", "Form, WhatsApp ve harita bağlantıları", "Temel SEO"]),
      ("İleri", "Uygulama yapmak isteyenler", ["E-ticaret sitesi", "Web uygulaması ve panel", "Claude Code ile geliştirme"])],
     [("wb-site", "Web tasarımı", "Kurumsal site; Claude ile tasarla, yayına al"),
      ("wb-landing", "Landing page", "Reklam için dönüşüm odaklı tek sayfa"),
      ("wb-qr", "QR menü", "Kafe ve restoran için QR menü sitesi"),
      ("wb-eticaret", "E-ticaret sitesi", "Ürün, sepet ve ödeme kurgusu"),
      ("wb-seo", "SEO ve Google İşletme", "Google'da bulunmak, harita kaydı"),
      ("wb-muhasebe", "Muhasebe uygulaması", "Gelir-gider, fatura ve rapor uygulamanı kendin kur")]),

    ("pazarlama", "Dijital pazarlama", "Sosyal medya, reklam ve metin",
     [("Başlangıç", "Kendi sayfasını yönetenler", ["Sosyal medya hesap düzeni", "İçerik takvimi", "Paylaşım metni ve hashtag"]),
      ("Orta", "Düzenli reklam verenler", ["Meta reklam yönetimi", "Metin yazarlığı", "Reels içerik stratejisi"]),
      ("İleri", "Performans pazarlama", ["Kampanya ve hedef kitle stratejisi", "Yorum ve DM otomasyonları", "Raporlama ve analiz"])],
     [("pz-sosyal", "Sosyal medya yönetimi", "Plan, üretim, paylaşım ve topluluk"),
      ("pz-meta", "Meta reklam yönetimi", "Instagram ve Facebook reklamları"),
      ("pz-google", "Google reklamları", "Arama ve YouTube reklamları"),
      ("pz-metin", "Metin yazarlığı", "Reklam, sosyal medya ve web metinleri"),
      ("pz-reels", "Reels içeriği oluşturma", "Fikir, senaryo, çekim planı ve kurgu"),
      ("pz-oto", "Instagram otomasyonu", "Yorum yazana otomatik DM, sık sorulanlar")]),

    ("ofis", "İş ve ofis verimliliği", "Şirket ekipleri için Claude",
     [("Başlangıç", "Ofis çalışanları", ["E-posta ve yazışma", "Toplantı notu ve özet", "Belge düzenleme"]),
      ("Orta", "Satış ve yönetim ekipleri", ["Teklif ve sunum hazırlama", "Tablo, Excel ve rapor", "Müşteri takibi"]),
      ("İleri", "Süreç yöneticileri", ["Muhasebe ve ön muhasebe akışı", "Ekip için Claude iş akışları", "Departman otomasyonları"])],
     [("of-teklif", "Teklif ve sunum", "Müşteriye hazır teklif ve sunum"),
      ("of-excel", "Excel ve raporlama", "Tablo, formül ve otomatik rapor"),
      ("of-muhasebe", "Muhasebe ve ön muhasebe", "Gelir-gider takibi ve raporlar"),
      ("of-ekip", "Ekip iş akışları", "Departmanına özel Claude düzeni"),
      ("of-sunum", "Sunum tasarımı", "Etkileyici sunum ve kurumsal doküman"),
      ("of-yazisma", "E-posta ve müşteri yazışmaları", "Hızlı, net ve kurumsal dil")]),
]

e = lambda s: html.escape(s, quote=True)

def add_btn(id_, name):
    return f'<button type="button" class="pk-add" data-id="{e(id_)}" data-name="{e(name)}">Sepete ekle <span aria-hidden="true">+</span></button>'

def build():
    tabs, panels = [], []
    for i, (cid, cname, cdesc, levels, mods) in enumerate(KATALOG):
        on = i == 0
        tabs.append(f'<button type="button" role="tab" class="pk-tab" data-cat="{cid}" aria-selected="{"true" if on else "false"}">{e(cname)}</button>')
        lv = []
        for j, (lname, who, items) in enumerate(levels):
            lis = "".join(f"<li>{e(x)}</li>" for x in items)
            lv.append(f'<article class="pack pk{" hi" if j == 1 else ""}"><span class="pk-step">{j + 1}/3</span><h3>{e(lname)}</h3><p class="price">{e(who)}</p><ul>{lis}</ul>{add_btn(cid + "-l" + str(j + 1), cname + " · " + lname)}</article>')
        md = []
        for mid, mt, mdsc in mods:
            md.append(f'<article class="pk-mod"><h4>{e(mt)}</h4><p>{e(mdsc)}</p>{add_btn(mid, mt + " eğitimi")}</article>')
        panels.append(f'''    <div class="pk-panel" data-cat="{cid}" role="tabpanel"{"" if on else " hidden"}>
      <p class="pk-cdesc">{e(cdesc)}</p>
      <h3 class="pk-h">Seviyeler <span>Başlangıçtan ileriye</span></h3>
      <div class="packs">{"".join(lv)}</div>
      <h3 class="pk-h">Uzmanlık eğitimleri <span>Konuya göre, ayrı ayrı</span></h3>
      <div class="pk-mods">{"".join(md)}</div>
    </div>''')
    return f'''<section class="band" id="paketler">
  <div class="wrap">
    <p class="eyebrow">Eğitim paketleri</p>
    <h2>Alanını seç, seviyeni belirle.<span class="sub">Hepsi Claude ve yapay zekâ ile. Sepete ekle, WhatsApp'tan tek mesajla talep et.</span></h2>
    <div class="pk-tabs" role="tablist">{"".join(tabs)}</div>
{chr(10).join(panels)}
    <h3 class="pk-h">Eğitim şekli <span>Fiyat şekle göre değişir</span></h3>
    <div class="pk-tiers">
      <article><b class="pk-lvl">₺ · En uygun</b><h4>Video eğitim</h4><p>Kayıtlı dersler, kendi hızında. Hazır skill dosyaları dahil.</p></article>
      <article><b class="pk-lvl">₺₺</b><h4>Online birebir</h4><p>Canlı görüntülü seans, kendi işin üzerinde. Sorularına anında cevap.</p></article>
      <article><b class="pk-lvl">₺₺₺</b><h4>Yüz yüze birebir</h4><p>İstanbul veya Şanlıurfa'da, bilgisayarının başında.</p></article>
      <article><b class="pk-lvl">Teklifle</b><h4>Kurumsal</h4><p>Ekibine özel program, yarım ya da tam gün, sonrasında destek.</p></article>
    </div>
    <p class="note">Kesin fiyat konuya, şekle ve kapsama göre belirlenir. Sepetini WhatsApp'tan gönder, bir iş günü içinde teklif al. Aradığın konu listede yoksa sepete not olarak yaz.</p>
  </div>
</section>
'''

CSS = '''.pk-tabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:40px}
.pk-tab{border:1px solid var(--line);background:transparent;color:var(--mute);border-radius:999px;padding:10px 16px;font:600 14px/1 var(--sans);cursor:pointer}
.pk-tab[aria-selected=true]{background:var(--accent);border-color:var(--accent);color:#111}
.pk-tab:hover{color:var(--ink)}
.pk-cdesc{margin:26px 0 0;color:var(--mute);font-size:16px}
.pk-step{font:600 12px/1 var(--sans);letter-spacing:.16em;color:var(--accent)}
.pk-mods{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:22px}
.pk-mod{background:var(--bg);padding:24px 24px 22px;display:flex;flex-direction:column;gap:8px}
.pk-mod h4{margin:0;font:600 19px/1.25 var(--serif)}
.pk-mod p{margin:0 0 6px;font-size:14px;color:var(--mute);flex:1}
@media (max-width:900px){.pk-mods{grid-template-columns:1fr}.pk-tabs{flex-wrap:nowrap;overflow-x:auto;padding-bottom:6px}.pk-tab{white-space:nowrap}}
'''

JS = '''
  document.querySelectorAll('.pk-tab').forEach(t=>t.addEventListener('click',()=>{
    document.querySelectorAll('.pk-tab').forEach(x=>x.setAttribute('aria-selected',x===t));
    document.querySelectorAll('.pk-panel').forEach(p=>p.hidden=p.dataset.cat!==t.dataset.cat);
  }));
'''

if __name__ == "__main__":
    p = pathlib.Path(__file__).resolve().parent.parent / "tr/claude/index.html"
    s = p.read_text(encoding="utf-8")
    a = s.index('<section class="band" id="paketler">'); b = s.index('<section class="band" id="kurumsal">')
    s = s[:a] + build() + s[b:]
    if ".pk-tabs{" not in s:
        s = s.replace("@media (max-width:900px){#paketler .packs", CSS + "@media (max-width:900px){#paketler .packs", 1)
    if "pk-tab').forEach" not in s:
        s = s.replace("  render();\n}\n</script>", JS + "  render();\n}\n</script>", 1)
    p.write_text(s, encoding="utf-8")
    n_l = sum(len(c[3]) for c in KATALOG); n_m = sum(len(c[4]) for c in KATALOG)
    print(f"{len(KATALOG)} kategori, {n_l} seviye, {n_m} uzmanlık eğitimi")
