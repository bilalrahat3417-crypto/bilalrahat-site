// Meztek daire seçici. Görüntüler Blender render'ıdır (render360.py); buradaki kamera tanımları o betikle aynı olmalı.
{
/* ---- AYARLAR: satış listesi ve telefon buradan değişir ---- */
const TELEFON = '905306264363';
const LISTE_VAR = false;       // Meztek satış listesini verince true yapın ve aşağıdaki iki listeyi doldurun (örn. '2-sol')
const SATILDI = [], OPSIYON = [];

const $ = i => document.getElementById(i);
const st = k => !LISTE_VAR ? ['m', 'Bilgi alın'] : SATILDI.includes(k) ? ['s', 'Satıldı'] : OPSIYON.includes(k) ? ['r', 'Opsiyonlu'] : ['m', 'Müsait'];
/* oda: ad, m², plan dikdörtgeni (cm: x0,x1,y0,y1), görseller, açıklama */
const ROOMS = {
  salon: ['Salon', '28', 6, 400, 1, 694, ['salon1', 'salon2'], 'Yola bakan geniş salon. Oturma grubu ve yemek masası aynı alanda.'],
  mutfak: ['Mutfak', '20', 410, 756, 130, 694, ['mutfak1', 'mutfak2'], 'Yemek masası sığan mutfak. Cam kapısı doğrudan balkona açılıyor.'],
  balkon: ['Balkon', '10,5', 768, 1182, 109, 377, ['balkon'], 'Köşe balkona hem mutfaktan hem oturma odasından çıkılıyor.'],
  oturma: ['Oturma odası', '22,5', 766, 1161, 387, 941, ['oturma1', 'oturma2'], 'Balkona açılan, yan cepheden de ışık alan günlük oturma odası.'],
  cocuk: ['Çocuk odası', '11', 766, 1062, 951, 1297, ['cocuk'], 'Yatak, çalışma masası ve dolap sığan oda.'],
  yatak: ['Yatak odası', '18,5', 380, 810, 1307, 1727, ['yatak1', 'yatak2'], 'Kendi giyinme odası ve duşu olan ebeveyn odası.'],
  banyo: ['Banyo', '5,2', 380, 627, 1089, 1297, ['banyo'], 'Cam bölmeli duş, asma klozet ve lavabo.'],
  giy: ['Giyinme', '5', 132, 370, 1391, 1599, [], ''], dus: ['Duş', '3', 132, 370, 1609, 1727, [], ''], wc: ['WC', '', 380, 627, 966, 1080, [], ''], hol: ['Hol', '', 239, 756, 704, 916, [], '']
};
const PANO = [];   // 360 görüntüsü (img/p_<oda>.webp) hazır olan odalar
const S = { mode: 'bina', kat: 7, yon: 'sol', sec: false, panel: false, oda: 'salon', aci: 0 };
const ad = () => `${S.kat}. kat, ${S.yon == 'sol' ? 'sol' : 'sağ'} daire`;

/* ---- geometri: Blender koordinatları (x: yoldan bakınca sola +, y: yola doğru +, z: yukarı), metre ---- */
const K = 1.011 / 100, GZ = .55, FH = 3.05, CH = 2.8, N = 10, STEP = 2, NF = 360 / STEP, KN = 10 / STEP, AD = 10, AV = 8;   // STEP: dönüş karesi adımı (derece), AD: yüklenmiş kare adımı, AV: görsel sürümü
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], norm = a => { const l = Math.hypot(...a); return a.map(v => v / l); };
const mkcam = (p, t, lens, ar = 4 / 3) => { const f = norm(sub(t, p)), r = norm(cross(f, [0, 0, 1])), u = cross(r, f); return { p, f, r, u, k: lens / 36, ar }; };
const proj = (c, P) => { const d = sub(P, c.p), z = dot(d, c.f); return [.5 + dot(d, c.r) / z * c.k, .5 - dot(d, c.u) / z * c.k * c.ar]; };
const zf = k => GZ + (k - 1) * FH, sx = y => y == 'sol' ? 1 : -1;
const camT = i => { const a = (-30 + STEP * i) * Math.PI / 180; return mkcam([74 * Math.sin(a), -8.7 + 74 * Math.cos(a), 24], [0, -8.7, 15.5], 37 * (4 / 3) / 2, 2); };   // dönüş kareleri 2:1 geniş format
const camK = k => { const t = [0, -8.7, zf(k) + .6]; return mkcam([0, t[1] + 40 * .574, t[2] + 40 * .819], t, 35); };
const camF = y => { const t = [5.9 * sx(y), -8.9, zf(6) + .3]; return mkcam([t[0], t[1] + 35 * .208, t[2] + 35 * .978], t, 35); };
const FP = [[-.5, 408, -6, 702], [408, 766, 122, 702], [766, 1190, 100, 392], [766, 1170, 380, 950], [232, 1071, 702, 1306], [125, 819, 1306, 1735]];
const rbox = (y, a, b, c, d, z0, z1, g = 0) => { const x0 = sx(y) * (a + .5) * K, x1 = sx(y) * (b + .5) * K; return [Math.min(x0, x1) - g, Math.max(x0, x1) + g, -d * K - g, -c * K + g, z0, z1]; };
const flat = (k, y, h = FH - .08) => FP.map(r => rbox(y, ...r, zf(k), zf(k) + h, .12));
const corners = b => [0, 1, 2, 3, 4, 5, 6, 7].map(i => [b[i & 1], b[2 + (i >> 1 & 1)], b[4 + (i >> 2)]]);
function hull(p) { p = p.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]); const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), h = []; for (const pass of [p, p.slice().reverse()]) { const s = h.length; for (const q of pass) { while (h.length - s >= 2 && cr(h[h.length - 2], h[h.length - 1], q) <= 0) h.pop(); h.push(q); } h.pop(); } return h; }
function rayBox(o, d, b) { let t0 = 0, t1 = 1e9; for (let i = 0; i < 3; i++) { const a = (b[2 * i] - o[i]) / d[i], c = (b[2 * i + 1] - o[i]) / d[i]; t0 = Math.max(t0, Math.min(a, c)); t1 = Math.min(t1, Math.max(a, c)); } return t0 <= t1 ? t0 : null; }

