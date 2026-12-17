"""Yapay Zekâ Danışmanlığı sayfası, üç dilde (Aralık 2026):
  /tr/yapay-zeka/        Türkçe
  /ai-consulting/        İngilizce
  /ar/ai-consulting/     Arapça (RTL)
Bölümler: giriş, yapay zekâ nedir, ne kuruyoruz (3 kol), neden şimdi, hizmetler (4 kart + tüm hizmetler + kurumsal),
sektörler (sahne cümleleriyle), eğitim programları, kaçırdığınız mesajın maliyeti hesaplayıcısı, 4 aşama,
ücretsiz görüşme akışı, güven, başvuru formu (WhatsApp'a gider), SSS, kapanış.
Fiyat yazılmaz. İlk görüşme ücretsiz ve 30 dakika.
Ayrıca: TR ana sayfadaki danışmanlık alanı, EN/AR sol menüye "AI Consulting" bağlantısı, sitemap.
Her sayfaya tools/site_ekler.py ekleri yalnızca bu dosyalar için uygulanır (sitenin geri kalanına dokunmaz).
Tekrar çalıştırılabilir.
Kullanım: python3 tools/yapay_zeka_sayfa.py"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import site_ekler  # noqa: E402

BASE = "https://bilalrahat.com.tr"
WA = "https://wa.me/905306264363"
IMG = "/assets/yz/danismanlik.jpg"
PATHS = {"tr": "/tr/yapay-zeka/", "en": "/ai-consulting/", "ar": "/ar/ai-consulting/"}
SHELL = {"tr": "tr/index.html", "en": "index.html", "ar": "ar/index.html"}
e = lambda s: html.escape(s, quote=True)

# Vaka çalışması: müşteri adı ve izni gelince doldurulur, ör.
# VAKA = {"tr": ("Minik Dehalar Kreşi", "Veli duyuruları ...", "Haftada 4 saat"), ...}
VAKA = None

ICON = lambda d, s=18: f'<svg class="ic" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I_BOT = '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9.5 16.5h5"/><circle cx="12" cy="3.5" r="1"/>'
I_CHAT = '<path d="M4 20l1.3-4A8 8 0 1 1 8 19z"/>'
I_PEN = '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13.5 6.5 4 4"/>'
I_IMG = '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>'
I_CLOCK = '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
I_CHECK = '<path d="m5 12 5 5L20 7"/>'
I_ARROW = '<path d="M5 12h14M13 6l6 6-6 6"/>'
I_PHONE = '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>'
I_GLOBE = '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'
I_DOC = '<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>'
I_CHART = '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'
I_SEARCH = '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>'
I_CAP = '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>'
I_SHIELD = '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>'
I_FLOW = '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.5 6H15a3 3 0 0 1 0 6H9a3 3 0 0 0 0 6h6.5"/>'
I_BOOK = '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M8 7h7"/>'
I_USERS = '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M21.5 20a6.5 6.5 0 0 0-4-6"/>'
I_SCHOOL = '<path d="M3 21h18M5 21V10l7-5 7 5v11M10 21v-5h4v5"/>'
I_STAR = '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>'

# --------------------------------------------------------------------------- içerik (TR / EN / AR)
T = {}

T["tr"] = dict(
    title="Yapay Zekâ Danışmanlığı · Bilal Rahat",
    desc="İşletmenize yapay zekâ kuruyor, ekibinize öğretiyoruz: WhatsApp asistanı, yorum cevaplama, içerik otomasyonu, eğitim ve kurumsal kurulum. İlk görüşme ücretsiz.",
    img_alt="Toplantı masasında açık dizüstü bilgisayarlar ve raporlar",
    nav_btn="Ücretsiz görüşme", floating="İşletmeni bir cümleyle anlat, ücretsiz görüşme iste…",
    menu_group="Danışmanlık", menu_item="Yapay Zekâ Danışmanlığı", menu_new="Yeni",
    hero_eyebrow="Yapay Zekâ Danışmanlığı",
    hero_h1="Tekrar eden işleri yapay zekâ yapsın, <em>siz işinize bakın.</em>",
    hero_lead="İşletmenize yapay zekâyı kuruyor, ekibinize öğretiyoruz. 15 yıllık ajans deneyimiyle; mesajdan teklife, içerikten rapora kadar. İlk görüşme ücretsiz: işletmenize gelir, dinler, hemen uygulanabilecek 3 fikir bırakırız.",
    hero_btn1="Ücretsiz görüşme iste ›", hero_btn2="Ne kuruyoruz",
    hero_badges=["İlk görüşme ücretsiz", "Şanlıurfa ve İstanbul'da yerinde", "Diğer şehirlerde online"],
    free="Ücretsiz", hero_card_t="30 dakikalık ön görüşme", hero_card_p="İşletmenizde, online ya da telefonla. Satış baskısı yok, 3 fikir sizde kalır.",
    nedir_eyebrow="Yapay zekâ nedir?",
    nedir_h2="Ne istediğinizi yazınca ya da söyleyince işi yapan bir yardımcı.",
    nedir_sub="Yorulmaz, gece de çalışır. Ama ne yapacağını ona doğru anlatmak gerekir. Biz o kısmı kuruyoruz.",
    nedir=[("Yazar", "Kampanya metni, ilan, teklif, menü açıklaması, duyuru. Saniyeler içinde, sizin üslubunuzla."),
           ("Cevaplar", "Müşteri mesajlarına, Google yorumlarına ve sık sorulan sorulara hazır, düzgün cevaplar."),
           ("Hazırlar", "Ürün görseli, sosyal medya paylaşımı, video metni, tablo özeti ve aylık rapor.")],
    kol_eyebrow="Ne kuruyoruz?",
    kol_h2="Üç hizmet kolu, tek amaç: ekibinize zaman kazandırmak.",
    kol_sub="Kendinize en yakın olanı seçin. Hangisiyle başlarsanız başlayın, süreç aynı ücretsiz görüşmeyle açılır.",
    kol=[("kobi", "kol-kobi.jpg", "1–50 kişilik işletmeler", "KOBİ kurulum",
          "WhatsApp'tan gelen soruya gece de cevap veren, yorumlarınıza sizin üslubunuzla dönen sistemleri işletmenize kuruyoruz.", "Hizmetleri gör", "#hizmetler"),
         ("egitim", "kol-egitim.jpg", "Ekipler, yöneticiler, okul kadroları", "Eğitim",
          "Ekibinize yapay zekâyı kendi işleri üzerinde öğretiyoruz; yarım günlük atölyeden 3 günlük programa kadar.", "Programları gör", "#egitim"),
         ("kurumsal", "kol-kurumsal.jpg", "50+ kişilik şirket, belediye, holding", "Kurumsal kurulum",
          "Claude ve ChatGPT'yi şirketinize kurallarıyla birlikte kuruyor, şirket bilgisini bilen asistanlar hazırlıyoruz.", "Kurumsal hizmetleri gör", "#kurumsal")],
    neden_eyebrow="Neden şimdi?",
    neden_h2="Yapay zekâ işinizi elinizden almaz. Onu kullanan rakibiniz alır.",
    neden=[("1 dakika mı, 1 saat mi?", "Müşteri akşam fiyat soruyor. Rakibiniz 1 dakikada dönüyor, siz sabah. Müşteri kimden alır?"),
           ("Saatler dakikalara iniyor", "Bir çalışanın gününü alan yazı ve yazışma işleri, doğru kurulumla dakikalarda bitiyor."),
           ("Mesele para değil", "Bu araçların çoğu ücretsiz ya da aylık bir abonelik fiyatında. Eksik olan araç değil, kurulum ve alışkanlık.")],
    hz_eyebrow="Hizmetler",
    hz_h2="Tek bir işi çözen, hazır kurulumlar.",
    hz_sub="En çok istenen dört kurulum aşağıda. Her biri işletmenizin bilgisi ve üslubuyla kurulur; siz onaylamadan müşteriye bir şey gitmez.",
    hz_who="En çok",
    hz=[("hz-whatsapp.jpg", I_CHAT, "WhatsApp yapay zekâ asistanı", "Mesajlara 7/24 cevap verir, fiyat ve randevu sorularını karşılar, satın almaya hazır müşteriyi size aktarır.", ["Restoran", "Klinik", "Galeri", "Emlak"]),
        ("hz-yorum.jpg", I_STAR, "Google yorumlarına cevap sistemi", "Her yoruma işletmenizin üslubuyla cevap taslağı hazırlar. Siz okuyup onaylarsınız; kötü yoruma da ölçülü bir dille dönülür.", ["Restoran", "Kafe", "Otel", "Klinik"]),
        ("hz-icerik.jpg", I_PEN, "İçerik ve sosyal medya otomasyonu", "Menü, ilan, kampanya metni ve görsel taslaklarını haftalık hazırlar. Paylaşım takviminiz boş kalmaz.", ["Mağaza", "Restoran", "Emlak"]),
        ("hz-kurulum.jpg", I_BOT, "Claude / ChatGPT işletme kurulumu", "Hesaplar, işletme bilgisi, hazır komutlar ve skill'ler kurulur. Ekibiniz ilk günden kullanmaya başlar.", ["Sahibi yöneten işletmeler"])],
    all_h="Tüm KOBİ hizmetleri",
    all=[(I_PHONE, "Telefon / sesli asistan", "Mesai dışında ve hat meşgulken gelen çağrıyı karşılar, not alır, randevu yazar."),
         (I_GLOBE, "Web sitesi sohbet asistanı", "Sitenizde sık sorulan soruları cevaplar, ziyaretçiye formu doldurtur."),
         (I_DOC, "Teklif ve müşteri takip otomasyonu", "Teklif taslağı, zamanında takip mesajı ve müşteri kaydı."),
         (I_CHART, "Rapor ve tablo özeti", "Excel ve satış verinizden haftalık ya da aylık iki paragraflık özet."),
         (I_SEARCH, "Yapay zekâ aramalarında görünürlük", "ChatGPT ve Gemini'nin işletmenizi önermesi için site ve profil düzenlemesi."),
         (I_SCHOOL, "Okul ve kreş paketi", "Veli duyurusu, etkinlik metni, bülten ve aylık rapor hazırlığı.")],
    kur_h="Kurumsal kurulum ve dönüşüm",
    kur_sub="50 kişiden büyük şirketler, belediyeler ve holdingler için. Dört aşamadaki kapsamlı dönüşüm projesiyle yürür; yazılım ekibimiz entegrasyonları üstlenir.",
    kur=[("Kurumsal Claude / ChatGPT kurulumu", "Hesaplar, kullanım kuralları, KVKK'ya uygun veri düzeni ve ekip eğitimi."),
         ("Şirket içi bilgi asistanı", "Şirketinizin belgelerini ve prosedürlerini bilen, çalışanlara cevap veren asistan."),
         ("Süreç otomasyonu ve ajanlar", "Fatura kontrolü, talep yönlendirme, onay akışları; CRM ve ERP entegrasyonu."),
         ("Yönetişim ve kurallar", "Hangi bilginin hangi araca verilmeyeceği, onay kapıları ve risk haritası."),
         ("Yarı zamanlı dönüşüm yöneticisi", "En az 6 ay, haftada yaklaşık 10 saat; yönetime rapor, sonra rolün ekibinize devri."),
         ("Belediye ve kamu", "Vatandaş duyuruları, sık sorulan sorular ve iç yazışmalar için kurallı kurulum.")],
    sek_eyebrow="Nerelerde işe yarar?",
    sek_h2="Her sektörde aynı araçlar, farklı işler.",
    sek_sub="Altı sektör sadece örnek. Sektörünüz listede yoksa görüşmede birlikte bakarız.",
    sek=[("Restoran, kafe", "Cumartesi gecesi 15 yeni Google yorumu geldi. Sabah hepsinin cevap taslağı sizin üslubunuzla hazır; siz sadece onaylıyorsunuz.", "Menü açıklamaları, kampanya metinleri, Google yorumlarına cevap"),
         ("Otomotiv, galeri", "Saat 22:00, galeriye WhatsApp'tan fiyat soruldu. Asistan 1 dakikada cevap verdi, sabah müşteri sizi aradı.", "Araç ilan metinleri, teklif taslakları, müşteri takip mesajları"),
         ("Emlak", "Müşteri “3+1, okula yakın, şu bütçe” yazdı. Portföyünüzdeki uygun ilanlar saniyeler içinde düzgün bir liste halinde önünüzde.", "İlan metni, ev tanıtım videosu metni, müşteriye uygun portföy listesi"),
         ("Klinik, sağlık", "Gece yarısı bir hasta “otopark var mı, yarın boş saat var mı” diye yazdı. Cevap anında gitti, sabah sekreter randevuyu onayladı.", "Randevu hatırlatma mesajları, sık sorulan sorulara hazır cevaplar"),
         ("Mağaza, e-ticaret", "200 yeni ürün geldi. Açıklamaları bir öğleden sonra yazıldı, ürünler aynı gün satışta.", "Ürün açıklamaları, ürün görselleri, sosyal medya paylaşımları"),
         ("Okul, kreş", "Yarın pijama günü. Veli duyurusu, etkinlik metni ve hatırlatma mesajı 5 dakikada hazır; öğretmen akşamını evde geçiriyor.", "Veli duyuruları, etkinlik metinleri, bülten hazırlığı")],
    eg_eyebrow="Eğitim programları",
    eg_h2="Ekibinize, kendi işleri üzerinde uygulamalı eğitim.",
    eg_sub="Slayt anlatmıyoruz. Her program, ekibinizin ertesi gün kullanacağı somut bir çıktıyla biter. Tek başına alınabilir ya da her aşamaya eklenebilir.",
    eg_out="Çıktı",
    eg=[("KOBİ'ler için yapay zekâ", "3 gün · günde yaklaşık 6 saat · kod yok", "İşletmenizi tanıyan yapay zekâ projesi, Google İşletme Profili düzeni, 1 aylık içerik takvimi, kampanya ve teklif şablonu.", None),
        ("Ekip atölyesi", "Yarım ya da tam gün · en fazla 25 kişi · yüz yüze", "Her çalışana kişisel asistan taslağı, iş akışı haritası, 30 günlük uygulama planı.", None),
        ("Yönetim çalıştayı", "1 gün + 30. günde 2 saat online takip", "Önceliklendirilmiş 3–5 iş, ilk adımlar ve yönetim için kısa karar notu.", None),
        ("Konu atölyeleri", "2–4 saat · tek beceri", "Bir konuda derinleşen kısa atölye. Seçtiğiniz konuda ekibiniz ilk işini atölyede çıkarır.",
         ["Yapay zekâ ile video ve görsel", "Yapay zekâ ile yazım", "Pazarlamada yapay zekâ", "Otomasyon ve ajanlar", "Meta reklamları"])],
    eg_star="Yapay zekâ ile video ve görsel üretimi atölyesi 15 yıllık prodüksiyon deneyimimizden geliyor.",
    eg_link="Bireysel eğitimler için: tüm eğitimler", eg_href="/tr/egitimler/",
    calc_eyebrow="Ücretsiz araç",
    calc_h2="Kaçırdığınız mesajın maliyeti.",
    calc_sub="Geç cevaplanan ya da hiç cevaplanmayan her mesaj, rakibe giden bir müşteri olabilir. Kendi rakamlarınızı girin, aylık tahmini kaybı görün.",
    calc_l=["Günde kaç mesaj geç cevaplanıyor ya da kaçıyor?", "Bunların yüzde kaçı satışa dönebilirdi?", "Ortalama satış tutarı", "Ayda kaç gün açıksınız?", "Para birimi"],
    calc_res="Aylık tahmini kayıp", calc_year="Yılda yaklaşık", calc_sale="ayda kaçan satış",
    calc_note="Bu bir tahmindir; gerçek rakam işletmenize göre değişir. Ücretsiz görüşmede bu rakamı birlikte netleştiririz.",
    calc_btn="Bu sonucu görüşme formuna ekle ›",
    calc_msg="Hesaplayıcı sonucu: günde {m} kaçan mesaj, aylık tahmini kayıp {k}.",
    cur_default="TRY",
    asama_eyebrow="Süreç", asama_h2="Dört aşamada yapay zekâ.",
    asama_sub="Ücretsiz görüşmeyle başlarsınız. Sonraki her aşama ayrıdır; istediğiniz yerde durabilirsiniz.",
    asama_go="Ücretsiz görüşme iste ›", asama_small="Ücret, işletmenizin büyüklüğüne göre ön görüşmede netleşir.",
    asamalar=[("ucretsiz", "1", "Ücretsiz ön görüşme", "Ücretsiz", "30 dk · işletmenizde, online ya da telefonla",
               "İşletmenize gelir ya da online görüşürüz. İşinizi dinler, en çok zaman alan işleri birlikte not alırız.",
               ["İşletmenizin günlük akışını dinleriz", "Zaman kaybettiren işleri birlikte listeleriz", "Hemen uygulanabilecek 3 fikir bırakırız", "Bir şey satın alma zorunluluğu yok"]),
              ("teshis", "2", "Teşhis ve yol haritası", "Ücretli · tek seferlik", "1 gün inceleme · 1 haftada teslim",
               "İşletmenizi bir gün boyunca inceleriz. Hangi işin yapay zekâya devredileceğini ve nasıl yapılacağını yazılı bir planla teslim ederiz.",
               ["En çok zaman alan 5 iş ve her biri için doğru araç", "90 günlük yol haritası (PDF)", "3 hazır komut kurulmuş ve çalışır halde", "Ekibinize 1 saatlik tanıtım"]),
              ("destek", "3", "Aylık yapay zekâ desteği", "Aylık", "Ayda 2 seans · en az 3 ay",
               "Yol haritasını birlikte uygularız. Her ay yeni bir iş akışı kurulur, ekibiniz yalnız kalmaz.",
               ["Her ay 1 yeni iş akışı ya da otomasyon", "Ayda 2 seans, yerinde ya da online", "İş günleri WhatsApp destek hattı", "Aylık kısa rapor: ne kuruldu, ne kadar zaman kazanıldı"]),
              ("donusum", "4", "Kapsamlı dönüşüm projesi", "Proje bazlı", "6–8 hafta",
               "Tüm süreçler baştan ele alınır. İşletmenize özel bir yapay zekâ sistemi kurulur ve ekibiniz eğitilir.",
               ["5–8 iş akışı: mesajlar, teklif, içerik, sosyal medya, raporlama", "İşletmenize özel komut ve skill kütüphanesi", "Ekibe kurumsal eğitim", "3 ay aylık destek dahil"])],
    asama_note="Teşhisten sonra 30 gün içinde aylık desteğe ya da dönüşüm projesine geçerseniz, teşhis ücreti ilk faturadan düşülür. Yapay zekâ araçlarının abonelikleri işletmenizin adına açılır ve ayrıca ödenir.",
    gor_eyebrow="Ücretsiz görüşmede ne oluyor?", gor_h2="30 dakikada, işletmenize özel ilk adım.",
    gor=[("Siz anlatırsınız", "Günün nasıl geçtiğini, hangi işlerin zaman aldığını anlatırsınız."),
         ("Biz not alırız", "Yapay zekâya devredilebilecek işleri birlikte işaretleriz."),
         ("3 fikir bırakırız", "Aynı gün uygulayabileceğiniz 3 somut kullanım fikri sizde kalır."),
         ("Karar sizin", "İsterseniz teşhis için yazılı teklif veririz. İstemezseniz orada biter.")],
    gv_eyebrow="Neden biz?", gv_h2="İçerik üreten bir ajans, yapay zekâyı işin içinden kurar.",
    gv_sub="2009'dan beri işletmeler için film, fotoğraf, web ve reklam üretiyoruz. Yapay zekâyı da önce kendi işimizde kullandık; size kurduğumuz her akışı önce biz denedik.",
    gv_stats=[("2009", "Mozaik Film'in kuruluş yılı"), ("500+", "çalıştığımız firma"), ("10+", "kişilik ekip, yazılımcı dahil"), ("2 ofis", "Şanlıurfa ve İstanbul")],
    gv_pr=[(I_SHIELD, "Gerek yoksa söyleriz", "Bir iş için yapay zekâ henüz işinize yaramayacaksa açıkça “daha erken” deriz."),
           (I_USERS, "Hesaplar sizin adınıza", "Araçların hesapları işletmenizin adına açılır, verileriniz sizde kalır."),
           (I_CHECK, "Teşhis ücreti mahsup", "30 gün içinde sonraki aşamaya geçerseniz teşhis ücreti ilk faturadan düşülür.")],
    gv_ref="Referanslarımızı görün", gv_ref_href="/tr/references/",
    vaka_tag="Gerçek kurulum",
    form_eyebrow="Ücretsiz ön görüşme", form_h2="İşletmeniz için hangi işler yapay zekâya devredilebilir?",
    form_sub="Formu doldurun, WhatsApp'tan gönderin. Bir iş günü içinde dönüp görüşme saatini birlikte belirleyelim.",
    form_pr=["Ücretsiz, bir şey satın alma zorunluluğu yok", "Şanlıurfa ve İstanbul'da işletmenize geliyoruz", "Diğer şehirlerde online ya da telefonla", "30 dakika"],
    f_ad="Ad soyad", f_is="İşletme adı", f_sek="Sektör", f_sec="Seçin", f_sehir="Şehir", f_sehir_ph="Ör: Şanlıurfa", f_diger="Diğer",
    f_sekil="Görüşme şekli", f_sekiller=["İşletmeme gelin", "Online", "Telefon"],
    f_zaman="En çok zamanınızı alan iş ne?", f_zaman_ph="Ör: Akşamları gelen WhatsApp fiyat sorularına cevap yetiştiremiyoruz.",
    f_err="Ad soyad ve işletme adını yazın.", f_send="WhatsApp'tan gönder ›", f_small="Bilgileriniz sitede saklanmaz; yalnızca WhatsApp mesajı olarak bize gelir.",
    wa_lines=["Merhaba Bilal, işletmem için ücretsiz yapay zekâ ön görüşmesi istiyorum.", "Ad soyad: ", "İşletme: ", "Sektör: ", "Şehir: ", "Görüşme şekli: ", "En çok zamanımızı alan iş: "],
    sss_eyebrow="Sık sorulanlar", sss_h2="Aklınızdaki sorular.",
    sss=[("Ücretsiz görüşme gerçekten ücretsiz mi?", "Evet. 30 dakikada işletmenizi dinler, hemen uygulayabileceğiniz 3 fikir bırakırız. Sonrasında devam edip etmemek tamamen size kalır."),
         ("Teknik bilgim yok, kullanabilir miyim?", "Evet. Kurulumu biz yapıyoruz; kullanımı telefondan mesaj yazmak kadar basit hale getiriyoruz."),
         ("Çalışanımın yerini mi alacak?", "Hayır. Çalışanınızın tekrar eden işini alır; ona müşteriye ve satışa ayıracak zaman kalır."),
         ("Hangi araçları kullanıyorsunuz?", "İşe göre seçiyoruz: yazı ve cevap işleri için Claude, ChatGPT ve Gemini; otomasyon için n8n; müşteri mesajları için WhatsApp Business. Hesaplar işletmenizin adına açılır."),
         ("Gerek yoksa söyler misiniz?", "Evet. Bir iş için yapay zekâ işinize yaramayacaksa ya da henüz erkense bunu açıkça “daha erken” diye söyleriz."),
         ("Teşhis ve sonraki aşamaların ücreti ne kadar?", "İşletmenin büyüklüğüne ve kapsama göre değişir. Ücretsiz görüşmenin sonunda size yazılı teklif veririz. Teşhisten sonra 30 gün içinde aylık desteğe ya da dönüşüm projesine geçerseniz, teşhis ücreti ilk faturadan düşülür."),
         ("Verilerim güvende mi?", "Hesaplar işletmenizin adına açılır, veriler sizde kalır. Hangi bilginin araçlara verilmeyeceğini de baştan birlikte belirleriz."),
         ("Yapay zekâ araçlarının abonelik ücreti dahil mi?", "Hayır. ChatGPT, Claude gibi araçların aboneliği işletmenin adına açılır ve ayrıca ödenir. Çoğunun ücretsiz sürümü de var; size uygun olanı birlikte seçeriz."),
         ("Hangi şehirlerde çalışıyorsunuz?", "Şanlıurfa ve İstanbul'da işletmenize geliyoruz. Diğer şehirlerde görüşme ve destek online yapılır."),
         ("Ne kadar sürede sonuç alırım?", "Teşhisin sonunda 3 hazır komut çalışır halde teslim edilir; ilk haftadan itibaren kullanmaya başlarsınız.")],
    cta_eyebrow="İlk adım", cta_h2="30 dakikada, işletmenize özel yapay zekâ fikirleri.",
    cta_lead="İlk görüşme ücretsiz. Teşhis ve sonraki aşamalar için görüşmenin sonunda yazılı teklif.",
    cta_btn="Ücretsiz görüşme iste ↗", cta_wa="WhatsApp ↗",
    wa_short="Merhaba Bilal, işletmem için ücretsiz yapay zekâ görüşmesi istiyorum.",
    ld_name="Yapay Zekâ Danışmanlığı", ld_type="Yapay zekâ danışmanlığı ve kurulumu", ld_cat="Danışmanlık aşamaları",
)

T["en"] = dict(
    title="AI Consulting for Businesses · Bilal Rahat",
    desc="We set up AI in your business and teach your team: WhatsApp assistant, review replies, content automation, training and company-wide setup. The first consultation is free.",
    img_alt="Open laptops and reports on a meeting table",
    nav_btn="Free consultation", floating="Describe your business, ask for a free consultation…",
    menu_group="Consulting", menu_item="AI Consulting", menu_new="New",
    hero_eyebrow="AI Consulting",
    hero_h1="Let AI handle the repetitive work, <em>you run your business.</em>",
    hero_lead="We set up AI in your business and teach your team how to use it. Backed by 15 years of agency work, from messages to quotes, from content to reports. The first consultation is free: we listen and leave you 3 ideas you can use right away.",
    hero_btn1="Book a free consultation ›", hero_btn2="What we set up",
    hero_badges=["First consultation free", "On site in Şanlıurfa and Istanbul", "Online everywhere else"],
    free="Free", hero_card_t="30-minute consultation", hero_card_p="At your business, online or by phone. No sales pressure, and the 3 ideas are yours to keep.",
    nedir_eyebrow="What is AI?",
    nedir_h2="An assistant that does the work when you type or say what you need.",
    nedir_sub="It never gets tired and works at night. But it has to be told exactly what to do. That is the part we set up.",
    nedir=[("Writes", "Campaign copy, listings, quotes, menu descriptions, announcements. In seconds, in your own voice."),
           ("Replies", "Clean, ready answers to customer messages, Google reviews and the questions you hear every day."),
           ("Prepares", "Product visuals, social posts, video scripts, spreadsheet summaries and monthly reports.")],
    kol_eyebrow="What we set up",
    kol_h2="Three service lines, one goal: give your team its time back.",
    kol_sub="Pick the one closest to you. Whichever you start with, it begins with the same free consultation.",
    kol=[("kobi", "kol-kobi.jpg", "Businesses with 1–50 people", "Small business setup",
          "We install systems that answer WhatsApp questions at night and reply to your reviews in your own voice.", "See services", "#hizmetler"),
         ("egitim", "kol-egitim.jpg", "Teams, managers, school staff", "Training",
          "We teach your team AI on their own daily work, from half-day workshops to a 3-day programme.", "See programmes", "#egitim"),
         ("kurumsal", "kol-kurumsal.jpg", "50+ people, municipalities, groups", "Enterprise setup",
          "We roll out Claude and ChatGPT with clear rules and build assistants that know your company.", "See enterprise services", "#kurumsal")],
    neden_eyebrow="Why now?",
    neden_h2="AI won't take your business. A competitor who uses it will.",
    neden=[("One minute or one hour?", "A customer asks for a price in the evening. Your competitor replies in a minute, you reply next morning. Who gets the sale?"),
           ("Hours become minutes", "The writing and messaging that fills an employee's day is done in minutes with the right setup."),
           ("It's not about money", "Most of these tools are free or cost a monthly subscription. What's missing isn't the tool; it's setup and habit.")],
    hz_eyebrow="Services",
    hz_h2="Ready-made setups that solve one job each.",
    hz_sub="Our four most requested setups are below. Each is built with your business information and voice, and nothing reaches a customer without your approval.",
    hz_who="Best for",
    hz=[("hz-whatsapp.jpg", I_CHAT, "WhatsApp AI assistant", "Answers messages 24/7, handles price and booking questions, and passes ready-to-buy customers to you.", ["Restaurants", "Clinics", "Car dealers", "Real estate"]),
        ("hz-yorum.jpg", I_STAR, "Google review replies", "Drafts a reply to every review in your voice. You read and approve; even harsh reviews get a calm answer.", ["Restaurants", "Cafés", "Hotels", "Clinics"]),
        ("hz-icerik.jpg", I_PEN, "Content and social media automation", "Prepares menu, listing and campaign copy plus visual drafts every week, so your calendar never runs dry.", ["Shops", "Restaurants", "Real estate"]),
        ("hz-kurulum.jpg", I_BOT, "Claude / ChatGPT business setup", "Accounts, business knowledge, ready prompts and skills are set up. Your team starts using them on day one.", ["Owner-run businesses"])],
    all_h="All small business services",
    all=[(I_PHONE, "Phone / voice assistant", "Picks up after-hours and busy-line calls, takes notes and books appointments."),
         (I_GLOBE, "Website chat assistant", "Answers frequent questions on your site and guides visitors to the form."),
         (I_DOC, "Quote and follow-up automation", "Quote drafts, timely follow-up messages and customer records."),
         (I_CHART, "Report and spreadsheet summaries", "A two-paragraph weekly or monthly summary from your Excel and sales data."),
         (I_SEARCH, "Visibility in AI search", "Site and profile work so ChatGPT and Gemini recommend your business."),
         (I_SCHOOL, "School and nursery package", "Parent announcements, event texts, newsletters and monthly reports.")],
    kur_h="Enterprise setup and transformation",
    kur_sub="For companies with more than 50 people, municipalities and groups. It runs as the full transformation project in our four stages; our software team handles the integrations.",
    kur=[("Enterprise Claude / ChatGPT rollout", "Accounts, usage rules, privacy-compliant data handling and team training."),
         ("Internal knowledge assistant", "An assistant that knows your documents and procedures and answers staff questions."),
         ("Process automation and agents", "Invoice checks, request routing, approval flows; CRM and ERP integration."),
         ("Governance and rules", "Which information never goes into which tool, approval gates and a risk map."),
         ("Part-time transformation lead", "At least 6 months, about 10 hours a week; reports to management, then hands the role to your team."),
         ("Municipalities and public sector", "A rule-based setup for public announcements, FAQs and internal correspondence.")],
    sek_eyebrow="Where does it help?",
    sek_h2="Same tools in every sector, different jobs.",
    sek_sub="These six sectors are just examples. If yours isn't listed, we'll look at it together in the consultation.",
    sek=[("Restaurants, cafés", "Fifteen new Google reviews came in on Saturday night. By morning every reply is drafted in your voice; you just approve.", "Menu descriptions, campaign copy, Google review replies"),
         ("Car dealers", "10 pm, a price question arrives on WhatsApp. The assistant answers in a minute, and the customer calls you in the morning.", "Vehicle listings, quote drafts, follow-up messages"),
         ("Real estate", "A client writes “3 bedrooms, near a school, this budget”. Matching listings from your portfolio appear as a clean list in seconds.", "Listing copy, property video scripts, matched portfolio lists"),
         ("Clinics, health", "At midnight a patient asks about parking and tomorrow's free slots. The answer goes out at once; the receptionist confirms in the morning.", "Appointment reminders, ready answers to common questions"),
         ("Shops, e-commerce", "200 new products arrived. Their descriptions were written in one afternoon, and they went on sale the same day.", "Product descriptions, product visuals, social posts"),
         ("Schools, nurseries", "Tomorrow is pyjama day. The parent notice, event text and reminder are ready in 5 minutes, and teachers get their evening back.", "Parent announcements, event texts, newsletters")],
    eg_eyebrow="Training programmes",
    eg_h2="Hands-on training on your team's own work.",
    eg_sub="No slide marathons. Every programme ends with something concrete your team will use the next day. Book it on its own or add it to any stage.",
    eg_out="You leave with",
    eg=[("AI for small businesses", "3 days · about 6 hours a day · no code", "An AI project that knows your business, a tidy Google Business Profile, a one-month content calendar, campaign and quote templates.", None),
        ("Team workshop", "Half or full day · up to 25 people · in person", "A personal assistant draft for every employee, a workflow map and a 30-day plan.", None),
        ("Leadership session", "1 day + a 2-hour online follow-up on day 30", "3–5 prioritised jobs, first steps and a short decision memo for management.", None),
        ("Topic workshops", "2–4 hours · one skill", "A short deep-dive on one topic. Your team produces its first piece of work during the session.",
         ["AI video and visuals", "Writing with AI", "AI in marketing", "Automation and agents", "Meta ads"])],
    eg_star="Our AI video and visual workshop comes from 15 years of production work.",
    eg_link="For individual courses: Claude training", eg_href="/claude/",
    calc_eyebrow="Free tool",
    calc_h2="What a missed message costs you.",
    calc_sub="Every message answered late, or not at all, can be a customer going to a competitor. Enter your own numbers and see the estimated monthly loss.",
    calc_l=["How many messages a day are answered late or missed?", "What share of them could have turned into a sale?", "Average sale value", "How many days a month are you open?", "Currency"],
    calc_res="Estimated monthly loss", calc_year="About per year", calc_sale="lost sales a month",
    calc_note="This is an estimate; the real figure depends on your business. We'll pin it down together in the free consultation.",
    calc_btn="Add this result to the consultation form ›",
    calc_msg="Calculator result: {m} missed messages a day, estimated monthly loss {k}.",
    cur_default="USD",
    asama_eyebrow="Process", asama_h2="AI in four stages.",
    asama_sub="You start with a free consultation. Each later stage is separate, and you can stop wherever you like.",
    asama_go="Book a free consultation ›", asama_small="The fee depends on the size of your business and is set after the consultation.",
    asamalar=[("ucretsiz", "1", "Free consultation", "Free", "30 min · at your business, online or by phone",
               "We visit or meet online, listen to how your business runs and note the jobs that take the most time.",
               ["We listen to your daily routine", "We list the time-consuming jobs together", "We leave 3 ideas you can use right away", "No obligation to buy anything"]),
              ("teshis", "2", "Diagnosis and roadmap", "Paid · one-off", "1-day review · delivered within a week",
               "We spend a day reviewing your business and deliver a written plan of which jobs to hand to AI and how.",
               ["Your 5 most time-consuming jobs and the right tool for each", "A 90-day roadmap (PDF)", "3 ready prompts, installed and working", "A 1-hour introduction for your team"]),
              ("destek", "3", "Monthly AI support", "Monthly", "2 sessions a month · minimum 3 months",
               "We put the roadmap into practice together. A new workflow every month, and your team is never on its own.",
               ["1 new workflow or automation every month", "2 sessions a month, on site or online", "WhatsApp support line on working days", "A short monthly report: what was set up, how much time was saved"]),
              ("donusum", "4", "Full transformation project", "Project-based", "6–8 weeks",
               "Every process is reviewed from scratch. A tailored AI system is built and your team is trained.",
               ["5–8 workflows: messages, quotes, content, social media, reporting", "A prompt and skill library for your business", "Company-wide team training", "3 months of monthly support included"])],
    asama_note="If you move on to monthly support or a transformation project within 30 days of the diagnosis, the diagnosis fee is deducted from your first invoice. AI tool subscriptions are opened in your business's name and paid separately.",
    gor_eyebrow="What happens in the free consultation?", gor_h2="A first step for your business, in 30 minutes.",
    gor=[("You talk", "You tell us how your day goes and which jobs eat your time."),
         ("We take notes", "Together we mark the jobs AI can take over."),
         ("We leave 3 ideas", "You keep 3 concrete ideas you can use the same day."),
         ("You decide", "If you like, we send a written quote for the diagnosis. If not, it ends there.")],
    gv_eyebrow="Why us?", gv_h2="A content agency sets up AI from inside the work.",
    gv_sub="Since 2009 we have produced film, photography, web and advertising for businesses. We used AI in our own work first; every workflow we set up for you, we tested on ourselves.",
    gv_stats=[("2009", "Mozaik Film founded"), ("500+", "companies served"), ("10+", "people on the team, developer included"), ("2 offices", "Şanlıurfa and Istanbul")],
    gv_pr=[(I_SHIELD, "We'll tell you if you don't need it", "If AI won't help a job yet, we'll say plainly that it's “too early”."),
           (I_USERS, "Accounts in your name", "Tool accounts are opened in your business's name and your data stays with you."),
           (I_CHECK, "Diagnosis fee credited", "Move to the next stage within 30 days and the diagnosis fee comes off your first invoice.")],
    gv_ref="See our references", gv_ref_href="/references/",
    vaka_tag="Real setup",
    form_eyebrow="Free consultation", form_h2="Which of your jobs could AI take over?",
    form_sub="Fill in the form and send it on WhatsApp. We'll get back to you within one working day to set a time.",
    form_pr=["Free, no obligation to buy", "We visit you in Şanlıurfa and Istanbul", "Online or by phone everywhere else", "30 minutes"],
    f_ad="Full name", f_is="Business name", f_sek="Sector", f_sec="Choose", f_sehir="City", f_sehir_ph="e.g. Dubai", f_diger="Other",
    f_sekil="How should we meet?", f_sekiller=["Visit my business", "Online", "Phone"],
    f_zaman="Which job takes most of your time?", f_zaman_ph="e.g. We can't keep up with WhatsApp price questions in the evening.",
    f_err="Please enter your name and business name.", f_send="Send on WhatsApp ›", f_small="Nothing is stored on the site; it reaches us only as a WhatsApp message.",
    wa_lines=["Hello Bilal, I'd like a free AI consultation for my business.", "Name: ", "Business: ", "Sector: ", "City: ", "Meeting: ", "The job that takes most of our time: "],
    sss_eyebrow="FAQ", sss_h2="Questions you may have.",
    sss=[("Is the consultation really free?", "Yes. In 30 minutes we listen to your business and leave 3 ideas you can use right away. Whether you continue is entirely up to you."),
         ("I'm not technical. Can I use it?", "Yes. We do the setup and make using it as simple as sending a message on your phone."),
         ("Will it replace my staff?", "No. It takes over their repetitive work and frees their time for customers and sales."),
         ("Which tools do you use?", "We choose by the job: Claude, ChatGPT and Gemini for writing and replies, n8n for automation, WhatsApp Business for customer messages. Accounts are opened in your business's name."),
         ("Will you tell me if I don't need it?", "Yes. If AI won't help a job, or it's too early, we'll say so plainly."),
         ("How much do the diagnosis and later stages cost?", "It depends on the size of your business and the scope. You get a written quote at the end of the free consultation. If you move to monthly support or a transformation project within 30 days of the diagnosis, the diagnosis fee is deducted from your first invoice."),
         ("Is my data safe?", "Accounts are opened in your business's name and your data stays with you. We also agree up front on which information never goes into the tools."),
         ("Are AI tool subscriptions included?", "No. Subscriptions to tools like ChatGPT and Claude are opened in your business's name and paid separately. Most have free versions too; we'll pick the right one together."),
         ("Where do you work?", "We visit businesses in Şanlıurfa and Istanbul. Everywhere else, consultations and support are online. Calls in English are handled by our English-speaking team."),
         ("How soon will I see results?", "At the end of the diagnosis, 3 ready prompts are handed over in working order, so you start using them in the first week.")],
    cta_eyebrow="First step", cta_h2="AI ideas for your business, in 30 minutes.",
    cta_lead="The first consultation is free. A written quote for the diagnosis and later stages follows the call.",
    cta_btn="Book a free consultation ↗", cta_wa="WhatsApp ↗",
    wa_short="Hello Bilal, I'd like a free AI consultation for my business.",
    ld_name="AI Consulting", ld_type="AI consulting and setup", ld_cat="Consulting stages",
)

T["ar"] = dict(
    title="استشارات الذكاء الاصطناعي للأعمال · بلال راحت",
    desc="نُدخل الذكاء الاصطناعي إلى عملك ونعلّم فريقك استخدامه: مساعد واتساب، الرد على التقييمات، أتمتة المحتوى، التدريب والإعداد المؤسسي. الاستشارة الأولى مجانية.",
    img_alt="حواسيب محمولة مفتوحة وتقارير على طاولة اجتماعات",
    nav_btn="استشارة مجانية", floating="صف عملك في جملة واطلب استشارة مجانية…",
    menu_group="الاستشارات", menu_item="استشارات الذكاء الاصطناعي", menu_new="جديد",
    hero_eyebrow="استشارات الذكاء الاصطناعي",
    hero_h1="دَع الذكاء الاصطناعي يتولّى الأعمال المتكررة، <em>وتفرّغ أنت لعملك.</em>",
    hero_lead="نُعِدّ الذكاء الاصطناعي داخل عملك ونعلّم فريقك استخدامه، بخبرة 15 عامًا في الوكالة: من الرسائل إلى عروض الأسعار، ومن المحتوى إلى التقارير. الاستشارة الأولى مجانية: نستمع إليك ونترك لك 3 أفكار تطبّقها فورًا.",
    hero_btn1="اطلب استشارة مجانية ›", hero_btn2="ماذا نُعِدّ لك",
    hero_badges=["الاستشارة الأولى مجانية", "زيارة ميدانية في شانلي أورفا وإسطنبول", "عبر الإنترنت في كل مكان آخر"],
    free="مجانًا", hero_card_t="استشارة لمدة 30 دقيقة", hero_card_p="في مقر عملك أو عبر الإنترنت أو بالهاتف. لا ضغط للبيع، والأفكار الثلاث تبقى لك.",
    nedir_eyebrow="ما هو الذكاء الاصطناعي؟",
    nedir_h2="مساعد يُنجز العمل حين تكتب له أو تقول ما تريد.",
    nedir_sub="لا يتعب ويعمل ليلًا أيضًا، لكن يجب أن يُشرح له بدقة ما عليه فعله. وهذا هو الجزء الذي نُعِدّه لك.",
    nedir=[("يكتب", "نصوص الحملات، الإعلانات، عروض الأسعار، أوصاف قوائم الطعام، الإعلانات الداخلية. في ثوانٍ وبأسلوبك أنت."),
           ("يُجيب", "ردود جاهزة ومرتّبة على رسائل العملاء وتقييمات Google والأسئلة التي تتكرر كل يوم."),
           ("يُجهّز", "صور المنتجات، منشورات التواصل الاجتماعي، نصوص الفيديو، ملخصات الجداول والتقارير الشهرية.")],
    kol_eyebrow="ماذا نُعِدّ لك؟",
    kol_h2="ثلاثة مسارات خدمة وهدف واحد: أن نعيد إلى فريقك وقته.",
    kol_sub="اختر الأقرب إليك. أيًّا كانت البداية، فهي تنطلق من الاستشارة المجانية نفسها.",
    kol=[("kobi", "kol-kobi.jpg", "أعمال من 1 إلى 50 شخصًا", "إعداد للأعمال الصغيرة",
          "نُعِدّ لعملك أنظمة تجيب على أسئلة واتساب ليلًا، وتردّ على تقييماتك بأسلوبك.", "اطّلع على الخدمات", "#hizmetler"),
         ("egitim", "kol-egitim.jpg", "الفرق والمديرون والكوادر التعليمية", "التدريب",
          "نعلّم فريقك الذكاء الاصطناعي على أعماله اليومية نفسها، من ورشة نصف يوم إلى برنامج من 3 أيام.", "اطّلع على البرامج", "#egitim"),
         ("kurumsal", "kol-kurumsal.jpg", "شركات من 50 شخصًا فأكثر، بلديات، مجموعات", "الإعداد المؤسسي",
          "نُطلق Claude وChatGPT في شركتك مع قواعد واضحة، ونبني مساعدين يعرفون معلومات شركتك.", "اطّلع على الخدمات المؤسسية", "#kurumsal")],
    neden_eyebrow="لماذا الآن؟",
    neden_h2="الذكاء الاصطناعي لن يأخذ عملك، لكن منافسك الذي يستخدمه قد يفعل.",
    neden=[("دقيقة أم ساعة؟", "عميل يسأل عن السعر مساءً. منافسك يردّ خلال دقيقة، وأنت في الصباح. ممّن سيشتري؟"),
           ("الساعات تصبح دقائق", "أعمال الكتابة والمراسلة التي تستهلك يوم موظف كامل تُنجَز في دقائق مع الإعداد الصحيح."),
           ("المسألة ليست مالًا", "معظم هذه الأدوات مجانية أو باشتراك شهري. الناقص ليس الأداة، بل الإعداد والعادة.")],
    hz_eyebrow="الخدمات",
    hz_h2="إعدادات جاهزة، كل واحد منها يحلّ مهمة محددة.",
    hz_sub="فيما يلي الإعدادات الأربعة الأكثر طلبًا. كل منها يُبنى بمعلومات عملك وأسلوبك، ولا يصل شيء إلى العميل دون موافقتك.",
    hz_who="الأنسب لـ",
    hz=[("hz-whatsapp.jpg", I_CHAT, "مساعد واتساب بالذكاء الاصطناعي", "يردّ على الرسائل على مدار الساعة، ويجيب عن أسئلة الأسعار والمواعيد، ويحوّل إليك العميل الجاهز للشراء.", ["المطاعم", "العيادات", "معارض السيارات", "العقارات"]),
        ("hz-yorum.jpg", I_STAR, "نظام الرد على تقييمات Google", "يُعِدّ مسودة رد على كل تقييم بأسلوب عملك. تقرأ وتوافق، وحتى التقييم السلبي يحظى بردّ هادئ.", ["المطاعم", "المقاهي", "الفنادق", "العيادات"]),
        ("hz-icerik.jpg", I_PEN, "أتمتة المحتوى ووسائل التواصل", "يُجهّز أسبوعيًا نصوص القوائم والإعلانات والحملات ومسودات الصور، فلا يبقى جدول نشرك فارغًا.", ["المتاجر", "المطاعم", "العقارات"]),
        ("hz-kurulum.jpg", I_BOT, "إعداد Claude / ChatGPT للأعمال", "نُعِدّ الحسابات ومعلومات العمل والأوامر الجاهزة والمهارات، فيبدأ فريقك الاستخدام من اليوم الأول.", ["الأعمال التي يديرها أصحابها"])],
    all_h="جميع خدمات الأعمال الصغيرة",
    all=[(I_PHONE, "مساعد هاتفي / صوتي", "يستقبل المكالمات خارج الدوام وعند انشغال الخط، ويدوّن الملاحظات ويحجز المواعيد."),
         (I_GLOBE, "مساعد محادثة للموقع", "يجيب عن الأسئلة المتكررة في موقعك ويرشد الزائر إلى النموذج."),
         (I_DOC, "أتمتة عروض الأسعار ومتابعة العملاء", "مسودات العروض، ورسائل المتابعة في وقتها، وسجلات العملاء."),
         (I_CHART, "ملخصات التقارير والجداول", "ملخص أسبوعي أو شهري من فقرتين انطلاقًا من بيانات Excel والمبيعات."),
         (I_SEARCH, "الظهور في بحث الذكاء الاصطناعي", "تحسين الموقع والملفات ليُرشّح ChatGPT وGemini عملك."),
         (I_SCHOOL, "باقة المدارس ودور الحضانة", "إعلانات أولياء الأمور، نصوص الفعاليات، النشرات والتقارير الشهرية.")],
    kur_h="الإعداد والتحوّل المؤسسي",
    kur_sub="للشركات التي يزيد عدد موظفيها على 50، والبلديات والمجموعات. يُنفَّذ ضمن مشروع التحوّل الشامل في مراحلنا الأربع، ويتولّى فريقنا البرمجي التكاملات.",
    kur=[("إطلاق Claude / ChatGPT مؤسسيًا", "الحسابات، قواعد الاستخدام، معالجة البيانات وفق قوانين الخصوصية، وتدريب الفريق."),
         ("مساعد المعرفة الداخلي", "مساعد يعرف وثائق شركتك وإجراءاتها ويجيب عن أسئلة الموظفين."),
         ("أتمتة العمليات والوكلاء", "تدقيق الفواتير، توجيه الطلبات، مسارات الموافقة؛ وتكامل مع CRM وERP."),
         ("الحوكمة والقواعد", "أي معلومات لا تدخل أي أداة، بوابات الموافقة، وخريطة المخاطر."),
         ("مدير تحوّل بدوام جزئي", "6 أشهر على الأقل، نحو 10 ساعات أسبوعيًا؛ يرفع التقارير للإدارة ثم يسلّم الدور لفريقك."),
         ("البلديات والقطاع العام", "إعداد منضبط بالقواعد لإعلانات المواطنين والأسئلة الشائعة والمراسلات الداخلية.")],
    sek_eyebrow="أين يفيد؟",
    sek_h2="الأدوات نفسها في كل قطاع، والمهام مختلفة.",
    sek_sub="هذه القطاعات الستة مجرد أمثلة. إن لم يكن قطاعك بينها، ننظر فيه معًا خلال الاستشارة.",
    sek=[("المطاعم والمقاهي", "وصل 15 تقييمًا جديدًا على Google ليلة السبت. في الصباح تكون مسودات الردود جاهزة بأسلوبك، وما عليك إلا الموافقة.", "أوصاف القوائم، نصوص الحملات، الرد على تقييمات Google"),
         ("معارض السيارات", "الساعة العاشرة ليلًا، وصل سؤال عن السعر عبر واتساب. ردّ المساعد خلال دقيقة، وفي الصباح اتصل بك العميل.", "نصوص إعلانات السيارات، مسودات العروض، رسائل المتابعة"),
         ("العقارات", "كتب العميل: «3 غرف، قرب مدرسة، بهذه الميزانية». تظهر الإعلانات المناسبة من محفظتك في قائمة مرتّبة خلال ثوانٍ.", "نصوص الإعلانات، نصوص فيديو العقار، قوائم مطابقة لطلب العميل"),
         ("العيادات والصحة", "منتصف الليل يسأل مريض عن الموقف ومواعيد الغد المتاحة. يصله الرد فورًا، وتؤكّد السكرتيرة الموعد صباحًا.", "رسائل تذكير بالمواعيد، ردود جاهزة على الأسئلة الشائعة"),
         ("المتاجر والتجارة الإلكترونية", "وصل 200 منتج جديد. كُتبت أوصافها في فترة ما بعد الظهر، وطُرحت للبيع في اليوم نفسه.", "أوصاف المنتجات، صور المنتجات، منشورات التواصل"),
         ("المدارس ودور الحضانة", "غدًا يوم البيجاما. إعلان أولياء الأمور ونص الفعالية ورسالة التذكير جاهزة خلال 5 دقائق، وتستعيد المعلمة مساءها.", "إعلانات أولياء الأمور، نصوص الفعاليات، النشرات")],
    eg_eyebrow="برامج التدريب",
    eg_h2="تدريب تطبيقي على أعمال فريقك نفسها.",
    eg_sub="لا عروض شرائح مطوّلة. كل برنامج ينتهي بمُخرَج ملموس يستخدمه فريقك في اليوم التالي. يمكن حجزه وحده أو إضافته إلى أي مرحلة.",
    eg_out="المُخرَج",
    eg=[("الذكاء الاصطناعي للأعمال الصغيرة", "3 أيام · نحو 6 ساعات يوميًا · دون برمجة", "مشروع ذكاء اصطناعي يعرف عملك، ملف Google التجاري مرتّب، تقويم محتوى لشهر، وقوالب للحملات وعروض الأسعار.", None),
        ("ورشة الفريق", "نصف يوم أو يوم كامل · حتى 25 شخصًا · حضوريًا", "مسودة مساعد شخصي لكل موظف، خريطة لسير العمل، وخطة لـ30 يومًا.", None),
        ("جلسة الإدارة", "يوم واحد + متابعة عبر الإنترنت لساعتين في اليوم الثلاثين", "3 إلى 5 مهام ذات أولوية، الخطوات الأولى، ومذكرة قرار قصيرة للإدارة.", None),
        ("ورش موضوعية", "من ساعتين إلى 4 ساعات · مهارة واحدة", "ورشة قصيرة تتعمّق في موضوع واحد، يُنجز فيها فريقك أول عمل له.",
         ["الفيديو والصور بالذكاء الاصطناعي", "الكتابة بالذكاء الاصطناعي", "الذكاء الاصطناعي في التسويق", "الأتمتة والوكلاء", "إعلانات Meta"])],
    eg_star="ورشة إنتاج الفيديو والصور بالذكاء الاصطناعي نابعة من خبرتنا الإنتاجية الممتدة 15 عامًا.",
    eg_link="للدورات الفردية: تدريب Claude", eg_href="/ar/claude/",
    calc_eyebrow="أداة مجانية",
    calc_h2="كم تكلّفك الرسالة الفائتة؟",
    calc_sub="كل رسالة يتأخر الرد عليها أو لا يُرد عليها قد تكون عميلًا يذهب إلى منافسك. أدخل أرقامك وشاهد الخسارة الشهرية التقديرية.",
    calc_l=["كم رسالة يوميًا يتأخر الرد عليها أو تفوتك؟", "ما النسبة التي كان يمكن أن تتحول إلى بيع؟", "متوسط قيمة البيع", "كم يومًا تعمل في الشهر؟", "العملة"],
    calc_res="الخسارة الشهرية التقديرية", calc_year="سنويًا نحو", calc_sale="بيعًا فائتًا في الشهر",
    calc_note="هذا تقدير، والرقم الفعلي يختلف بحسب عملك. نحدّده معًا في الاستشارة المجانية.",
    calc_btn="أضف هذه النتيجة إلى نموذج الاستشارة ›",
    calc_msg="نتيجة الحاسبة: {m} رسائل فائتة يوميًا، الخسارة الشهرية التقديرية {k}.",
    cur_default="SAR",
    asama_eyebrow="آلية العمل", asama_h2="الذكاء الاصطناعي في أربع مراحل.",
    asama_sub="تبدأ باستشارة مجانية. كل مرحلة بعدها منفصلة، ويمكنك التوقف حيث تشاء.",
    asama_go="اطلب استشارة مجانية ›", asama_small="تتحدد الرسوم بحسب حجم عملك بعد الاستشارة.",
    asamalar=[("ucretsiz", "1", "استشارة مجانية", "مجانًا", "30 دقيقة · في مقرك أو عبر الإنترنت أو بالهاتف",
               "نزورك أو نلتقي عبر الإنترنت، نستمع إلى سير عملك ونسجّل المهام التي تستهلك أكثر وقتك.",
               ["نستمع إلى يومك المعتاد", "نحدد معًا المهام المستهلكة للوقت", "نترك لك 3 أفكار تطبّقها فورًا", "لا التزام بشراء أي شيء"]),
              ("teshis", "2", "التشخيص وخريطة الطريق", "مدفوع · لمرة واحدة", "مراجعة ليوم واحد · التسليم خلال أسبوع",
               "نراجع عملك ليوم كامل ونسلّمك خطة مكتوبة بالمهام التي تُسند إلى الذكاء الاصطناعي وكيفية ذلك.",
               ["أكثر 5 مهام استهلاكًا للوقت والأداة المناسبة لكل منها", "خريطة طريق لـ90 يومًا (PDF)", "3 أوامر جاهزة مُعدّة وتعمل", "تعريف بالأدوات لفريقك لمدة ساعة"]),
              ("destek", "3", "دعم شهري بالذكاء الاصطناعي", "شهري", "جلستان شهريًا · 3 أشهر على الأقل",
               "نطبّق خريطة الطريق معًا. سير عمل جديد كل شهر، ولا يبقى فريقك وحده.",
               ["سير عمل أو أتمتة جديدة كل شهر", "جلستان شهريًا، حضوريًا أو عبر الإنترنت", "خط دعم عبر واتساب في أيام العمل", "تقرير شهري قصير: ماذا أُعدّ وكم وقتًا وُفّر"]),
              ("donusum", "4", "مشروع تحوّل شامل", "حسب المشروع", "6 إلى 8 أسابيع",
               "تُراجَع كل العمليات من البداية، ويُبنى نظام ذكاء اصطناعي خاص بعملك ويُدرَّب فريقك.",
               ["من 5 إلى 8 مسارات عمل: الرسائل، العروض، المحتوى، التواصل الاجتماعي، التقارير", "مكتبة أوامر ومهارات خاصة بعملك", "تدريب مؤسسي للفريق", "3 أشهر من الدعم الشهري مشمولة"])],
    asama_note="إذا انتقلت إلى الدعم الشهري أو مشروع التحوّل خلال 30 يومًا من التشخيص، تُخصم رسوم التشخيص من فاتورتك الأولى. اشتراكات أدوات الذكاء الاصطناعي تُفتح باسم عملك وتُدفع بشكل منفصل.",
    gor_eyebrow="ماذا يحدث في الاستشارة المجانية؟", gor_h2="خطوة أولى خاصة بعملك، خلال 30 دقيقة.",
    gor=[("أنت تتحدث", "تخبرنا كيف يمضي يومك وأي المهام تستهلك وقتك."),
         ("نحن ندوّن", "نحدد معًا المهام التي يمكن إسنادها إلى الذكاء الاصطناعي."),
         ("نترك 3 أفكار", "تبقى لك 3 أفكار عملية تطبّقها في اليوم نفسه."),
         ("القرار لك", "إن شئت نرسل عرضًا مكتوبًا للتشخيص، وإن لم تشأ ينتهي الأمر هنا.")],
    gv_eyebrow="لماذا نحن؟", gv_h2="وكالة تنتج المحتوى تُعِدّ الذكاء الاصطناعي من داخل العمل.",
    gv_sub="منذ 2009 ننتج للأعمال الأفلام والصور والمواقع والإعلانات. استخدمنا الذكاء الاصطناعي في عملنا أولًا، وكل مسار عمل نُعِدّه لك جرّبناه على أنفسنا.",
    gv_stats=[("2009", "سنة تأسيس Mozaik Film"), ("+500", "شركة عملنا معها"), ("+10", "أشخاص في الفريق، بينهم مبرمج"), ("مكتبان", "شانلي أورفا وإسطنبول")],
    gv_pr=[(I_SHIELD, "نخبرك إن لم تكن بحاجة إليه", "إن لم يكن الذكاء الاصطناعي مفيدًا لمهمة ما بعد، نقول بوضوح إن الوقت «مبكر»."),
           (I_USERS, "الحسابات باسمك", "تُفتح حسابات الأدوات باسم عملك، وتبقى بياناتك لديك."),
           (I_CHECK, "خصم رسوم التشخيص", "انتقل إلى المرحلة التالية خلال 30 يومًا وتُخصم رسوم التشخيص من فاتورتك الأولى.")],
    gv_ref="اطّلع على مراجعنا", gv_ref_href="/ar/references/",
    vaka_tag="إعداد حقيقي",
    form_eyebrow="استشارة مجانية", form_h2="أي من مهامك يمكن إسنادها إلى الذكاء الاصطناعي؟",
    form_sub="املأ النموذج وأرسله عبر واتساب. نعود إليك خلال يوم عمل واحد لتحديد موعد.",
    form_pr=["مجانية ودون التزام بالشراء", "نزورك في شانلي أورفا وإسطنبول", "عبر الإنترنت أو الهاتف في كل مكان آخر", "30 دقيقة"],
    f_ad="الاسم الكامل", f_is="اسم النشاط التجاري", f_sek="القطاع", f_sec="اختر", f_sehir="المدينة", f_sehir_ph="مثلًا: الرياض", f_diger="أخرى",
    f_sekil="طريقة الاستشارة", f_sekiller=["زيارة مقر عملي", "عبر الإنترنت", "بالهاتف"],
    f_zaman="ما المهمة التي تستهلك أكثر وقتك؟", f_zaman_ph="مثلًا: لا نلحق بالرد على أسئلة الأسعار عبر واتساب مساءً.",
    f_err="يرجى كتابة الاسم واسم النشاط التجاري.", f_send="أرسل عبر واتساب ›", f_small="لا تُحفظ بياناتك في الموقع؛ تصلنا فقط كرسالة واتساب.",
    wa_lines=["مرحبًا بلال، أرغب في استشارة مجانية في الذكاء الاصطناعي لعملي.", "الاسم: ", "النشاط التجاري: ", "القطاع: ", "المدينة: ", "طريقة الاستشارة: ", "المهمة التي تستهلك أكثر وقتنا: "],
    sss_eyebrow="الأسئلة الشائعة", sss_h2="أسئلة قد تخطر ببالك.",
    sss=[("هل الاستشارة مجانية فعلًا؟", "نعم. خلال 30 دقيقة نستمع إلى عملك ونترك لك 3 أفكار تطبّقها فورًا. والاستمرار بعدها قرارك وحدك."),
         ("لست تقنيًا، هل أستطيع الاستخدام؟", "نعم. نحن نتولّى الإعداد ونجعل الاستخدام بسهولة كتابة رسالة على هاتفك."),
         ("هل سيحلّ محل موظفي؟", "لا. يتولّى أعمالهم المتكررة ويمنحهم وقتًا للعملاء والمبيعات."),
         ("ما الأدوات التي تستخدمونها؟", "نختار بحسب المهمة: Claude وChatGPT وGemini للكتابة والردود، وn8n للأتمتة، وWhatsApp Business لرسائل العملاء. تُفتح الحسابات باسم عملك."),
         ("هل ستخبرونني إن لم أكن بحاجة إليه؟", "نعم. إن لم يكن الذكاء الاصطناعي مفيدًا لمهمة ما، أو كان الوقت مبكرًا، نقول ذلك بوضوح."),
         ("كم تكلّف مرحلة التشخيص والمراحل التالية؟", "يختلف ذلك بحسب حجم عملك ونطاقه. تحصل على عرض مكتوب في نهاية الاستشارة المجانية. وإذا انتقلت إلى الدعم الشهري أو مشروع التحوّل خلال 30 يومًا من التشخيص، تُخصم رسومه من فاتورتك الأولى."),
         ("هل بياناتي آمنة؟", "تُفتح الحسابات باسم عملك وتبقى البيانات لديك. ونتفق معك مسبقًا على المعلومات التي لا تدخل الأدوات أبدًا."),
         ("هل اشتراكات أدوات الذكاء الاصطناعي مشمولة؟", "لا. اشتراكات أدوات مثل ChatGPT وClaude تُفتح باسم عملك وتُدفع بشكل منفصل. ولمعظمها نسخ مجانية أيضًا، ونختار معك الأنسب."),
         ("أين تعملون؟", "نزور الأعمال في شانلي أورفا وإسطنبول، وفي كل مكان آخر تكون الاستشارة والدعم عبر الإنترنت. المراسلة بالعربية متاحة كتابيًا."),
         ("متى أرى النتائج؟", "في نهاية التشخيص تُسلَّم 3 أوامر جاهزة تعمل، فتبدأ استخدامها من الأسبوع الأول.")],
    cta_eyebrow="الخطوة الأولى", cta_h2="أفكار ذكاء اصطناعي خاصة بعملك، خلال 30 دقيقة.",
    cta_lead="الاستشارة الأولى مجانية، ويتبعها عرض مكتوب للتشخيص والمراحل التالية.",
    cta_btn="اطلب استشارة مجانية ↗", cta_wa="واتساب ↗",
    wa_short="مرحبًا بلال، أرغب في استشارة مجانية في الذكاء الاصطناعي لعملي.",
    ld_name="استشارات الذكاء الاصطناعي", ld_type="استشارات وإعداد الذكاء الاصطناعي", ld_cat="مراحل الاستشارة",
)

CURRENCIES = ["TRY", "USD", "EUR", "SAR", "AED", "GBP"]
CALC_DEFAULT = {"TRY": 500, "USD": 50, "EUR": 50, "SAR": 200, "AED": 200, "GBP": 40}
NUMLOC = {"tr": "tr-TR", "en": "en-US", "ar": "ar-u-nu-latn"}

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
.yz-sec{padding-block:clamp(64px,8vw,120px);border-top:1px solid var(--line);scroll-margin-top:64px}
.yz-sec h2{font-size:clamp(32px,3.6vw,54px);line-height:1.05;letter-spacing:-.02em;margin:0;max-width:18em}
.yz-sec h2 .sub{display:block;font-size:.42em;line-height:1.4;color:var(--mute);letter-spacing:0;margin-top:14px;font-family:var(--sans);font-weight:400;max-width:44em}
.yz-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:40px}
.yz-card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:24px;box-shadow:inset 0 1px 0 rgba(240,186,198,.14)}
.yz-card .yi{display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:var(--metal);color:#ffd9e0;margin-bottom:16px}
.yz-card h3{font-size:21px;margin:0 0 8px}
.yz-card p{margin:0;color:var(--mute);font-size:15px}
.yz-kol{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:40px}
.yz-kol a{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:24px;overflow:hidden;text-decoration:none;color:var(--ink);box-shadow:inset 0 1px 0 rgba(240,186,198,.16);transition:box-shadow .25s,border-color .25s}
.yz-kol a:hover{border-color:rgba(176,120,132,.45);box-shadow:inset 0 1px 0 rgba(255,210,220,.38),0 0 0 1px rgba(176,120,132,.35),0 0 32px rgba(122,40,58,.45)}
.yz-kol figure{margin:0;position:relative;overflow:hidden;aspect-ratio:4/3;background:#141517}
.yz-kol img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
.yz-kol a:hover img{transform:scale(1.05)}
.yz-kol figcaption{position:absolute;inset-inline-start:12px;bottom:12px;padding:8px 11px;border-radius:10px;background:rgba(9,10,10,.72);backdrop-filter:blur(8px);font:600 12px/1.2 var(--sans);color:#e7e7ea}
.yz-kol .kb{display:flex;flex-direction:column;gap:8px;padding:20px 22px 22px;flex:1}
.yz-kol h3{font-size:24px;line-height:1.1;margin:0}
.yz-kol p{margin:0;color:var(--mute);font-size:15px}
.yz-kol .go{margin-top:auto;padding-top:10px;display:inline-flex;align-items:center;gap:8px;font:600 14px/1 var(--sans);color:#f0c3cc}
.yz-kol .go svg{transition:transform .2s}
.yz-kol a:hover .go svg{transform:translateX(4px)}
[dir=rtl] .yz-kol .go svg,[dir=rtl] .yz-more svg{transform:scaleX(-1)}
[dir=rtl] .yz-kol a:hover .go svg{transform:scaleX(-1) translateX(4px)}
.yz-why{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:40px}
.yz-why div{border-top:1px solid rgba(240,186,198,.4);padding-top:20px}
.yz-why b{display:block;font:600 clamp(22px,2vw,28px)/1.15 var(--serif);margin-bottom:10px}
.yz-why p{margin:0;color:var(--mute);font-size:15px}
.yz-hz{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:40px}
.yz-hz article{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden;box-shadow:inset 0 1px 0 rgba(240,186,198,.14)}
.yz-hz figure{margin:0;position:relative;aspect-ratio:1/.8;background:#141517;overflow:hidden}
.yz-hz figure img{width:100%;height:100%;object-fit:cover}
.yz-hz figure::after{content:"";position:absolute;inset:auto 0 0;height:55%;background:linear-gradient(transparent,rgba(18,19,20,.95))}
.yz-hz .yi{position:absolute;inset-inline-start:14px;bottom:12px;z-index:1;display:grid;place-items:center;width:40px;height:40px;border-radius:12px;background:var(--metal);color:#ffd9e0;box-shadow:0 0 18px rgba(222,96,128,.45)}
.yz-hz .hb{display:flex;flex-direction:column;gap:8px;padding:16px 18px 18px;flex:1}
.yz-hz h3{font-size:19px;line-height:1.2;margin:0}
.yz-hz p{margin:0;color:var(--mute);font-size:14.5px}
.yz-chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto;padding-top:6px;align-items:center}
.yz-chips small{font:600 11px/1 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:#c9a9b0;margin-inline-end:2px}
.yz-chips span{font:600 12px/1 var(--sans);padding:6px 9px;border-radius:999px;background:rgba(214,225,255,.06);border:1px solid rgba(255,255,255,.08);color:#dcdce0}
.yz-panel{margin-top:16px;background:var(--card);border:1px solid var(--line);border-radius:24px;padding:clamp(20px,2.6vw,32px);box-shadow:inset 0 1px 0 rgba(240,186,198,.14)}
.yz-panel>h3{font-size:22px;margin:0}
.yz-panel>p{margin:8px 0 0;color:var(--mute);font-size:15px;max-width:70ch}
.yz-list{list-style:none;margin:22px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.yz-list li{display:flex;gap:12px;align-items:flex-start;padding:14px;border-radius:16px;background:rgba(0,0,0,.28);border:1px solid rgba(255,255,255,.06)}
.yz-list li>svg{flex:none;color:#f0b9c4;margin-top:2px}
.yz-list b{display:block;font:600 15px/1.3 var(--sans);margin-bottom:4px}
.yz-list span{color:var(--mute);font-size:14px;line-height:1.45}
.yz-panel.kur{border-color:rgba(240,186,198,.24);background:radial-gradient(70% 120% at 100% 100%,rgba(94,30,42,.5),transparent 62%),var(--card)}
.yz-panel.kur .yz-list li>svg{color:var(--lime)}
.yz-sek{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:40px}
.yz-sek article{display:flex;flex-direction:column;gap:12px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px 22px}
.yz-sek b{font:600 17px/1.2 var(--serif)}
.yz-sek q{display:block;quotes:none;position:relative;padding-inline-start:16px;border-inline-start:2px solid rgba(240,185,196,.55);color:#e6e6ea;font-size:15px;line-height:1.5}
.yz-sek span{margin-top:auto;color:var(--mute);font-size:13.5px;padding-top:10px;border-top:1px solid var(--line)}
.yz-eg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:40px}
.yz-eg article{display:flex;flex-direction:column;gap:10px;background:var(--card);border:1px solid var(--line);border-radius:20px;padding:22px;box-shadow:inset 0 1px 0 rgba(240,186,198,.14)}
.yz-eg .yi{display:grid;place-items:center;width:40px;height:40px;border-radius:12px;background:var(--metal);color:#ffd9e0}
.yz-eg h3{font-size:20px;line-height:1.15;margin:4px 0 0}
.yz-eg .d{display:flex;gap:7px;align-items:flex-start;font-size:13px;color:#c9a9b0;margin:0}
.yz-eg .d svg{flex:none;margin-top:1px}
.yz-eg .o{margin-top:4px;padding-top:12px;border-top:1px solid var(--line);color:#dcdce0;font-size:14.5px}
.yz-eg .o small{display:block;font:700 11px/1 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--lime);margin-bottom:8px}
.yz-eg .yz-chips span.st{border-color:rgba(200,245,74,.5);color:#eaffb0}
.yz-egfoot{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px 24px;align-items:center;margin-top:18px;color:var(--mute);font-size:14px}
.yz-more{display:inline-flex;align-items:center;gap:8px;color:#f0c3cc;font:600 14px/1 var(--sans);text-decoration:none}
.yz-more:hover{color:#fff}
.yz-calc{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:16px;margin-top:40px;align-items:stretch}
.yz-calc form{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:clamp(20px,2.6vw,30px);display:grid;gap:18px;box-shadow:inset 0 1px 0 rgba(240,186,198,.14)}
.yz-calc label{display:grid;gap:10px;font:600 14px/1.35 var(--sans);color:#d9d9de}
.yz-calc .row{display:grid;grid-template-columns:minmax(0,1fr) 92px;gap:12px;align-items:center}
.yz-calc input[type=range]{width:100%;accent-color:#e9a3b3;height:28px}
.yz-calc input[type=number],.yz-calc select{width:100%;font:600 15px/1.2 var(--sans);color:var(--ink);background:#0c0d0d;border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:11px 12px;text-align:center}
.yz-calc input[type=number]:focus,.yz-calc select:focus{outline:0;border-color:#d6a1ab;box-shadow:0 0 0 3px rgba(214,161,171,.2)}
.yz-calc .two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}
.yz-res{position:relative;overflow:hidden;display:flex;flex-direction:column;justify-content:center;gap:10px;border-radius:24px;padding:clamp(24px,3vw,40px);border:1px solid rgba(240,186,198,.24);background:radial-gradient(60% 90% at 18% 110%,rgba(255,90,60,.35),transparent 70%),radial-gradient(60% 90% at 86% 110%,rgba(226,76,242,.3),transparent 70%),#140d11;box-shadow:inset 0 1px 0 rgba(240,186,198,.2),0 0 60px rgba(122,40,58,.25)}
.yz-res small{font:700 11.5px/1 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:#f0c3cc}
.yz-res output{display:block;font:600 clamp(40px,5vw,68px)/1 var(--serif);letter-spacing:-.02em;background:linear-gradient(90deg,#fff,#f3c2cd);-webkit-background-clip:text;background-clip:text;color:transparent;font-variant-numeric:tabular-nums}
.yz-res .sub2{display:flex;flex-wrap:wrap;gap:8px 18px;color:#dcdce0;font-size:14.5px}
.yz-res .sub2 b{font-weight:700;color:#fff}
.yz-res p{margin:4px 0 0;color:var(--mute);font-size:13.5px;max-width:52ch}
.yz-res .box{align-self:flex-start;margin-top:8px;border-radius:999px;cursor:pointer;background:transparent;font-family:var(--sans)}
.yz-steps{list-style:none;margin:44px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;position:relative}
.yz-step{position:relative;display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:22px;padding:24px 22px 22px;box-shadow:inset 0 1px 0 rgba(240,186,198,.14);scroll-margin-top:80px}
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
.yz-stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:40px}
.yz-stats div{padding:22px 22px 20px;border-radius:20px;background:var(--card);border:1px solid var(--line);box-shadow:inset 0 1px 0 rgba(240,186,198,.14)}
.yz-stats b{display:block;font:600 clamp(34px,3.4vw,50px)/1 var(--serif);letter-spacing:-.02em;background:linear-gradient(90deg,#fff,#e9b7c1);-webkit-background-clip:text;background-clip:text;color:transparent}
.yz-stats span{display:block;margin-top:10px;color:var(--mute);font-size:14px}
.yz-pr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:14px}
.yz-pr>div{display:flex;gap:14px;align-items:flex-start;padding:20px 22px;border-radius:20px;border:1px solid rgba(200,245,74,.22);background:rgba(200,245,74,.03)}
.yz-pr svg{flex:none;color:var(--lime);margin-top:2px}
.yz-pr b{display:block;font:600 16px/1.3 var(--sans);margin-bottom:6px}
.yz-pr p{margin:0;color:var(--mute);font-size:14.5px}
.yz-vaka{margin-top:14px;padding:22px 24px;border-radius:20px;background:var(--card);border:1px solid rgba(240,186,198,.24)}
.yz-vaka small{font:700 11px/1 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--lime)}
.yz-vaka h3{font-size:20px;margin:10px 0 6px}.yz-vaka p{margin:0;color:var(--mute)}.yz-vaka b{color:#fff}
.yz-gvfoot{margin-top:18px}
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
[dir=rtl] .yz-hero h1,[dir=rtl] .yz-sec h2{letter-spacing:0;line-height:1.2}
[dir=rtl] .yz-step::after{background:linear-gradient(270deg,rgba(240,185,196,.7),rgba(240,185,196,.1))}
@media (max-width:1180px){.yz-steps,.yz-hz,.yz-eg{grid-template-columns:repeat(2,minmax(0,1fr))}.yz-step::after{display:none}.yz-list{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:980px){.yz-hero .wrap,.yz-form,.yz-calc{grid-template-columns:minmax(0,1fr)}.yz-3,.yz-why,.yz-kol,.yz-pr{grid-template-columns:minmax(0,1fr)}.yz-sek,.yz-stats{grid-template-columns:repeat(2,minmax(0,1fr))}.yz-flow{grid-template-columns:repeat(2,minmax(0,1fr))}.yz-kol figure{aspect-ratio:16/9}}
@media (max-width:600px){.yz-steps,.yz-sek,.yz-flow,.yz-hz,.yz-eg,.yz-list{grid-template-columns:minmax(0,1fr)}.yz-form form{grid-template-columns:minmax(0,1fr)}.yz-seg{grid-template-columns:minmax(0,1fr)}.yz-hero{padding-top:calc(64px + 36px)}.yz-calc .two{grid-template-columns:minmax(0,1fr)}.yz-hz figure{aspect-ratio:16/10}}
@media (prefers-reduced-motion:reduce){.yz-kol img,.yz-kol .go svg{transition:none}}
</style>
"""


