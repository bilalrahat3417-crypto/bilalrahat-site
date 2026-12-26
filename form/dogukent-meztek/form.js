// Soru türleri: teyit (doğru / düzeltme), dosya (göndereceğim / yok), sec (tek seçim), cok (çok seçim), yazi, uzun, daireler, baslik
const WA = '905306264363', KEY = 'meztek_form_v1';
const T = (id, l) => ({ t: 'teyit', id, l }), D = (id, l, h, once) => ({ t: 'dosya', id, l, h, once }),
  S = (id, l, o, h) => ({ t: 'sec', id, l, o, h }), C = (id, l, o, h) => ({ t: 'cok', id, l, o, h }),
  Y = (id, l, h, a = {}) => ({ t: 'yazi', id, l, h, a }), U = (id, l, h) => ({ t: 'uzun', id, l, h }), B = l => ({ t: 'baslik', l });

const FORM = [
  ['Projedeki bilgileri kontrol edin', 'Elimizdeki projeden çıkardığımız bilgiler bunlar. Yanlış olanın doğrusunu yazın.', [
    T('t_kat', '10 kat, her katta 2 daire, toplam 20 daire'),
    T('t_tip', 'Dairelerin hepsi 3+1 ve brüt 177 m²'),
    T('t_oda', 'Salon 28 m², mutfak 20 m², balkon 10,5 m²'),
    T('t_balkon', 'Balkona oturma odasından ve mutfaktan çıkılıyor, salondan çıkılmıyor'),
    T('t_arsa', 'Arsa 48 x 43,5 m, çevresinde 1 m yüksekliğinde duvar var'),
    T('t_kapi', 'Araç girişi otopark tarafında, yola bakan duvarda'),
    S('cephe', 'Yan cephe duvarının rengi hangisi?', ['Bej', 'Beyaz', 'Başka']),
    Y('cephe_kod', 'Dış cephe boya ve kaplama kodları', 'Biliyorsanız marka, renk kodu ve ahşap görünümlü kaplamanın adı'),
    [Y('net', 'Dairenin net alanı', 'm² olarak'), Y('teslim', 'Planlanan teslim tarihi', 'Ay ve yıl')],
    [Y('asansor', 'Asansör sayısı'), Y('otopark', 'Otopark', 'Kaç araçlık, açık mı kapalı mı')],
    U('ortak', 'Zemin katta ve bahçede neler olacak?', 'Örneğin dükkân, sığınak, çocuk parkı, kamelya, güvenlik'),
    S('ruhsat', 'Yapı ruhsatı alındı mı?', ['Alındı', 'Başvuruldu', 'Henüz yok'])]],
  ['Göndereceğiniz dosyalar', 'Her satırda dosyanın sizde olup olmadığını işaretleyin. “Önce lazım” yazanlar gelmeden doğru modele ve görsele geçemiyoruz.', [
    B('Proje'),
    D('d_mimari', 'Mimari proje', 'Kat planları, kesitler ve dört cephe. DWG, RVT ya da SKP dosyası ile PDF çıktısı', 1),
    D('d_malzeme', 'Malzeme listesi ya da teknik şartname', 'Cephe, zemin, kapı, pencere, mutfak ve banyo ürünlerinin marka, model ve renkleri', 1),
    D('d_vaziyet', 'Vaziyet ve peyzaj planı', 'Bahçe, otopark, yürüyüş yolu, duvar ve giriş kapılarının yeri'),
    D('d_ic', 'İç mimari proje', 'Mutfak ve banyo çizimleri, tavan ve aydınlatma planı'),
    D('d_3d', '3D model ya da daha önce yapılmış görseller', 'SKP, 3DS Max, Revit, Lumion dosyası ya da yüksek çözünürlüklü resimler'),
    B('Firma'),
    D('d_logo', 'Meztek İnşaat ve Doğukent Meztek logoları', 'AI, SVG, EPS ya da PDF. Yoksa eldeki en büyük PNG', 1),
    D('d_marka', 'Kurumsal renkler, yazı tipi, katalog ve broşür'),
    D('d_biten', 'Tamamlanan projelerin fotoğrafları', 'Proje adı, yeri ve bitiş yılıyla birlikte'),
    B('Arsa ve şantiye'),
    D('d_arsa', 'Arsanın ve çevresinin güncel fotoğrafları', 'Yoldan görünüş, komşu parseller, balkonların bakacağı yön'),
    D('d_video', 'Varsa şantiye ve drone videoları', 'Telefondan orijinal dosya olarak gönderin, WhatsApp video olarak gönderilince kalite düşer')]],
  ['Web sitesi', 'Sitede yalnızca burada onayladığınız bilgiler yer alır.', [
    { t: 'daireler', id: 'dr', l: 'Dairelerin satış durumu', h: 'Sol ve sağ, binaya yoldan bakışa göredir.' },
    S('fiyat', 'Fiyatlar sitede yazsın mı?', ['Yazsın', 'Yazmasın, bizi arasınlar', 'Başlangıç fiyatı yazsın']),
    U('odeme', 'Fiyat ve ödeme bilgisi', 'Sitede yazacaksa fiyatlar, peşinat, taksit, takas, kredi durumu'),
    [Y('s_tel', 'Sitede görünecek satış telefonu', '', { type: 'tel', inputmode: 'tel' }), Y('s_wa', 'Satış WhatsApp numarası', '', { type: 'tel', inputmode: 'tel' })],
    [Y('s_mail', 'Satış e-postası', '', { inputmode: 'email' }), Y('s_saat', 'Satış ofisi çalışma saatleri')],
    U('s_adres', 'Satış ofisinin ve projenin adresi', 'Google Harita bağlantısı da ekleyebilirsiniz'),
    S('alan', 'Site hangi adreste yayınlansın?', ['Alan adımız var', 'Yeni alan adı alınsın', 'Karar vermedik']),
    Y('alan_ad', 'Alan adı', 'Var olan ya da istediğiniz adres. Şifre yazmayın.'),
    C('dil', 'Site hangi dillerde olsun?', ['Türkçe', 'Arapça', 'İngilizce']),
    Y('sosyal', 'Sosyal medya hesapları', 'Instagram, Facebook, YouTube'),
    U('firma', 'Meztek İnşaat’ı kısaca anlatın', 'Kuruluş yılı, tamamladığınız projeler, teslim ettiğiniz konut sayısı'),
    U('konum', 'Projenin çevresinde neler var?', 'Okul, hastane, market, ana yol. Yaklaşık uzaklıklarıyla')]],
  ['Tanıtım filmi', 'Filmin dilini ve uzunluğunu bu cevaplara göre kuracağız.', [
    C('f_yer', 'Film nerede kullanılacak?', ['Instagram ve TikTok', 'Web sitesi', 'YouTube', 'Satış ofisi ekranı', 'Televizyon', 'Dijital pano']),
    S('f_sure', 'Uzunluğu ne olsun?', ['30 saniyeye kadar', '1 dakika', '2 dakika ve üstü', 'Siz önerin']),
    U('f_alici', 'Daireleri en çok kimlere satmak istiyorsunuz?', 'Örneğin aileler, yatırımcılar, yurt dışında yaşayanlar'),
    U('f_mesaj', 'İzleyen kişinin aklında kalması gereken üç şey nedir?'),
    C('f_ses', 'Anlatım nasıl olsun?', ['Seslendirme', 'Yalnızca müzik ve yazı', 'Firma yetkilisi konuşsun', 'Siz önerin']),
    U('f_ornek', 'Beğendiğiniz film ya da site örnekleri', 'Bağlantılarını yapıştırın, neyini beğendiğinizi yazın'),
    Y('f_tarih', 'Film ve site ne zamana hazır olmalı?', 'Lansman ya da satış başlangıcı varsa tarihini yazın'),
    Y('f_santiye', 'Şantiyede çekim için kiminle görüşelim?', 'Ad, telefon ve uygun günler')]],
  ['Gönderen', '', [
    [Y('ad', 'Adınız soyadınız', '', { autocomplete: 'name', req: 'Adınızı ve soyadınızı yazın.' }), Y('gorev', 'Firmadaki göreviniz', '', { autocomplete: 'organization-title' })],
    Y('tel', 'Telefon numaranız', '', { type: 'tel', inputmode: 'tel', autocomplete: 'tel', req: 'Size ulaşabileceğimiz numarayı yazın, örneğin 0532 000 00 00.' }),
    Y('onayci', 'Görsellere ve metinlere son onayı kim verecek?', 'Ad ve telefon'),
    U('link', 'Dosyaların indirme bağlantısı', 'Google Drive, WeTransfer ya da benzeri. Drive’da “bağlantıya sahip olan herkes” açık olmalı'),
    U('not', 'Eklemek istedikleriniz'),
    { t: 'onay', id: 'onay', l: 'Verdiğim bilgilerin ve göndereceğim dosyaların web sitesinde ve tanıtım filminde kullanılmasını onaylıyorum.' }]],
];