/* ---- sayfa parçaları ---- */
for (let k = N; k; k--) $('rail').insertAdjacentHTML('beforeend', `<button data-f="${k}" aria-label="${k}. kat">${k}</button>`);
let l = ''; for (let k = N; k; k--) { l += `<div class="fl"><b>${k}. kat</b>` + ['sol', 'sag'].map(y => { const s = st(k + '-' + y); return `<button data-k="${k}-${y}" class="${s[0]}">${y == 'sol' ? 'Sol' : 'Sağ'}<span>${s[1]}</span></button>`; }).join('') + '</div>'; }
$('floors').innerHTML = l; $('lh').textContent = LISTE_VAR ? `20 dairenin ${20 - SATILDI.length - OPSIYON.length} tanesi müsait` : 'Dairenizi seçin'; $('dur').hidden = $('cdw').hidden = !LISTE_VAR;
$('chips').innerHTML = Object.keys(ROOMS).filter(r => ROOMS[r][6].length).map(r => `<button data-r="${r}">${ROOMS[r][0]}</button>`).join('');
const stage = $('bina'), view = $('view'), ov = $('ov'), g2 = ov.getContext('2d'), lbl = $('lbl'), pins = $('pins'), tip = $('tip');
const roomEl = {}; for (const r in ROOMS) { const has = ROOMS[r][6].length, e = document.createElement(has ? 'button' : 'span'); e.innerHTML = ROOMS[r][0].replace(' odası', '<i>&nbsp;odası</i>') + (ROOMS[r][1] ? `<i>&nbsp;· ${ROOMS[r][1]} m²</i>` : ''); if (has) e.dataset.r = r; lbl.append(e); roomEl[r] = e; }
const coreEl = document.createElement('span'); coreEl.textContent = 'Asansör ve merdiven'; lbl.append(coreEl);
const pinEl = {}; for (const y of ['sol', 'sag']) { const b = document.createElement('button'); pins.append(b); pinEl[y] = b; }

/* ---- görüntüler: dönüş kareleri küçük boyda tuvale çizilir, durunca o açının büyük hâli yüklenir ---- */
const have = [], TF = []; let fr = 0, hover = null;
const p2 = i => String(i).padStart(2, '0'), tsrc = i => `img/a/a${String(i * STEP).padStart(3, '0')}.webp?v=${AV}`;
const tc = $('tc'), gt = tc.getContext('2d'), gb = $('bg').getContext('2d'), hi = $('hi'), vt = $('vt'), vk = $('vk');
function drawT() { const f = TF[fr]; if (f && have[fr] && !insa) { gt.drawImage(f, 0, 0, tc.width, tc.height); arka(f); } }
function arka(f) { { const w = f.width, h = f.height, e = w * .05;
    if (stage.clientHeight * 1.4 >= stage.clientWidth) { gb.drawImage(f, 0, 0, w, h * .03, 0, 0, 32, 8); gb.fillStyle = '#1b2128'; gb.fillRect(0, 8, 32, 8); }   // dik ekran: üstte gökyüzü, altta koyu zemin
    else { gb.drawImage(f, 0, 0, e, h, 0, 0, 16, 16); gb.drawImage(f, w - e, 0, e, h, 16, 0, 16, 16); } } }
function loadT(i, cb) { const im = new Image(); im.decoding = 'async'; im.onload = () => { have[i] = 1; if (i == fr) { drawT(); $('load').hidden = true; } cb && cb(); }; im.onerror = () => cb && cb(); im.src = tsrc(i); TF[i] = im; }
{ const sira = []; for (const a of [90, 30, 10, 6, 2, 1]) for (let g = 0; g < 360; g += a) if (g % AD == 0 && g % STEP == 0 && !sira.includes(g / STEP)) sira.push(g / STEP);   // önce ana açılar, sonra aralar
  let n = 0; const sonra = () => { if (n < sira.length) loadT(sira[n++], sonra); }; for (let q = 0; q < 6; q++) sonra(); }