def js(L, lang):
    wa = json.dumps(L["wa_lines"], ensure_ascii=False)
    return """<script>
{
  const W = """ + wa + """;
  const f = document.getElementById('yzform');
  if (f) f.addEventListener('submit', ev => {
    ev.preventDefault();
    const v = n => (f.elements[n] && f.elements[n].value || '').trim();
    const err = document.getElementById('yzerr');
    if (!v('ad') || !v('isletme')) { err.hidden = false; (v('ad') ? f.elements.isletme : f.elements.ad).focus(); return; }
    err.hidden = true;
    const satir = [W[0], '', W[1] + v('ad'), W[2] + v('isletme'),
      v('sektor') ? W[3] + v('sektor') : '', v('sehir') ? W[4] + v('sehir') : '',
      W[5] + v('sekil'), v('is') ? W[6] + v('is') : ''].filter((s, i) => s || i === 1);
    window.open('""" + WA + """?text=' + encodeURIComponent(satir.join('\\n')), '_blank', 'noopener');
  });
  const c = document.getElementById('yzcalc');
  if (c) {
    const DEF = """ + json.dumps(CALC_DEFAULT) + """, LOC = '""" + NUMLOC[lang] + """', MSG = """ + json.dumps(L["calc_msg"], ensure_ascii=False) + """;
    const out = document.getElementById('yzk'), yr = document.getElementById('yzy'), sl = document.getElementById('yzs');
    const num = n => Math.max(0, parseFloat(c.elements[n].value) || 0);
    const money = (x, cur) => { try { return new Intl.NumberFormat(LOC, {style: 'currency', currency: cur, maximumFractionDigits: 0}).format(x); } catch (e) { return Math.round(x) + ' ' + cur; } };
    let last = '';
    const calc = () => {
      const m = num('m'), o = Math.min(100, num('o')), t = num('t'), d = Math.min(31, num('d')), cur = c.elements.cur.value;
      const sat = m * d * o / 100, k = sat * t;
      out.textContent = money(k, cur); yr.textContent = money(k * 12, cur);
      sl.textContent = new Intl.NumberFormat(LOC, {maximumFractionDigits: 0}).format(sat);
      last = MSG.replace('{m}', m).replace('{k}', money(k, cur));
    };
    c.querySelectorAll('[data-pair]').forEach(r => {
      const n = c.elements[r.dataset.pair];
      r.addEventListener('input', () => { n.value = r.value; calc(); });
      n.addEventListener('input', () => { r.value = n.value; calc(); });
    });
    c.elements.cur.addEventListener('change', () => { const t = DEF[c.elements.cur.value]; c.elements.t.value = t; c.querySelector('[data-pair=t]').value = t; calc(); });
    c.addEventListener('submit', ev => ev.preventDefault());
    document.getElementById('yzcalcgo').addEventListener('click', () => {
      const ta = f && f.elements.is; if (ta) ta.value = (ta.value ? ta.value + '\\n' : '') + last;
      document.getElementById('basvuru').scrollIntoView({behavior: 'smooth'}); setTimeout(() => f && f.elements.ad.focus({preventScroll: true}), 600);
    });
    calc();
  }
}
</script>
"""


