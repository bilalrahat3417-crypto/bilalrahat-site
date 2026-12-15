"""Yapay Zekâ Film Çalışmaları sayfası (TR + EN), sol menü bağlantısı ve ana sayfa alanı.
film/index.html kabuğunu kullanır; site.py ve site_ekler.py'den sonra çalışır, tekrar çalıştırılabilir.
Videolar: assets/video/yapay-zeka-film/
Kullanım: python3 tools/yapay_zeka_film.py"""
import datetime, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://bilalrahat.com.tr"
V = "/assets/video/yapay-zeka-film/"
A, B = "<!--yzf:basla-->", "<!--yzf:bitir-->"
URLS = {"tr": "/tr/yapay-zeka-film/", "en": "/ai-film/"}

# (TR başlık, TR metin, EN başlık, EN metin)
ROPE = [
    ("Taş", "Göbekli Tepe, MÖ 9600. Bir avuç insan, kuru iplerle dev bir taşa asılır. Ayağa kaldırmak istedikleri şey, o güne kadar kimsenin dikmediği bir sütundur. Taş kıpırdar, kayar ve devrilir.",
     "The stone", "Göbekli Tepe, 9600 BC. A handful of people pull on dry ropes tied to a giant stone. They want to raise a pillar, something no one has ever done. The stone stirs, slips and falls."),
    ("Şifacı", "Genç ustanın ayağı sakatlanır. Kadınlar susar, kalabalık açılır ve şifacı gelir. Ezilmiş otları yaraya sürer. Filmin ilk yeşili burada, acının tam ortasında belirir.",
     "The healer", "The young mason is left lame. The women fall silent, the crowd parts and the healer comes. She presses crushed herbs on the wound. The first green of the film appears here, in the middle of the pain."),
    ("Kırk yıl", "Kamera yerinden kalkmaz. Kar yağar, erir, ot yeşerir, sararır. Uzakta birileri hep yeniden dener. Taş aynı yerde kalır; yanında oturan genç adam yaşlanır.",
     "Forty years", "The camera never moves. Snow falls and melts, grass turns green, then gold. Far away, someone always tries again. The stone stays where it is, and the young man beside it grows old."),
    ("Dede ve torun", "Artık bir dededir. Torununa, dev taşın küçücük bir benzerini verir; ot sapından yeşil bir ip bağlar. Çocuk için bu bir oyuncaktır, dede için hiç bitmemiş bir iş.",
     "Grandfather and grandson", "He is a grandfather now. He gives the boy a tiny copy of the great stone and ties a green string of grass around it. To the child it is a toy. To the old man it is work never finished."),
    ("Ayakta durmayan oyuncak", "Çocuk küçük taşı diker, taş devrilir. İpini çeker, taş kayar. Büyüklerin kırk yıldır çözemediği sorun, şimdi bir çocuğun avucundadır.",
     "The toy that will not stand", "The boy stands the little stone up and it falls. He pulls the string and it slides. The problem his people could not solve in forty years now fits in a child's hand."),
    ("Çukur, çatal, ip", "Dede eğilir, yardım etmek ister. Değneğini toprağa saplar; ip çatala takılır, oyuncağın ayağı küçük bir çukura oturur. İp gerilir. Ve küçük taş, kendiliğinden ayağa kalkar.",
     "Hole, fork, rope", "The old man leans in to help. He plants his crutch in the ground, the string catches in the fork and the foot of the toy drops into a small pit. The string tightens. And the little stone rises on its own."),
    ("Bakış", "Hiçbir şey söylenmez. Önce küçük taşa bakar, sonra uzaktaki dev taşa. Kırk yıllık yorgunluk, tek bir yüzde yavaşça gülümsemeye döner.",
     "The look", "Nothing is said. He looks at the small stone, then at the giant one in the distance. On a single face, forty years of weariness slowly turn into a smile."),
    ("Köye haber", "Topal ayağıyla sıçraya sıçraya koşar. Anlatır, kimse anlamaz. Sonra torun oyuncağıyla gösterir: çukur, değnek, ip, çek! Koca bir halka olmuş köy, sonunda görür.",
     "Word to the village", "He runs, leaping on his bad foot. He explains and no one understands. Then the boy shows them with his toy: hole, stick, rope, pull! Gathered in a great circle, the village finally sees it."),
    ("Yeşil halat", "Çocuğun bir tutam ottan ipi, yüzlerce elin ördüğü bir halata dönüşür. Eller birbirine, otlar birbirine geçer. Oyuncağın ipi artık bir taşı kaldıracak kadar güçlüdür.",
     "The green rope", "The child's blade of grass becomes a rope braided by many hands. Fingers cross, stems lock together. The string of a toy is now strong enough to lift a stone."),
    ("Kalkış", "Altın saat. Yüzlerce insan aynı halata, aynı anda asılır. Toz kalkar, çatallar gıcırdar, taş doğrulur. Kırk yıl yerde yatan sütun, gökyüzüne yaslanır.",
     "The rising", "Golden hour. Hundreds of people lean into the same rope at the same moment. Dust lifts, the forks creak, the stone straightens. After forty years on the ground, the pillar stands against the sky."),
    ("İlk sütun", "Kollar havaya kalkar, yaşlı adam taşa sarılır. Alacakaranlıkta geriye bir değnek, bir oyuncak ve yeşil bir ip kalır. Büyük fikirler bazen bir çocuğun oyununda bekler.",
     "The first pillar", "Arms go up and the old man embraces the stone. At dusk, a crutch, a toy and a green rope are all that remain. Sometimes a great idea is waiting inside a child's game."),
]

