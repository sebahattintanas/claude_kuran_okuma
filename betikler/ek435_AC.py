# -*- coding: utf-8 -*-
"""ek435_AC.py — aday 435 ekleri: Ek A (iki yönlü mesafe, K0 katmanı) + Ek C (nakarat sınırlı aralık işareti).
Tanım: notlar/ONKAYIT_435_ek.md §2, §4, §8.3 (karar defteri md. 43 a-k). Ek B (K1-K3) bu betikte YOK (1P turundan sonra).

Özet tanım
- Kavramlar: bulgu_allah_gradyan.json'daki 35 ad, aynen (kapıyla aynı çözücü: dikey_oku._hedef_indeksler); yalnız köklü,
  lafız olmayan tokenler.  D = 20 (yalnız).
- Ek A ölçüsü: her kavram tokeni için SÛRE İÇİNDE geri mesafe (t − önceki lafız) ve ileri mesafe (sonraki lafız − t), kelime
  (akış indeksi) farkı. O yönde sûre içinde lafız yoksa token o yönün hesabına girmez (sayısı raporlanır).
- Null (43b, 43i): konum-eşli; havuz = o yönde mesafesi tanımlı, köklü, lafız OLMAYAN kelimeler; dilim profili kavramın o yöndeki
  geçerli tokenlerinden; dilim başına yerine koymasız örnek; istatistik medyan (dikey_oku tanımı: sıralı dizinin len//2'nci elemanı).
- Kollar (aynı akış, aynı permütasyon): 'ana'; 'muhur' (43c, 43k-2: BÜTÜN mühür tokenleri — mühür penceresinde e_el = ilâhî —
  hem kavramdan hem havuzdan çıkar; mühür = esmâ ön-kaydı §8.14-4 / -17l); 'nakarat' (43d, 43e, 43j, 43k-1: iki sınır lafız tokeni
  aynı nakarat3 'tam' öbeğinin (aynı ya da FARKLI) geçişlerinin KELİMELERİ içinde — 'tam' ya da 'ic' geçiş — olan ardışık lafız aralıklarının
  İÇİNDEKİ bütün kelimeler, sınırlar hariç, hem kavramdan hem havuzdan çıkar). İki kol birlikte uygulanmaz (43k-3).
  'korunuyor' = kolda anlamlılık kararı ana kolla aynı; token yoksa None (43k-5). Vokatif Allâhümme (§5; 43k-7): her kavram ve
  yönde, ölçülen aralığın üzerinden vokatif geçen token sayısı raporlanır; çapa değildir.
- p (43h): iki yönlü, p = min(1, 2·min(p_alt, p_üst)), p_x = (sayım + 1) / (P + 1). Ek A: P = 100.000 (43f).
  Bonferroni ailesi (43f): 280 ikincil test (Ek A K0 70 + Ek B K1-K3 210); eşik 0,05 / 280. Kollar paydaya girmez.
  Vokatif yalnız Ek A ana kolunda raporlanır (Ek C birincil kolunda yok; denetim 19/4).
- Ek C'nin birincil teste dönük kolu (§8.1 (ii); 43g): kapının ölçüsü (en yakın lafza mutlak mesafe, `dikey_oku._MESAFE`, kapının
  havuzu — lafız dahil), D = 20, P = 10.000, nakarat işaretli aralıkların içindeki kelimeler düşer; Bonferroni 0,05 / 35 (kapı);
  kapı kararı korunuyor mu ve bant raporlanır (43k-4). Ek C kelime payı paydası bütün akış (43k-6).
- Tohum (43g): default_rng([20261204, E, K, k, y]); E: Ek A 1, Ek C-birincil 3; K = 0; k: kavram sırası 0-34; y: geri 0, ileri 1,
  birincil 2. Kollar aynı akışı kullanır.
- Örnekleyici: yerine koymasız örnek, reddetmeli (yinelenen indeksli satır yeniden çekilir); yoğun dilimde (n·4 ≥ havuz) rastgele
  anahtarların en küçük n'i. İkisi de yerine koymasız düzgün örnektir.

Kullanım (cwd = calisma): python3 ek435_AC.py --yapay   → yalnız yapay veri (gerçek kavram mesafesi HESAPLANMAZ)
                          python3 ek435_AC.py --kos     → TEK gerçek koşu (kullanıcı onayıyla) → ek435_AC.json
"""
import sys, json, re, hashlib, time, collections, bisect
import numpy as np
import dikey_oku as d
import esma_suzgec as z, esma_el