const nearest = (i, dir) => { for (let n = 0; n <= NF / 2; n++) for (const s of [dir, -dir]) { const j = ((i + s * n) % NF + NF) % NF; if (have[j]) return j; } return fr; };
/* ---- sesler: dosya yok, tarayıcıda üretilir; ilk dokunuştan sonra başlar ---- */
let ac = null, sesAcik = true; try { sesAcik = localStorage.getItem('mz-ses') != '0'; } catch { }
const SES = {
  hover: (c, t, o) => ton(c, t, o, 1500, 1100, .035, .05), tik: (c, t, o) => { ton(c, t, o, 900, 320, .06, .16); gur(c, t, o, 3200, 3200, .02, .10); },
  pop: (c, t, o) => ton(c, t, o, 420, 760, .08, .09), vus: (c, t, o) => gur(c, t, o, 300, 1700, .42, .12), tok: (c, t, o) => { ton(c, t, o, 120, 48, .16, .34); gur(c, t, o, 900, 300, .05, .10); }
};
function ton(c, t, o, f0, f1, d, g) { const s = c.createOscillator(), a = c.createGain(); s.type = 'sine'; s.frequency.setValueAtTime(f0, t); s.frequency.exponentialRampToValueAtTime(f1, t + d); a.gain.setValueAtTime(g, t); a.gain.exponentialRampToValueAtTime(.0001, t + d); s.connect(a).connect(o); s.start(t); s.stop(t + d); }
let gb0 = null; function gur(c, t, o, f0, f1, d, g) { if (!gb0) { gb0 = c.createBuffer(1, c.sampleRate, c.sampleRate); const x = gb0.getChannelData(0); for (let i = 0; i < x.length; i++) x[i] = Math.random() * 2 - 1; } const s = c.createBufferSource(), q = c.createBiquadFilter(), a = c.createGain(); s.buffer = gb0; q.type = 'bandpass'; q.Q.value = .8; q.frequency.setValueAtTime(f0, t); q.frequency.exponentialRampToValueAtTime(f1, t + d); a.gain.setValueAtTime(.0001, t); a.gain.exponentialRampToValueAtTime(g, t + d * .35); a.gain.exponentialRampToValueAtTime(.0001, t + d); s.connect(q).connect(a).connect(o); s.start(t, Math.random() * .4, d + .02); }
const ses = n => { if (sesAcik && ac && ac.state == 'running') SES[n](ac, ac.currentTime, ac.destination); };
addEventListener('pointerdown', () => { try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); if (ac.state != 'running') ac.resume(); } catch { } }, { capture: true });
const sesYaz = () => { $('ses').textContent = sesAcik ? 'Ses açık' : 'Ses kapalı'; $('ses').setAttribute('aria-pressed', sesAcik); };
$('ses').onclick = () => { sesAcik = !sesAcik; try { localStorage.setItem('mz-ses', sesAcik ? '1' : '0'); } catch { } sesYaz(); ses('tik'); }; sesYaz();
/* ---- açılış: kamera dönerken katlar üst üste oturur (img/g00-g35) ---- */
const INSA_VAR = false;   // img/g00-g35 eklenince true
const GF = []; let insa = 0; $('kur').hidden = !INSA_VAR;
const ciz = f => { gt.drawImage(f, 0, 0, tc.width, tc.height); arka(f); };
async function kur() {
  if (!INSA_VAR || insa || S.mode != 'bina') return; const no = insa = Date.now(); clearTimeout(hiT); hi.style.opacity = 0; hover = null; draw(); stage.classList.add('insa');
  const hazir = Promise.all(Array.from({ length: 36 }, (_, i) => GF[i] || new Promise((ok, no) => { const im = new Image(); im.onload = () => { GF[i] = im; ok(im); }; im.onerror = no; im.src = `img/g${p2(i)}.webp`; })));
  let kareler = null; try { kareler = await Promise.race([hazir, new Promise(r => setTimeout(() => r(null), GF.length ? 9000 : 5000))]); } catch { }
  if (kareler && insa == no && S.mode == 'bina') { $('load').hidden = true; let i = 0, son = 0; await new Promise(bitti => { const ad = t => { if (insa != no || S.mode != 'bina') return bitti(); if (t - son >= 82) { son = t; if (i > 35) return bitti(); ciz(kareler[i]); if (i && i % 3 == 0) ses(i < 33 ? 'tok' : 'vus'); i++; } requestAnimationFrame(ad); }; requestAnimationFrame(ad); }); }
  if (insa == no) dur();
}
function dur() { if (!insa) return; insa = 0; stage.classList.remove('insa'); if (S.mode == 'bina') { fr = 0; cur.cam = camT(0); drawT(); sharp(); draw(); } }
let hiT = 0;
function sharp() {   // durunca net kare
  clearTimeout(hiT); hi.style.transition = 'none'; hi.style.opacity = 0;
  hiT = setTimeout(() => { if (fr % KN) return spin(Math.round(fr / KN) * KN); const f = fr, n = new Image(); n.onload = () => { if (f != fr || S.mode != 'bina' || down) return; hi.src = n.src; hi.style.transition = ''; hi.style.opacity = 1; }; n.src = `img/h${p2(f / KN)}.webp?v=${AV}`; }, 320);
}
const im = [$('ia'), $('ib')]; let act = 0, curSrc = '';
function show(src) {
  if (src == curSrc) return; curSrc = src; $('load').hidden = false; $('load').textContent = 'Görüntü yükleniyor…';
  const n = im[1 - act]; n.onload = () => { if (curSrc != src) return; n.style.opacity = 1; im[act].style.opacity = 0; act = 1 - act; $('load').hidden = true; };
  n.onerror = () => { $('load').textContent = 'Görüntü yüklenemedi. Sayfayı yenileyin.'; }; n.src = src;
}