URFA = [
    ("Kale ve Balıklıgöl", "İki sütunun arasından şehre bakış, bir dönüşle göl kıyısı.", "The castle and Balıklıgöl", "The city between two columns, then one turn to the lakeside."),
    ("Kapalı çarşı", "Kubbelerden süzülen ışık, kumaşlar ve kalabalık.", "The covered bazaar", "Light falling from the domes, fabrics and the crowd."),
    ("Baharatçı", "Asılı isotlar, çuval çuval renk.", "The spice shop", "Hanging peppers and sacks full of colour."),
    ("Gümrük Hanı ve Fırfırlı", "Asma altında bir kahve, ardından taş işçiliğinin önünde bir durak.", "Gümrük Hanı and Fırfırlı", "Coffee under the vines, then a stop before carved stone."),
    ("Kızılkoyun'dan şehre", "Kaya mezarlarının önünden yola çıkış ve şehrin üzerinden dalış.", "From Kızılkoyun to the city", "Setting off from the rock tombs, then a dive over the city."),
    ("Ön camdan içeri", "Kamera yoldan kalkar, doğruca araca girer.", "Through the windscreen", "The camera lifts off the road and heads straight into the car."),
    ("Halay ve Göbeklitepe", "Araçta serçe parmak halayı, sonra on iki bin yıllık taşlar.", "Halay and Göbeklitepe", "A little-finger halay in the car, then twelve-thousand-year-old stones."),
    ("Yokuş", "Virajlı yolda alçaktan takip.", "The climb", "A low chase along the winding road."),
    ("Halfeti", "Fırat kıyısı, tekne ve köprü.", "Halfeti", "The banks of the Euphrates, a boat and the bridge."),
    ("Takoran Vadisi", "Kanyonun üzerinden uçuş, uçurumun kenarında mola.", "Takoran Valley", "A flight over the canyon and a pause at the edge of the cliff."),
    ("Karacadağ", "Yolculuk karda biter.", "Karacadağ", "The journey ends in the snow."),
]

BASYAPIT = [
    ("Vinç", "Film, gün batımında vincin içinden tırmanarak başlar.", "The crane", "The film opens with a climb through the crane at sunset."),
    ("Yükseliş", "Beton iskelet birkaç saniyede bitmiş bir kuleye dönüşür.", "The rise", "In seconds, a concrete frame becomes a finished tower."),
    ("Giriş ve lobi", "Kapı açılır, kamera lobiden geçip merdivenlere sarılır.", "Entrance and lobby", "The door opens and the camera sweeps through the lobby and up the stairs."),
    ("Salon", "Koridordan salona: akşam ışığında bir ev.", "The living room", "From the hallway into the living room: a home in evening light."),
    ("Odalar ve banyo", "Her oda bir sonrakine tek hareketle bağlanır.", "Bedrooms and bathroom", "Each room leads to the next in a single move."),
    ("Pencereden dışarı", "Kamera pencereden çıkar, kulelerin arasına dalar.", "Out of the window", "The camera leaves through the window and dives between the towers."),
    ("Bahçe", "Yürüyüş yolları, çocuk parkı ve gölet.", "The gardens", "Walking paths, a playground and a pond."),
    ("Cepheden çatıya", "Balkonların önünden yukarı, gün batımına.", "From facade to roof", "Up past the balconies and into the sunset."),
    ("Kuşbakışı", "Son karede projenin tamamı.", "From above", "The whole development in the final frame."),
]