KIP = sys.argv[1] if len(sys.argv) > 1 else ''
assert KIP in ('--yapay', '--kos'), 'kullanım: --yapay | --kos'
TOHUM, D, ALFA = 20261204, 20, 0.05
P_A, P_C = 100_000, 10_000
AILE = 280; ESIK_A = ALFA / AILE; ESIK_C = ALFA / 35
PARCA = 5_000                                           # permütasyon parça boyu (bellek)
ARAP = re.compile('[؀-ۿ]')
BETIK_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
GRADYAN = 'bulgu_allah_gradyan.json' if __import__('os').path.exists('bulgu_allah_gradyan.json') else 'bulgular/bulgu_allah_gradyan.json'
assert sha(GRADYAN).startswith('ecfbd90c'), 'gradyan dosyası değişmiş'
for _f, _o in (('kuran_akis.py', 'afcc699d'), ('lemma_iskelet.json', '4b45b8d5'), ('kok_anlam_tablosu.json', '235af834'), ('esma_listesi.json', '19fb1b12'),
               ('lafiz_vokatif.json', '3c8a58a6')):                     # denetim 18/4: sessiz boş tablo olmasın
    assert sha(_f).startswith(_o), 'girdi değişmiş: ' + _f
GIRDI_SHA = {f: sha(f) for f in (GRADYAN, 'nakarat_katmani.json', 'morph.txt', 'esma_el.py', 'esma_suzgec.py', 'dikey_oku.py',
                                 'kuran_akis.py', 'kok_anlam_tablosu.json', 'esma_listesi.json', 'lafiz_vokatif.json', 'lemma_iskelet.json',
                                 'ciktilar/aday435_kapi.json')}               # denetim 19/3: koşu başında
BULASMA = ('Ekler kapı (2026-12-04) ve H1-H4 (2026-12-05) sonuçları bilinirken tanımlandı ve koşuldu (ONKAYIT_435_ek §8.2 bulaşma notu); '
           'ikincildir, kapıyı ve bantları değiştiremez (§1).')

# ------------------------------------------------------------ 1. akış, lafız, sûre içi yönlü mesafe
ak, ALLAH = d._akis(); N = len(ak)
assert N == 77429 and len(ALLAH) == 2699
SURE = np.array([x['key'][0] for x in ak]); KOK = np.array([bool(x['kok']) for x in ak]); LAF = np.array([bool(x['is_allah']) for x in ak])
assert all(ak[i]['i'] == i for i in range(N)) and LAF.sum() == 2699 and set(np.where(LAF)[0]) == set(ALLAH)
GERI = np.full(N, -1); ILERI = np.full(N, -1)
p = None; ps = None
for i in range(N):
    if SURE[i] != ps: p, ps = None, SURE[i]
    if p is not None: GERI[i] = i - p
    if LAF[i]: p = i
n_ = None; ns = None
for i in range(N - 1, -1, -1):
    if SURE[i] != ns: n_, ns = None, SURE[i]
    if n_ is not None: ILERI[i] = n_ - i
    if LAF[i]: n_ = i
