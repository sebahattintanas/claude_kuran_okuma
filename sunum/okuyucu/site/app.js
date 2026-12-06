/* Mercek Okuyucu — v1. Framework yok; veriler site/veri/ altından tembel yüklenir. */
'use strict';

// ------------------------------------------------------------------ durum
const D = {
  indeks: null, kaynak: null, katmanlar: [], diyanet: undefined, diyanetMeta: null, arama: null,
  sureler: {}, sure: null, veri: null, cizilen: 0,
  merkez: { tur: 'lafiz', deger: null }, merkezKume: new Set(), merkezRab: null,
  rastgeleSira: -1, secili: null, acikKatman: new Set(),
  gorunum: { ar: true, diy: true, oneri: true, ekip: true },
};
const PARCA = 24;  // tek seferde çizilen kart
const $ = (s, k = document) => k.querySelector(s);
const $$ = (s, k = document) => Array.from(k.querySelectorAll(s));
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const nfc = (s) => (s || '').normalize('NFC');
const AR_RAKAM = (n) => String(n).replace(/\d/g, d => '٠١٢٣٤٥٦٧٨٩'[d]);

async function jsonAl(yol) {
  const r = await fetch(yol, { cache: 'no-cache' });
  if (!r.ok) throw new Error(`${yol}: ${r.status}`);
  return r.json();
}
function yukleniyor(acik, yazi) {
  const e = $('#yukleniyor');
  if (yazi) e.textContent = yazi;
  e.classList.toggle('goster', !!acik);
}
function sakla(k, v) { try { localStorage.setItem('mo.' + k, JSON.stringify(v)); } catch (_) { } }
function getir(k, vars) { try { const v = localStorage.getItem('mo.' + k); return v == null ? vars : JSON.parse(v); } catch (_) { return vars; } }

// ------------------------------------------------------------------ etiketler (sade Türkçe)
const ETIKET = {
  N: 'isim', V: 'fiil', P: 'edat / harf',
  PN: 'özel isim', ADJ: 'sıfat', PRON: 'zamir', DEM: 'işaret ismi', REL: 'ilgi zamiri (ism-i mevsûl)',
  T: 'zaman zarfı', LOC: 'mekân zarfı', VN: 'masdar', ACT_PCPL: 'etken ortaç (ism-i fâil)', PASS_PCPL: 'edilgen ortaç (ism-i mef\'ûl)',
  NOM: 'yalın (merfû)', ACC: '-i hâli (mansûb)', GEN: '-in hâli (mecrûr)', INDEF: 'belirsiz (nekre)', DET: 'belirlilik takısı (el-)',
  M: 'eril', F: 'dişil', MS: 'eril tekil', MD: 'eril ikil', MP: 'eril çoğul', FS: 'dişil tekil', FD: 'dişil ikil', FP: 'dişil çoğul',
  D: 'ikil', P_: 'çoğul',
  '1S': '1. şahıs tekil', '1P': '1. şahıs çoğul',
  '2MS': '2. şahıs eril tekil', '2FS': '2. şahıs dişil tekil', '2MD': '2. şahıs eril ikil', '2FD': '2. şahıs dişil ikil', '2D': '2. şahıs ikil',
  '2MP': '2. şahıs eril çoğul', '2FP': '2. şahıs dişil çoğul',
  '3MS': '3. şahıs eril tekil', '3FS': '3. şahıs dişil tekil', '3MD': '3. şahıs eril ikil', '3FD': '3. şahıs dişil ikil', '3D': '3. şahıs ikil',
  '3MP': '3. şahıs eril çoğul', '3FP': '3. şahıs dişil çoğul',
  PERF: 'geçmiş (mâzi)', IMPF: 'şimdiki-geniş (muzâri)', IMPV: 'emir', PASS: 'edilgen',
  'MOOD:IND': 'bildirme kipi (merfû)', 'MOOD:SUBJ': 'dilek kipi (mansûb)', 'MOOD:JUS': 'cezm kipi (meczûm)',
  PREF: 'önek', SUFF: 'sonek', CONJ: 'bağlaç (atıf)', SUB: 'masdar harfi (bağlayıcı)', REM: 'devam harfi (isti\'nâf)', CIRC: 'hâl vavı',
  RSLT: 'sonuç (fe)', CAUS: 'sebep', COM: 'beraberlik vavı', PRP: 'amaç harfi', EMPH: 'vurgu (te\'kîd)', CERT: 'kesinlik (kad)',
  FUT: 'gelecek (sev / sevfe)', NEG: 'olumsuzluk', PRO: 'yasaklama (nehy)', INTG: 'soru', COND: 'şart', RES: 'kısıtlama (hasr)',
  EXP: 'istisna', VOC: 'seslenme (nidâ)', ADDR: 'hitap eki', ATT: 'dikkat çekme (hâ)', ANS: 'cevap', INC: 'başlama', AMD: 'düzeltme',
  EXL: 'açıklama', SUR: 'şaşırtma (izâ)', EXH: 'teşvik', AVR: 'uzaklaştırma (ihmal)', INT: 'tefsir', EQ: 'eşitlik', PREV: 'engelleme',
  RET: 'geri dönüş (idrâb)', INL: 'mukattaa harfleri', NV: 'fiil-isim (ism-i fiil)', DIST: 'uzaklık (işaret)', SUP: 'ek / üstünlük (tafdîl)',
};
const ROMA = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];
function etiketTr(o) {
  if (!o) return '';
  if (ETIKET[o]) return ETIKET[o];
  let m = o.match(/^VF:(\d+)$/); if (m) return `${ROMA[+m[1]] || m[1]}. bab`;
  m = o.match(/^\((I{1,3}|IV|V|VI{0,3}|IX|X)\)$/); if (m) return `${m[1]}. bab`;
  m = o.match(/^FAM:(.+)$/); if (m) return `${m[1]} ailesi`;
  m = o.match(/^SP:(.+)$/); if (m) return `${m[1]} kardeşleri`;
  return null;  // bilinmeyen → ham gösterilir
}
const ROL = { o: 'önek', g: 'gövde', s: 'sonek' };