T = {
    "tr": dict(
        title="Yapay Zekâ Film Çalışmaları · Bilal Rahat",
        desc="THE ROPE: Göbekli Tepe'nin ilk sütununu anlatan yapay zekâ kısa filmi, sahne sahne. Ve Şanlıurfa geçiş filminden kareler.",
        nav="Yapay Zekâ Filmleri", new="Yeni", eyebrow="Yapay Zekâ Film Çalışmaları",
        h1a="Yapay zekâyla çekilen,", h1b="yönetmen gözüyle kurulan filmler.",
        lead="Hikâye, çekim planı, ışık, ses ve kurgu bizden; kamera yapay zekâ. Aşağıda üç proje var: Göbekli Tepe'de geçen THE ROPE, Şanlıurfa'yı dolaşan bir geçiş filmi ve bir konut projesini bitmeden gezdiren Başyapıt.",
        projs="Projeler", r_facts=[("Tür","Kısa film"),("Süre","84 saniye"),("Format","21:9, yatay"),("Yıl","2026")], u_facts=[("Tür","Şehir ve gezi filmi"),("Format","9:16, dikey"),("Çözünürlük","1080 × 1920"),("Durum","Yapım sürüyor")], u_sub="Kaleden Karacadağ'a tek nefeste", u_c="Bir çift, on bir durak, kesintisiz geçişler.", r_c="Bir çocuğun oyuncağı dev bir taşı ayağa kaldırır.", u_scenes="Duraklar", u_scenes_p="Her durak çalışmadan seçilmiş bir sahne. Sesi kendi düğmesinden açılır.", r_tag="Proje 1", r_h="THE ROPE", r_sub="Göbekli Tepe'nin ilk sütunu",
        r_p="On iki bin yıl önce koca bir halkın kaldıramadığı taşı, bir çocuğun oyuncağı ayağa kaldırır. Neredeyse sözsüz bir film: başarısızlık, oyun ve bir fikrin doğduğu an üzerine. Runtime Hackathon için üretildi.",
        full="Filmin tamamını sesli izleyin", story="Sahne sahne hikâye", story_p="On bir sahne, bir taş, bir ip. Her sahnenin sesini kendi düğmesinden açabilirsiniz.",
        scene="Sahne", on="Sesi aç", off="Sesi kapat",
        u_tag="Proje 2", u_h="Şanlıurfa geçiş filmi", u_p="Bir çift Urfa'yı baştan sona gezer; her mekân bir kamera hareketiyle ötekine dönüşür. Film yapım aşamasında; buradakiler şimdiye kadar seçilen sahneler.",
        home_tag="Yeni · Yapay Zekâ Film Çalışmaları", home_h="THE ROPE: bir çocuğun oyuncağı, on iki bin yıllık bir taşı kaldırır.", home_p="Göbekli Tepe'de geçen yapay zekâ kısa filmimizi sahne sahne anlattık. Şanlıurfa geçiş filmi ve Başyapıt konut projesi de aynı sayfada.", home_b="Filmleri izle"),
    "en": dict(
        title="AI Film Work · Bilal Rahat",
        desc="THE ROPE: an AI short film about the first pillar of Göbekli Tepe, told scene by scene. Plus scenes from a travel film through Şanlıurfa.",
        nav="AI Films", new="New", eyebrow="AI Film Work",
        h1a="Shot with AI,", h1b="built with a director's eye.",
        lead="Story, shot list, light, sound and edit are ours; the camera is AI. Three projects below: THE ROPE, set at Göbekli Tepe; a travel film through Şanlıurfa; and Başyapıt, a tour of a housing development before it is built.",
        projs="Projects", r_facts=[("Type","Short film"),("Length","84 seconds"),("Format","21:9, horizontal"),("Year","2026")], u_facts=[("Type","City and travel film"),("Format","9:16, vertical"),("Resolution","1080 × 1920"),("Status","In production")], u_sub="From the castle to Karacadağ in one breath", u_c="One couple, eleven stops, seamless transitions.", r_c="A child's toy raises a giant stone.", u_scenes="The stops", u_scenes_p="Each stop is a scene selected from the work. Turn on its sound with its own button.", r_tag="Project 1", r_h="THE ROPE", r_sub="The first pillar of Göbekli Tepe",
        r_p="Twelve thousand years ago, a child's toy raises the stone a whole people could not. An almost wordless film about failure, play and the moment an idea is born. Made for the Runtime Hackathon.",
        full="Watch the full film with sound", story="The story, scene by scene", story_p="Eleven scenes, one stone, one rope. Turn on the sound of each scene with its own button.",
        scene="Scene", on="Sound on", off="Sound off",
        u_tag="Project 2", u_h="Şanlıurfa travel film", u_p="A couple crosses Urfa from end to end, and each place turns into the next with a camera move. The film is in production; these are the scenes selected so far.",
        home_tag="New · AI Film Work", home_h="THE ROPE: a child's toy raises a twelve-thousand-year-old stone.", home_p="Our AI short film set at Göbekli Tepe, told scene by scene. Our Şanlıurfa travel film and the Başyapıt housing film are on the same page.", home_b="Watch the films"),
}

