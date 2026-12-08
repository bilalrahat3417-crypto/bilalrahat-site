# Tasarım reçetesi: OpenArt Director tarzı (Aralık 2026)

Kaynak: openart.ai/suite/director. Ölçüler sayfanın kodundan alındı.

## İskelet
1. **Sol menü** (232 px, sabit, 18 px köşe, #121314): logo, Ana Sayfa, EĞİTİM (öne çıkan kart: Claude Eğitimi + "Yeni" rozeti), HİZMETLER (2 sütun küçük kutular), İLETİŞİM, altta dil seçimi.
2. **Üst bar** (64 px, yapışkan, bulanık arka plan): diller, Instagram ikonu, WhatsApp (yumuşak pembe), "Projenizi anlatın" (pembe CTA).
3. **Giriş (hero)**: alt köşeleri 40 px yuvarlak panel, koyudan mercan/pembe ışıltıya geçiş; ortada gradyan başlık + alt satır + 32 px köşeli yazı kutusu (hizmet seçimi, WhatsApp'a gönder) + beyaz cam öneri hapları.
4. **Ne üretelim?**: 6 sütun kare kartlar, görsel + alttaki buzlu etiket (ikon + ad), "Yeni" yeşil rozet.
5. **Seçili projeler**: yatay kaydırmalı 16:9 kartlar, yeşil tür/yıl rozeti, sağda ok düğmesi.
6. **Arşivden**: kategori hapları + 24 px köşeli paneller (başlık, açıklama, "Tümünü gör"), 1 büyük + 4 küçük mozaik.
7. **Claude tanıtım paneli**, **marka hapları**, stüdyo, iletişim.
8. **Alttaki yüzen yazı kutusu**: tüm sayfalarda, WhatsApp'a mesaj açar.

## Reçete
- Zemin #090A0A · kart #121314 · çizgi rgba(255,255,255,.08) · yazı #EDEEF0 · soluk #9A9CA3
- Pembe #FB23C2 (CTA) · yumuşak pembe zemin rgba(252,2,165,.19) / yazı #FF82DB · yeşil rozet #C8F54A
- Başlık fontu: Bricolage Grotesque 600, harf aralığı -0.02em · gövde: Inter
- H1 gradyan yazı: soldan sağa beyaz → %55 beyaz
- Köşeler: düğme 10 px · kart 16 px · panel 24 px · yazı kutusu 32 px · hero altı 40 px · hap 999 px
- Haplar: 13 px / 600, zemin rgba(214,225,255,.05→.09)
- Hero ışıltısı: sol altta #FF5A3C, sağ altta #E24CF2, ortada #FF7DB0 radyal geçişler
- Kart görselleri: Magnific, Nano Banana 2.1, Rahatlama modu (kredisiz), 1:1, 1K → assets/tiles/*.jpg