/* ---- hangi durumda hangi görüntü, kamera ve odak ---- */
let cur = null, R = { x: 0, y: 0, w: 1, h: 1 }, durum = false;
function viewFor() {
  const W = stage.clientWidth, H = stage.clientHeight, m = W < 680, cardH = $('card').hidden ? 150 : $('card').offsetHeight;
  if (S.mode == 'bina') return { cam: camT(fr), box: [-12.6, 12.6, -18, 1, 0, 33.5], whole: 1, cap: 1, min: 1, safe: m ? [0, 60, 50, $('intro').offsetHeight + 30] : [Math.min(W * .33, 440), 44, 60, 24] };
  if (!S.sec) return { cam: camK(S.kat), src: `img/k${String(S.kat).padStart(2, '0')}.webp?v=${AV}`, box: [-12.7, 12.7, -17.8, .8, zf(S.kat), zf(S.kat) + 3], cap: 1.12, min: .55, safe: m ? [6, 104, 54, cardH + 20] : [40, 76, 90, 60] };
  if (!S.panel) return { cam: camF(S.yon), src: `img/f_${S.yon}.webp?v=${AV}`, box: rbox(S.yon, 0, 1190, 0, 1737, zf(6), zf(6) + 2.8), cap: 1.25, min: .5, free: 1, safe: m ? [8, 104, 54, cardH + 28] : [Math.min(W * .38, 480), 44, 80, 36] };
  const [, , a, b, c, d] = ROOMS[S.oda]; return { cam: camF(S.yon), src: `img/f_${S.yon}.webp?v=${AV}`, box: rbox(S.yon, a, b, c, d, zf(6), zf(6) + 2.8, 1.6), cap: 1.7, min: .5, free: 1, safe: m ? [8, 60, 8, H * .58 + 8] : [416, 24, 80, 24] };
}
function layout(instant) {
  const W = stage.clientWidth, H = stage.clientHeight; if (!W || !H) return;
  cur = viewFor(); const AR = cur.cam.ar, pts = corners(cur.box).map(p => proj(cur.cam, p)), xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const fx0 = Math.min(...xs), fx1 = Math.max(...xs), fy0 = Math.min(...ys), fy1 = Math.max(...ys), [sl, stp, sr, sb] = cur.safe;
  const cover = Math.max(W, H * AR), fit = Math.min((W - sl - sr) / (fx1 - fx0), (H - stp - sb) / (fy1 - fy0) * AR);
  let w = fit >= cover ? Math.min(fit, cover * cur.cap) : Math.max(fit, cover * cur.min);
  if (cur.whole) w = W < 680 ? W / .62 : W > H * 1.4 ? H * AR : W;   // açılışta görüntünün tamamı ekrana sığar
  const h = w / AR;
  let x = sl + (W - sl - sr) / 2 - (fx0 + fx1) / 2 * w, y = stp + (H - stp - sb) / 2 - (fy0 + fy1) / 2 * h;
  if (cur.free) x = Math.max(x, Math.min(0, W - w)); else x = w >= W ? Math.min(0, Math.max(W - w, x)) : (W - w) / 2;
  if (cur.whole) { x = W < 680 ? W / 2 - w * .5 : (W - w) / 2; y = W < 680 ? Math.max(56, 56 + (H - sb - 56 - h) / 2) : (H - h) / 2; }
  if (h >= H) y = Math.min(0, Math.max(H - h, y));
  const moved = Math.abs(R.w - w) > 1 || Math.abs(R.x - x) > 1 || Math.abs(R.y - y) > 1;
  R = { x, y, w, h };
  if (instant) { stage.classList.add('noan'); requestAnimationFrame(() => requestAnimationFrame(() => stage.classList.remove('noan'))); }
  // katman sabit boyda kalır, yalnızca transform değişir: tarayıcı görüntüyü yeniden boyutlandırmaz
  const el = S.mode == 'bina' ? vt : vk; el.style.width = cover + 'px'; el.style.height = cover / AR + 'px'; el.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${(w / cover).toFixed(4)})`;
  vt.style.opacity = S.mode == 'bina' ? 1 : 0; vk.style.opacity = S.mode == 'bina' ? 0 : 1; vt.classList.toggle('lb', S.mode == 'bina' && h < H - 1); vt.classList.toggle('sb', S.mode == 'bina' && w < W - 1);
  const d = Math.min(devicePixelRatio || 1, 1.5), cw = Math.round(W * d), ch = Math.round(H * d); if (ov.width != cw || ov.height != ch) { ov.width = cw; ov.height = ch; }
  if (moved && !instant) { stage.classList.add('mv'); clearTimeout(layout.t); layout.t = setTimeout(() => { stage.classList.remove('mv'); }, 760); }
  draw();
}
function fill(boxes, color) { g2.beginPath(); for (const b of boxes) { const hp = hull(corners(b).map(p => proj(cur.cam, p))); hp.forEach((p, i) => g2[i ? 'lineTo' : 'moveTo']((R.x + p[0] * R.w) * ov.width / stage.clientWidth, (R.y + p[1] * R.h) * ov.height / stage.clientHeight)); g2.closePath(); } g2.fillStyle = color; g2.fill(); }
const put = (el, P) => { const [nx, ny] = proj(cur.cam, P), x = R.x + nx * R.w, y = R.y + ny * R.h, ok = x > 4 && x < stage.clientWidth - 4 && y > 50 && y < stage.clientHeight - 4 && !(y < 118 && x < 230); el.style.visibility = ok ? '' : 'hidden'; el.style.transform = `translate(-50%,-50%) translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; };
function draw() {
  g2.clearRect(0, 0, ov.width, ov.height); const kat = S.mode == 'kat', small = stage.clientWidth < 680;
  if (!kat) { if (durum) for (const [list, col] of [[SATILDI, 'rgba(16,21,27,.72)'], [OPSIYON, 'rgba(184,116,47,.5)']]) fill(list.flatMap(k => flat(...k.split('-'))), col); if (hover) fill(flat(...hover), st(hover.join('-'))[0] == 's' ? 'rgba(16,21,27,.6)' : 'rgba(240,160,90,.5)'); }
  else if (!S.sec && hover) fill(flat(...hover, .06), 'rgba(240,160,90,.4)');
  else if (S.panel) { const [, , a, b, c, d] = ROOMS[S.oda]; fill([rbox(S.yon, a, b, c, d, zf(6), zf(6) + .03)], 'rgba(240,160,90,.3)'); }
  for (const y of ['sol', 'sag']) { const b = pinEl[y], s = st(S.kat + '-' + y); b.hidden = !kat || S.sec; if (!b.hidden) { b.dataset.k = S.kat + '-' + y; b.className = s[0]; b.innerHTML = `${LISTE_VAR ? "<i></i>" : ""}${y == 'sol' ? 'Sol' : 'Sağ'} daire${small || !LISTE_VAR ? '' : ' · ' + s[1]}`; b.setAttribute('aria-label', `${y == 'sol' ? 'Sol' : 'Sağ'} daire, ${s[1]}`); put(b, [sx(y) * 6.3, -7.6, zf(S.kat) + 2]); } }
  coreEl.hidden = !kat || S.sec; if (!coreEl.hidden) put(coreEl, [0, -11, zf(S.kat) + 3.1]);
  for (const r in roomEl) { const e = roomEl[r], [, , a, b, c, d, ph] = ROOMS[r]; e.hidden = !kat || !S.sec || (small && !ph.length); e.classList.toggle('on', S.panel && r == S.oda); if (!e.hidden) put(e, [sx(S.yon) * ((a + b) / 2 + .5) * K, -(c + d) / 2 * K, zf(6) + 1.2]); }
  tip.hidden = kat || !hover; if (!tip.hidden) { const [k, y] = hover; tip.textContent = `${k}. kat, ${y == 'sol' ? 'sol' : 'sağ'} daire${LISTE_VAR ? ' · ' + st(k + '-' + y)[1] : ''}`; put(tip, [sx(y) * 6.3, -8.7, zf(k) + FH + 1.6]); }
}