CSS = """<style>
.yf-film{margin-top:28px;border-radius:24px;overflow:hidden;background:#000;border:1px solid var(--line)}
.yf-film video{display:block;width:100%;aspect-ratio:2206/946;background:#000}
.yf-head{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:16px clamp(24px,5vw,72px);align-items:end}
.yf-head h2{margin:0}.yf-head p{margin:0;color:var(--mute);font-size:17px;line-height:1.6}
.yf-sub{display:block;margin-top:10px;font:500 clamp(17px,1.8vw,21px)/1.3 var(--sans);color:#d6a1ab;letter-spacing:0}
.yf-note{margin:14px 0 0;color:var(--mute);font-size:14px}
.yf-scenes{display:grid;gap:clamp(56px,7vw,96px);margin-top:clamp(36px,5vw,64px)}
.yf-s{display:grid;gap:22px}
.yf-v{position:relative;border-radius:18px;overflow:hidden;background:#000}
.yf-v video{display:block;width:100%;height:100%;object-fit:cover}
.yf-s .yf-v{aspect-ratio:2206/946}
.yf-t{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:8px clamp(24px,5vw,72px);align-items:start}
.yf-t h3{margin:0;font:600 clamp(24px,2.8vw,36px)/1.15 var(--serif);letter-spacing:-.02em;text-wrap:balance}
.yf-t h3 small{display:block;margin-bottom:8px;font:600 13px/1 var(--sans);color:#d6a1ab;letter-spacing:0}
.yf-t p{margin:0;font-size:clamp(17px,1.5vw,20px);line-height:1.65;color:#d5d6da;max-width:62ch}
.yf-m{position:absolute;inset-inline-end:14px;bottom:14px;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid rgba(255,255,255,.28);background:rgba(9,10,10,.74);color:#fff;font:600 13px/1 var(--sans);cursor:pointer}
.yf-m:hover,.yf-m[aria-pressed=true]{background:#5e1e2a;border-color:#b07884}
.yf-m:focus-visible{outline:2px solid #fff;outline-offset:2px}
.yf-u{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px 16px;margin-top:clamp(32px,4vw,52px)}
.yf-u .yf-v{aspect-ratio:9/16}
.yf-u h3{margin:14px 0 4px;font:600 18px/1.25 var(--serif)}.yf-u p{margin:0;color:var(--mute);font-size:14.5px;line-height:1.5}
.yf-p{display:grid;grid-template-columns:minmax(0,2.33fr) minmax(0,1fr);gap:16px}
.yf-p a{position:relative;display:block;height:clamp(320px,32vw,440px);border-radius:24px;overflow:hidden;background:#000;color:#fff;text-decoration:none;border:1px solid var(--line)}
.yf-p img{width:100%;height:100%;object-fit:cover;object-position:0 50%;transition:transform .5s}.yf-p a:hover img{transform:scale(1.03)}
.yf-p a::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(9,10,10,.94),transparent 70%)}
.yf-p div{position:absolute;z-index:1;inset-inline:24px;bottom:22px}
.yf-p small{font:600 13px/1 var(--sans);color:#d6a1ab}.yf-p h3{margin:8px 0 6px;font:600 clamp(22px,2.2vw,32px)/1.15 var(--serif);letter-spacing:-.02em}.yf-p p{margin:0;color:#d5d6da;font-size:15.5px;line-height:1.5}
.yf-p a:focus-visible{outline:2px solid #fff;outline-offset:3px}
.yf-p.p3{grid-template-columns:minmax(0,1.6fr) minmax(0,1fr) minmax(0,1.6fr)}.yf-p.p3 a:first-child img{object-position:68% 50%}
.yf-169 video{aspect-ratio:16/9}.yf-u.yf-b{grid-template-columns:repeat(3,minmax(0,1fr))}.yf-u.yf-b .yf-v{aspect-ratio:16/9}
.yf-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px 20px}.yf-two h3{margin:14px 0 4px;font:600 20px/1.25 var(--serif)}.yf-two p{margin:0;color:var(--mute);font-size:15px}
.yf-facts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px 24px;margin:32px 0 0;padding:20px 0 0;border-top:1px solid var(--line)}
.yf-facts dt{color:var(--mute);font-size:13px}.yf-facts dd{margin:5px 0 0;font-size:16px;font-weight:600}
.yf-proj{border-top:1px solid var(--line)!important}.yf-st{margin:clamp(48px,6vw,80px) 0 0}.yf-st h3{margin:0;font:600 clamp(24px,2.8vw,36px)/1.15 var(--serif);letter-spacing:-.02em}.yf-st p{margin:8px 0 0;color:var(--mute);font-size:16px}
@media (max-width:900px){.yf-u.yf-b{grid-template-columns:repeat(2,minmax(0,1fr))}.yf-p,.yf-p.p3{grid-template-columns:minmax(0,1fr)}.yf-p a{height:300px}.yf-facts{grid-template-columns:repeat(2,minmax(0,1fr))}.yf-head,.yf-t{grid-template-columns:minmax(0,1fr)}.yf-u{grid-template-columns:repeat(2,minmax(0,1fr))}.yf-u .yf-m{inset-inline-end:8px;bottom:8px;padding:0 12px}}
@media (max-width:560px){.yf-u.yf-b,.yf-two{grid-template-columns:minmax(0,1fr)!important}.yf-s .yf-v,.yf-film{border-radius:12px}}
</style>"""

