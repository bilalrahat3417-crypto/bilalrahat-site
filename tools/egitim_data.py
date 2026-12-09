"""Alan → alt grup → eğitim → 3 seviye ders içerikleri.
Eğitim başlık/açıklamaları egitim_katalog.KATALOG'dan; burada gruplar ve seviye dersleri var."""

GRUPLAR = {
    "claude": [("Claude ile çalışma", ["cl-sohbet"]), ("Otomasyon ve geliştirme", ["cl-skill", "cl-code", "cl-oto"])],
    "grafik": [("Fotoğraf ve görsel düzenleme", ["gr-ps", "gr-sosyal"]), ("Vektör, logo ve kimlik", ["gr-ai", "gr-logo", "gr-tipo"]), ("Baskı ve uygulama", ["gr-baski", "gr-qr"])],
    "kurgu": [("Kurgu programları", ["kr-dav", "kr-pr", "kr-mobil"]), ("Renk ve görüntü", ["kr-col", "kr-vfx", "kr-mg"]), ("Ses ve yayın", ["kr-ses", "kr-altyazi", "kr-youtube"])],
    "produksiyon": [("Fotoğrafçılık", ["pr-foto", "pr-portre", "pr-urun"]), ("Kamera ve ışık", ["pr-kamera", "pr-isik", "pr-tel"]), ("Video çekimi ve planlama", ["pr-sunucu", "pr-drone", "pr-senaryo"])],
    "uc": [("Modelleme ve Blender", ["3d-model", "3d-bl"]), ("Ürün ve mimari", ["3d-urun", "3d-mimari"]), ("Animasyon", ["3d-logo", "3d-cizgi"])],
    "aigorsel": [("Görsel üretim", ["ai-urun", "ai-karakter"]), ("Video ve avatar", ["ai-video", "ai-avatar"]), ("Ses ve müzik", ["ai-ses", "ai-muzik"])],
    "web": [("Site kurulumu", ["wb-site", "wb-landing", "wb-qr"]), ("Satış ve görünürlük", ["wb-eticaret", "wb-seo"]), ("Uygulama", ["wb-muhasebe"])],
    "pazarlama": [("Sosyal medya", ["pz-sosyal", "pz-reels", "pz-oto"]), ("Reklam", ["pz-meta", "pz-google"]), ("Metin", ["pz-metin"])],
    "ofis": [("Yazışma ve doküman", ["of-yazisma", "of-sunum", "of-teklif"]), ("Veri ve finans", ["of-excel", "of-muhasebe"]), ("Ekip", ["of-ekip"])],
}

# KATALOG'da olmayan yeni eğitimler: id -> (başlık, açıklama)
EK_EGITIM = {
    "cl-sohbet": ("Claude ile etkili çalışma", "Doğru istekle, ilk seferde kullanılabilir sonuç"),
    "gr-sosyal": ("Sosyal medya tasarımı", "Post, hikâye ve carousel; marka şablonlarıyla"),
    "pr-foto": ("Fotoğrafçılık", "Pozlama, kompozisyon ve düzenleme; sıfırdan müşteri işine"),
    "pr-portre": ("Portre ve etkinlik fotoğrafçılığı", "Kişi, kurumsal portre, açılış ve etkinlik çekimi"),
    "pr-kamera": ("Profesyonel kamera kullanımı", "Fotoğraf ve video makinesi: manuel ayarlar, lens, log çekim"),
}