/* ---- durum ---- */
function sync(why) {
  const kat = S.mode == 'kat', k = S.kat + '-' + S.yon, s = st(k);
  stage.classList.toggle('kat', kat); $('intro').hidden = kat; $('back').hidden = !kat; $('turn').hidden = kat; $('card').hidden = !kat || S.panel; $('panel').hidden = !S.panel;
  for (const b of $('rail').querySelectorAll('button')) b.setAttribute('aria-pressed', kat && +b.dataset.f == S.kat);
  for (const e of document.querySelectorAll('.floors [data-k]')) e.classList.toggle('on', S.sec && e.dataset.k == k);
  $('cn').textContent = S.sec ? ad() : S.kat + '. kat'; $('cp').textContent = S.sec ? '' : 'Bu katta iki daire var. Görmek istediğinize dokunun.'; $('cdl').hidden = $('cb').hidden = !S.sec; $('cd').textContent = s[1];
  $('pn').textContent = ad(); $('ps').textContent = '3+1, 177 m²' + (LISTE_VAR ? ' · ' + s[1] : '');
  const [n, al, , , , , ph, t] = ROOMS[S.oda]; $('rn').textContent = n; $('ra').textContent = al ? al + ' m²' : ''; $('rt').textContent = t;
  if (S.panel) { const p = $('photo'); p.src = `img/${ph[S.aci % ph.length]}.jpg?v=${AV}`; p.alt = n + ' görseli'; p.className = S.yon == 'sag' ? 'flip' : ''; }
  $('p360').hidden = !PANO.includes(S.oda);
  $('ang').innerHTML = ph.length > 1 ? ph.map((_, i) => `<button data-a="${i}" aria-pressed="${i == S.aci}">${i + 1}. açı</button>`).join('') : '';
  for (const b of $('chips').children) b.setAttribute('aria-pressed', b.dataset.r == S.oda);
  const m = `Merhaba, Doğukent Meztek projesindeki ${S.sec ? ad() : 'daireler'} (3+1, 177 m²) hakkında fiyat ve ödeme bilgisi almak istiyorum.`;
  $('msg').textContent = m; $('wa').href = `https://wa.me/${TELEFON}?text=${encodeURIComponent(m)}`;
  if (why == 'foto') return;
  hover = null; const v = viewFor(); if (S.mode == 'bina') { drawT(); sharp(); } else { clearTimeout(hiT); show(v.src); } layout();
}
const pick = (k, y) => { S.mode = 'kat'; S.kat = +k; if (y) { S.yon = y; S.sec = true; history.replaceState(null, '', '#daire-' + k + '-' + y); } else { S.sec = false; S.panel = false; } sync(); };
document.addEventListener('click', e => {
  const q = s => e.target.closest(s), k = q('[data-k]'), f = q('[data-f]'), r = q('[data-r]'), a = q('[data-a]');
  if (e.target.closest('.stage,.floors') && (k || f || r || a)) ses(k || f ? 'vus' : 'tik');
  if (k || f) ses('tik'); if (r) setTimeout(() => ses('pop'), 220);
  if (k) { const [n, y] = k.dataset.k.split('-'); if (k.closest('.floors')) { S.panel = false; stage.scrollIntoView(); } pick(n, y); }
  else if (f) pick(f.dataset.f);
  else if (r) { S.oda = r.dataset.r; S.aci = 0; S.panel = true; sync(); }
  else if (a) { S.aci = +a.dataset.a; sync('foto'); $('ang').children[S.aci].focus(); }
});
$('dur').onclick = () => { durum = !durum; $('dur').setAttribute('aria-pressed', durum); $('key').hidden = !durum; draw(); };
$('kur').onclick = () => { kur(); };
$('back').onclick = () => { ses('vus'); S.mode = 'bina'; S.sec = S.panel = false; sync(); };
$('in').onclick = () => { S.panel = true; sync(); $('px').focus(); }; $('px').onclick = () => { S.panel = false; sync(); $('in').focus(); };