JS = """<script>
{
  const off = b => { const v = b.parentNode.querySelector('video'); v.muted = true; b.setAttribute('aria-pressed', 'false'); b.textContent = b.dataset.on; };
  const films = document.querySelectorAll('.yf-ctl');
  document.addEventListener('click', e => {
    const b = e.target.closest('.yf-m'); if (!b) return;
    const open = b.getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.yf-m[aria-pressed=true]').forEach(off);
    if (open) return;
    const v = b.parentNode.querySelector('video'); if (!v.src) v.src = v.dataset.src;
    films.forEach(f => f.pause()); v.muted = false; v.currentTime = 0; v.play().catch(() => {});
    b.setAttribute('aria-pressed', 'true'); b.textContent = b.dataset.off;
  });
  films.forEach(f => f.addEventListener('play', () => { films.forEach(o => o !== f && o.pause()); document.querySelectorAll('.yf-m[aria-pressed=true]').forEach(off); }));
}
</script>"""

e = html.escape


def clip(name, label, t):
    return (f'<div class="yf-v"><video data-src="{V}{name}.mp4" poster="{V}{name}.jpg" muted loop playsinline preload="none" aria-label="{e(label)}"></video>'
            f'<button type="button" class="yf-m" aria-pressed="false" data-on="{t["on"]}" data-off="{t["off"]}" aria-label="{e(label)}: {t["on"]}">{t["on"]}</button></div>')


def facts(rows):
    return '<dl class="yf-facts">' + "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in rows) + "</dl>"


BT = {
    "tr": dict(tag="Proje 3", h="Başyapıt", sub="Bir konut projesinin yapay zekâ tanıtım filmi", card="Şantiyeden anahtar teslime, tek uçuşta.",
               p="Henüz bitmemiş bir projeyi bitmiş gibi gezdiren filmler. Kamera şantiyeden kalkar, kulenin yükselişini izler, dairelere girer, pencereden çıkıp bahçeye ve çatıya uçar. Görüntülerin tamamı yapay zekâ ile üretildi.",
               facts=[("Tür", "İnşaat ve konut tanıtımı"), ("Süre", "3 film × 45 saniye"), ("Format", "16:9, yatay"), ("Çözünürlük", "1920 × 1080")],
               st="Sahne sahne uçuş", stp="Vinçten kuşbakışına dokuz sahne. Sesi kendi düğmesinden açılır.", ot="Aynı proje, iki farklı kurgu", v1="Tek plan", v1p="Şantiyeden kuşbakışına kesintisiz tek uçuş.", v2="Sekiz çekim", v2p="Kulenin yükselişiyle başlayan, daha ritmik kurgu."),
    "en": dict(tag="Project 3", h="Başyapıt", sub="An AI promo film for a housing development", card="From building site to finished home in one flight.",
               p="Films that let you walk through a development before it is finished. The camera lifts off the building site, watches the tower rise, enters the apartments, leaves through a window and flies to the gardens and the roof. Every image was made with AI.",
               facts=[("Type", "Construction and real estate promo"), ("Length", "3 films × 45 seconds"), ("Format", "16:9, horizontal"), ("Resolution", "1920 × 1080")],
               st="The flight, scene by scene", stp="Nine scenes, from the crane to the view from above. Turn on the sound with its own button.", ot="Same project, two other cuts", v1="One take", v1p="One unbroken flight from the building site to the view from above.", v2="Eight shots", v2p="A more rhythmic cut that opens with the tower rising."),
}