// ------------------------------------------------------------------ küçük metin biçimleyici (ölçüm / mercek)
function mdLite(s) {
  let h = esc(s);
  h = h.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  h = h.replace(/\*\((.+?)\)\*/g, '<em>($1)</em>');
  h = h.replace(/`([^`]+)`/g, '<code>$1</code>');
  h = h.replace(/([\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF][\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\s|]*[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]|[\u0600-\u06FF])/g,
    '<span lang="ar" class="arapca">$1</span>');
  return h.replace(/\n/g, '<br>');
}
function olcumBol(s) {
  // " · " ayırıcılarını parantez dışında böl
  const p = []; let d = 0, cur = '';
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (c === '(' || c === '[') d++;
    if (c === ')' || c === ']') d = Math.max(0, d - 1);
    if (d === 0 && s.startsWith(' · ', i)) { p.push(cur); cur = ''; i += 2; continue; }
    cur += c;
  }
  if (cur) p.push(cur);
  return p;
}

// ------------------------------------------------------------------ rozetler
const ROZET = {
  bulgu: ['r-bulgu', 'bulgu (ön-kayıtlı, sınanmış)'],
  aday: ['r-aday', 'aday (sınanmadı)'],
  null: ['r-null', 'null'],
  kurani: ['r-kurani', "Kur'an içi"],
  yorum: ['r-yorum', 'yorum'],
  olcum: ['r-olcum', 'ölçüm'],
  dogrulanmadi: ['r-dogrulanmadi', 'doğrulanmadı'],
  bekliyor: ['r-bekliyor', 'bekliyor'],
  reddedildi: ['r-reddedildi', 'reddedildi'],
  taslak: ['r-taslak', 'taslak'],
};
const rozet = (t, yazi, baslik) => {
  const [c, y] = ROZET[t] || ['r-kurani', t];
  return `<span class="rozet ${c}"${baslik ? ` title="${esc(baslik)}"` : ''}>${esc(yazi || y)}</span>`;
};

// ------------------------------------------------------------------ açılış
async function basla() {
  temaKur(getir('tema', matchMedia('(prefers-color-scheme: dark)').matches ? 'koyu' : 'acik'));
  Object.assign(D.gorunum, getir('gorunum', {}));
  gorunumUygula();
  yukleniyor(true, 'dizin yükleniyor…');
  try {
    [D.indeks, D.kaynak] = await Promise.all([jsonAl('veri/indeks.json'), jsonAl('veri/kaynak.json')]);
  } catch (e) {
    $('#kartlar').innerHTML = `<div class="uyari-kutu">Site verisi bulunamadı (${esc(e.message)}).<br>
      Önce <code>python uret.py</code> ya da <code>python baslat.py</code> çalıştırın.</div>`;
    yukleniyor(false);
    return;
  }
  try { const k = await jsonAl('veri/katmanlar.json'); D.katmanlar = k.katmanlar || []; D.katmanHata = k.hatalar || []; } catch (_) { D.katmanlar = []; }
  D.acikKatman = new Set(getir('katmanlar', D.katmanlar.map(k => k._dosya)));
  // Diyanet: yoksa çökmez
  try { const d = await jsonAl('veri/diyanet.json'); D.diyanet = d.ayetler; D.diyanetMeta = d._meta; }
  catch (_) { D.diyanet = null; }

  sureSeciciKur();
  merkezKur();
  katmanMenuKur();
  olaylariBagla();
  altBilgi();
  ustYukseklik();
  window.addEventListener('resize', ustYukseklik);

  const m = getir('merkez', { tur: 'lafiz', deger: null });
  await merkezSec(m.tur, m.deger, true);
  await hashGit(location.hash || '#1:1');
  yukleniyor(false);
}
function ustYukseklik() { document.documentElement.style.setProperty('--ust-h', $('#ust').offsetHeight + 'px'); }

function temaKur(t) { document.documentElement.dataset.theme = t; sakla('tema', t); const b = $('#temaBtn'); if (b) b.textContent = t === 'koyu' ? '☀' : '☾'; }
function gorunumUygula() {
  for (const k of Object.keys(D.gorunum)) {
    document.body.classList.toggle('gizle-' + k, !D.gorunum[k]);
    const b = $(`[data-gor="${k}"]`); if (b) b.setAttribute('aria-pressed', String(!!D.gorunum[k]));
  }
}

function sureSeciciKur() {
  $('#sureSec').innerHTML = D.indeks.sureler.map(s =>
    `<option value="${s.no}">${s.no}. ${esc(s.ad_tr || '')} (${s.n} ayet) — \u2067${esc(s.ad.replace(/^سُورَةُ\s*/, ''))}\u2069</option>`).join('');
}

// ------------------------------------------------------------------ sûre yükleme / çizim
async function sureYukle(s) {
  if (!D.sureler[s]) {
    yukleniyor(true, `sûre ${s} yükleniyor…`);
    D.sureler[s] = await jsonAl(`veri/s${String(s).padStart(3, '0')}.json`);
    yukleniyor(false);
  }
  return D.sureler[s];
}
async function sureAc(s) {
  if (D.sure === s) return;
  const v = await sureYukle(s);
  D.sure = s; D.veri = v; D.cizilen = 0;
  $('#sureSec').value = String(s);
  $('#kartlar').innerHTML = v.besmele ? `<div class="besmele" lang="ar" dir="rtl">${esc(v.besmele)}</div>` : '';
  sureBasCiz();
  parcaCiz();
}
function parcaCiz(hedef) {
  const v = D.veri; if (!v) return;
  const son = Math.min(v.ayetler.length, Math.max(D.cizilen + PARCA, hedef || 0));
  if (son <= D.cizilen) return;
  const frag = document.createDocumentFragment();
  const tmp = document.createElement('div');
  for (let i = D.cizilen; i < son; i++) {
    tmp.innerHTML = kartHtml(v.ayetler[i]);
    frag.appendChild(tmp.firstElementChild);
  }
  $('#kartlar').appendChild(frag);
  D.cizilen = son;
  merkezBoya();
}

function kartHtml(ay) {
  const s = D.sure, a = ay.a, anahtar = `${s}:${a}`;
  // Arapça
  const ar = ay.t.map(t => typeof t === 'number'
    ? `<span class="w" data-i="${t}" data-id="${s}:${a}:${t + 1}">${esc(ay.w[t][0])}</span>`
    : `<span class="dur">${esc(t)}</span>`).join(' ');
  // mealler
  const diy = D.diyanet ? D.diyanet[anahtar] : null;
  const diyHtml = D.diyanet === null
    ? `<div class="meal diy yok"><h4>Diyanet</h4><p>Diyanet meali indirilmedi. İnternet varken <code>python baslat.py</code> ya da <code>python uret.py --diyanet</code>.</p></div>`
    : `<div class="meal diy${diy ? '' : ' yok'}"><h4>Diyanet</h4><p>${diy ? esc(diy) : 'bu ayet yok'}</p></div>`;
  const oneriHtml = `<div class="meal oneri${ay.meal ? '' : ' yok'}"><h4>Öneri meal ${rozet('taslak', 'taslak · Claude çalışma çevirisi')}${ay.birlesik ? ' ' + `<span class="rozet r-birlesik" title="okuma_metni anahtarı ${esc(ay.birlesik)}: iki ayete aynı meal">birleşik meal (${esc(ay.birlesik)})</span>` : ''}</h4><p>${ay.meal ? esc(ay.meal) : 'meal yok'}</p></div>`;
  const kararRozet = ay.karar.length ? ay.karar.map((k, i) =>
    `<span class="rozet r-karar" title="${esc(k.karar + (k.gerekce ? ' — ' + k.gerekce : ''))}">meal kararı · ${esc(k.dosya)} · ${esc((k.md || '').replace('KARARLAR ', ''))}</span>`).join(' ') : '';
  const katmanlar = katmanHtml(anahtar);
  const ust = [
    `<a class="ayet-no" href="#${anahtar}">${anahtar}</a>`,
    ay.hizalama ? rozet('dogrulanmadi', 'morph yüzeyi', ay.hizalama) : '',
    ay.cipa && ay.cipa.cipa ? `<span class="cipa-rozet">${rozet('aday', 'çıpa · tek kodlayıcı · κ yok · aday', 'çıpa kaydı: ' + (ay.cipa.kademe || ''))}</span>` : '',
  ].join(' ');
  return `<article class="ayet" id="a-${s}-${a}" data-a="${a}">
    <header class="ayet-bas">${ust}</header>
    <div class="ar" lang="ar" dir="rtl">${ar} <span class="son">﴿${AR_RAKAM(a)}﴾</span></div>
    <div class="mealler">${diyHtml}${oneriHtml}</div>
    <div class="fark-sat">
      <button class="dugme fark-dugme" data-fark="${a}" ${D.diyanet ? '' : 'disabled title="Diyanet meali yok"'}>Farkı göster</button>
      ${kararRozet}
    </div>
    <div class="fark-govde gizli" data-fark-govde="${a}"></div>
    ${katlarHtml(ay)}
    ${katmanlar}
  </article>`;
}

function katlarHtml(ay) {
  const olcum = [];
  if (ay.olcum) olcum.push(kat('olcum', '›', 'Ölçüm', 'olcum'));
  if (ay.esma) olcum.push(kat('esma', '›', 'Esmâ kaydı', 'esma'));
  for (const [k, tur] of ay.ek.map(e => [e[0], e[1]])) if (tur === 'olcum') olcum.push(kat('ek:' + k, '›', k.replace(/_/g, ' '), 'ek'));
  const yorum = [];
  const ad = { '◇': 'Matematikçi merceği', '◈K': 'Kozmolog', '◈B': 'Biyolog / beden merceği', '◈D': 'Dilbilim (söz dizimi) merceği', '◈A': 'Aktör merceği', not: 'Okuma notu' };
  for (const [i] of ay.mercek) yorum.push(kat('m:' + i, i === 'not' ? '◇' : i, ad[i] || i, 'mercek'));
  if (ay.dikey) yorum.push(kat('dikey', '▽', 'Dikey okuma', 'dikey'));
  if (ay.cipa && (ay.cipa.kademe || ay.cipa.not_)) yorum.push(kat('cipa', '◈', 'Çıpa kaydı', 'cipa'));
  for (const [k, tur] of ay.ek.map(e => [e[0], e[1]])) if (tur === 'yorum') yorum.push(kat('ek:' + k, '◇', k.replace(/_/g, ' '), 'ek'));
  if (!olcum.length && !yorum.length) return '';
  return `<div class="katlar">
    ${olcum.length ? `<div class="aile-olcum"><div class="aile-baslik">› ölçüm ${rozet('olcum')} ${rozet('kurani')}</div>${olcum.join('')}</div>` : ''}
    ${yorum.length ? `<div class="aile-yorum"><div class="aile-baslik">◇◈▽ ekip yorumu ${rozet('yorum')} ${rozet('aday', 'aday / yorum — ölçüm değildir')}</div>${yorum.join('')}</div>` : ''}
  </div>`;
}
function kat(anahtar, isaret, baslik, tur) {
  return `<details class="kat" data-kat="${esc(anahtar)}"><summary><span class="isaret">${esc(isaret)}</span> ${esc(baslik)}</summary><div class="kat-govde"></div></details>`;
}
function katDoldur(det) {
  const govde = det.querySelector('.kat-govde');
  if (govde.dataset.dolu) return;
  const a = +det.closest('.ayet').dataset.a;
  const ay = D.veri.ayetler.find(x => x.a === a);
  const k = det.dataset.kat;
  let h = '';
  if (k === 'olcum') h = '<ul>' + olcumBol(ay.olcum).map(p => `<li>${mdLite(p)}</li>`).join('') + '</ul>';
  else if (k === 'esma') h = '<ul>' + Object.entries(ay.esma).map(([a_, b]) => `<li><code>${esc(a_)}</code> ${esc(JSON.stringify(b))}</li>`).join('') + '</ul>';
  else if (k === 'dikey') {
    const sat = ay.dikey.split('\n');
    h = `<div class="dikey-bas">${mdLite(sat[0])}</div>` + sat.slice(1).map(x => `<div class="dikey-satir">${mdLite(x.trim())}</div>`).join('');
  } else if (k === 'cipa') {
    const c = ay.cipa;
    h = `<p>${rozet('aday', 'çıpa · tek kodlayıcı · κ yok · aday')} kademe <b>${esc(c.kademe ?? '—')}</b> · olgu ${c.olgu ? 'evet' : 'hayır'} · çıpa ${c.cipa ? 'evet' : 'hayır'}</p>${c.not_ ? `<p>${mdLite(c.not_)}</p>` : ''}`;
  } else if (k.startsWith('ek:')) {
    const e = ay.ek.find(x => x[0] === k.slice(3));
    h = `<pre>${mdLite(e[2])}</pre>`;
  } else if (k.startsWith('m:')) {
    const i = k.slice(2);
    const m = ay.mercek.find(x => x[0] === i)[1];
    if (i === '◈K') {
      h = `<div class="serit serit-lafiz"><div class="serit-ad">Lafız</div>${mdLite(m)}</div>
        <details class="kat"><summary>Fizik okuması — YORUM ${rozet('yorum')} ${rozet('dogrulanmadi')}</summary>
        <div class="kat-govde"><div class="serit serit-fizik"><div class="serit-ad">Fizik okuması — YORUM</div>
        Bu ayet için kayıtlı bir fizik okuması satırı yok (okuma_metni ◈K yalnız lafız satırını tutuyor).</div></div></details>`;
    } else h = mdLite(m);
  }
  govde.innerHTML = h;
  govde.dataset.dolu = '1';
}

function katmanHtml(anahtar) {
  return D.katmanlar.filter(k => D.acikKatman.has(k._dosya) && k.ayetler[anahtar]).map(k =>
    `<div class="katman-serit">${rozet(k.durum)} ${rozet(k.etiket === 'aranırken bulundu' ? 'dogrulanmadi' : 'kurani', k.etiket)}
      <span class="kart-ad">${esc(k.kart)}</span><span class="uzman">— ${esc(k.uzman)}</span>
      <div class="not">${esc(k.ayetler[anahtar])}</div></div>`).join('');
}

// ------------------------------------------------------------------ fark (kelime düzeyi)
function belirtec(s) { return s.split(/\s+/).filter(Boolean); }
function karsilastir(t) { return t.toLocaleLowerCase('tr').replace(/[.,;:!?'"“”‘’«»()\[\]—–-]/g, ''); }
function farkHesapla(a, b) {
  const A = belirtec(a), B = belirtec(b), ka = A.map(karsilastir), kb = B.map(karsilastir);
  const n = A.length, m = B.length;
  const L = Array.from({ length: n + 1 }, () => new Int16Array(m + 1));
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--)
    L[i][j] = ka[i] === kb[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  const out = []; let i = 0, j = 0;
  while (i < n && j < m) {
    if (ka[i] === kb[j]) { out.push(['=', B[j]]); i++; j++; }
    else if (L[i + 1][j] >= L[i][j + 1]) out.push(['-', A[i++]]);
    else out.push(['+', B[j++]]);
  }
  while (i < n) out.push(['-', A[i++]]);
  while (j < m) out.push(['+', B[j++]]);
  return out;
}
function farkGoster(a) {
  const govde = $(`[data-fark-govde="${a}"]`), btn = $(`[data-fark="${a}"]`);
  const ac = govde.classList.contains('gizli');
  govde.classList.toggle('gizli', !ac);
  btn.textContent = ac ? 'Farkı gizle' : 'Farkı göster';
  if (!ac || govde.dataset.dolu) return;
  const ay = D.veri.ayetler.find(x => x.a === a);
  const diy = D.diyanet[`${D.sure}:${a}`] || '';
  const f = farkHesapla(diy, ay.meal || '');
  const ekle = f.filter(x => x[0] === '+').length, cik = f.filter(x => x[0] === '-').length;
  let h = f.map(([t, w]) => t === '=' ? esc(w) : t === '+' ? `<ins title="öneri mealde var">${esc(w)}</ins>` : `<del title="Diyanet'te var">${esc(w)}</del>`).join(' ');
  h += `<div class="fark-not"><del>kırmızı</del> yalnız Diyanet'te · <ins>yeşil</ins> yalnız öneri mealde · ${cik} çıkan / ${ekle} eklenen sözcük.
    <b>Kelime farkı anlam farkı demek değildir</b> (terim tercihi / söz dizimi / anlam).</div>`;
  if (ay.karar.length) h += `<div class="karar-kutu">${ay.karar.map(k => `<div class="k">${rozet('kurani', 'meal kararı')} <b>${esc(k.karar)}</b>${k.secim ? ` → ${esc(k.secim)}` : ''} · ${esc(k.dosya)} ${esc(k.oge)} · <b>${esc(k.md)}</b><br>
      ${k.eski ? `<del>${esc(k.eski)}</del> → <ins>${esc(k.yeni)}</ins><br>` : ''}${k.gerekce ? `<span class="sayac-not">${esc(k.gerekce)}</span>` : ''}</div>`).join('')}</div>`;
  govde.innerHTML = h; govde.dataset.dolu = '1';
}

// ------------------------------------------------------------------ merkez
function merkezKur() {
  D.rastgeleSira = getir('rastgeleSira', -1);
}
function merkezListeDoldur(tur) {
  const dl = $('#merkezListe');
  if (tur === 'kok') dl.innerHTML = D.indeks.kok_liste.map(k => `<option value="${esc(k)}">${esc((D.indeks.kok[k] || {}).tr || '')}</option>`).join('');
  else if (tur === 'lem') dl.innerHTML = lemmaSirali().slice(0, 4000).map(k => `<option value="${esc(k)}">${D.indeks.lem[k].w.length} kelime</option>`).join('');
}
let _lemSirali = null;
function lemmaSirali() { return _lemSirali || (_lemSirali = Object.keys(D.indeks.lem).sort((a, b) => D.indeks.lem[b].w.length - D.indeks.lem[a].w.length)); }

async function merkezSec(tur, deger, sessiz) {
  const I = D.indeks, M = I.merkez;
  let kume = [], not = '';
  D.merkezRab = null;
  $('#merkezGir').classList.toggle('gizli', !(tur === 'kok' || tur === 'lem'));
  $('#rastgeleBtn').classList.toggle('gizli', tur !== 'rastgele');
  if (tur === 'kok' || tur === 'lem') merkezListeDoldur(tur);
  if (tur === 'lafiz') { kume = I.lem[M.lafiz].w; not = `Merkez: <b lang="ar">${esc(M.lafiz)}</b> lemması (LEM) — ${kume.length} kelime.`; }
  else if (tur === 'rab') { kume = Object.keys(M.rab); D.merkezRab = M.rab; not = `Merkez: Rab göndergesi (rab_gonderge, ${esc(M.rab_meta.karar || '')}) — ${kume.length} kelime; düz çizgi = gönderge allah, alt çizgi = diğer göndergeler (efendi / sahte_rab / iddia / tartışmalı).`; }
  else if (tur === 'hitap') { kume = M.hitap; not = `Merkez: hitap kalıpları — ${kume.length} kelime. Kural: ${esc(M.hitap_kural)}`; }
  else if (tur === 'kok' || tur === 'lem') {
    const tablo = tur === 'kok' ? I.kok : I.lem;
    if (deger && tablo[deger]) {
      kume = tablo[deger].w;
      not = `Merkez: ${tur === 'kok' ? 'kök' : 'lemma'} <b lang="ar">${esc(deger)}</b>${tur === 'kok' && tablo[deger].tr ? ' (' + esc(tablo[deger].tr) + ')' : ''} — ${kume.length} kelime.`;
      $('#merkezGir').value = deger;
    } else { not = `Listeden bir ${tur === 'kok' ? 'kök' : 'lemma'} seçin (elle yazılan, listede yoksa kabul edilmez).`; deger = null; }
  } else if (tur === 'rastgele') {
    const R = M.rastgele;
    if (deger == null) { D.rastgeleSira = (D.rastgeleSira + 1) % R.havuz.length; deger = R.havuz[D.rastgeleSira]; sakla('rastgeleSira', D.rastgeleSira); }
    kume = I.lem[deger].w;
    not = `Rastgele eşleşik sözcük: <b lang="ar">${esc(deger)}</b> — ${kume.length} kelime (lafız ${R.lafiz_kelime}). Havuz ${R.havuz.length} lemma, sıklık ${R.aralik[0]}–${R.aralik[1]} kelime, tohum ${R.tohum}; sıra ${D.rastgeleSira + 1}/${R.havuz.length}. Amaç: örüntünün lafza özgü olup olmadığını gözle karşılaştırmak. ${rozet('kurani')}`;
  } else { not = ''; }
  D.merkez = { tur, deger };
  D.merkezKume = new Set(kume);
  $('#merkezTur').value = tur;
  $('#merkezNot').innerHTML = not;
  sakla('merkez', tur === 'rastgele' ? { tur, deger } : D.merkez);
  merkezBoya();
  if (D.veri) sureBasCiz();
  ustYukseklik();
}
function merkezBoya() {
  for (const e of $$('#kartlar .w')) {
    const id = e.dataset.id, var_ = D.merkezKume.has(id);
    e.classList.toggle('mz', var_);
    e.classList.toggle('mz-ikincil', !!(var_ && D.merkezRab && D.merkezRab[id] !== 'allah'));
    if (var_ && D.merkezRab) e.title = 'Rab göndergesi: ' + D.merkezRab[id]; else if (e.title.startsWith('Rab')) e.title = '';
  }
}

// ------------------------------------------------------------------ sûre başı grafikleri
function sureBasCiz() {
  const v = D.veri, s = D.sure, n = v.ayetler.length;
  const say = new Array(n + 1).fill(0);
  const on = s + ':';
  for (const id of D.merkezKume) if (id.startsWith(on)) say[+id.split(':')[1]]++;
  const top = say.reduce((a, b) => a + b, 0);
  const W = 1000, bw = W / n, H1 = 46, H2 = 30, H3 = 10, g = 8, Y2 = H1 + g + 14, Y3 = Y2 + H2 + g + 14;
  const mx = Math.max(1, ...say), uz = v.ayetler.map(a => a.d.n), mu = Math.max(...uz);
  let h = `<svg viewBox="-2 -14 ${W + 4} ${Y3 + H3 + 16}" role="img" aria-label="Sûre profili">`;
  h += `<text class="serit-ad" x="0" y="-3">MERKEZ GEÇİŞİ / AYET (ham sayı, en çok ${mx})</text>`;
  h += `<text class="serit-ad" x="0" y="${Y2 - 3}">AYET UZUNLUĞU (kelime, en çok ${mu})</text>`;
  h += `<text class="serit-ad" x="0" y="${Y3 - 3}">BASKIN ŞAHIS (defter.json)</text>`;
  v.ayetler.forEach((ay, i) => {
    const x = i * bw, c = say[ay.a], hh = c ? Math.max(2, c / mx * H1) : 0, uh = ay.d.n / mu * H2;
    const b = ay.d.bask;
    h += `<g class="tik" data-git="${ay.a}"><title>${s}:${ay.a} — merkez ${c} · ${ay.d.n} kelime · baskın şahıs ${b ?? '—'}</title>
      <rect x="${x}" y="-2" width="${bw}" height="${Y3 + H3 + 4}" fill="transparent"/>
      ${hh ? `<rect class="cubuk" x="${x + bw * .1}" y="${H1 - hh}" width="${Math.max(.6, bw * .8)}" height="${hh}"/>` : ''}
      <rect class="uzun" x="${x + bw * .1}" y="${Y2 + H2 - uh}" width="${Math.max(.6, bw * .8)}" height="${uh}"/>
      <rect class="s${b || 0}" x="${x}" y="${Y3}" width="${bw + .3}" height="${H3}"/></g>`;
  });
  h += `<line x1="0" x2="${W}" y1="${H1}" y2="${H1}" stroke="currentColor" stroke-opacity=".15"/></svg>`;
  const sur = D.indeks.sureler[s - 1];
  $('#sureBas').innerHTML = `
    <div class="baslik"><h1>${s}. ${esc(v.ad_tr || '')}</h1><span class="meta">${n} ayet · merkez geçişi bu sûrede ${top} kelime</span>
      <span class="ar-ad" lang="ar" dir="rtl">${esc(v.ad)}</span></div>
    <div class="grafik">${h}</div>
    <div class="grafik-alt">${rozet('kurani', "Betimleme; Kur'an içi")}
      <span class="lejant"><i style="background:var(--mz-cizgi)"></i>merkez (yumuşatma yok)</span>
      <span class="lejant"><i class="s1" style="background:#b0603a"></i>1. şahıs</span>
      <span class="lejant"><i style="background:#3f7fae"></i>2. şahıs</span>
      <span class="lejant"><i style="background:#8a8f6a"></i>3. şahıs</span>
      <span class="lejant"><i style="background:var(--cizgi)"></i>şahıs yok</span>
      <span>· çubuğa tıklayınca ayete gider</span></div>`;
}

// ------------------------------------------------------------------ kelime paneli
function cekmeceAc(baslik, html) {
  $('#cekmeceBaslik').textContent = baslik;
  $('#cekmeceGovde').innerHTML = html;
  $('#cekmece').classList.add('acik');
  $('#cekmece').setAttribute('aria-hidden', 'false');
  $('#cekmeceGovde').scrollTop = 0;
}
function cekmeceKapat() {
  $('#cekmece').classList.remove('acik'); $('#cekmece').setAttribute('aria-hidden', 'true');
  $$('.w.acik').forEach(e => e.classList.remove('acik'));
}
function sayac(liste, s) {
  const ayet = new Set(liste.map(x => x.split(':').slice(0, 2).join(':')));
  const bu = liste.filter(x => x.startsWith(s + ':'));
  const buAyet = new Set(bu.map(x => x.split(':').slice(0, 2).join(':')));
  return `<span class="sayac"><b>${liste.length}</b> kelime / <b>${ayet.size}</b> ayet (korpus) · bu sûrede <b>${bu.length}</b> kelime / <b>${buAyet.size}</b> ayet</span>`;
}
function gecisListesi(liste, simdiki) {
  const grup = new Map();
  for (const id of liste) {
    const [s, a] = id.split(':'); const k = `${s}:${a}`;
    if (!grup.has(s)) grup.set(s, new Map());
    const g = grup.get(s); g.set(k, (g.get(k) || 0) + 1);
  }
  const tek = grup.size <= 1 || liste.length <= 40;
  return [...grup.entries()].map(([s, g]) => {
    const ad = D.indeks.sureler[s - 1];
    const lst = [...g.entries()].map(([k, c]) => `<a class="gecis${k === simdiki ? ' bu' : ''}" href="#${k}">${k}${c > 1 ? ' ×' + c : ''}</a>`).join('');
    return `<details class="gecis-grup"${tek || +s === D.sure ? ' open' : ''}><summary>${s}. ${esc(ad.ad_tr || '')} — ${g.size} ayet</summary><div class="lst">${lst}</div></details>`;
  }).join('');
}
function kelimePanel(a, i, el) {
  const ay = D.veri.ayetler.find(x => x.a === a), w = ay.w[i], s = D.sure;
  const [yuzey, segler, kok, lem, gloss, duz] = w;
  $$('.w.acik').forEach(e => e.classList.remove('acik')); el && el.classList.add('acik');
  const segH = segler.map(([y, kaba, oz, rol, sl, sk]) => {
    const ozl = oz ? oz.split('|') : [];
    const tr = [etiketTr(kaba)].concat(ozl.filter(o => o !== 'PREF' && o !== 'SUFF').map(o => {
      const t = etiketTr(o); return t ? esc(t) : `<span class="ham">${esc(o)}</span>`;
    }));
    return `<div class="seg ${rol}"><div class="sr">${ROL[rol]}</div><div class="sy" lang="ar">${esc(y) || '∅'}</div>
      <div class="st">${tr.filter(Boolean).join(' · ')}</div>${sl ? `<div class="st" lang="ar" title="segment lemması">${esc(sl)}</div>` : ''}
      <div class="ham" title="ham morfoloji etiketi">${esc(kaba)}${oz ? '|' + esc(oz) : ''}</div></div>`;
  }).join('');
  const K = kok ? D.indeks.kok[kok] : null, L = lem ? D.indeks.lem[lem] : null;
  const id = `${s}:${a}:${i + 1}`;
  let h = `<div class="kp-yuzey" lang="ar">${esc(yuzey)}</div><div class="kp-yer">${id} · kelime ${i + 1}/${ay.w.length}</div>`;
  if (duz.length) h += `<div class="duzeltme">${rozet('aday', 'morph_duzeltme üst katmanı')} Bu kelimenin etiketi düzeltildi (morph.txt değişmedi):<br>${duz.map(d => `<code>${esc(d.cikar)}</code> → <code>${esc(d.yaz)}</code> — ${esc(d.neden)} <span class="sayac-not">(${esc(d.kaynak)})</span>`).join('<br>')}</div>`;
  h += `<div class="segler">${segH}</div>`;
  h += `<table class="kp-tablo">
    <tr><th>Kök</th><td>${kok ? `<span class="arapca" lang="ar">${esc(kok)}</span> ${K && K.tr ? '— ' + esc(K.tr) : ''}` : '<span class="sayac-not">kök yok</span>'}</td></tr>
    ${K ? `<tr><th>Kök sayımı</th><td>${sayac(K.w, s)}</td></tr>` : ''}
    <tr><th>Lemma</th><td>${lem ? `<span class="arapca" lang="ar">${esc(lem)}</span>` : '<span class="sayac-not">lemma yok (ör. bağımsız zamir)</span>'}</td></tr>
    ${L ? `<tr><th>Lemma sayımı</th><td>${sayac(L.w, s)}</td></tr>` : ''}
    <tr><th>Token glossu</th><td>${gloss ? esc(gloss) : '<span class="sayac-not">—</span>'} <span class="sayac-not">(gloss2_v2)</span></td></tr>
  </table>
  <div class="sayac-not">Sayım birimi: <b>kelime</b> = morph.txt'te s:a:k kelimesi; <b>ayet</b> = o kelimeyi en az bir kez içeren ayet. ${rozet('kurani')}</div>
  <div class="kp-dugmeler">
    ${kok ? `<button class="dugme" data-merkez-kok="${esc(kok)}">Bu kökü merkez yap</button>` : ''}
    ${lem ? `<button class="dugme" data-merkez-lem="${esc(lem)}">Bu lemmayı merkez yap</button>` : ''}
  </div>`;
  const sek = [];
  if (K) sek.push(['kok', 'Kökün geçişleri', K.w]);
  if (L) sek.push(['lem', 'Lemmanın geçişleri', L.w]);
  if (sek.length) {
    h += `<div class="sekmeler">${sek.map((x, j) => `<button class="cip" data-sekme="${x[0]}" aria-pressed="${j === 0}">${x[1]} (${x[2].length})</button>`).join('')}</div>`;
    h += sek.map((x, j) => `<div data-sekme-govde="${x[0]}"${j ? ' class="gizli"' : ''}>${gecisListesi(x[2], `${s}:${a}`)}</div>`).join('');
  }
  cekmeceAc('Kelime', h);
}

// ------------------------------------------------------------------ arama
const HAREKE = /[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]/g;
const harekesiz = (s) => nfc(s).replace(HAREKE, '').replace(/[\u0671\u0622\u0623\u0625]/g, '\u0627').replace(/\u0649/g, '\u064A');
const harekeVar = (s) => /[\u064B-\u065F\u0670\u06D6-\u06ED]/.test(s);
function aramaSayac() { const n = (+sessionStorage.getItem('mo.arama') || 0) + 1; sessionStorage.setItem('mo.arama', n); return n; }

async function ara(tur, sorgu) {
  sorgu = (sorgu || '').trim();
  if (!sorgu) return;
  let sonuc = []; // [anahtar, isabet sayısı, gösterilecek metin, vurgulanacak]
  let birim = 'ayet', not = '';
  if (tur === 'kok' || tur === 'lem') {
    const tablo = tur === 'kok' ? D.indeks.kok : D.indeks.lem, q = nfc(sorgu);
    if (!tablo[q]) {
      cekmeceAc('Arama', `<div class="uyari-kutu not">“${esc(sorgu)}” ${tur === 'kok' ? 'kök' : 'lemma'} listesinde yok. Kutudaki öneri listesinden seçin.</div>`);
      return;
    }
    const g = new Map();
    for (const id of tablo[q].w) { const k = id.split(':').slice(0, 2).join(':'); g.set(k, (g.get(k) || 0) + 1); }
    await aramaVeri();
    const ar = new Map(D.arama.map(x => [x[0], x[1]]));
    sonuc = [...g.entries()].map(([k, c]) => [k, c, ar.get(k), null, true]);
    birim = 'kelime';
  } else {
    await aramaVeri();
    if (tur === 'ar') {
      const hk = harekeVar(sorgu), q = hk ? nfc(sorgu) : harekesiz(sorgu);
      if (!D._harekesiz) D._harekesiz = D.arama.map(x => harekesiz(x[1]));
      D.arama.forEach((x, i) => {
        const metin = hk ? x[1] : D._harekesiz[i]; const c = metin.split(q).length - 1;
        if (c) sonuc.push([x[0], c, hk ? x[1] : D._harekesiz[i], q, true]);
      });
      not = hk ? 'Harekeli arama: Uthmani yazımla birebir (NFC) karşılaştırır; Uthmani işaretleri (ör. ـۡ sükûn) klavye harekesinden farklı olabilir.'
        : 'Harekesiz arama: hareke ve Kur\'an işaretleri silinir; ٱ أ إ آ → ا, ى → ي. Uthmani imlâ korunur (ör. السموت, elifsiz): standart yazımla arama bazen sonuç vermez.';
    } else {
      if (tur === 'diy' && !D.diyanet) { cekmeceAc('Arama', `<div class="uyari-kutu not">Diyanet meali indirilmedi; Diyanet içinde arama yapılamaz.</div>`); return; }
      const q = sorgu.toLocaleLowerCase('tr');
      const kaynak = tur === 'diy' ? Object.entries(D.diyanet) : D.arama.map(x => [x[0], x[2]]);
      for (const [k, m] of kaynak) {
        const c = (m || '').toLocaleLowerCase('tr').split(q).length - 1;
        if (c) sonuc.push([k, c, m, sorgu, false]);
      }
      if (tur === 'diy') sonuc.sort((x, y) => ayetSira(x[0]) - ayetSira(y[0]));
      not = 'Meal araması çevirinin sözcük seçimini ölçer, Arapça metni değil.' + (tur === 'oneri' ? ' (Öneri meal = Claude çalışma çevirisi.)' : ' (Diyanet meali.)');
    }
  }
  const n = aramaSayac();
  aramaGoster(tur, sorgu, sonuc, birim, not, n);
}
function ayetSira(k) { const [s, a] = k.split(':').map(Number); return s * 1000 + a; }
async function aramaVeri() {
  if (D.arama) return;
  yukleniyor(true, 'arama verisi yükleniyor…');
  D.arama = (await jsonAl('veri/arama.json')).ayetler;
  yukleniyor(false);
}
function vurgula(metin, q, tr) {
  if (!q) return esc(metin);
  const alt = tr ? metin.toLocaleLowerCase('tr') : metin, qq = tr ? q.toLocaleLowerCase('tr') : q;
  let out = '', i = 0, j;
  while ((j = alt.indexOf(qq, i)) >= 0) { out += esc(metin.slice(i, j)) + '<mark>' + esc(metin.slice(j, j + qq.length)) + '</mark>'; i = j + qq.length; }
  return out + esc(metin.slice(i));
}
function aramaGoster(tur, sorgu, sonuc, birim, not, n) {
  const turAd = { ar: 'Arapça dizge', kok: 'Kök', lem: 'Lemma', oneri: 'Öneri meal', diy: 'Diyanet meal' }[tur];
  const ayetSay = sonuc.length, isabet = sonuc.reduce((a, x) => a + x[1], 0);
  const surede = new Array(115).fill(0);
  for (const x of sonuc) surede[+x[0].split(':')[0]]++;
  const oran = D.indeks.sureler.map(s => surede[s.no] / s.n), mx = Math.max(1e-9, ...oran);
  const W = 1000, bw = W / 114;
  const svg = `<p class="sayac-not" style="margin:8px 0 2px">Sûrelere dağılım: isabetli ayet ÷ sûrenin ayet sayısı (1 → 114)</p><svg viewBox="0 0 ${W} 64">${oran.map((o, i) => o ? `<rect class="c" x="${i * bw}" y="${60 - o / mx * 56}" width="${bw * .8}" height="${o / mx * 56}"><title>${i + 1}. sûre: ${surede[i + 1]} / ${D.indeks.sureler[i].n} ayet</title></rect>` : '').join('')}<line x1="0" x2="${W}" y1="60" y2="60" stroke="currentColor" stroke-opacity=".2"/></svg>`;
  const SINIR = 300;
  const liste = sonuc.slice(0, SINIR).map(([k, c, m, q, ar]) => `<div class="sonuc" data-git-ayet="${k}"><div class="k">${k}${c > 1 ? ` · ${c} ${birim === 'kelime' ? 'kelime' : 'isabet'}` : ''}</div>
    <div class="m${ar ? ' ar-yazi' : ''}"${ar ? ' lang="ar"' : ''}>${ar ? vurgula(m || '', q, false) : vurgula(m || '', q, true)}</div></div>`).join('');
  cekmeceAc('Arama', `
    <div class="uyari-kutu"><b>Bu sayım betimleyicidir, bulgu değildir.</b> Bu oturumda <b>${n}</b> arama yaptınız — çok arama yapan rastlantıyla örüntü bulur.</div>
    ${not ? `<div class="uyari-kutu not">${esc(not)}</div>` : ''}
    <div>${esc(turAd)}: <b ${/[\u0600-\u06FF]/.test(sorgu) ? 'lang="ar" class="ar-yazi" style="font-size:20px"' : ''}>${esc(sorgu)}</b></div>
    <div class="toplam">${ayetSay} ayet <span class="sayac-not">(${isabet} ${birim === 'kelime' ? 'kelime' : 'isabet'})</span></div>
    ${rozet('kurani')} ${rozet('olcum', 'sayım')}
    <div class="dagilim">${svg}</div>
    ${liste || '<p class="sayac-not">Sonuç yok.</p>'}
    ${sonuc.length > SINIR ? `<p class="sayac-not">İlk ${SINIR} ayet gösteriliyor (toplam ${sonuc.length}).</p>` : ''}`);
}
function aramaListesiDoldur() {
  const tur = $('#aramaTur').value, dl = $('#aramaListe');
  if (tur === 'kok') dl.innerHTML = D.indeks.kok_liste.map(k => `<option value="${esc(k)}">${esc((D.indeks.kok[k] || {}).tr || '')}</option>`).join('');
  else if (tur === 'lem') dl.innerHTML = lemmaSirali().slice(0, 4000).map(k => `<option value="${esc(k)}">${D.indeks.lem[k].w.length} kelime</option>`).join('');
  else dl.innerHTML = '';
}

// ------------------------------------------------------------------ gezinme
async function git(s, a, sessiz) {
  s = +s; a = +a || 1;
  if (!(s >= 1 && s <= 114)) return;
  await sureAc(s);
  a = Math.min(Math.max(1, a), D.veri.ayetler.length);
  parcaCiz(a + 2);
  const el = document.getElementById(`a-${s}-${a}`);
  $$('.ayet.secili').forEach(e => e.classList.remove('secili'));
  if (el) {
    el.classList.add('secili');
    D.secili = a;
    if (a === 1 && !sessiz) window.scrollTo({ top: 0 }); else el.scrollIntoView({ block: 'start' });
  }
  const h = `#${s}:${a}`;
  if (location.hash !== h) history.replaceState(null, '', h);
}
async function hashGit(h) {
  const m = (h || '').match(/^#?(\d{1,3})(?::(\d{1,3}))?/);
  if (m) await git(m[1], m[2] || 1, !m[2]);
  else await git(1, 1, true);
}
function gorunenAyet() {
  const kartlar = $$('#kartlar .ayet'), ust = $('#ust').offsetHeight + 4;
  for (const k of kartlar) { const r = k.getBoundingClientRect(); if (r.bottom > ust + 30) return +k.dataset.a; }
  return 1;
}
async function adim(d) {
  const a = (D.secili && document.getElementById(`a-${D.sure}-${D.secili}`) && Math.abs(document.getElementById(`a-${D.sure}-${D.secili}`).getBoundingClientRect().top) < innerHeight) ? D.secili : gorunenAyet();
  let s = D.sure, b = a + d;
  if (b < 1) { if (s === 1) return; s--; await sureAc(s); b = D.veri.ayetler.length; }
  else if (b > D.veri.ayetler.length) { if (s === 114) return; s++; b = 1; }
  await git(s, b);
}

// ------------------------------------------------------------------ katman menüsü
function katmanMenuKur() {
  const m = $('#katmanMenu');
  if (!D.katmanlar.length) { m.innerHTML = '<span class="sayac-not">Katman yok. <code>sunum/okuyucu/katmanlar/*.json</code> ekleyin.</span>'; return; }
  m.innerHTML = D.katmanlar.map(k => `<label><input type="checkbox" data-katman="${esc(k._dosya)}" ${D.acikKatman.has(k._dosya) ? 'checked' : ''}>
    ${rozet(k.durum)} ${esc(k.kart)} <span class="sayac-not">— ${esc(k.uzman)} · ${esc(k.etiket)} · ${Object.keys(k.ayetler).length} ayet</span></label>`).join('')
    + (D.katmanHata && D.katmanHata.length ? `<span class="kirmizi">Okunamayan katman: ${D.katmanHata.map(h => esc(h.dosya + ' (' + h.hata + ')')).join('; ')}</span>` : '');
}
function kartlariYenidenCiz() {
  const a = gorunenAyet(); const s = D.sure; D.sure = null; D.cizilen = 0;
  sureAc(s).then(() => git(s, a));
}

// ------------------------------------------------------------------ alt bilgi ve hakkında
function kisa(sha) { return sha ? sha.slice(0, 10) : '—'; }
function altBilgi() {
  const k = D.kaynak, g = k.git || {};
  const dm = D.diyanetMeta;
  $('#alt').innerHTML = `
    <p><b>Öneri meal</b> = Claude çalışma çevirisi; Diyanet meali değildir; otoriter değildir; çelişkide oturum kaydı geçerlidir.
      <b>Ekip yorumu</b> = yorum / aday, ölçüm değildir. <b>Kontrol korpusu yok:</b> Kur'an'a özgülük iddiası kurulamaz (KARARLAR md. 53d).</p>
    <p>Depo <code>${esc(kisa(g.head))}</code> · git ${esc(g.durum || 'bilinmiyor')} · üretim ${esc(k.uretim)} · ${esc(k.surum)} ·
      Diyanet: ${dm ? `${esc(dm.baski)} · indirme ${esc(dm.indirme_tarihi)} · sha256 <code>${esc(kisa(dm.sha256))}</code>` : 'indirilmedi'}
      · <a href="#" id="altHakkinda">Hakkında / köken</a></p>`;
  $('#altHakkinda').addEventListener('click', e => { e.preventDefault(); hakkindaAc(); });
}
function hakkindaAc() {
  const k = D.kaynak, g = k.git || {}, dm = D.diyanetMeta, om = k.okuma_metni || {};
  const sema = om.sema || {};
  $('#hakkindaGovde').innerHTML = `
    <h3>Zorunlu uyarılar</h3>
    <ul class="zorunlu">
      <li><b>Öneri meal = Claude çalışma çevirisi; Diyanet meali değildir; otoriter değildir; çelişkide oturum kaydı geçerlidir.</b></li>
      <li>okuma_metni şeması (aynen): <i>${esc(sema.meal || '')}</i></li>
      <li>okuma_metni uyarısı (aynen): <i>${esc(om.uyari || '')}</i></li>
      <li><b>Ekip yorumu = yorum / aday, ölçüm değildir.</b> Ölçüm (›) deniz yeşili, yorum (◇◈▽) kiremit zeminde gösterilir.</li>
      <li>Kök / lemma: <b>mustafa0x/quran-morphology</b> (veri/morph.txt) + <b>morph_duzeltme</b> üst katmanı (${esc(k.morph_duzeltme.meta.karar || '')}; ${k.morph_duzeltme.uygulanan} kayıt uygulandı; morph.txt değişmez).</li>
      <li><b>Kontrol korpusu yok: Kur'an'a özgülük iddiası kurulamaz (KARARLAR md. 53d).</b></li>
      <li>Nüzul bilgisi: ${k.nuzul_kullanildi ? '<span class="kirmizi">nuzul.json — bellekten, doğrulanmadı</span>' : 'bu sitede kullanılmadı (nuzul.json okunmadı).'}</li>
      <li>Arama ve sûre grafikleri betimleyicidir, bulgu değildir; çok arama rastlantıyla örüntü üretir.</li>
    </ul>
    <h3>Rozet dili</h3>
    <p>${['bulgu', 'aday', 'null', 'kurani', 'yorum', 'olcum', 'dogrulanmadi', 'bekliyor', 'reddedildi'].map(t => rozet(t)).join(' ')}</p>
    <p class="sayac-not">Null sonuç olumlu sonuçla aynı görsel ağırlıktadır.</p>
    <h3>Üretim</h3>
    <table>
      <tr><td>Depo HEAD</td><td><code>${esc(g.head || 'bilinmiyor')}</code></td></tr>
      <tr><td>git status</td><td>${esc(g.durum || 'bilinmiyor')}${g.kirli_dosya ? ` (${g.kirli_dosya} dosya)` : ''}</td></tr>
      <tr><td>Üretim zamanı</td><td>${esc(k.uretim)}</td></tr>
      <tr><td>Betik sürümü</td><td>${esc(k.surum)} (sunum/okuyucu/uret.py)</td></tr>
      <tr><td>Öneri meal eksik ayet</td><td>${k.meal_eksik_sayi}${k.meal_eksik_sayi ? ': ' + esc(k.meal_eksik.join(', ')) : ''}</td></tr>
      <tr><td>Birleşik meal anahtarları</td><td>${esc(k.birlesik_meal.join(', '))}</td></tr>
      <tr><td>kuran_veri ↔ morph hizalaması düşen</td><td>${esc(k.hizalama_kuran_veri_morph.join(', ') || 'yok')} (morph yüzeyleri gösterilir)</td></tr>
      <tr><td>Meal kararları</td><td>${Object.entries(k.kararlar_md).map(([a, b]) => esc(a + ': ' + b)).join(' · ')}</td></tr>
    </table>
    <h3>Testler</h3>
    <table>${k.testler.map(t => `<tr><td>${t.gecti ? 'GEÇTİ' : '<span class="kirmizi">DÜŞTÜ</span>'}</td><td>${esc(t.test)}</td><td>${esc(t.ayrinti)}</td></tr>`).join('')}</table>
    <h3>Girdi dosyaları (sha256)</h3>
    <table>${Object.entries(k.girdiler).map(([a, b]) => `<tr><td><code>${esc(a)}</code></td><td><code>${esc(b)}</code></td></tr>`).join('')}</table>
    <h3>Diyanet meali</h3>
    ${dm ? `<table>
      <tr><td>URL</td><td><code>${esc(dm.url)}</code></td></tr>
      <tr><td>Baskı</td><td>${esc(dm.baski)}${dm.baski !== dm.beklenen_baski ? ` <span class="kirmizi">beklenen ${esc(dm.beklenen_baski)}</span>` : ''}</td></tr>
      <tr><td>İndirme tarihi</td><td>${esc(dm.indirme_tarihi)}</td></tr>
      <tr><td>sha256 (yanıt)</td><td><code>${esc(dm.sha256)}</code></td></tr>
      ${dm.not ? `<tr><td>Not</td><td class="kirmizi">${esc(dm.not)}</td></tr>` : ''}
    </table><p class="sayac-not">Diyanet metni yalnız bu bilgisayarda kalır (yerel/ ve site/veri/ depoya girmez).</p>`
      : '<p>İndirilmedi. İnternet varken <code>python baslat.py</code> ya da <code>python uret.py --diyanet</code>.</p>'}
    <h3>Merkezler</h3>
    <ul>
      <li>Lafız: LEM <span lang="ar" class="ar-yazi">${esc(D.indeks.merkez.lafiz)}</span>.</li>
      <li>Rab: rab_gonderge.json (${esc(D.indeks.merkez.rab_meta.karar || '')}) — ${esc(D.indeks.merkez.rab_meta.tanim || '')}</li>
      <li>Hitap: ${esc(D.indeks.merkez.hitap_kural)}</li>
      <li>Rastgele eşleşik: ${esc(D.indeks.merkez.rastgele.kural)}.</li>
    </ul>
    <h3>Kısayollar</h3>
    <p><code>j</code> / <code>k</code> sonraki / önceki ayet · <code>/</code> arama · <code>Esc</code> paneli kapat</p>`;
  $('#hakkinda').showModal();
}

// ------------------------------------------------------------------ olaylar
function olaylariBagla() {
  $('#sureSec').addEventListener('change', e => git(+e.target.value, 1));
  $('#gitForm').addEventListener('submit', e => {
    e.preventDefault();
    const m = $('#gitGir').value.trim().match(/^(\d{1,3})(?:\s*[:.\s]\s*(\d{1,3}))?$/);
    if (m) git(m[1], m[2] || 1); $('#gitGir').blur();
  });
  $('#aramaForm').addEventListener('submit', e => { e.preventDefault(); ara($('#aramaTur').value, $('#aramaGir').value); });
  $('#aramaTur').addEventListener('change', aramaListesiDoldur);
  $('#merkezTur').addEventListener('change', e => {
    const t = e.target.value;
    merkezSec(t, t === 'kok' || t === 'lem' ? ($('#merkezGir').value && (t === 'kok' ? D.indeks.kok : D.indeks.lem)[nfc($('#merkezGir').value)] ? nfc($('#merkezGir').value) : null) : null);
  });
  $('#merkezGir').addEventListener('change', e => merkezSec(D.merkez.tur, nfc(e.target.value.trim())));
  $('#rastgeleBtn').addEventListener('click', () => merkezSec('rastgele', null));
  for (const b of $$('[data-gor]')) b.addEventListener('click', () => {
    const k = b.dataset.gor; D.gorunum[k] = !D.gorunum[k]; sakla('gorunum', D.gorunum); gorunumUygula();
  });
  $('#katmanBtn').addEventListener('click', () => {
    const m = $('#katmanMenu'); m.classList.toggle('gizli'); $('#katmanBtn').setAttribute('aria-expanded', String(!m.classList.contains('gizli'))); ustYukseklik();
  });
  $('#katmanMenu').addEventListener('change', e => {
    const d = e.target.dataset.katman; if (!d) return;
    e.target.checked ? D.acikKatman.add(d) : D.acikKatman.delete(d);
    sakla('katmanlar', [...D.acikKatman]); kartlariYenidenCiz();
  });
  $('#temaBtn').addEventListener('click', () => temaKur(document.documentElement.dataset.theme === 'koyu' ? 'acik' : 'koyu'));
  $('#hakkindaBtn').addEventListener('click', hakkindaAc);
  $('#hakkindaKapat').addEventListener('click', () => $('#hakkinda').close());
  $('#cekmeceKapat').addEventListener('click', cekmeceKapat);

  $('#kartlar').addEventListener('click', e => {
    const w = e.target.closest('.w');
    if (w) { const a = +w.closest('.ayet').dataset.a; kelimePanel(a, +w.dataset.i, w); return; }
    const f = e.target.closest('[data-fark]');
    if (f && !f.disabled) { farkGoster(+f.dataset.fark); return; }
  });
  $('#kartlar').addEventListener('toggle', e => { if (e.target.matches('details.kat[data-kat]') && e.target.open) katDoldur(e.target); }, true);
  $('#sureBas').addEventListener('click', e => { const t = e.target.closest('[data-git]'); if (t) git(D.sure, +t.dataset.git); });
  $('#cekmeceGovde').addEventListener('click', e => {
    const s = e.target.closest('[data-sekme]');
    if (s) {
      $$('[data-sekme]').forEach(b => b.setAttribute('aria-pressed', String(b === s)));
      $$('[data-sekme-govde]').forEach(g => g.classList.toggle('gizli', g.dataset.sekmeGovde !== s.dataset.sekme)); return;
    }
    const mk = e.target.closest('[data-merkez-kok]'); if (mk) { merkezSec('kok', mk.dataset.merkezKok); return; }
    const ml = e.target.closest('[data-merkez-lem]'); if (ml) { merkezSec('lem', ml.dataset.merkezLem); return; }
    const sg = e.target.closest('[data-git-ayet]'); if (sg) { hashGit('#' + sg.dataset.gitAyet); if (innerWidth < 760) cekmeceKapat(); }
  });
  window.addEventListener('hashchange', () => hashGit(location.hash));
  // tembel çizim
  new IntersectionObserver(es => { if (es.some(x => x.isIntersecting)) parcaCiz(); }, { rootMargin: '1200px' }).observe($('#nobet'));
  document.addEventListener('keydown', e => {
    const yaziyor = /INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName);
    if (e.key === 'Escape') { if ($('#hakkinda').open) return; cekmeceKapat(); $('#katmanMenu').classList.add('gizli'); document.activeElement.blur(); return; }
    if (yaziyor || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === '/') { e.preventDefault(); $('#aramaGir').focus(); }
    else if (e.key === 'j') { e.preventDefault(); adim(1); }
    else if (e.key === 'k') { e.preventDefault(); adim(-1); }
  });
}

basla().catch(e => { console.error(e); yukleniyor(false); });