const $ = s => document.querySelector(s), fm = $('#fm'), st = $('#st');
const hint = q => q.h ? `<span class="h" id="${q.id}_h">${q.h}</span>` : '';
const pills = (id, o, type, lbl) => `<div class="p" role="group" aria-label="${lbl}">${o.map(v => `<label><input type="${type}" name="${id}" value="${v}"><span>${v}</span></label>`).join('')}</div>`;
const KAT = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], DURUM = ['Satışta', 'Opsiyonlu', 'Satıldı', 'Satılmayacak'];
const TEYIT = ['Doğru', 'Düzeltme var'], DOSYA = ['Var, göndereceğim', 'Bizde yok', 'Başkasında'];

function draw(q) {
  if (Array.isArray(q)) return `<div class="two">${q.map(draw).join('')}</div>`;
  const { t, id, l } = q;
  if (t === 'baslik') return `<h3>${l}</h3>`;
  if (t === 'teyit') return `<div class="i"><span class="q">${l}</span>${pills(id, TEYIT, 'radio', l)}<div class="x" data-for="${id}" data-on="Düzeltme var" hidden><input name="${id}_n" aria-label="Doğrusu: ${l}" placeholder="Doğrusunu yazın"></div></div>`;
  if (t === 'dosya') return `<div class="i"><span class="q">${l}${q.once ? '<span class="tag">Önce lazım</span>' : ''}${hint(q)}</span>${pills(id, DOSYA, 'radio', l)}<div class="x" data-for="${id}" data-on="Başkasında" hidden><input name="${id}_n" aria-label="Kimden isteyelim: ${l}" placeholder="Kimden isteyelim? Ad ve telefon"></div></div>`;
  if (t === 'sec' || t === 'cok') return `<div class="f"><span class="q">${l}${hint(q)}</span>${pills(id, q.o, t === 'sec' ? 'radio' : 'checkbox', l)}</div>`;
  if (t === 'onay') return `<label class="ok"><input type="checkbox" name="${id}" value="Evet"><span>${l}</span></label>`;
  if (t === 'daireler') return `<div class="f"><span class="q">${l}${hint(q)}</span><button type="button" id="hep">Boş olanları “Satışta” yap</button><div class="kat"><b>Kat</b><b>Sol daire</b><b>Sağ daire</b>${KAT.map(k => `<b>${k}</b>` + ['sol', 'sag'].map(y => `<select name="dr_${k}_${y}" aria-label="${k}. kat ${y === 'sol' ? 'sol' : 'sağ'} daire"><option value="">Seçin</option>${DURUM.map(d => `<option>${d}</option>`).join('')}</select>`).join('')).join('')}</div></div>`;
  const { req, ...a } = q.a || {}, at = Object.entries(a).map(([k, v]) => `${k}="${v}"`).join(' ');
  const desc = [q.h && id + '_h', req && id + '_e'].filter(Boolean).join(' ');
  const com = `id="${id}" name="${id}" ${desc ? `aria-describedby="${desc}"` : ''}`;
  return `<div class="f"><label class="q" for="${id}">${l}${req ? ' (zorunlu)' : ''}${hint(q)}</label>${t === 'uzun' ? `<textarea ${com}></textarea>` : `<input ${com} ${at} ${req ? `required data-req="${req}"` : ''}>`}${req ? `<p class="e" id="${id}_e" role="alert" hidden></p>` : ''}</div>`;
}
fm.innerHTML = FORM.map(([b, d, q]) => `<section><h2>${b}</h2>${d ? `<p class="d">${d}</p>` : ''}<div>${q.map(draw).join('')}</div></section>`).join('');