def basyapit_kart(L):
    b = BT[L]
    return f"""
      <a href="#insaat"><img src="{V}basyapit-film-3.jpg" alt=""><div><small>{b['tag']}</small><h3>{b['h']}</h3><p>{e(b['card'])}</p></div></a>"""


def film(n, label):
    return f'<div class="yf-film yf-169"><video class="yf-ctl" src="{V}basyapit-film-{n}.mp4" poster="{V}basyapit-film-{n}.jpg" controls playsinline preload="none" aria-label="{e(label)}"></video></div>'


def basyapit_html(L):
    b = BT[L]; t = T[L]; k = 0 if L == "tr" else 2
    cells = "".join(f"""
      <article>{clip(f'basyapit-{i:02d}', s[k], t)}<h3>{e(s[k])}</h3><p>{e(s[k + 1])}</p></article>""" for i, s in enumerate(BASYAPIT, 1))
    return f"""<section class="band yf-proj" id="insaat">
  <div class="wrap">
    <p class="eyebrow">{b['tag']}</p>
    <div class="yf-head"><h2>{b['h']}<span class="yf-sub">{e(b['sub'])}</span></h2><p>{e(b['p'])}</p></div>
    {facts(b['facts'])}
    {film(3, b['h'])}
    <div class="yf-st"><h3>{e(b['st'])}</h3><p>{e(b['stp'])}</p></div>
    <div class="yf-u yf-b">{cells}
    </div>
    <div class="yf-st"><h3>{e(b['ot'])}</h3></div>
    <div class="yf-two"><article>{film(1, b['v1'])}<h3>{e(b['v1'])}</h3><p>{e(b['v1p'])}</p></article><article>{film(2, b['v2'])}<h3>{e(b['v2'])}</h3><p>{e(b['v2p'])}</p></article></div>
  </div>
</section>
"""


def main_html(L):
    t = T[L]; k = 0 if L == "tr" else 2
    scenes = "".join(f"""
      <article class="yf-s" id="{'sahne' if L == 'tr' else 'scene'}-{i}">
        {clip(f'rope-{i:02d}', s[k], t)}
        <div class="yf-t"><h3><small>{t['scene']} {i} / {len(ROPE)}</small>{e(s[k])}</h3><p>{e(s[k + 1])}</p></div>
      </article>""" for i, s in enumerate(ROPE, 1))
    urfa = "".join(f"""
      <article>{clip(f'urfa-{i:02d}', s[k], t)}<h3>{e(s[k])}</h3><p>{e(s[k + 1])}</p></article>""" for i, s in enumerate(URFA, 1))
    return f"""{CSS}
<section class="phero">
  <div class="wrap">
    <p class="eyebrow">{t['eyebrow']}</p>
    <h1>{e(t['h1a'])}<br>{e(t['h1b'])}</h1>
    <p class="lead">{e(t['lead'])}</p>
  </div>
</section>
<section class="band" id="{'projeler' if L == 'tr' else 'projects'}" style="padding-bottom:0">
  <div class="wrap">
    <p class="eyebrow">{t['projs']}</p>
    <div class="yf-p p3">
      <a href="#the-rope"><img src="{V}the-rope.jpg" alt=""><div><small>{t['r_tag']}</small><h3>{t['r_h']}</h3><p>{e(t['r_c'])}</p></div></a>
      <a href="#urfa"><img src="{V}urfa-01.jpg" alt=""><div><small>{t['u_tag']}</small><h3>{e(t['u_h'])}</h3><p>{e(t['u_c'])}</p></div></a>{basyapit_kart(L)}
    </div>
  </div>
</section>
<section class="band" id="the-rope">
  <div class="wrap">
    <p class="eyebrow">{t['r_tag']}</p>
    <div class="yf-head"><h2>{t['r_h']}<span class="yf-sub">{e(t['r_sub'])}</span></h2><p>{e(t['r_p'])}</p></div>
    {facts(t['r_facts'])}
    <div class="yf-film"><video id="yf-full" class="yf-ctl" src="{V}the-rope.mp4" poster="{V}the-rope.jpg" controls playsinline preload="none" aria-label="THE ROPE"></video></div>
    <p class="yf-note">{e(t['full'])}</p>
  </div>
</section>
<section class="band" id="{'hikaye' if L == 'tr' else 'story'}">
  <div class="wrap">
    <div class="yf-head"><h2>{e(t['story'])}</h2><p>{e(t['story_p'])}</p></div>
    <div class="yf-scenes">{scenes}
    </div>
  </div>
</section>
<section class="band yf-proj" id="urfa">
  <div class="wrap">
    <p class="eyebrow">{t['u_tag']}</p>
    <div class="yf-head"><h2>{e(t['u_h'])}<span class="yf-sub">{e(t['u_sub'])}</span></h2><p>{e(t['u_p'])}</p></div>
    {facts(t['u_facts'])}
    <div class="yf-st"><h3>{t['u_scenes']}</h3><p>{e(t['u_scenes_p'])}</p></div>
    <div class="yf-u">{urfa}
    </div>
  </div>
</section>
{basyapit_html(L)}"""