def li(x, s=16):
    return f'<li>{ICON(I_CHECK, s)}{e(x)}</li>'


def asamalar_html(L):
    out = []
    for key, n, h, tag, dur, p, items in L["asamalar"]:
        hi = key == "ucretsiz"
        go = (f'<div class="go"><a class="box solid" href="#basvuru">{e(L["asama_go"])}</a></div>' if hi
              else f'<div class="go"><small>{e(L["asama_small"])}</small></div>')
        out.append(f'''
      <li class="yz-step{" hi" if hi else ""}" id="asama-{key}">
        <span class="n">{n}</span><span class="t">{e(tag)}</span>
        <h3>{e(h)}</h3><p class="d">{e(dur)}</p>
        <p>{e(p)}</p>
        <ul>{"".join(li(x) for x in items)}</ul>{go}
      </li>''')
    return "".join(out)


def chips(items, label=None, star=None):
    lab = f"<small>{e(label)}</small>" if label else ""
    return '<div class="yz-chips">' + lab + "".join(
        f'<span{" class=st" if star and i == 0 else ""}>{e(x)}</span>' for i, x in enumerate(items)) + "</div>"


def main_html(L, lang):
    arrow = ICON(I_ARROW, 16)
    kol = "".join(f'''
      <a href="{h}" id="kol-{k}"><figure><img src="/assets/yz/{img}" alt="" loading="lazy" width="1200" height="900"><figcaption>{e(who)}</figcaption></figure>
        <div class="kb"><h3>{e(t)}</h3><p>{e(p)}</p><span class="go">{e(go)} {arrow}</span></div></a>''' for k, img, who, t, p, go, h in L["kol"])
    hz = "".join(f'''
      <article><figure><img src="/assets/yz/{img}" alt="" loading="lazy" width="1000" height="750"><span class="yi">{ICON(ic)}</span></figure>
        <div class="hb"><h3>{e(t)}</h3><p>{e(p)}</p>{chips(w, L["hz_who"])}</div></article>''' for img, ic, t, p, w in L["hz"])
    allh = "".join(f"<li>{ICON(ic)}<div><b>{e(t)}</b><span>{e(p)}</span></div></li>" for ic, t, p in L["all"])
    kur = "".join(f"<li>{ICON(I_CHECK)}<div><b>{e(t)}</b><span>{e(p)}</span></div></li>" for t, p in L["kur"])
    sek = "".join(f'<article><b>{e(a)}</b><q>{e(s)}</q><span>{e(t)}</span></article>' for a, s, t in L["sek"])
    eg_ic = [I_CAP, I_USERS, I_FLOW, I_BOOK]
    eg = "".join(f'''
      <article><span class="yi">{ICON(eg_ic[i])}</span><h3>{e(t)}</h3><p class="d">{ICON(I_CLOCK, 14)}{e(d)}</p>
        <div class="o"><small>{e(L["eg_out"])}</small>{e(o)}</div>{chips(c, star=True) if c else ""}</article>''' for i, (t, d, o, c) in enumerate(L["eg"]))
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in L["sss"])
    sek_opts = "".join(f"<option>{e(a)}</option>" for a, _, _ in L["sek"]) + f"<option>{e(L['f_diger'])}</option>"
    seg = "".join(f'<label><input type="radio" name="sekil" value="{e(s)}"{" checked" if i == 0 else ""}><span>{e(s)}</span></label>' for i, s in enumerate(L["f_sekiller"]))
    stats = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in L["gv_stats"])
    pr = "".join(f"<div>{ICON(ic, 20)}<div><b>{e(t)}</b><p>{e(p)}</p></div></div>" for ic, t, p in L["gv_pr"])
    vaka = ""
    if VAKA and VAKA.get(lang):
        vt, vp, vr = VAKA[lang]
        vaka = f'<div class="yz-vaka"><small>{e(L["vaka_tag"])}</small><h3>{e(vt)}</h3><p>{e(vp)} <b>{e(vr)}</b></p></div>'
    cl = L["calc_l"]
    cur0 = L["cur_default"]
    curopts = "".join(f'<option{" selected" if c == cur0 else ""}>{c}</option>' for c in CURRENCIES)
    t0 = CALC_DEFAULT[cur0]
    rng = lambda n, v, mn, mx, st=1: f'<div class="row"><input type="range" data-pair="{n}" min="{mn}" max="{mx}" step="{st}" value="{v}" aria-hidden="true" tabindex="-1"><input type="number" name="{n}" min="0" max="{mx * 10}" step="{st}" value="{v}" inputmode="decimal"></div>'
    wa_msg = WA + "?text=" + __import__("urllib.parse").parse.quote(L["wa_short"])
    p0 = L["asamalar"][0]
    return f"""<main>
<section class="yz-hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">{e(L["hero_eyebrow"])}</p>
      <h1>{L["hero_h1"]}</h1>
      <p class="lead">{e(L["hero_lead"])}</p>
      <div class="yz-acts"><a class="box solid" href="#basvuru">{e(L["hero_btn1"])}</a><a class="box" href="#ne-kuruyoruz">{e(L["hero_btn2"])}</a></div>
      <div class="yz-badges">{"".join(f"<span>{ICON(I_CHECK, 14)}{e(b)}</span>" for b in L["hero_badges"])}</div>
    </div>
    <div class="yz-hcard"><img src="{IMG}" alt="{e(L["img_alt"])}" width="1200" height="670">
      <div><span class="yz-free">{e(L["free"])}</span><b>{e(L["hero_card_t"])}</b><p>{e(L["hero_card_p"])}</p></div>
    </div>
  </div>
</section>

<section class="yz-sec" id="nedir">
  <div class="wrap">
    <p class="eyebrow">{e(L["nedir_eyebrow"])}</p>
    <h2>{e(L["nedir_h2"])}<span class="sub">{e(L["nedir_sub"])}</span></h2>
    <div class="yz-3">{"".join(f'<div class="yz-card"><span class="yi">{ICON(ic)}</span><h3>{e(t)}</h3><p>{e(p)}</p></div>' for ic, (t, p) in zip([I_PEN, I_CHAT, I_IMG], L["nedir"]))}</div>
  </div>
</section>

<section class="yz-sec" id="ne-kuruyoruz">
  <div class="wrap">
    <p class="eyebrow">{e(L["kol_eyebrow"])}</p>
    <h2>{e(L["kol_h2"])}<span class="sub">{e(L["kol_sub"])}</span></h2>
    <div class="yz-kol">{kol}
    </div>
  </div>
</section>

<section class="yz-sec" id="neden">
  <div class="wrap">
    <p class="eyebrow">{e(L["neden_eyebrow"])}</p>
    <h2>{e(L["neden_h2"])}</h2>
    <div class="yz-why">{"".join(f"<div><b>{e(t)}</b><p>{e(p)}</p></div>" for t, p in L["neden"])}</div>
  </div>
</section>

<section class="yz-sec" id="hizmetler">
  <div class="wrap">
    <p class="eyebrow">{e(L["hz_eyebrow"])}</p>
    <h2>{e(L["hz_h2"])}<span class="sub">{e(L["hz_sub"])}</span></h2>
    <div class="yz-hz">{hz}
    </div>
    <div class="yz-panel" id="tum-hizmetler"><h3>{e(L["all_h"])}</h3><ul class="yz-list">{allh}</ul></div>
    <div class="yz-panel kur" id="kurumsal"><h3>{e(L["kur_h"])}</h3><p>{e(L["kur_sub"])}</p><ul class="yz-list">{kur}</ul></div>
  </div>
</section>

<section class="yz-sec" id="sektorler">
  <div class="wrap">
    <p class="eyebrow">{e(L["sek_eyebrow"])}</p>
    <h2>{e(L["sek_h2"])}<span class="sub">{e(L["sek_sub"])}</span></h2>
    <div class="yz-sek">{sek}</div>
  </div>
</section>

<section class="yz-sec" id="egitim">
  <div class="wrap">
    <p class="eyebrow">{e(L["eg_eyebrow"])}</p>
    <h2>{e(L["eg_h2"])}<span class="sub">{e(L["eg_sub"])}</span></h2>
    <div class="yz-eg">{eg}
    </div>
    <div class="yz-egfoot"><span>{e(L["eg_star"])}</span><a class="yz-more" href="{L["eg_href"]}">{e(L["eg_link"])} {arrow}</a></div>
  </div>
</section>

<section class="yz-sec" id="hesapla">
  <div class="wrap">
    <p class="eyebrow">{e(L["calc_eyebrow"])}</p>
    <h2>{e(L["calc_h2"])}<span class="sub">{e(L["calc_sub"])}</span></h2>
    <div class="yz-calc">
      <form id="yzcalc" novalidate>
        <label>{e(cl[0])}{rng("m", 5, 0, 100)}</label>
        <label>{e(cl[1])} (%){rng("o", 20, 0, 100)}</label>
        <div class="two">
          <label>{e(cl[2])}{rng("t", t0, 0, t0 * 20, 1)}</label>
          <label>{e(cl[4])}<select name="cur">{curopts}</select></label>
        </div>
        <label>{e(cl[3])}{rng("d", 26, 1, 31)}</label>
      </form>
      <div class="yz-res" aria-live="polite">
        <small>{e(L["calc_res"])}</small>
        <output id="yzk">–</output>
        <div class="sub2"><span>{e(L["calc_year"])} <b id="yzy">–</b></span><span><b id="yzs">–</b> {e(L["calc_sale"])}</span></div>
        <p>{e(L["calc_note"])}</p>
        <button type="button" class="box" id="yzcalcgo">{e(L["calc_btn"])}</button>
      </div>
    </div>
  </div>
</section>

<section class="yz-sec" id="asamalar">
  <div class="wrap">
    <p class="eyebrow">{e(L["asama_eyebrow"])}</p>
    <h2>{e(L["asama_h2"])}<span class="sub">{e(L["asama_sub"])}</span></h2>
    <ol class="yz-steps">{asamalar_html(L)}
    </ol>
    <p class="yz-note">{e(L["asama_note"])}</p>
  </div>
</section>

<section class="yz-sec" id="gorusme">
  <div class="wrap">
    <p class="eyebrow">{e(L["gor_eyebrow"])}</p>
    <h2>{e(L["gor_h2"])}</h2>
    <ol class="yz-flow">{"".join(f"<li><h3>{e(t)}</h3><p>{e(p)}</p></li>" for t, p in L["gor"])}</ol>
  </div>
</section>

<section class="yz-sec" id="guven">
  <div class="wrap">
    <p class="eyebrow">{e(L["gv_eyebrow"])}</p>
    <h2>{e(L["gv_h2"])}<span class="sub">{e(L["gv_sub"])}</span></h2>
    <div class="yz-stats">{stats}</div>
    <div class="yz-pr">{pr}</div>{vaka}
    <div class="yz-gvfoot"><a class="yz-more" href="{L["gv_ref_href"]}">{e(L["gv_ref"])} {arrow}</a></div>
  </div>
</section>

<section class="yz-sec" id="basvuru">
  <div class="wrap yz-form">
    <div>
      <p class="eyebrow">{e(L["form_eyebrow"])}</p>
      <h2>{e(L["form_h2"])}<span class="sub">{e(L["form_sub"])}</span></h2>
      <ul class="yz-promise">{"".join(f"<li>{ICON(I_CLOCK if i == 3 else I_CHECK)}{e(x)}</li>" for i, x in enumerate(L["form_pr"]))}</ul>
    </div>
    <form id="yzform" novalidate>
      <label>{e(L["f_ad"])}<input name="ad" autocomplete="name" required></label>
      <label>{e(L["f_is"])}<input name="isletme" autocomplete="organization" required></label>
      <label>{e(L["f_sek"])}<select name="sektor"><option value="">{e(L["f_sec"])}</option>{sek_opts}</select></label>
      <label>{e(L["f_sehir"])}<input name="sehir" autocomplete="address-level2" placeholder="{e(L["f_sehir_ph"])}"></label>
      <fieldset><legend>{e(L["f_sekil"])}</legend>
        <div class="yz-seg">{seg}</div>
      </fieldset>
      <label class="w">{e(L["f_zaman"])} <textarea name="is" placeholder="{e(L["f_zaman_ph"])}"></textarea></label>
      <p class="yz-err" id="yzerr" hidden>{e(L["f_err"])}</p>
      <div class="send-row"><button type="submit" class="box solid">{e(L["f_send"])}</button><small>{e(L["f_small"])}</small></div>
    </form>
  </div>
</section>

<section class="yz-sec" id="sss">
  <div class="wrap">
    <p class="eyebrow">{e(L["sss_eyebrow"])}</p>
    <h2>{e(L["sss_h2"])}</h2>
    <div class="yz-faq">{faq}</div>
  </div>
</section>

<section class="band" id="start">
  <div class="wrap cta">
    <div>
      <p class="eyebrow">{e(L["cta_eyebrow"])}</p>
      <h2>{e(L["cta_h2"])}</h2>
      <p class="lead" style="margin-top:22px">{e(L["cta_lead"])}</p>
    </div>
    <div class="ctas" style="margin-top:0">
      <a class="box solid" href="#basvuru">{e(L["cta_btn"])}</a>
      <a class="box" href="{wa_msg}">{e(L["cta_wa"])}</a>
    </div>
  </div>
</section>
</main>"""


