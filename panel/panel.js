/* Bilal Rahat · Öğrenci Paneli. Veri: Supabase (bilalrahat-panel). Anahtar yayınlanabilir anahtardır; erişimi satır güvenliği (RLS) belirler. */
(function () {
  const URL = 'https://kxyxcpknjaksirjedunt.supabase.co';
  const KEY = 'sb_publishable_uTWbFX2eJ1_X708grVYDdA_4hDNn1Aa';
  const $ = id => document.getElementById(id);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const safeUrl = u => /^https:\/\//i.test(u || '') ? u : '';
  const msg = t => { $('lgMsg').textContent = t || ''; };
  function toast(m) { const t = $('toast'); t.textContent = m; t.classList.add('on'); clearTimeout(toast.x); toast.x = setTimeout(() => t.classList.remove('on'), 2600); }
  if (!window.supabase) { msg('Bağlantı kurulamadı. Sayfayı yenile.'); return; }
  const db = window.supabase.createClient(URL, KEY);
  const SEKIL = ['Video eğitim', 'Online birebir', 'Kurumsal'];
  const GUN = ['Paz', 'Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt'];
  let me = null, role = null, view = null, selPaket = null, selDers = null;

  // ---------- giriş ekranı ----------
  const forms = ['fIn', 'fUp', 'fRs', 'fNp'];
  function showForm(f) { forms.forEach(x => { $(x).hidden = x !== f; }); msg(''); }
  document.querySelectorAll('[data-f]').forEach(b => b.onclick = () => showForm(b.dataset.f));
  const busy = (form, on) => { const b = form.querySelector('button[type=submit]'); if (b) b.disabled = on; };
  $('fIn').onsubmit = async e => { e.preventDefault(); busy(e.target, true); const { error } = await db.auth.signInWithPassword({ email: $('e1').value.trim(), password: $('p1').value }); busy(e.target, false); if (error) msg(/confirm/i.test(error.message) ? 'E-postana gelen onay bağlantısına tıkla, sonra giriş yap.' : 'E-posta ya da şifre hatalı.'); };
  $('fUp').onsubmit = async e => { e.preventDefault(); busy(e.target, true); const { data, error } = await db.auth.signUp({ email: $('e2').value.trim(), password: $('p2').value, options: { data: { ad: $('n2').value.trim() }, emailRedirectTo: location.origin + '/panel/' } }); busy(e.target, false); if (error) { msg('Kayıt yapılamadı: ' + error.message); return; } if (!data.session) { showForm('fIn'); msg('Kayıt alındı. E-postana gelen onay bağlantısına tıkla, sonra giriş yap.'); } };
  $('fRs').onsubmit = async e => { e.preventDefault(); busy(e.target, true); const { error } = await db.auth.resetPasswordForEmail($('e3').value.trim(), { redirectTo: location.origin + '/panel/' }); busy(e.target, false); msg(error ? 'Gönderilemedi: ' + error.message : 'Bağlantı e-postana gönderildi.'); };
  $('fNp').onsubmit = async e => { e.preventDefault(); busy(e.target, true); const { error } = await db.auth.updateUser({ password: $('p4').value }); busy(e.target, false); if (error) { msg('Kaydedilemedi: ' + error.message); return; } showForm('fIn'); start(); };

  db.auth.onAuthStateChange((ev, session) => {
    if (ev === 'PASSWORD_RECOVERY') { $('app').classList.remove('on'); $('login').style.display = 'grid'; showForm('fNp'); msg('Yeni şifreni belirle.'); return; }
    if (ev === 'SIGNED_IN' && (!me || me.id !== session.user.id)) setTimeout(start, 0);
    if (ev === 'SIGNED_OUT') { me = null; role = null; $('app').classList.remove('on'); $('login').style.display = 'grid'; showForm('fIn'); }
  });

  async function start() {
    const { data: { session } } = await db.auth.getSession();
    if (!session) return;
    const { data: p, error } = await db.from('profiles').select('*').eq('id', session.user.id).maybeSingle();
    if (error || !p) { msg('Profil okunamadı. Birkaç saniye sonra yeniden dene.'); return; }
    me = p; role = p.rol === 'yonetici' ? 'yon' : 'ogr';
    $('login').style.display = 'none'; $('app').classList.add('on');
    go(NAV[role][0][0]);
  }

  // ---------- kabuk ----------
  const NAV = {
    ogr: [['paket', 'Paketlerim'], ['ders', 'Dersler'], ['odev', 'Ödevler'], ['soru', 'Sorular'], ['canli', 'Canlı dersler'], ['belge', 'Belgeler'], ['sonuc', 'Sonuçlar']],
    yon: [['talep', 'Talepler'], ['ogrenci', 'Öğrenciler'], ['icerik', 'Ders içerikleri'], ['degerlendir', 'Ödev değerlendir'], ['cevap', 'Sorular'], ['paylas', 'Belge paylaş'], ['planla', 'Canlı ders planla']]
  };
  function side() {
    $('side').innerHTML = '<div class="who"><b>' + esc(me.ad || me.email) + '</b><small>' + (role === 'ogr' ? 'Öğrenci' : 'Yönetici') + '</small></div>' +
      NAV[role].map(x => '<button class="nv' + (x[0] === view ? ' on' : '') + '" data-v="' + x[0] + '">' + x[1] + '</button>').join('') +
      '<a class="nv" href="/studyo/" style="all:unset;cursor:pointer;display:block;padding:10px 12px;font-size:14px;color:var(--mute)">‹ Stüdyoya dön</a><button class="nv out" data-v="__out">Çıkış</button>';
    $('side').querySelectorAll('button.nv').forEach(b => b.onclick = () => b.dataset.v === '__out' ? db.auth.signOut() : go(b.dataset.v));
  }
  const head = (h, p) => '<div class="head"><div><h2>' + h + '</h2><p>' + p + '</p></div></div>';
  const empty = t => '<div class="c"><p style="margin:0">' + t + '</p></div>';
  async function go(v) {
    view = v; side(); $('main').innerHTML = head(NAV[role].find(x => x[0] === v)[1], 'Yükleniyor…');
    try { await V[v](); } catch (e) { $('main').innerHTML = head('Bir sorun oldu', esc(e.message || String(e))) + '<button class="btn s" id="retry">Yeniden dene</button>'; $('retry').onclick = () => go(v); }
    scrollTo(0, 0);
  }
  const q = async p => { const { data, error } = await p; if (error) throw error; return data || []; };
  const set = h => { $('main').innerHTML = h; };
  const on = (sel, fn) => $('main').querySelectorAll(sel).forEach(e => { e.onclick = ev => fn(e, ev); });
  const fmt = iso => { const d = new Date(iso); return GUN[d.getDay()] + ' ' + d.toLocaleDateString('tr-TR', { day: 'numeric', month: 'long' }) + ' · ' + d.toLocaleTimeString('tr-TR', { hour: '2-digit', minute: '2-digit' }); };
  const opts = (rows, val, label, sel) => rows.map(r => '<option value="' + esc(r[val]) + '"' + (String(r[val]) === String(sel) ? ' selected' : '') + '>' + esc(r[label]) + '</option>').join('');

  // ---------- öğrenci ----------
  async function myPaketler() { return (await q(db.from('kayitlar').select('paket_id, sekil, paketler(id, ad)').eq('ogrenci_id', me.id))).filter(k => k.paketler); }
  const V = {
    async paket() {
      const [kay, tum, tal, ders, il] = await Promise.all([myPaketler(), q(db.from('paketler').select('*').order('sira')), q(db.from('talepler').select('*, paketler(ad)').eq('ogrenci_id', me.id).eq('durum', 'bekliyor')), q(db.from('dersler').select('id, paket_id')), q(db.from('ilerleme').select('ders_id').eq('ogrenci_id', me.id))]);
      const done = new Set(il.map(x => x.ders_id)), mine = new Set(kay.map(k => k.paket_id)), wait = new Set(tal.map(t => t.paket_id));
      const rest = tum.filter(p => !mine.has(p.id) && !wait.has(p.id));
      set(head('Paketlerim', 'Onaylanan eğitimlerin burada görünür.') + '<div class="grid">' +
        kay.map(k => { const ds = ders.filter(d => d.paket_id === k.paket_id), n = ds.filter(d => done.has(d.id)).length, pr = ds.length ? Math.round(n / ds.length * 100) : 0; return '<div class="c"><span class="tagx w">' + esc(k.sekil || 'Video eğitim') + '</span><h3 style="margin-top:10px">' + esc(k.paketler.ad) + '</h3><p>' + ds.length + ' ders</p><div class="bar"><span style="width:' + pr + '%"></span></div><small style="color:var(--mute)">%' + pr + ' tamamlandı</small><div style="margin-top:14px"><button class="btn s" data-open="' + k.paket_id + '">Derslere git</button></div></div>'; }).join('') +
        tal.map(t => '<div class="c" style="border-style:dashed"><span class="tagx w">Onay bekliyor</span><h3 style="margin-top:10px">' + esc(t.paketler ? t.paketler.ad : '') + '</h3><p>' + esc(t.sekil) + ' · talebin alındı.</p></div>').join('') +
        (rest.length ? '<div class="c"><h3>Yeni eğitim talep et</h3><p>Seç, gönder; onaylanınca burada açılır.</p><div class="frm"><select id="np">' + opts(rest, 'id', 'ad') + '</select><select id="ns">' + SEKIL.map(s => '<option>' + s + '</option>').join('') + '</select><textarea id="nn" placeholder="Not (isteğe bağlı)"></textarea><button class="btn s" id="nsend">Talep gönder</button></div></div>' : '') + '</div>');
      on('[data-open]', e => { selPaket = +e.dataset.open; selDers = null; go('ders'); });
      if ($('nsend')) $('nsend').onclick = async () => { $('nsend').disabled = true; const { error } = await db.from('talepler').insert({ paket_id: +$('np').value, sekil: $('ns').value, notu: $('nn').value.trim() || null }); if (error) { toast('Gönderilemedi: ' + error.message); $('nsend').disabled = false; return; } toast('Talebin gönderildi'); go('paket'); };
    },
    async ders() {
      const kay = await myPaketler();
      if (!kay.length) { set(head('Dersler', 'Henüz onaylanmış bir eğitimin yok.') + empty('Paketlerim sayfasından eğitim talep edebilirsin.')); return; }
      if (!kay.some(k => k.paket_id === selPaket)) selPaket = kay[0].paket_id;
      const [ders, il] = await Promise.all([q(db.from('dersler').select('*').eq('paket_id', selPaket).order('sira')), q(db.from('ilerleme').select('ders_id').eq('ogrenci_id', me.id))]);
      const done = new Set(il.map(x => x.ders_id));
      if (!ders.length) { set(head('Dersler', '') + empty('Bu eğitime henüz ders eklenmedi.')); return; }
      let cur = ders.find(d => d.id === selDers) || ders.find(d => !done.has(d.id)) || ders[0]; selDers = cur.id;
      const u = safeUrl(cur.video_url);
      const player = !u ? '<div class="player"><div><b>' + cur.sira + '. ' + esc(cur.baslik) + '</b>Bu dersin videosu henüz eklenmedi</div></div>' : /\.(mp4|webm)(\?|$)/i.test(u) ? '<video class="vid" controls controlsList="nodownload" src="' + esc(u) + '"></video>' : '<iframe class="vid" src="' + esc(u) + '" allow="fullscreen; picture-in-picture; encrypted-media" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>';
      set(head('Dersler', (kay.length > 1 ? '<select id="psel" style="max-width:420px;margin-top:6px">' + opts(kay.map(k => ({ id: k.paket_id, ad: k.paketler.ad })), 'id', 'ad', selPaket) + '</select>' : esc(kay[0].paketler.ad))) +
        '<div class="two"><div>' + player + '<div class="c"><div class="row" style="padding-top:0"><div><b>' + cur.sira + '. ' + esc(cur.baslik) + '</b><small>' + (cur.odev ? 'Ödev: ' + esc(cur.odev) : 'Bu derse ödev eklenmedi') + '</small></div><div class="acts">' + (cur.odev ? '<button class="btn g s" id="toOdev">Ödeve git</button>' : '') + '<button class="btn s" id="mark"' + (done.has(cur.id) ? ' disabled' : '') + '>' + (done.has(cur.id) ? 'İzlendi ✓' : 'İzlendi olarak işaretle') + '</button></div></div></div></div>' +
        '<div class="c"><h3>Ders listesi</h3><p>' + ders.filter(d => done.has(d.id)).length + ' / ' + ders.length + ' tamamlandı</p>' + ders.map(d => '<button class="les' + (d.id === cur.id ? ' on' : '') + (done.has(d.id) ? ' done' : '') + '" data-i="' + d.id + '"><span>' + (done.has(d.id) ? '✓' : d.sira) + '</span>' + esc(d.baslik) + '</button>').join('') + '</div></div>');
      on('.les', e => { selDers = +e.dataset.i; go('ders'); });
      if ($('psel')) $('psel').onchange = () => { selPaket = +$('psel').value; selDers = null; go('ders'); };
      if ($('toOdev')) $('toOdev').onclick = () => go('odev');
      $('mark').onclick = async () => { const { error } = await db.from('ilerleme').insert({ ders_id: cur.id }); if (error) { toast('Kaydedilemedi: ' + error.message); return; } toast('Ders tamamlandı'); go('ders'); };
    },
    async odev() {
      const [ders, tes] = await Promise.all([q(db.from('dersler').select('id, sira, baslik, odev, paketler(ad)').not('odev', 'is', null).order('paket_id').order('sira')), q(db.from('teslimler').select('*').eq('ogrenci_id', me.id))]);
      const by = {}; tes.forEach(t => { by[t.ders_id] = t; });
      const list = ders.filter(d => (d.odev || '').trim());
      set(head('Ödevler', 'Ödevini metin ya da bağlantı olarak teslim et; geri bildirim burada görünür.') + (list.length ? '<div class="c">' + list.map(d => { const t = by[d.id]; return '<div class="q"><b>' + esc(d.paketler ? d.paketler.ad : '') + ' · Ders ' + d.sira + '</b><p>' + esc(d.odev) + '</p>' + (t ? '<p>Teslimin: ' + esc(t.icerik) + '</p>' + (t.geri_bildirim ? '<p class="a">' + esc(t.geri_bildirim) + '</p>' : '<p><span class="tagx w">Değerlendirme bekleniyor</span></p>') : '<textarea data-ta="' + d.id + '" placeholder="Ödevin ya da dosyanın bağlantısı" style="margin-top:10px"></textarea><div style="margin-top:10px"><button class="btn s" data-t="' + d.id + '">Teslim et</button></div>') + '</div>'; }).join('') + '</div>' : empty('Şu an bekleyen ödevin yok.')));
      on('[data-t]', async e => { const v = $('main').querySelector('[data-ta="' + e.dataset.t + '"]').value.trim(); if (!v) { toast('Önce ödevini yaz'); return; } e.disabled = true; const { error } = await db.from('teslimler').insert({ ders_id: +e.dataset.t, icerik: v }); if (error) { toast('Teslim edilemedi: ' + error.message); e.disabled = false; return; } toast('Ödev teslim edildi'); go('odev'); });
    },
    async soru() {
      const s = await q(db.from('sorular').select('*').eq('ogrenci_id', me.id).order('created_at', { ascending: false }));
      set(head('Sorular', 'Derslerle ilgili sorularını yaz; cevaplar burada birikir.') + '<div class="two"><div class="c">' + (s.length ? s.map(x => '<div class="q"><b>' + esc(x.soru) + '</b>' + (x.cevap ? '<p class="a">' + esc(x.cevap) + '</p>' : '<p>Cevap bekleniyor</p>') + '</div>').join('') : '<p style="margin:0">Henüz soru sormadın.</p>') + '</div><div class="c"><h3>Soru sor</h3><p>Hangi derste takıldığını da yaz.</p><textarea id="qt" placeholder="Sorun…"></textarea><div style="margin-top:10px"><button class="btn s" id="qs">Gönder</button></div></div></div>');
      $('qs').onclick = async () => { const v = $('qt').value.trim(); if (!v) return; $('qs').disabled = true; const { error } = await db.from('sorular').insert({ soru: v }); if (error) { toast('Gönderilemedi: ' + error.message); $('qs').disabled = false; return; } toast('Sorun gönderildi'); go('soru'); };
    },
    async canli() {
      const c = await q(db.from('canli_dersler').select('*').gte('zaman', new Date(Date.now() - 2 * 3600e3).toISOString()).order('zaman'));
      set(head('Canlı dersler', 'Planlanan derslerin ve bağlantıları.') + (c.length ? '<div class="c">' + c.map(x => '<div class="row"><div><b>' + esc(x.baslik) + '</b><small>' + fmt(x.zaman) + ' · ' + esc(x.platform) + '</small></div><div class="acts">' + (safeUrl(x.link) ? '<a class="btn s" href="' + esc(x.link) + '" target="_blank" rel="noopener">Derse katıl ›</a>' : '<span class="tagx">Bağlantı eklenecek</span>') + '</div></div>').join('') + '</div>' : empty('Planlanmış canlı dersin yok.')));
    },
    async belge() {
      const b = await q(db.from('belgeler').select('*').order('created_at', { ascending: false }));
      set(head('Belgeler', 'Ders notların, uygulama dosyaların ve sertifikan.') + (b.length ? '<div class="c">' + b.map(x => '<div class="row"><div><b>' + esc(x.baslik) + '</b><small>' + esc(x.tur) + '</small></div><div class="acts">' + (safeUrl(x.url) ? '<a class="btn g s" href="' + esc(x.url) + '" target="_blank" rel="noopener">Aç ›</a>' : '') + '</div></div>').join('') + '</div>' : empty('Henüz paylaşılan belge yok.')));
    },
    async sonuc() {
      const s = await q(db.from('sonuclar').select('*').eq('ogrenci_id', me.id).order('created_at', { ascending: false }));
      set(head('Sonuçlar', 'Quiz ve bitirme projesi değerlendirmelerin.') + (s.length ? '<div class="grid">' + s.map(x => '<div class="c"><p>' + esc(x.baslik) + '</p><div class="big">' + esc(x.puan || '—') + '</div>' + (x.durum ? '<span class="tagx w">' + esc(x.durum) + '</span>' : '') + '</div>').join('') + '</div>' : empty('Henüz sonuç girilmedi.')));
    },

    // ---------- yönetici ----------
    async talep() {
      const t = await q(db.from('talepler').select('*, profiles(ad, email), paketler(ad)').eq('durum', 'bekliyor').order('created_at'));
      set(head('Talepler', 'Onayladığında eğitim öğrencinin panelinde açılır.') + (t.length ? '<div class="c">' + t.map(x => '<div class="row"><div><b>' + esc(x.profiles ? (x.profiles.ad || x.profiles.email) : '') + '</b><small>' + esc(x.paketler ? x.paketler.ad : '') + ' · ' + esc(x.sekil) + (x.profiles ? ' · ' + esc(x.profiles.email) : '') + (x.notu ? ' · Not: ' + esc(x.notu) : '') + '</small></div><div class="acts"><button class="btn g s" data-k="' + x.id + '" data-o="0">Reddet</button><button class="btn s" data-k="' + x.id + '" data-o="1">Onayla</button></div></div>').join('') + '</div>' : empty('Bekleyen talep yok.')));
      on('[data-k]', async e => { e.disabled = true; const { error } = await db.rpc('talep_karar', { t: +e.dataset.k, onay: e.dataset.o === '1' }); if (error) { toast('Yapılamadı: ' + error.message); e.disabled = false; return; } toast(e.dataset.o === '1' ? 'Onaylandı' : 'Reddedildi'); go('talep'); });
    },
    async ogrenci() {
      const [pr, kay] = await Promise.all([q(db.from('profiles').select('*').eq('rol', 'ogrenci').order('created_at', { ascending: false })), q(db.from('kayitlar').select('ogrenci_id, paket_id, paketler(ad)'))]);
      set(head('Öğrenciler', 'Kayıtlı kişiler, eğitimleri ve sonuç girişi.') + (pr.length ? '<div class="two"><div class="c">' + pr.map(p => { const k = kay.filter(x => x.ogrenci_id === p.id); return '<div class="row"><div><b>' + esc(p.ad || p.email) + '</b><small>' + esc(p.email) + ' · ' + (k.length ? k.map(x => esc(x.paketler ? x.paketler.ad : '')).join(', ') : 'Eğitimi yok') + '</small></div></div>'; }).join('') + '</div><div class="c"><h3>Sonuç gir</h3><p>Quiz ya da bitirme projesi.</p><div class="frm"><select id="so">' + pr.map(p => '<option value="' + p.id + '">' + esc(p.ad || p.email) + '</option>').join('') + '</select><input class="f" id="sb" placeholder="Başlık (ör. Seviye 1 · Quiz)"><input class="f" id="sp" placeholder="Puan (ör. 8 / 10)"><input class="f" id="sd" placeholder="Durum (ör. Geçti)"><button class="btn s" id="ss">Kaydet</button></div></div></div>' : empty('Henüz kayıtlı öğrenci yok.')));
      if ($('ss')) $('ss').onclick = async () => { const b = $('sb').value.trim(); if (!b) { toast('Başlık yaz'); return; } const { error } = await db.from('sonuclar').insert({ ogrenci_id: $('so').value, baslik: b, puan: $('sp').value.trim() || null, durum: $('sd').value.trim() || null }); toast(error ? 'Kaydedilemedi: ' + error.message : 'Sonuç kaydedildi'); if (!error) go('ogrenci'); };
    },
    async icerik() {
      const pk = await q(db.from('paketler').select('*').order('sira'));
      if (!pk.some(p => p.id === selPaket)) selPaket = pk[0] ? pk[0].id : null;
      const ders = selPaket ? await q(db.from('dersler').select('*').eq('paket_id', selPaket).order('sira')) : [];
      set(head('Ders içerikleri', 'Her derse video bağlantısını ve ödev metnini ekle.') + '<select id="psel" style="max-width:460px;margin-bottom:14px">' + opts(pk, 'id', 'ad', selPaket) + '</select><div class="c">' + ders.map(d => '<div class="q"><b>' + d.sira + '. ' + esc(d.baslik) + '</b><div class="frm" style="margin-top:10px"><input class="f" data-v="' + d.id + '" placeholder="Video bağlantısı (https://…)" value="' + esc(d.video_url || '') + '"><textarea data-o="' + d.id + '" placeholder="Ödev metni">' + esc(d.odev || '') + '</textarea><div><button class="btn s" data-save="' + d.id + '">Kaydet</button></div></div></div>').join('') + '</div>');
      $('psel').onchange = () => { selPaket = +$('psel').value; go('icerik'); };
      on('[data-save]', async e => { const id = e.dataset.save, v = $('main').querySelector('[data-v="' + id + '"]').value.trim(), o = $('main').querySelector('[data-o="' + id + '"]').value.trim(); if (v && !safeUrl(v)) { toast('Bağlantı https:// ile başlamalı'); return; } const { error } = await db.from('dersler').update({ video_url: v || null, odev: o || null }).eq('id', +id); toast(error ? 'Kaydedilemedi: ' + error.message : 'Kaydedildi'); });
    },
    async degerlendir() {
      const t = await q(db.from('teslimler').select('*, profiles(ad, email), dersler(sira, baslik, odev)').eq('durum', 'teslim').order('created_at'));
      set(head('Ödev değerlendir', 'Kısa geri bildirim: bir iyi yan, bir düzeltme, bir sonraki adım.') + (t.length ? '<div class="c">' + t.map(x => '<div class="q"><b>' + esc(x.profiles ? (x.profiles.ad || x.profiles.email) : '') + ' · Ders ' + (x.dersler ? x.dersler.sira + ' · ' + esc(x.dersler.baslik) : '') + '</b><p>Ödev: ' + esc(x.dersler ? x.dersler.odev : '') + '</p><p>Teslim: ' + esc(x.icerik) + '</p><textarea data-fb="' + x.id + '" placeholder="Geri bildirim" style="margin-top:10px"></textarea><div style="margin-top:10px"><button class="btn s" data-send="' + x.id + '">Gönder</button></div></div>').join('') + '</div>' : empty('Değerlendirilecek ödev yok.')));
      on('[data-send]', async e => { const v = $('main').querySelector('[data-fb="' + e.dataset.send + '"]').value.trim(); if (!v) { toast('Önce geri bildirimi yaz'); return; } e.disabled = true; const { error } = await db.from('teslimler').update({ geri_bildirim: v, durum: 'degerlendirildi' }).eq('id', +e.dataset.send); if (error) { toast('Gönderilemedi: ' + error.message); e.disabled = false; return; } toast('Geri bildirim gönderildi'); go('degerlendir'); });
    },
    async cevap() {
      const s = await q(db.from('sorular').select('*, profiles(ad, email)').is('cevap', null).order('created_at'));
      set(head('Sorular', 'Öğrencilerden gelen cevapsız sorular.') + (s.length ? '<div class="c">' + s.map(x => '<div class="q"><b>' + esc(x.profiles ? (x.profiles.ad || x.profiles.email) : '') + '</b><p>' + esc(x.soru) + '</p><textarea data-c="' + x.id + '" placeholder="Cevap" style="margin-top:10px"></textarea><div style="margin-top:10px"><button class="btn s" data-ans="' + x.id + '">Cevapla</button></div></div>').join('') + '</div>' : empty('Cevap bekleyen soru yok.')));
      on('[data-ans]', async e => { const v = $('main').querySelector('[data-c="' + e.dataset.ans + '"]').value.trim(); if (!v) return; e.disabled = true; const { error } = await db.from('sorular').update({ cevap: v }).eq('id', +e.dataset.ans); if (error) { toast('Gönderilemedi: ' + error.message); e.disabled = false; return; } toast('Cevaplandı'); go('cevap'); });
    },
    async paylas() {
      const [pk, pr, b] = await Promise.all([q(db.from('paketler').select('id, ad').order('sira')), q(db.from('profiles').select('id, ad, email').eq('rol', 'ogrenci')), q(db.from('belgeler').select('*, paketler(ad), profiles(ad, email)').order('created_at', { ascending: false }))]);
      set(head('Belge paylaş', 'Dosyayı bir bulut klasörüne yükle, bağlantısını buraya ekle.') + '<div class="two"><div class="c"><h3>Yeni belge</h3><p>Bir eğitimin tüm öğrencilerine ya da tek kişiye.</p><div class="frm"><input class="f" id="bn" placeholder="Belge adı"><select id="bk"><option>Ders notu</option><option>Uygulama dosyası</option><option>Skill</option><option>Sertifika</option></select><input class="f" id="bu" placeholder="Bağlantı (https://…)"><select id="bh"><optgroup label="Eğitim">' + pk.map(p => '<option value="p' + p.id + '">' + esc(p.ad) + '</option>').join('') + '</optgroup><optgroup label="Tek öğrenci">' + pr.map(p => '<option value="o' + p.id + '">' + esc(p.ad || p.email) + '</option>').join('') + '</optgroup></select><button class="btn s" id="bs">Paylaş</button></div></div><div class="c"><h3>Paylaşılan belgeler</h3><p>' + b.length + ' belge</p>' + b.map(x => '<div class="row"><div><b>' + esc(x.baslik) + '</b><small>' + esc(x.tur) + ' · ' + esc(x.paketler ? x.paketler.ad : x.profiles ? (x.profiles.ad || x.profiles.email) : '') + '</small></div><div class="acts"><button class="btn g s" data-del="' + x.id + '">Kaldır</button></div></div>').join('') + '</div></div>');
      $('bs').onclick = async () => { const n = $('bn').value.trim(), u = $('bu').value.trim(), h = $('bh').value; if (!n || !safeUrl(u)) { toast('Ad ve https:// ile başlayan bağlantı gerekli'); return; } const row = { baslik: n, tur: $('bk').value, url: u }; if (h[0] === 'p') row.paket_id = +h.slice(1); else row.ogrenci_id = h.slice(1); const { error } = await db.from('belgeler').insert(row); toast(error ? 'Paylaşılamadı: ' + error.message : 'Belge paylaşıldı'); if (!error) go('paylas'); };
      on('[data-del]', async e => { const { error } = await db.from('belgeler').delete().eq('id', +e.dataset.del); toast(error ? 'Kaldırılamadı: ' + error.message : 'Belge kaldırıldı'); if (!error) go('paylas'); });
    },
    async planla() {
      const [pk, c] = await Promise.all([q(db.from('paketler').select('id, ad').order('sira')), q(db.from('canli_dersler').select('*, paketler(ad)').gte('zaman', new Date(Date.now() - 2 * 3600e3).toISOString()).order('zaman'))]);
      set(head('Canlı ders planla', 'Eklediğin ders, o eğitimin öğrencilerinin takviminde bağlantısıyla görünür.') + '<div class="two"><div class="c"><h3>Yeni canlı ders</h3><p>Meet ya da Zoom bağlantısını yapıştır.</p><div class="frm"><input class="f" id="ct" placeholder="Ders adı"><input class="f" id="cz" type="datetime-local" aria-label="Tarih ve saat"><select id="cp"><option>Google Meet</option><option>Zoom</option></select><input class="f" id="cl" placeholder="Bağlantı (https://…)"><select id="ck"><option value="">Tüm öğrenciler (ör. aylık soru-cevap)</option>' + opts(pk, 'id', 'ad') + '</select><button class="btn s" id="cadd">Takvime ekle</button></div></div><div class="c"><h3>Planlanan dersler</h3><p>' + c.length + ' ders</p>' + c.map(x => '<div class="row"><div><b>' + esc(x.baslik) + '</b><small>' + fmt(x.zaman) + ' · ' + esc(x.platform) + ' · ' + esc(x.paketler ? x.paketler.ad : 'Tüm öğrenciler') + '</small></div><div class="acts"><button class="btn g s" data-del="' + x.id + '">Kaldır</button></div></div>').join('') + '</div></div>');
      $('cadd').onclick = async () => { const t = $('ct').value.trim(), z = $('cz').value, l = $('cl').value.trim(); if (!t || !z) { toast('Ders adı ve tarih gerekli'); return; } if (l && !safeUrl(l)) { toast('Bağlantı https:// ile başlamalı'); return; } const { error } = await db.from('canli_dersler').insert({ baslik: t, zaman: new Date(z).toISOString(), platform: $('cp').value, link: l || null, paket_id: $('ck').value ? +$('ck').value : null }); toast(error ? 'Eklenemedi: ' + error.message : 'Takvime eklendi'); if (!error) go('planla'); };
      on('[data-del]', async e => { const { error } = await db.from('canli_dersler').delete().eq('id', +e.dataset.del); toast(error ? 'Kaldırılamadı: ' + error.message : 'Ders kaldırıldı'); if (!error) go('planla'); });
    }
  };
  start();
})();