def strip(s):
    return re.sub(re.escape(A) + r".*?" + re.escape(B), "", s, flags=re.S)


def page(L):
    t = T[L]; src = "tr/film/index.html" if L == "tr" else "film/index.html"
    old = "/tr/film/" if L == "tr" else "/film/"
    s = strip((ROOT / src).read_text(encoding="utf-8"))
    ot = re.search(r"<title>(.*?)</title>", s).group(1)
    od = re.search(r'<meta name="description" content="(.*?)">', s).group(1)
    s = s.replace(ot, e(t["title"])).replace(od, e(t["desc"], quote=True))
    cta = re.search(r'<section class="band" id="start">.*?</section>', s, re.S).group(0)
    s = re.sub(r"<main>.*?</main>", lambda m: "<main>" + main_html(L) + cta + "\n</main>", s, count=1, flags=re.S)
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', "", s)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{u}">\n' for l, u in URLS.items()) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{URLS["en"]}">\n'
    s = s.replace('<link rel="canonical"', alts + '<link rel="canonical"', 1)
    s = s.replace(BASE + old, BASE + URLS[L]).replace(BASE + "/assets/og.jpg", f"{BASE}{V}the-rope.jpg")
    # menü: Film kutusu etkin görünmesin; dil bağlantıları bu sayfanın karşılığına gitsin
    s = s.replace(f'<a class="tool on" href="{old}" aria-current="page">', f'<a class="tool" href="{old}">')
    s = s.replace('href="/film/" hreflang="en"', f'href="{URLS["en"]}" hreflang="en"').replace('href="/tr/film/" hreflang="tr"', f'href="{URLS["tr"]}" hreflang="tr"')
    return s.replace("</body>", A + JS + B + "\n</body>", 1)


def reel_page():
    """/ai-reel/: ai-film ile aynı filmler; menü, iletişim ve sosyal bağlantı YOK (platform başvuruları için), arama motoruna kapalı."""
    src = (ROOT / "film/index.html").read_text(encoding="utf-8")
    fonts = "".join(re.findall(r'<link (?:rel="preconnect"|href="https://fonts\.googleapis)[^>]*>\n?', src))
    css = re.search(r'<link rel="stylesheet" href="/assets/site\.css[^>]*>', src).group(0)
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Film Portfolio · Bilal Rahat</title>
<meta name="description" content="{e(T['en']['desc'])}">
<meta property="og:title" content="AI Film Portfolio · Bilal Rahat">
<meta property="og:image" content="{BASE}{V}the-rope.jpg">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#090a0a">
<link rel="icon" type="image/svg+xml" href="/assets/logo-icon.svg?v=5">
{fonts}{css}
<style>body{{padding:0!important}}.reel{{max-width:1320px;margin:0 auto;padding:0 clamp(16px,3vw,40px) 80px}}.reel-h{{position:relative;z-index:5;display:flex;align-items:center;gap:12px;padding:22px 0;font:600 17px/1 var(--sans)}}.reel-h img{{width:32px;height:auto}}</style>
</head>
<body>
<div class="reel">
<div class="reel-h"><img src="/assets/logo.svg?v=5" alt="" width="32" height="23">Bilal Rahat</div>
<main>{main_html('en')}</main>
</div>
<script>
{{
  const io = new IntersectionObserver(es => es.forEach(x => {{ const v = x.target; if (x.isIntersecting) {{ if (!v.src) v.src = v.dataset.src; v.play().catch(() => {{}}); }} else v.pause(); }}), {{ rootMargin: '200px' }});
  document.querySelectorAll('video[data-src]').forEach(v => io.observe(v));
}}
</script>
{JS}
</body>
</html>
"""


def home_block(L):
    t = T[L]
    return A + f"""