# id -> [Başlangıç dersleri, Orta dersleri, İleri dersleri]
DERS = {
    "cl-sohbet": [["Hesap ve arayüz", "İyi brief yazma", "Metin ve e-posta üretimi"], ["Projeler ve dosyalar", "Uzun belgelerle çalışma", "Çıktıyı düzelttirme teknikleri"], ["Rol ve ton tanımlama", "Karmaşık işi adımlara bölme", "Kalite kontrol akışı"]],
    "cl-skill": [["Skill nedir", "Hazır skill kullanma", "Basit skill oluşturma"], ["Şablon ve örnek dosyalar", "Markana özel skill", "Skill'i test etme"], ["Çok adımlı skill'ler", "Skill kütüphanesi", "Ekiple paylaşma"]],
    "cl-code": [["Kurulum", "İlk komutlar", "Dosya okuma ve düzenleme"], ["Klasör düzenleme", "Rapor ve dönüştürme işleri", "Web sitesi geliştirme"], ["Otomatik iş akışları", "Git ve yayına alma", "Büyük projeler"]],
    "cl-oto": [["Bağlantı mantığı", "Takvim ve e-posta bağlama", "Basit otomasyon"], ["Zamanlanmış görevler", "Uygulamalar arası akış", "Bildirimler"], ["Departman otomasyonları", "Güvenlik ve izin kontrolü", "Ölçme ve iyileştirme"]],

    "gr-ps": [["Arayüz ve katmanlar", "Kırpma ve renk düzeltme", "Basit rötuş"], ["Maske ve seçim", "Kompozit görsel", "Yapay zekâ ile doldurma"], ["Profesyonel rötuş", "Ürün ve reklam kompoziti", "Toplu işlem ve eylemler"]],
    "gr-sosyal": [["Post ve hikâye ölçüleri", "Yazı ve görsel dengesi", "Claude ile metin"], ["Kampanya seti", "Marka şablonları", "Carousel tasarımı"], ["Aylık tasarım sistemi", "Reklam görseli A/B", "Ekip şablon kütüphanesi"]],
    "gr-ai": [["Arayüz ve araçlar", "Basit şekil ve ikon", "Renk ve yazı"], ["Kalem aracıyla vektör çizim", "İllüstrasyon", "Baskıya hazır dosya"], ["Karmaşık illüstrasyon", "İkon seti ve sistem", "Desen ve doku"]],
    "gr-logo": [["Logo türleri", "Renk ve yazı seçimi", "Claude ile isim ve fikir"], ["Logo çizimi", "Kartvizit ve antetli", "Sosyal medya kimliği"], ["Marka kılavuzu", "Kurumsal kimlik sistemi", "Sunum ve teslim"]],
    "gr-tipo": [["Font seçimi ve eşleştirme", "Hiyerarşi", "Okunurluk"], ["Başlık ve slogan tasarımı", "Yazıyla vurgu", "Özel harf düzenleme"], ["Logotype tasarımı", "Kinetik yazı", "Font sistemi"]],
    "gr-baski": [["Ölçü, taşma payı, çözünürlük", "Afiş ve broşür", "CMYK ve renk"], ["Katalog ve menü", "Ambalaj açılımı", "Matbaa ile çalışma"], ["Ambalaj serisi", "Özel baskı teknikleri", "Prova ve kalite kontrol"]],
    "gr-qr": [["QR menü nedir", "Menü içeriği hazırlama", "Basit tasarım"], ["Marka uyumlu menü", "Fotoğraflı ürün sayfası", "Masa kartı ve QR stand"], ["Çok dilli menü", "Kampanya ve güncelleme akışı", "Şube yönetimi"]],

    "kr-dav": [["Proje ve medya düzeni", "Kesme ve birleştirme", "Dışa aktarma"], ["Çok kameralı kurgu", "Fairlight ile ses", "Hız ve geçiş efektleri"], ["Maskeleme ve takip (tracking)", "Fusion temelleri", "Renk ve kurgu akışı", "Proje arşivleme"]],
    "kr-pr": [["Arayüz ve zaman çizelgesi", "Temel kurgu", "Müzik ekleme"], ["Ses düzeni", "Altyazı ve yazı", "Renk düzeltme"], ["After Effects bağlantısı", "Teslim formatları", "Ekip projeleri"]],
    "kr-mobil": [["CapCut arayüzü", "Kesme ve müzik", "Altyazı"], ["Geçiş ve hız efektleri", "Şablon kullanımı", "Ses düzeni"], ["Trend formatlar", "Marka şablonu", "Hızlı üretim akışı"]],
    "kr-col": [["Düzeltme ve derecelendirme farkı", "Beyaz dengesi ve pozlama", "Hazır LUT kullanımı"], ["Node ağacı", "Maskeleme (Power Window) ve takip", "Ten rengini koruma", "Sahneler arası eşleme"], ["Kendi LUT'unu yapma", "Log profilleri: DJI, Sony, GoPro", "Sinematik görünüm"]],
    "kr-vfx": [["Kompozit mantığı", "Yeşil perde", "Basit efekt"], ["Hareket takibi", "Maske ve rotoskop", "Parçacık efektleri"], ["3D ve videoyu birleştirme", "Sahne temizleme", "Reklam efektleri"]],
    "kr-mg": [["Anahtar kare mantığı", "Hareketli yazı", "Basit animasyon"], ["Logo animasyonu", "Geçiş paketleri", "İnfografik animasyon"], ["Kinetik tipografi", "Şablon paketi hazırlama", "Marka hareket dili"]],
    "kr-ses": [["Ses temizleme", "Müzik seviyesi", "Seslendirme kaydı"], ["Yapay zekâ seslendirme", "Ses efektleri", "Konuşmayı müziğin üstünde tutma"], ["Miks ve mastering", "Ses yüksekliği standartları", "Podcast düzeni"]],
    "kr-altyazi": [["Otomatik altyazı", "Düzeltme", "Stil verme"], ["Çeviri ve çok dilli altyazı", "Animasyonlu altyazı", "Dosya formatları"], ["Dublaj ve ses çevirisi", "Erişilebilirlik", "Toplu altyazı akışı"]],
    "kr-youtube": [["Uzun video yapısı", "Giriş ve bölümler", "Kapak"], ["Tempo ve izlenme süresi", "B-roll kullanımı", "Kısa video kesitleri"], ["Seri ve kanal düzeni", "Analizle iyileştirme", "Ekip akışı"]],

    "pr-tel": [["Kadraj ve ışık", "Sabit çekim", "Ses alma"], ["Manuel ayarlar", "B-roll planı", "Mobil ışık ve mikrofon"], ["Sinematik telefon çekimi", "Reklam kalitesi", "Tek kişilik prodüksiyon"]],
    "pr-urun": [["Işık çadırı ve fon", "Kompozisyon", "Telefonla ürün"], ["Kamera ile ürün çekimi", "Yansımalı ürünler", "Rötuş akışı"], ["Reklam ürün fotoğrafı", "Kompozit ve sahne", "Katalog akışı"]],
    "pr-sunucu": [["Kameraya konuşma", "Teleprompter", "Ses"], ["Röportaj ışığı", "İki kamera düzeni", "Yönlendirme"], ["Kurumsal tanıtım çekimi", "Set yönetimi", "Canlı yayın düzeni"]],
    "pr-foto": [["Pozlama üçgeni: diyafram, enstantane, ISO", "Kompozisyon ve kadraj", "Telefon ve kamerayla ilk çekimler"], ["Manuel modda çekim", "Mekân, yemek ve sokak fotoğrafı", "Lightroom ile düzenleme"], ["Kendi fotoğraf dilin", "Müşteri işi ve teslim akışı", "Claude ile portfolyo ve fiyat teklifi"]],
    "pr-portre": [["Poz verdirme", "Doğal ışıkta portre", "Lens ve mesafe seçimi"], ["Flaşla portre", "Etkinlik akışını takip", "Hızlı seçim ve düzenleme"], ["Kurumsal portre seti", "Çok fotoğrafçılı etkinlik", "Aynı gün teslim"]],
    "pr-kamera": [["Kamera menüsü ve çekim modları", "Odak ve beyaz dengesi", "Lens türleri"], ["Kare hızı ve enstantane kuralı", "Log profil, histogram ve zebra", "Gimbal, tripod ve slider"], ["Sinema kamerası düzeni", "Çok kameralı set", "Renk düzenlemeye hazır çekim"]],
    "pr-isik": [["Işık türleri", "Üç nokta ışık", "Doğal ışık"], ["Ürün ışığı", "Ten ve renk sıcaklığı", "Gece ve iç mekân"], ["Sinematik ışık kurgusu", "Büyük set ışığı", "Renkli efekt ışığı"]],
    "pr-drone": [["Güvenli uçuş ve kurallar", "Temel manevralar", "Çekim ayarları"], ["Sinematik drone planları", "Mekân tanıtımı", "Renk profili"], ["FPV tek plan", "Rota planlama", "Reklam drone çekimi"]],
    "pr-senaryo": [["Fikirden senaryoya", "Claude ile senaryo", "Çekim listesi"], ["Storyboard", "Çekim planı ve takvim", "Bütçe"], ["Reklam filmi senaryosu", "Müşteri sunumu", "Prodüksiyon dosyası"]],

    "3d-model": [["Arayüz", "Temel şekiller", "Düzenleme araçları"], ["Topoloji", "Sert yüzey modelleme", "UV açma"], ["Organik modelleme", "Detay ve heykel", "Baskı ve oyun için model"]],
    "3d-bl": [["Claude'a sahne kurdurma", "Python ile ilk komut", "Otomatik nesne yerleşimi"], ["Toplu malzeme ve ışık", "Kamera animasyonu otomasyonu", "Tekrarlayan işleri betikleme"], ["Kendi Blender araçların", "Render kuyruğu", "Proje şablonları"]],
    "3d-urun": [["Ürün modeli", "Malzeme ve doku", "Stüdyo ışığı"], ["Gerçekçi render", "Kamera ve kadraj", "Sahne tasarımı"], ["Animasyonlu ürün filmi", "Sıvı ve parçacık", "Reklam kalitesinde render"]],
    "3d-mimari": [["Plan ve ölçü", "Duvar ve mekân", "Mobilya"], ["Malzeme ve ışık", "İç mekân render", "Dış cephe"], ["Animasyonlu tur", "Emlak tanıtım filmi", "Gerçek zamanlı sunum"]],
    "3d-logo": [["Logoyu 3D'ye çevirme", "Malzeme", "Basit animasyon"], ["Kamera hareketi", "Işık efektleri", "Müzikle senkron"], ["Parçacık ve fizik", "Marka açılış filmi", "Yayın paketleri"]],
    "3d-cizgi": [["Karakter tasarımı", "Hikâye ve senaryo", "Basit animasyon"], ["Rig ve poz", "Sahne ve kamera", "Seslendirme"], ["Bölüm yapımı", "Yapay zekâ ile hızlandırma", "Dizi akışı"]],

    "ai-urun": [["Prompt yazma", "Referansla üretim", "Arka plan değiştirme"], ["Ürünü sabit tutma", "Kampanya görseli", "Boyut ve format"], ["Katalog üretimi", "Reklam serisi", "Görsel kalite kontrolü"]],
    "ai-karakter": [["Karakter tasarlama", "Tutarlı yüz", "Poz ve ifade"], ["360° karakter kartı", "Farklı sahneler", "Maskot kullanımı"], ["Karakter serisi", "Videoda karakter", "Marka maskot sistemi"]],
    "ai-video": [["Görselden video", "Hareket ve kamera", "Kısa klipler"], ["Sahne sahne reklam", "Ses ve müzik ekleme", "Tutarlılık"], ["Yapay zekâ reklam filmi", "Kurguyla birleştirme", "Prodüksiyon akışı"]],
    "ai-avatar": [["Avatar nedir", "Hazır avatarla video", "Metin yazma"], ["Kendi avatarını oluşturma", "Dudak senkronu", "Çok dilli video"], ["Dijital ikiz", "Eğitim ve satış videoları", "Toplu üretim"]],
    "ai-ses": [["Hazır seslerle seslendirme", "Tonlama", "Dışa aktarma"], ["Ses klonlama", "Duygu ve vurgu", "Çok dilli ses"], ["Marka sesi", "Dublaj", "Etik ve izin"]],
    "ai-muzik": [["Tür ve ruh hali seçimi", "Kısa müzik", "Döngüler"], ["Reklam müziği", "Ses efektleri", "Videoyla senkron"], ["Marka müziği", "Jingle", "Lisans ve kullanım"]],

    "wb-site": [["Tek sayfa site", "Alan adı", "Yayına alma"], ["Çok sayfalı kurumsal site", "Form ve WhatsApp", "Mobil uyum"], ["Çok dilli site", "Hız ve güvenlik", "Bakım ve güncelleme"]],
    "wb-landing": [["Sayfa yapısı", "Başlık ve teklif", "Form"], ["Reklamla bağlantı", "Dönüşüm takibi", "A/B test"], ["Kampanya sayfa sistemi", "Otomatik takip", "Analiz"]],
    "wb-qr": [["QR menü sayfası", "Ürün ve fiyat", "QR kod"], ["Fotoğraflı menü", "Kolay güncelleme", "Masa kartları"], ["Çok dilli menü", "Sipariş ve WhatsApp", "Şubeler"]],
    "wb-eticaret": [["Altyapı seçimi", "Ürün girişi", "Ödeme"], ["Kargo ve kampanya", "Ürün fotoğrafı ve metni", "Mobil deneyim"], ["Reklam ve piksel", "Stok ve sipariş akışı", "Büyüme"]],
    "wb-seo": [["Google İşletme kaydı", "Anahtar kelime", "Sayfa başlıkları"], ["İçerik ve blog", "Yerel SEO", "Site hızı"], ["Teknik SEO", "Rapor ve takip", "Yapay zekâ aramaları"]],
    "wb-muhasebe": [["Gelir-gider tablosu", "Kategoriler", "Aylık rapor"], ["Fatura ve teklif şablonları", "Cari takip", "Grafikler"], ["Kendi muhasebe uygulaman", "Otomatik raporlar", "Ekip erişimi"]],

    "pz-sosyal": [["Profil düzeni", "İçerik türleri", "Paylaşım saatleri"], ["İçerik takvimi", "Topluluk yönetimi", "Analiz"], ["Çok hesap yönetimi", "Ajans akışı", "Raporlama"]],
    "pz-reels": [["Fikir bulma", "İlk 3 saniye", "Senaryo"], ["Çekim ve kurgu planı", "Seri formatlar", "Yorum çağrısı"], ["Viral analiz", "Deneme Reels", "İçerik sistemi"]],
    "pz-oto": [["Yorum anahtar kelimesi", "Otomatik DM", "Karşılama mesajı"], ["Sık sorulanlar", "Sayfa yönlendirme", "Etiketleme"], ["Satış hunisi", "Çoklu kampanya", "Ölçüm"]],
    "pz-meta": [["Reklam hesabı kurulumu", "Hedefleme", "İlk kampanya"], ["Kitle ve piksel", "Reklam görseli ve metni", "Bütçe"], ["Ölçeklendirme", "Dönüşüm optimizasyonu", "Raporlama"]],
    "pz-google": [["Arama reklamı mantığı", "Anahtar kelime", "İlk kampanya"], ["YouTube reklamları", "Dönüşüm takibi", "Teklif stratejileri"], ["Performance Max", "Ölçeklendirme", "Raporlama"]],
    "pz-metin": [["Başlık ve kanca", "Ürün açıklaması", "Sosyal medya metni"], ["Reklam metni", "E-posta ve WhatsApp mesajı", "Marka sesi"], ["Satış sayfası metni", "Kampanya konsepti", "Metin testi"]],

    "of-yazisma": [["E-posta yazma", "Kibar ve net dil", "Şablonlar"], ["Müşteri yazışmaları", "Şikâyet cevapları", "Çok dilli yazışma"], ["Kurumsal yazışma standardı", "Otomatik taslaklar", "Ekip şablonları"]],
    "of-sunum": [["Sunum yapısı", "Görsel düzen", "Claude ile içerik"], ["Kurumsal şablon", "Veri görselleştirme", "Konuşma notları"], ["Satış ve yatırımcı sunumu", "Marka sunum sistemi", "Canlı sunum"]],
    "of-teklif": [["Teklif yapısı", "Fiyat ve kapsam", "Şablon"], ["Müşteriye özel teklif", "Sözleşme taslağı", "Takip"], ["Teklif sistemi", "Otomatik teklif", "Kazanma analizi"]],
    "of-excel": [["Tablo düzeni", "Temel formüller", "Grafik"], ["Pivot ve filtre", "Claude ile formül", "Raporlar"], ["Otomatik raporlama", "Panolar", "Veri temizleme"]],
    "of-muhasebe": [["Gelir-gider takibi", "Fatura düzeni", "Aylık özet"], ["Cari ve tahsilat takibi", "Bütçe", "Muhasebeciyle çalışma"], ["Nakit akışı", "Otomatik raporlar", "Karar panoları"]],
    "of-ekip": [["Ekipte Claude kullanımı", "Ortak kurallar", "Gizlilik"], ["Departman şablonları", "Proje ve dosya düzeni", "Ekip içi eğitim"], ["Departman otomasyonları", "Ölçme", "Yaygınlaştırma"]],
}