YON = {0: GERI, 1: ILERI}
TABAN = KOK & ~LAF                                       # 43i: havuz ve kavram tokenleri köklü, lafız değil
DIL = np.minimum(D - 1, np.arange(N) * D // N)

# ------------------------------------------------------------ 2. mühür tokenleri (esmâ ön-kaydı §8.14-4 / -17l; esma_h14 ile aynı kural)
ISLEV7 = {'PRON', 'DEM', 'REL', 'T', 'LOC', 'COND', 'INTG'}
MUHUR_TOK = set(); muhurlu = set()
for (s, a), ay in z.W.items():
    ic = []
    for w in sorted(ay):
        for t, f in ay[w]:
            if t != 'N': continue
            L = z.lem(f)
            if L and not (set(f) & ISLEV7) and (any(x.startswith('ROOT:') for x in f) or 'PN' in f): ic.append((w, L))
    for w, L in ic[-3:]:
        if L in z.SET and esma_el.KARAR.get('%d:%d:%d' % (s, a, w)) == 'ilahi':
            MUHUR_TOK.add((s, a, w)); muhurlu.add((s, a))
assert len(muhurlu) == 636, len(muhurlu)
WID = [tuple(x['wid']) for x in ak]                      # (sûre, ayet, kelime)
MUHUR_IX = np.array([w in MUHUR_TOK for w in WID])
WID_ = WID
NKT = collections.defaultdict(set)                      # yalnız 'tam' geçiş ayetleri (ic_katkili sayımı için)
for _ob, _v in json.load(open('nakarat_katmani.json', encoding='utf-8'))['nakarat3']['obek'].items():
    for _a, _t in _v['gecisler']:
        if _t == 'tam': NKT[(int(_ob.split('|')[0]), _a)].add(_ob)
WIX = {w: i for i, w in enumerate(WID)}
VOK = [WIX[tuple(map(int, k.split(':')[:3]))] for k in json.load(open('lafiz_vokatif.json', encoding='utf-8'))['tokenler']]
assert len(VOK) == 5 and not any(LAF[v] for v in VOK)

# ------------------------------------------------------------ 3. Ek C: nakarat3 'tam' öbekleri, işaretli aralıklar
NKJ = json.load(open('nakarat_katmani.json', encoding='utf-8'))['nakarat3']
assert len(NKJ['ayet']) == 165 and len(NKJ['obek']) == 47
ISK = json.load(open('lemma_iskelet.json', encoding='utf-8'))   # nakarat3'ün kurulduğu iskelet (onarim/27_nakarat3.py); kelime başına bir öğe
assert all(len(ISK['%d:%d' % k]) == len(z.W[k]) for k in z.W)
def kel(s, a): return list(enumerate(ISK['%d:%d' % (s, a)], start=1))      # (kelime no, iskelet öğesi)
KAPSAM = collections.defaultdict(set)                   # (s, a, w) -> içinde bulunduğu öbek kimlikleri (kelime düzeyi; md. 43d, 43k-1)
ic_gecis = 0
for ob, v in NKJ['obek'].items():
    s = int(ob.split('|')[0]); kal = ob.split('|', 1)[1].split(' ')       # öbek kimliği = 'sûre|kalıp' (nakarat_katmani.py)
    tam = [a for a, t in v['gecisler'] if t == 'tam']; assert tam
    for a in tam: assert [x for w, x in kel(s, a)] == kal, (ob, a)
    for a, t in v['gecisler']:
        kk = kel(s, a); L = len(kal)
        bas = [i for i in range(len(kk) - L + 1) if [x for w, x in kk[i:i + L]] == kal]
        assert bas, 'kalıp ayette bulunamadı: %s %d:%d' % (ob, s, a)
        if t != 'tam': ic_gecis += 1
        for i in bas:
            for w, x in kk[i:i + L]: KAPSAM[(s, a, w)].add(ob)
NAK_IX = np.zeros(N, bool); isaretli = 0; isaretli_kelime = 0; aralik_say = 0; ic_katkili = 0
for j in range(len(ALLAH) - 1):
    a, b = ALLAH[j], ALLAH[j + 1]
    if SURE[a] != SURE[b]: continue
    aralik_say += 1
    ortak = KAPSAM.get(WID_[a], set()) & KAPSAM.get(WID_[b], set())
    if ortak:
        isaretli += 1; isaretli_kelime += b - a - 1; NAK_IX[a + 1:b] = True      # 43j: sınırlar hariç
        if not (NKT.get(ak[a]['key'], set()) & NKT.get(ak[b]['key'], set()) & ortak): ic_katkili += 1
assert (isaretli, isaretli_kelime, len(MUHUR_TOK)) == (13, 410, 987), 'dondurulmuş yapısal sayımlar değişmiş'   # denetim 19/3
ayni_gecis = sum(1 for j in range(len(ALLAH) - 1) if SURE[ALLAH[j]] == SURE[ALLAH[j + 1]] and ak[ALLAH[j]]['key'] == ak[ALLAH[j + 1]]['key']
                 and NAK_IX[ALLAH[j] + 1:ALLAH[j + 1]].any())
EKC_META = dict(ayni_ayet_aralik=ayni_gecis, ic_gecis=ic_gecis, ic_katkili_aralik=ic_katkili, sure_ici_aralik=aralik_say, isaretli_aralik=isaretli, isaretli_kelime=isaretli_kelime,
                kelime_payi=round(isaretli_kelime / N, 6))

# ------------------------------------------------------------ 4. örnekleyici ve test
def medyan(v):
    k = v.shape[-1] // 2; return np.partition(v, k, axis=-1)[..., k]
def ornek(havuz, n, m, rng):
    """m satır, her satır havuzdan yerine koymasız n eleman (değerler)."""
    H = len(havuz); assert n <= H
    if n * 4 >= H or n * (n - 1) > H:                   # denetim 18/1: reddetmeli yol yalnız satır kabul olasılığı ≳ e^-0,5 iken
        sec = np.argpartition(rng.random((m, H)), n - 1, axis=1)[:, :n] if n < H else np.tile(np.arange(H), (m, 1))
        return havuz[sec]
    sec = rng.integers(0, H, size=(m, n))
    while True:
        s = np.sort(sec, axis=1); bad = np.where((s[:, 1:] == s[:, :-1]).any(axis=1))[0]
        if not len(bad): break
        sec[bad] = rng.integers(0, H, size=(len(bad), n))
    return havuz[sec]
def test(kav, havuz_mask, mesafe, P, rng):
    """kav: kavram token indeksleri (geçerli); havuz_mask: havuz kelimeleri; mesafe: indeks -> mesafe dizisi."""
    goz = int(medyan(mesafe[kav][None, :])[0])
    hd = DIL[kav]; prof = [(k, int((hd == k).sum())) for k in range(D)]
    havuzlar = {k: mesafe[np.where(havuz_mask & (DIL == k))[0]] for k, n in prof if n}
    nul = np.empty(P, dtype=np.int64); bas = 0
    while bas < P:
        m = min(PARCA, P - bas)
        nul[bas:bas + m] = medyan(np.concatenate([ornek(havuzlar[k], n, m, rng) for k, n in prof if n], axis=1)); bas += m
    alt = (int((nul <= goz).sum()) + 1) / (P + 1); ust = (int((nul >= goz).sum()) + 1) / (P + 1)
    nm = float(np.median(nul))
    return dict(n=int(len(kav)), gozlenen_medyan=goz, null_medyan=nm,
                null_aralik95=[float(np.percentile(nul, 2.5)), float(np.percentile(nul, 97.5))],
                yon='yakin' if goz < nm else ('uzak' if goz > nm else 'esit'),
                p_alt=alt, p_ust=ust, p_iki_yonlu=min(1.0, 2 * min(alt, ust)))
KOLLAR = {'ana': np.zeros(N, bool), 'muhur': None, 'nakarat': NAK_IX}
def ek_a(kav_tum, k, P, dislanan_muhur):
    KOLLAR['muhur'] = dislanan_muhur
    out = {}
    for y in (0, 1):
        M = YON[y]; gecerli = TABAN & (M >= 0)
        kav = np.array([t for t in kav_tum if gecerli[t]], dtype=np.int64)
        r = dict(yon_tanimsiz_dislanan=int(len(kav_tum) - len(kav)))
        for kol, cik in KOLLAR.items():
            kk = kav[~cik[kav]] if len(kav) else kav
            r[kol] = (test(kk, gecerli & ~cik, M, P, np.random.default_rng([TOHUM, 1, 0, k, y])) if len(kk)
                      else dict(n=0, not_='token kalmadı')); r[kol]['dislanan'] = int(len(kav) - len(kk))
        out['geri' if y == 0 else 'ileri'] = r
    return out

# ------------------------------------------------------------ 5. kavramlar
adlar = [x['kavram'] for x in json.load(open(GRADYAN, encoding='utf-8'))['gradyan_cetveli']]
assert len(adlar) == 35 and len(set(adlar)) == 35
def hedef(ad):
    ar = bool(ARAP.search(ad))
    return [t for t in d._hedef_indeksler(kok=ad if ar else None, kavram_ad=None if ar else ad)]

if KIP == '--yapay':
    # Yapay doğrulama: gerçek kavram tokenlerinin mesafesi HESAPLANMAZ. (1) null-doğru yapay kavramlar: havuzdan, rastgele dilim
    # profiliyle çekilen tokenler → p düzgün dağılmalı; (2) ekili kavramlar: geri mesafesi 1-3 olan kelimelerden → 'geri' çok
    # yakın, anlamlı; ileri yönde aynı tokenler serbest; (3) mühür / nakarat kollarının yapısal sayımları.
    rng0 = np.random.default_rng(99)
    print('yapı: akış %d · lafız %d · mühürlü ayet %d · mühür tokeni %d · Ek C %s' % (N, len(ALLAH), len(muhurlu), len(MUHUR_TOK), EKC_META))
    print('yön tanımsız (taban kelimeler): geri %d · ileri %d / %d' % ((TABAN & (GERI < 0)).sum(), (TABAN & (ILERI < 0)).sum(), TABAN.sum()))
    havuz = np.where(TABAN & (GERI >= 0) & (ILERI >= 0))[0]
    PY = 2000; ps = []
    for r in range(30):
        kav = rng0.choice(havuz, int(rng0.integers(30, 400)), replace=False)
        ps.append(test(kav, TABAN & (GERI >= 0), GERI, PY, np.random.default_rng([1, r]))['p_iki_yonlu'])
    ps = np.array(ps); print('null-doğru 30 yapay kavram (P=%d): p<0,05 %d/30 · medyan p %.3f' % (PY, (ps < 0.05).sum(), np.median(ps)))
    for y, kol, cik in ((1, 'ana', np.zeros(N, bool)), (0, 'muhur', MUHUR_IX), (1, 'nakarat', NAK_IX)):
        M = YON[y]; g = TABAN & (M >= 0) & ~cik; hv = np.where(g)[0]; ps2 = []
        for r in range(20):
            kav = rng0.choice(hv, int(rng0.integers(30, 400)), replace=False)
            ps2.append(test(kav, g, M, PY, np.random.default_rng([3, y, r]))['p_iki_yonlu'])
        print('null-doğru 20 yapay kavram, yön %d kol %s: p<0,05 %d/20' % (y, kol, (np.array(ps2) < 0.05).sum()))
    uzak = np.where(TABAN & (ILERI >= 60))[0]
    r = test(rng0.choice(uzak, 100, replace=False), TABAN & (ILERI >= 0), ILERI, PY, np.random.default_rng([4]))
    print('ekili uzak (ileri ≥ 60) n=100: medyan %d null %.1f p2 %.5f %s' % (r['gozlenen_medyan'], r['null_medyan'], r['p_iki_yonlu'], r['yon']))
    t0 = time.time(); H0 = np.where(TABAN & (GERI >= 0) & (DIL == 0))[0]
    r = test(rng0.choice(H0, 400, replace=False), TABAN & (GERI >= 0), GERI, 20000, np.random.default_rng(6))
    print('dar dilim sınaması (dilim 0, havuz %d, n=400, P=20.000): %.1f sn' % (len(H0), time.time() - t0))
    yakin = np.where(TABAN & (GERI >= 1) & (GERI <= 3))[0]
    for n in (20, 60, 200):
        kav = rng0.choice(yakin, n, replace=False)
        r = test(kav, TABAN & (GERI >= 0), GERI, PY, np.random.default_rng([2, n]))
        print('ekili n=%d: geri medyan %d null %.1f p2 %.5f %s' % (n, r['gozlenen_medyan'], r['null_medyan'], r['p_iki_yonlu'], r['yon']))
    t0 = time.time(); kav = rng0.choice(havuz, 975, replace=False)
    test(kav, TABAN & (GERI >= 0), GERI, 20000, np.random.default_rng(5)); dt = time.time() - t0
    print('süre: n=975, P=20.000 → %.1f sn  (tahmini tam koşu: 35 × 2 yön × 3 kol × 100.000 perm ≈ %.0f dk, üst sınır)' % (dt, dt * 5 * 210 / 60))
    sys.exit(0)

# ------------------------------------------------------------ 6. TEK gerçek koşu
t0 = time.time()
KAV = {ad: hedef(ad) for ad in adlar}
for ad, ix in KAV.items(): assert ix, 'çözülemeyen ad %r' % ad
KAV_TOK = set(t for ix in KAV.values() for t in ix)
DIS_MUHUR = MUHUR_IX.copy()                              # md. 43k-2: BÜTÜN mühür tokenleri hem kavramdan hem havuzdan çıkar
MES = d._konum_hazirla() or d._MESAFE
MES_ARR = np.full(N, -1); MES_ARR[list(MES)] = [MES[t] for t in MES]
KAPI_HAVUZ = MES_ARR >= 0                                 # kapının havuzu (lafız dahil)
KAPI_DOSYA = 'ciktilar/aday435_kapi.json'; assert sha(KAPI_DOSYA).startswith('683663fe')
KAPI = {x['ad']: x for x in json.load(open(KAPI_DOSYA, encoding='utf-8'))['sonuc']}; assert set(KAPI) == set(adlar)
sonuc = []
for k, ad in enumerate(adlar):
    ix = KAV[ad]
    lafiz_kavram = int(sum(LAF[t] for t in ix)); koksuz = int(sum(not KOK[t] for t in ix))
    kav_tum = [t for t in ix if TABAN[t]]
    r = dict(ad=ad, gecis=len(ix), lafiz_token_dislanan=lafiz_kavram, koksuz_dislanan=koksuz,
             muhur_tokeni=int(DIS_MUHUR[kav_tum].sum()) if kav_tum else 0, nakarat_icinde=int(NAK_IX[kav_tum].sum()) if kav_tum else 0)
    r['ekA'] = ek_a(kav_tum, k, P_A, DIS_MUHUR)
    for y in ('geri', 'ileri'):
        a = r['ekA'][y]['ana']; a['anlamli'] = bool(a.get('p_iki_yonlu', 1) <= ESIK_A)
        for kol in ('muhur', 'nakarat'):                       # md. 43k-5: aynı anlamlılık kararı; ana kolda token yoksa tanımsız
            b = r['ekA'][y][kol]
            b['korunuyor'] = None if not a.get('n') or not b.get('n') else bool(b['p_iki_yonlu'] <= ESIK_A) == a['anlamli']
        M = YON[0 if y == 'geri' else 1]
        gec = [t for t in kav_tum if M[t] >= 0]                 # md. 43k-7: ölçülen aralığın üzerinden vokatif Allâhümme geçen token
        r['ekA'][y]['vokatif_komsulugu'] = sum(1 for t in gec for v in VOK if (t - M[t] < v < t if y == 'geri' else t < v < t + M[t]))
    kb = np.array([t for t in ix if KAPI_HAVUZ[t]], dtype=np.int64); kbn = kb[~NAK_IX[kb]]
    c = (test(kbn, KAPI_HAVUZ & ~NAK_IX, MES_ARR, P_C, np.random.default_rng([TOHUM, 3, 0, k, 2])) if len(kbn)
         else dict(n=0, not_='token kalmadı'))                                 # denetim 19/2
    r['ekC_birincil_nakarat_haric'] = c; c['dislanan'] = int(len(kb) - len(kbn)); kp = KAPI[ad]
    c['anlamli'] = bool(c['p_iki_yonlu'] <= ESIK_C) if len(kbn) else None
    c['kapi_anlamli'] = kp['anlamli']; c['kapi_korunuyor'] = None if c['anlamli'] is None else c['anlamli'] == kp['anlamli']
    c['bant'] = (None if not c['anlamli'] else 'merkez' if c['gozlenen_medyan'] <= 5 else 'orta' if c['gozlenen_medyan'] <= 20 else 'ceper')
    c['kapi_bant'] = kp['bant']
    sonuc.append(r)
    g, i_ = r['ekA']['geri']['ana'], r['ekA']['ileri']['ana']
    print('%-12s geri n=%4d med %4s null %6.1f p2=%.5f %s | ileri n=%4d med %4s null %6.1f p2=%.5f %s | %.0f sn' % (
        ad, g.get('n', 0), g.get('gozlenen_medyan'), g.get('null_medyan', -1), g.get('p_iki_yonlu', 1), '*' if g['anlamli'] else '-',
        i_.get('n', 0), i_.get('gozlenen_medyan'), i_.get('null_medyan', -1), i_.get('p_iki_yonlu', 1), '*' if i_['anlamli'] else '-', time.time() - t0))
json.dump(dict(tanim='ONKAYIT_435_ek.md §2, §4, §8.3; KARARLAR md. 43', betik_sha=BETIK_SHA, bulasma_notu=BULASMA,
               girdi_sha=GIRDI_SHA,
               perm_ekA=P_A, perm_ekC=P_C, tohum=TOHUM, D=D, aile=AILE, esik_ekA=ESIK_A, esik_ekC_birincil=ESIK_C,
               muhurlu_ayet=len(muhurlu), muhur_tokeni=len(MUHUR_TOK), kavram_muhur_tokeni=int(sum(MUHUR_IX[t] for t in KAV_TOK)), ekC=EKC_META,
               sure_sn=round(time.time() - t0, 1), sonuc=sonuc),
          open('ek435_AC.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('yazıldı: ek435_AC.json')