/* ---- çevirme, üzerine gelme, dokunma ---- */
let spT = 0;
function spin(to) {   // ana açıya yumuşak geçiş
  cancelAnimationFrame(spT); to = (to % NF + NF) % NF;
  const adim = () => { if (down || S.mode != 'bina') return; let f = ((to - fr) % NF + NF) % NF; if (f > NF / 2) f -= NF; if (!f) return sharp();
    const s = Math.sign(f) * Math.max(1, Math.round(Math.abs(f) / 5)); let y = ((fr + s) % NF + NF) % NF; if (!have[y]) y = to; fr = y; drawT(); hover = null; cur.cam = camT(fr); draw(); spT = requestAnimationFrame(adim); };
  clearTimeout(hiT); hi.style.transition = 'none'; hi.style.opacity = 0; adim();
}
function turn(to, dir = 1) { cancelAnimationFrame(spT); dur(); fr = nearest(to, dir); drawT(); sharp(); hover = null; cur.cam = camT(fr); draw(); }
function hit(e) {
  const b = stage.getBoundingClientRect(), nx = (e.clientX - b.left - R.x) / R.w, ny = (e.clientY - b.top - R.y) / R.h, c = cur.cam;
  const d = norm([0, 1, 2].map(i => c.f[i] + c.r[i] * (nx - .5) / c.k - c.u[i] * (ny - .5) / (c.k * c.ar)));
  let best = null, bt = 1e9; const ks = S.mode == 'kat' ? [S.kat] : Array.from({ length: N }, (_, i) => i + 1);
  for (const k of ks) for (const y of ['sol', 'sag']) for (const bx of flat(k, y)) { const t = rayBox(c.p, d, bx); if (t != null && t < bt) { bt = t; best = [k, y]; } }
  return best;
}
const ui = e => e.target.closest('button,a,.panel,.card,header');
let down = null;
stage.addEventListener('pointerdown', e => { if (ui(e) || stage.classList.contains('mv')) return; dur(); down = { x: e.clientX, y: e.clientY, f: fr, drag: false }; });
addEventListener('pointermove', e => {
  if (down) {
    const dx = e.clientX - down.x; if (!down.drag && Math.abs(dx) > 7 && Math.abs(dx) > Math.abs(e.clientY - down.y)) { down.drag = true; try { stage.setPointerCapture(e.pointerId); } catch { } }
    if (down.drag && S.mode == 'bina') { const to = ((down.f + Math.round(dx * KN / Math.max(9, stage.clientWidth / 42))) % NF + NF) % NF; if (to != fr) turn(to, dx > 0 ? 1 : -1); }
    return;
  }
  if (e.pointerType != 'mouse' || !stage.contains(e.target) || ui(e) || (S.mode == 'kat' && S.sec)) { if (hover) { hover = null; draw(); } return; }
  if (insa) return;
  const h = hit(e); if (String(h) != String(hover)) { hover = h; if (h) ses('hover'); view.style.cursor = h ? 'pointer' : ''; draw(); }
});
addEventListener('pointerup', e => { const d = down; down = null; if (d && d.drag && S.mode == 'bina') sharp(); if (!d || d.drag || ui(e) || (S.mode == 'kat' && S.sec)) return; const h = hit(e); if (h) { ses('tik'); ses('vus'); pick(h[0], h[1]); } });
addEventListener('pointercancel', () => { down = null; });
view.addEventListener('keydown', e => { const a = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (!a || S.mode != 'bina') return; e.preventDefault(); dur(); spin((Math.round(fr / KN) + a) * KN); });
$('tl').onclick = () => { dur(); spin((Math.round(fr / KN) - 1) * KN); }; $('tr').onclick = () => { dur(); spin((Math.round(fr / KN) + 1) * KN); };