def jsonld(L, lang):
    url = BASE + PATHS[lang]
    faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["sss"]]}
    offers = [{"@type": "Offer", "name": a[2], "price": "0", "priceCurrency": "TRY"} if a[0] == "ucretsiz" else {"@type": "Offer", "name": a[2]} for a in L["asamalar"]]
    offers += [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": h[2]}} for h in L["hz"]]
    svc = {"@type": "Service", "name": L["ld_name"], "serviceType": L["ld_type"],
           "provider": {"@id": BASE + "/#bilal"}, "areaServed": [{"@type": "City", "name": "Şanlıurfa"}, {"@type": "City", "name": "İstanbul"}, {"@type": "Country", "name": "Türkiye"}],
           "url": url, "inLanguage": lang,
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": L["ld_cat"], "itemListElement": offers}}
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [svc, faq]}, ensure_ascii=False) + "</script>\n"


MENU_A, MENU_B = "<!--yzd:basla-->", "<!--yzd:bitir-->"
GROUP_BEFORE = {"en": '<p class="sg">Training</p>', "ar": '<p class="sg">التدريب</p>'}


def menu_link(lang, on):
    L = T[lang]
    cur = ' aria-current="page"' if on else ""
    return (MENU_A + f'<p class="sg">{L["menu_group"]}</p>\n  <a class="si feat{" on" if on else ""}" href="{PATHS[lang]}"{cur}><span class="fi">{ICON(I_BOT)}</span>'
            f'<span style="flex:1 1 auto;min-width:0;line-height:1.2">{L["menu_item"]}</span><em style="flex:none">{L["menu_new"]}</em></a>\n  ' + MENU_B)