const val = n => [...fm.querySelectorAll(`[name="${n}"]`)].filter(e => !/radio|checkbox/.test(e.type) || e.checked).map(e => e.value.trim()).filter(Boolean).join(', ');
const reveal = () => fm.querySelectorAll('.x').forEach(x => x.hidden = val(x.dataset.for) !== x.dataset.on);

function save() {
  const o = {};
  for (const e of fm.elements) if (e.name) { const v = val(e.name); if (v) o[e.name] = v; }
  try { localStorage.setItem(KEY, JSON.stringify(o)); st.textContent = 'Bu cihazda kaydedildi.'; } catch { st.textContent = 'Tarayıcınız kaydetmeye izin vermiyor, sayfayı kapatmadan gönderin.'; }
}
function load() {
  let o; try { o = JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return; }
  for (const e of fm.elements) if (e.name in o) {
    if (/radio|checkbox/.test(e.type)) e.checked = o[e.name].split(', ').includes(e.value) || o[e.name] === e.value; else e.value = o[e.name];
  }
}

function lines(q) {
  if (Array.isArray(q)) return q.flatMap(lines);
  if (q.t === 'baslik') return [];
  if (q.t === 'daireler') return DURUM.map(d => [d, KAT.slice().reverse().flatMap(k => [['sol', 'sol'], ['sag', 'sağ']].filter(([y]) => val(`dr_${k}_${y}`) === d).map(([, y]) => `${k} ${y}`))]).filter(([, a]) => a.length).map(([d, a]) => `Daireler, ${d.toLocaleLowerCase("tr")}: ${a.length === 20 ? 'hepsi' : a.join(', ')}`);
  const v = val(q.id); if (!v) return [];
  if (q.t === 'onay') return ['Kullanım onayı: Evet'];
  const n = fm.querySelector(`.x[data-for="${q.id}"]:not([hidden])`) ? val(q.id + '_n') : '';
  return [`${q.l.replace(/\?$/, '')}: ${v}${n ? ` (${n})` : ''}`];
}
function text() {
  const b = FORM.map(([h, , q]) => [h, q.flatMap(lines)]).filter(([, l]) => l.length).map(([h, l]) => `*${h}*\n${l.map(x => '- ' + x).join('\n')}`);
  return ['*Doğukent Meztek bilgi formu*', ...b].join('\n\n');
}