$('rng').oninput = e => $('cmp').style.setProperty('--p', e.target.value + '%');
$('copy').onclick = async () => { try { await navigator.clipboard.writeText($('msg').textContent); $('copy').textContent = 'Kopyalandı'; } catch { $('copy').textContent = 'Metni seçip kopyalayın'; } setTimeout(() => { $('copy').textContent = 'Mesajı kopyala'; }, 2500); };
const fromHash = () => { const m = location.hash.match(/^#daire-(10|[1-9])-(sol|sag)$/); if (m) pick(m[1], m[2]); return m; };
const ro = new ResizeObserver(() => layout(true)); ro.observe(stage);
if (!fromHash()) { sync(); if (!matchMedia('(prefers-reduced-motion:reduce)').matches) kur(); }
addEventListener('hashchange', fromHash);

/* ---- oda içinde 360 derece bakış: img/p_<oda>.webp (eş dikdörtgen panorama), sağ dairede aynalanır ---- */
{
  const pv = $('pv'), c = pv.querySelector('canvas'), P = new Map(); let g = null, U = null, y = 0, q = 0, fv = 72, vy = 0, vq = 0, ck = true, hz = false, son = 0, m2 = 0, acik = false, ayna = 1;
  const kur3 = () => {
    g = c.getContext('webgl', { antialias: false }); if (!g) return false;
    const sh = (t, k) => { const o = g.createShader(t); g.shaderSource(o, k); g.compileShader(o); return o; }, p = g.createProgram();
    g.attachShader(p, sh(g.VERTEX_SHADER, 'attribute vec2 a;varying vec2 v;void main(){v=a;gl_Position=vec4(a,0.,1.);}'));
    g.attachShader(p, sh(g.FRAGMENT_SHADER, 'precision highp float;varying vec2 v;uniform sampler2D s;uniform float y,q,f,o,m;void main(){vec3 d=normalize(vec3(v.x*f*o,v.y*f,1.));float C=cos(q),S=sin(q);d=vec3(d.x,d.y*C+d.z*S,d.z*C-d.y*S);float l=atan(d.x,d.z)+y;gl_FragColor=texture2D(s,vec2(fract(m*l/6.2831853+.5),.5-asin(clamp(d.y,-1.,1.))/3.1415927));}'));
    g.bindAttribLocation(p, 0, 'a'); g.linkProgram(p); g.useProgram(p); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0);
    U = {}; for (const n of 'yqfom') U[n] = g.getUniformLocation(p, n); g.bindTexture(g.TEXTURE_2D, g.createTexture());
    for (const [a, b] of [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]]) g.texParameteri(g.TEXTURE_2D, a, b); return true;
  };
  const boy = () => { const r = Math.min(devicePixelRatio || 1, 2); c.width = c.clientWidth * r; c.height = c.clientHeight * r; if (g) g.viewport(0, 0, c.width, c.height); ck = true; };
  const don = t => { if (!acik) return; requestAnimationFrame(don); const dt = Math.min(.05, (t - son) / 1000 || 0); son = t; if (!hz) return;
    if (!P.size && Math.abs(vy) + Math.abs(vq) > 1e-4) { y += vy; q += vq; const k = Math.pow(.03, dt); vy *= k; vq *= k; ck = true; }
    q = Math.max(-1.15, Math.min(1.15, q)); if (!ck) return; ck = false; g.uniform1f(U.y, y); g.uniform1f(U.q, q); g.uniform1f(U.f, Math.tan(fv * Math.PI / 360)); g.uniform1f(U.o, c.width / c.height); g.uniform1f(U.m, ayna); g.drawArrays(g.TRIANGLES, 0, 3); };
  const ara2 = () => { const a = [...P.values()]; return Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y); };
  c.addEventListener('pointerdown', e => { P.set(e.pointerId, { x: e.clientX, y: e.clientY }); vy = vq = 0; pv.classList.add('ok'); c.setPointerCapture(e.pointerId); if (P.size == 2) m2 = ara2(); });
  c.addEventListener('pointermove', e => { const o = P.get(e.pointerId); if (!o) return; const k = fv * Math.PI / 180 / c.clientHeight, dx = (e.clientX - o.x) * k, dy = (e.clientY - o.y) * k; o.x = e.clientX; o.y = e.clientY;
    if (P.size == 2) { const n = ara2(); fv = Math.max(38, Math.min(88, fv * m2 / n)); m2 = n; } else { y -= dx; q += dy; vy = -dx * .6; vq = dy * .6; } ck = true; });
  const br = e => P.delete(e.pointerId); c.addEventListener('pointerup', br); c.addEventListener('pointercancel', br);
  c.addEventListener('wheel', e => { e.preventDefault(); fv = Math.max(38, Math.min(88, fv + Math.sign(e.deltaY) * 3)); ck = true; }, { passive: false });
  c.addEventListener('keydown', e => { const k = { ArrowLeft: [-.14, 0], ArrowRight: [.14, 0], ArrowUp: [0, .1], ArrowDown: [0, -.1] }[e.key]; if (k) { y += k[0]; q += k[1]; ck = true; e.preventDefault(); } else if (e.key == 'Escape') kapat(); });
  const kapat = () => { acik = false; pv.hidden = true; $('p360').focus(); };
  $('pvx').onclick = kapat; new ResizeObserver(boy).observe(c);
  $('p360').onclick = () => {
    if (!g && !kur3()) return; const oda = S.oda; pv.hidden = false; pv.classList.remove('ok'); acik = true; hz = false; ayna = S.yon == 'sag' ? -1 : 1; y = 0; q = -.06; fv = 72; $('pvn').textContent = ROOMS[oda][0] + ' · ' + ad(); $('pvy').hidden = false; boy(); ses('vus');
    const im = new Image(), buyuk = g.getParameter(g.MAX_TEXTURE_SIZE) >= 6144 && innerWidth > 900; im.onload = () => { if (!acik || oda != S.oda) return; g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, im); hz = true; ck = true; $('pvy').hidden = true; };
    im.src = `img/p${buyuk ? '' : 'k'}_${oda}.webp?v=${AV}`; requestAnimationFrame(don); c.focus();
  };
}
/* ---- kaydırarak tur: 360 dönüş, 5. kat, daire planı, salon, balkon ---- */
if (!matchMedia('(prefers-reduced-motion:reduce)').matches) {
  const el = $('tur'), cv = $('tr0'), g = cv.getContext('2d'), li = [...el.querySelectorAll('li')];
  const BAS = [0, .42, .58, .74, .88, 1.001], YUM = .045, IM = {}, al = s => { if (!IM[s]) { const im = IM[s] = new Image(); im.onload = () => { im.ok = 1; kirli = true; }; im.src = 'img/' + s + '?v=' + AV; } return IM[s]; };
  let hedef = 0, p = 0, sahne = 0, kirli = true, calis = false, dolu = false, dt = 0, kare = -1;
  const yumus = x => (x = Math.min(1, Math.max(0, x))) * x * (3 - 2 * x), ara = (a, b, t) => a + (b - a) * t;
  const olc = () => { const d = Math.min(devicePixelRatio || 1, 1.5), b = cv.getBoundingClientRect(); cv.width = b.width * d; cv.height = b.height * d; kirli = true; };
  const bas = (im, cx, cy, z, al2) => {   // cx,cy: görselde ortalanacak nokta; z: yakınlaşma
    if (!im || !im.width) return; const W = cv.width, H0 = cv.height, m = innerWidth <= 680, H = m ? H0 * .66 : H0, k = Math.max(W / im.width, H / im.height) * z, w = im.width * k, h = im.height * k;
    const x = Math.min(0, Math.max(W - w, W / 2 - cx * w)), y = Math.min(0, Math.max(H - h, H / 2 - cy * h)); g.globalAlpha = al2; g.save(); g.beginPath(); g.rect(0, 0, W, H); g.clip(); g.drawImage(im, x, y, w, h); g.restore(); g.globalAlpha = 1;
  };
  const dik = () => innerWidth <= 680;
  const S0 = [
    (q, a) => { const i = nearest(((3 * KN + Math.round(q * NF)) % NF + NF) % NF, 1), net = i % KN ? null : IM[`h${p2(i / KN)}.webp`]; kare = i % KN ? -1 : i / KN; bas(net && net.ok ? net : TF[i], dik() ? .5 : .46, .5, 1, a); },
    (q, a) => bas(al('k05.webp'), .5, ara(.5, .42, q), ara(1, 1.22, q), a),
    (q, a) => bas(al('f_sol.webp'), ara(.5, dik() ? .5 : .44, q), ara(.5, .56, q), ara(1.05, dik() ? 1.25 : 1.55, q), a),
    (q, a) => bas(al('salon1.jpg'), .5, .5, ara(1.02, 1.2, q), a),
    (q, a) => bas(al('balkon.jpg'), .5, .5, ara(1.2, 1.02, q), a)];
  const ciz2 = () => { g.fillStyle = '#1b2128'; g.fillRect(0, 0, cv.width, cv.height); let n = 0; while (p >= BAS[n + 1]) n++;
    const q = i => (p - BAS[i]) / (BAS[i + 1] - BAS[i]); S0[n](q(n), 1); const son = BAS[n + 1] - p; if (n < 4 && son < YUM) S0[n + 1](Math.max(0, q(n + 1)), yumus(1 - son / YUM));
    const yz = n < 4 && son < YUM / 2 ? n + 1 : n; if (yz != sahne) { sahne = yz; li.forEach((x, i) => x.classList.toggle('on', i == yz)); ses('vus'); }
    $('cz').style.transform = `scaleX(${p})`; };
  const don = () => { if (!calis) return; const f = hedef - p; if (Math.abs(f) > .0004) { p += f * .14; kirli = true; clearTimeout(dt); dt = setTimeout(() => { if (sahne == 0 && kare >= 0) al(`h${p2(kare)}.webp`); }, 160); } if (kirli) { kirli = false; ciz2(); } requestAnimationFrame(don); };
  const kay = () => { const b = el.getBoundingClientRect(); hedef = Math.min(1, Math.max(0, -b.top / (b.height - innerHeight))); };
  addEventListener('scroll', kay, { passive: true }); new ResizeObserver(() => { olc(); kay(); }).observe(cv);
  new IntersectionObserver(e => { const v = e[e.length - 1].isIntersecting; if (v && !dolu) { dolu = true; ['k05.webp', 'f_sol.webp', 'salon1.jpg', 'balkon.jpg'].forEach(al); } if (v && !calis) { calis = true; kay(); p = hedef; kirli = true; don(); } else if (!v) calis = false; }, { rootMargin: '60% 0px' }).observe(el);
}
}