def strip_menu(s):
    return re.sub(re.escape(MENU_A) + r".*?" + re.escape(MENU_B), "", s, flags=re.S)


def add_menu(s, lang, on=False):
    s = strip_menu(s)
    return s.replace(GROUP_BEFORE[lang], menu_link(lang, on) + GROUP_BEFORE[lang])


def page(lang):
    L = T[lang]
    url = BASE + PATHS[lang]
    src = (ROOT / SHELL[lang]).read_text(encoding="utf-8")
    src = site_ekler.clean(src)
    src = strip_menu(src)
    he = src.index("</head>"); head = src[:he]
    head = re.sub(r"<title>.*?</title>", f"<title>{e(L['title'])}</title>", head)
    for prop in ('name="description"', 'property="og:description"'):
        head = re.sub(rf'(<meta {prop} content=")[^"]*', lambda m: m.group(1) + e(L["desc"]), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e(L["title"]), head)
    head = head.replace(BASE + "/assets/og.jpg", BASE + IMG)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', head)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', "", head)
    alts = "".join(f'<link rel="alternate" hreflang="{k}" href="{BASE + v}">\n' for k, v in PATHS.items())
    alts += f'<link rel="alternate" hreflang="x-default" href="{BASE + PATHS["en"]}">\n'
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", head, flags=re.S)
    head = head.replace(f'<link rel="canonical" href="{url}">', f'<link rel="canonical" href="{url}">\n' + alts.rstrip("\n"), 1)
    head += jsonld(L, lang)
    body = src[he:]
    a = body.index("<main>"); b = body.index("</main>") + len("</main>")
    body = body[:a] + main_html(L, lang) + body[b:]
    body = re.sub(r'<a class="si on" href="([^"]*)" aria-current="page">', r'<a class="si" href="\1">', body)
    body = re.sub(r'<!--yz:ana-->.*?<!--/yz:ana-->\n?', "", body, flags=re.S)
    body = re.sub(r'<a class="btn pink" href="#start">[^<]*', f'<a class="btn pink" href="#basvuru">{e(L["nav_btn"])} ', body)
    for ph in ("Projeni bir cümleyle anlat…", "Describe your project…", "صف مشروعك في جملة…"):
        body = body.replace(f'placeholder="{ph}"', f'placeholder="{e(L["floating"])}"')
    body = re.sub(r'href="[^"]*" hreflang="(en|tr|ar)"', lambda m: f'href="{PATHS[m.group(1)]}" hreflang="{m.group(1)}"', body)
    if lang in GROUP_BEFORE:
        body = add_menu(body, lang, on=True)
    return head + body.replace("</body>", CSS + js(L, lang) + "</body>", 1)