<section class="osec" id="yapay-zeka-film">
  <style>.yfh{{position:relative;display:block;border-radius:24px;overflow:hidden;background:#000;color:#fff;text-decoration:none}}.yfh video{{display:block;width:100%;aspect-ratio:2206/946;min-height:420px;object-fit:cover;opacity:.9}}.yfh::after{{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(9,10,10,.94),rgba(9,10,10,.35) 55%,transparent 80%)}}.yfh div{{position:absolute;z-index:1;inset-inline:clamp(20px,3vw,40px);bottom:clamp(20px,3vw,36px);max-width:760px}}.yfh .tag{{margin:0 0 12px;font:700 12px/1 var(--sans);color:var(--lime)}}.yfh h2{{margin:0 0 12px;font:600 clamp(24px,3.2vw,42px)/1.12 var(--serif);letter-spacing:-.02em;text-wrap:balance}}.yfh p{{margin:0 0 18px;color:#d5d6da;font-size:16px;line-height:1.55}}</style>
  <a class="yfh" href="{URLS[L]}"><video data-src="{V}rope-10.mp4" poster="{V}the-rope.jpg" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video>
    <div><p class="tag">{t['home_tag']}</p><h2>{e(t['home_h'])}</h2><p>{e(t['home_p'])}</p><span class="btn pink">{t['home_b']} <span aria-hidden="true">›</span></span></div></a>
</section>
""" + B


FILM_IC = '<svg class="ic" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 9l5 3-5 3z"/></svg>'


def build():
    for L, u in URLS.items():
        out = ROOT / u.strip("/") / "index.html"; out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(L), encoding="utf-8")
    reel = ROOT / "ai-reel/index.html"; reel.parent.mkdir(exist_ok=True)
    reel.write_text(reel_page(), encoding="utf-8")
    n = 0
    for f in ROOT.rglob("index.html"):
        rel = "/" + f.parent.relative_to(ROOT).as_posix() + "/"
        rel = "/" if rel == "/./" else rel
        if rel.startswith(("/ar/", "/wifi/")):
            continue
        s = f.read_text(encoding="utf-8")
        if '<header class="top">' not in s or '<div class="tools">' not in s:
            continue
        L = "tr" if rel.startswith("/tr/") else "en"; t = T[L]; own = rel == URLS[L]
        js = A + JS + B if own else ""
        s = strip(s)
        link = (A + f'<a class="si feat{" on" if own else ""}" href="{URLS[L]}"{" aria-current=page" if own else ""}><span class="fi">{FILM_IC}</span>'
                f'<span style="flex:1 1 auto;min-width:0;line-height:1.2">{t["nav"]}</span><em style="flex:none">{t["new"]}</em></a>' + B)
        s = s.replace('<div class="tools">', link + '<div class="tools">')
        if rel in ("/", "/tr/"):
            i = s.index('<section class="osec">\n  <div class="ohead"><h2 class="oh">' + ("Seçili projeler" if L == "tr" else "Selected projects"))
            s = s[:i] + home_block(L) + s[i:]
        if js:
            s = s.replace("</body>", js + "\n</body>", 1)
        f.write_text(s, encoding="utf-8"); n += 1
    sm = ROOT / "sitemap.xml"; x = sm.read_text(encoding="utf-8")
    for u in URLS.values():
        if f"<loc>{BASE}{u}</loc>" not in x:
            x = x.replace("</urlset>", f"  <url>\n    <loc>{BASE}{u}</loc>\n    <lastmod>{datetime.date.today().isoformat()}</lastmod>\n    <priority>0.9</priority>\n  </url>\n</urlset>")
    sm.write_text(x, encoding="utf-8")
    print(f"yapay zekâ film: 2 sayfa, menü {n} sayfada")


if __name__ == "__main__":
    build()