function check(e) {
  const p = $(`#${e.id}_e`), bad = e.type === 'tel' ? e.value.replace(/\D/g, '').length < 10 : !e.value.trim();
  p.hidden = !bad; p.textContent = bad ? e.dataset.req : ''; bad ? e.setAttribute('aria-invalid', 'true') : e.removeAttribute('aria-invalid');
  return !bad;
}
const clear = e => { $(`#${e.id}_e`).hidden = true; e.removeAttribute('aria-invalid'); };
const REQ = [...fm.querySelectorAll('[data-req]')];
REQ.forEach(e => { e.addEventListener('blur', () => check(e)); e.addEventListener('input', () => clear(e)); });

async function copy(t) {
  try { await navigator.clipboard.writeText(t); return true; } catch {
    const a = document.createElement('textarea'); a.value = t; document.body.append(a); a.select();
    const ok = document.execCommand('copy'); a.remove(); return ok;
  }
}
fm.addEventListener('input', () => { reveal(); save(); });
fm.addEventListener('submit', async ev => {
  ev.preventDefault();
  const bad = REQ.filter(e => !check(e));
  if (bad.length) { bad[0].focus(); st.textContent = 'Göndermek için adınızı ve telefonunuzu yazın.'; return; }
  const t = text(), url = m => `https://wa.me/${WA}?text=${encodeURIComponent(m)}`;
  if (url(t).length < 6000) { window.open(url(t), '_blank'); st.textContent = 'WhatsApp açıldı. Mesajı gönderin, ardından dosyaları aynı sohbete ekleyin.'; return; }
  // Uzun cevaplar bağlantıya sığmaz: metin kopyalanır, kişi sohbete yapıştırır.
  const w = window.open('', '_blank'), ok = await copy(t);
  if (!ok) { w && w.close(); st.textContent = 'Metin kopyalanamadı. “PDF kaydet” ile kaydedip WhatsApp’tan gönderin.'; return; }
  const u = url('Merhaba, Doğukent Meztek formunu doldurdum. Cevaplar bir sonraki mesajda.');
  if (w) w.location = u; else location.href = u;
  st.textContent = 'Cevaplarınız uzun olduğu için kopyalandı. WhatsApp’ta mesaj kutusuna yapıştırıp gönderin.';
});
$('#hep').onclick = () => { fm.querySelectorAll('select').forEach(s => s.value ||= 'Satışta'); save(); };
$('#cp').onclick = async () => { st.textContent = await copy(text()) ? 'Cevaplarınız kopyalandı.' : 'Metin kopyalanamadı, “PDF kaydet”i deneyin.'; };
const summary = () => { $('#oz').textContent = text().replace(/^\*(.*)\*$/gm, '$1'); };
$('#pr').onclick = () => { summary(); print(); };
addEventListener('beforeprint', summary);
load(); reveal();