# --------------------------------------------------------------------------- TR ana sayfa alanı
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
        for a in T["tr"]["asamalar"])
    return (HOME_A + f"""
<section class="osec" id="yapay-zeka">
  <article class="yzh">
    <div>
      <p class="tag">Yeni · Yapay Zekâ Danışmanlığı</p>
      <h2>Dört adımda yapay zekâ. İlk adım ücretsiz.</h2>
      <p>Mesajlar, teklifler, içerik ve raporlar: tekrar eden işleri yapay zekâya devredin. İşletmenize gelir, dinler, hemen uygulanabilecek 3 fikir bırakırız.</p>
      <ol>{steps}</ol>
      <div class="acts"><a class="btn pink" href="/tr/yapay-zeka/#basvuru">Ücretsiz görüşme iste <span aria-hidden="true">›</span></a><a class="btn soft" href="/tr/yapay-zeka/">Nasıl çalışıyor</a></div>
    </div>
    <figure><img src="{IMG}" alt="" loading="lazy" width="1200" height="670"><figcaption><em>Ücretsiz</em>30 dk ön görüşme</figcaption></figure>
  </article>
</section>
""" + HOME_CSS + HOME_B + "\n")


def home_patch():
    f = ROOT / "tr/index.html"; t = f.read_text(encoding="utf-8")
    t = re.sub(r"\n?" + re.escape(HOME_A) + r".*?" + re.escape(HOME_B) + r"\n?", "", t, flags=re.S)
    i = t.index("</section>", t.index('<section class="ohero">')) + len("</section>\n")
    t = t[:i] + "\n" + home_block() + t[i:]
    opt = "<option>Yapay zekâ danışmanlığı</option>"
    if opt not in t:
        t = t.replace("<option>Claude Eğitimi</option></select>", "<option>Claude Eğitimi</option>" + opt + "</select>", 1)
    sug = '<button type="button" data-fill="İşletmeme yapay zekâ kur" data-svc="Yapay zekâ danışmanlığı">'
    if sug not in t:
        t = t.replace('<div class="sugg">', '<div class="sugg">' + sug + 'İşletmeme yapay zekâ kur <span aria-hidden="true">↖</span></button>', 1)
    f.write_text(t, encoding="utf-8")


def menu_patch():
    """EN ve AR sayfaların sol menüsüne danışmanlık bağlantısı (yalnızca kendi işaretleri arasında)."""
    n = 0
    for f in ROOT.rglob("index.html"):
        rel = "/" + f.parent.relative_to(ROOT).as_posix() + "/"
        rel = "/" if rel == "/./" else rel
        if rel.startswith("/tr/") or rel in PATHS.values():
            continue
        lang = "ar" if rel.startswith("/ar/") else "en"
        s = f.read_text(encoding="utf-8")
        if '<header class="top">' not in s or GROUP_BEFORE[lang] not in s:
            continue
        t = add_menu(s, lang)
        if t != s:
            f.write_text(t, encoding="utf-8"); n += 1
    return n


# --------------------------------------------------------------------------- ana sayfa (TR/EN/AR): hero danışmanlığa döner, "Ne üretelim?" ızgarasının başına danışmanlık kartı
HERO = {
    "tr": [("Projeni anlat, gerisini biz çekelim.", "İşletmenize yapay zekâ kuruyoruz."),
           ("Reklam filmi, 3D CGI, FPV drone, fotoğraf ve web. 2009'dan beri Mozaik Film ekibiyle.",
            "Tekrar eden işleri yapay zekâ yapsın, siz işinize bakın. İlk görüşme ücretsiz. Film, 3D CGI ve drone prodüksiyonunda 2009'dan beri Mozaik Film ekibiyle."),
           ("Ne üretmek istiyorsun? Ör: Restoranım için 30 saniyelik Reels reklamı…", "İşletmeni anlat: en çok hangi iş zamanını alıyor? Ör: Akşam gelen WhatsApp mesajlarına yetişemiyoruz…")],
    "en": [("Tell me your project. We film the rest.", "We set up AI in your business."),
           ("Commercials, 3D CGI, FPV drone, photo and web. With the Mozaik Film team since 2009.",
            "Let AI handle the repetitive work while you run your business. The first consultation is free. Film, 3D CGI and drone production with the Mozaik Film team since 2009."),
           ("What do you want to make? e.g. a 30-second Reels ad for my restaurant…", "Tell us about your business: which job takes most of your time?…")],
    "ar": [("أخبرني بمشروعك، والباقي علينا.", "نُدخل الذكاء الاصطناعي إلى عملك."),
           ("إعلانات وCGI ودرون FPV وتصوير وويب. مع فريق موزاييك فيلم منذ 2009.",
            "دَع الذكاء الاصطناعي يتولّى الأعمال المتكررة وتفرّغ أنت لعملك. الاستشارة الأولى مجانية. وإنتاج الأفلام وCGI والدرون مع فريق موزاييك فيلم منذ 2009."),
           ("ماذا تريد أن تصنع؟ مثلًا: إعلان Reels لمطعمي مدته 30 ثانية…", "حدّثنا عن عملك: ما المهمة التي تستهلك أكثر وقتك؟…")],
}
TILE_A, TILE_B = "<!--yz:kart-->", "<!--/yz:kart-->"
HOMES = {"tr": "tr/index.html", "en": "index.html", "ar": "ar/index.html"}
FIRST_TILE = {"tr": '<a class="qtile" href="/tr/claude/">', "en": '<a class="qtile" href="/claude/">', "ar": '<a class="qtile" href="/ar/claude/">'}


def home_all_patch():
    for lang, rel in HOMES.items():
        f = ROOT / rel; t = f.read_text(encoding="utf-8")
        for old, new in HERO[lang]:
            t = t.replace(old, new)
        t = re.sub(re.escape(TILE_A) + r".*?" + re.escape(TILE_B) + r"\n *", "", t, flags=re.S)
        L = T[lang]
        tile = (TILE_A + f'<a class="qtile" href="{PATHS[lang]}"><img src="/assets/yz/kol-kurumsal.jpg" alt="" loading="lazy"><em>{L["menu_new"]}</em>'
                f'<span class="ql">{ICON(I_BOT, 16)}{L["menu_item"]}</span></a>' + TILE_B + "\n      ")
        t = t.replace(FIRST_TILE[lang], tile + FIRST_TILE[lang], 1)
        f.write_text(t, encoding="utf-8")


def sitemap_patch():
    f = ROOT / "sitemap.xml"; t = f.read_text(encoding="utf-8")
    import datetime
    for p in PATHS.values():
        u = BASE + p
        if u in t:
            continue
        row = f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{datetime.date.today().isoformat()}</lastmod>\n    <priority>0.9</priority>\n  </url>\n"
        t = t.replace("</urlset>", row + "</urlset>")
    f.write_text(t, encoding="utf-8")


def build():
    for lang, p in PATHS.items():
        out = ROOT / p.strip("/") / "index.html"; out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang), encoding="utf-8")
        site_ekler.isle(out)
    home_patch()
    home_all_patch()
    n = menu_patch()
    sitemap_patch()
    print(f"yapay zekâ sayfası (tr, en, ar) + TR ana sayfa alanı + EN/AR menü ({n} sayfa) + sitemap")


if __name__ == "__main__":
    build()
