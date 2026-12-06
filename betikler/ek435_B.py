# -*- coding: utf-8 -*-
"""ek435_B.py — aday 435 Ek B: taşıyıcı duyarlılık katmanları K1-K3 (Ek A ölçüsüyle). Tanım: notlar/ONKAYIT_435_ek.md §3, §8.5;
karar defteri md. 43 (a-l), 45-48. Ek A (K0) ve Ek C `ek435_AC.py` ile koşuldu (§8.4).

- Çapalar: K1 = lafız + rabb lemması (975) + tanrısal birinci şahıs (tablolar/p1_isaret.json → tanrisal_1p_capa); K2 = K1 + PASS fiil
  kelimeleri (aday 1037'nin 6 'mâte' tokeni ve md. 48f'nin 4 sahte PASS'ı hariç: 1.141); K3 = K2 + e_el = ilâhî esmâ tokenleri.
- Ölçüm dışı 17 ayet (p1_isaret.json → ayet_disi): kelimeleri kavram tokenlerinden ve havuzdan çıkar; birinci şahısları çapa olmaz,
  öteki çapaları kalır (45c, 48d).
- Her katmanda: sûre içi geri / ileri mesafe = en yakın önceki / sonraki ÇAPAYA kelime farkı; çapa kelimeleri kavram tokenlerinden
  ve havuzdan çıkar (45d); havuz = köklü, çapa olmayan, ölçüm dışı olmayan, o yönde mesafesi tanımlı kelimeler (43b, 43i).
- Kollar (48b): ana; mühür hariç (987 mühür tokeni); nakarat hariç — aralıklar katmanın kendi çapalarıyla (48c; 43d/43j/43k-1/43l).
- p iki yönlü, P = 100.000, tohum [20261204, 2, K, k, y], Bonferroni 0,05 / 280; 'korunuyor' = kolda anlamlılık kararı katmanın
  ana koluyla aynı; vokatif: ölçülen aralığın üzerinden geçen token sayısı (48e).
Kullanım (cwd = calisma): python3 ek435_B.py --yapay | --kos   → ek435_B.json
"""
import sys, json, re, hashlib, time, collections, bisect
import numpy as np
import dikey_oku as d
import esma_suzgec as z, esma_el

KIP = sys.argv[1] if len(sys.argv) > 1 else ''
assert KIP in ('--yapay', '--kos'), 'kullanım: --yapay | --kos'
TOHUM, D, ALFA = 20261204, 20, 0.05
P_B = 100_000
AILE = 280; ESIK = ALFA / AILE
PARCA = 5_000                                           # permütasyon parça boyu (bellek)
ARAP = re.compile('[؀-ۿ]')
BETIK_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
GRADYAN = 'bulgu_allah_gradyan.json' if __import__('os').path.exists('bulgu_allah_gradyan.json') else 'bulgular/bulgu_allah_gradyan.json'
assert sha(GRADYAN).startswith('ecfbd90c'), 'gradyan dosyası değişmiş'
for _f, _o in (('kuran_akis.py', 'afcc699d'), ('lemma_iskelet.json', '4b45b8d5'), ('kok_anlam_tablosu.json', '235af834'), ('esma_listesi.json', '19fb1b12'),
               ('lafiz_vokatif.json', '3c8a58a6'), ('p1_isaret.json', '27fc9641')):                     # denetim 18/4: sessiz boş tablo olmasın
    assert sha(_f).startswith(_o), 'girdi değişmiş: ' + _f
GIRDI_SHA = {f: sha(f) for f in (GRADYAN, 'nakarat_katmani.json', 'morph.txt', 'esma_el.py', 'esma_suzgec.py', 'dikey_oku.py',
                                 'kuran_akis.py', 'kok_anlam_tablosu.json', 'esma_listesi.json', 'lafiz_vokatif.json', 'lemma_iskelet.json', 'p1_isaret.json')}               # denetim 19/3: koşu başında
BULASMA = ('Ekler kapı (2026-12-04) ve H1-H4 (2026-12-05) sonuçları bilinirken tanımlandı ve koşuldu (ONKAYIT_435_ek §8.2 bulaşma notu); '
           'ikincildir, kapıyı ve bantları değiştiremez (§1).')


# ------------------------------------------------------------ 1. akış, sabit maskeler
ak, ALLAH = d._akis(); N = len(ak)
assert N == 77429 and len(ALLAH) == 2699
SURE = np.array([x['key'][0] for x in ak]); KOK = np.array([bool(x['kok']) for x in ak]); LAF = np.array([bool(x['is_allah']) for x in ak])
assert all(ak[i]['i'] == i for i in range(N)) and LAF.sum() == 2699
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
assert len(MUHUR_TOK) == 987                                  # denetim 23/4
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

# ------------------------------------------------------------ 3. çapa katmanları
SEG = collections.defaultdict(list)
for _l in open('morph.txt', encoding='utf-8'):
    _p = _l.rstrip('\n').split('\t'); _s, _a, _w, _g = map(int, _p[0].split(':')); SEG[(_s, _a, _w)].append(_p[3].split('|'))
RAB = np.array([any('LEM:' + z.RAB == x for F in SEG[w] for x in F) for w in WID]); assert RAB.sum() == 975, RAB.sum()
P1 = json.load(open('p1_isaret.json', encoding='utf-8'))
DIS_AYET = {tuple(map(int, a.split(':'))) for a in P1['ayet_disi']}; assert len(DIS_AYET) == 17
T1P = np.zeros(N, bool)
for x in P1['tanrisal_1p_capa']:
    a, w = x.split('|'); s_, a_ = map(int, a.split(':')); T1P[WIX[(s_, a_, int(w))]] = True
assert T1P.sum() == 2149 and not any(T1P[i] for i in range(N) if WID[i][:2] in DIS_AYET)
MATE = {(23, 35), (23, 82), (37, 16), (37, 53), (50, 3), (56, 47)}                 # aday 1037 (§3)
PAS_HAM = np.array([any('PASS' in F for F in SEG[w]) for w in WID]); assert PAS_HAM.sum() == 1151, PAS_HAM.sum()
mate_ix = [i for i in range(N) if PAS_HAM[i] and WID[i][:2] in MATE and any('LEM:ماتَ' in x for F in SEG[WID[i]] for x in F)]
assert len(mate_ix) == 6, [WID[i] for i in mate_ix]
SAHTE_PAS = [(3, 159, 5), (17, 35, 4), (26, 21, 4), (39, 73, 18)]                   # md. 48f (denetim 23/3): etken fiil, PASS etiketli
assert all(PAS_HAM[WIX[w]] for w in SAHTE_PAS)
PAS = PAS_HAM.copy(); PAS[mate_ix] = False; PAS[[WIX[w] for w in SAHTE_PAS]] = False; assert PAS.sum() == 1141
ESM = np.array([esma_el.KARAR.get('%d:%d:%d' % w) == 'ilahi' for w in WID]); assert ESM.sum() == 1063, ESM.sum()
CAPA = {1: LAF | RAB | T1P}; CAPA[2] = CAPA[1] | PAS; CAPA[3] = CAPA[2] | ESM
DIS = np.array([w[:2] in DIS_AYET for w in WID])
def yonlu(C):
    G = np.full(N, -1); I_ = np.full(N, -1); p = None; ps = None
    for i in range(N):
        if SURE[i] != ps: p, ps = None, SURE[i]
        if p is not None: G[i] = i - p
        if C[i]: p = i
    n_ = None; ns = None
    for i in range(N - 1, -1, -1):
        if SURE[i] != ns: n_, ns = None, SURE[i]
        if n_ is not None: I_[i] = n_ - i
        if C[i]: n_ = i
    return G, I_

# ------------------------------------------------------------ 3b. nakarat öbek kapsamı (ek435_AC ile aynı kural)
NKJ = json.load(open('nakarat_katmani.json', encoding='utf-8'))['nakarat3']
assert len(NKJ['ayet']) == 165 and len(NKJ['obek']) == 47
ISK = json.load(open('lemma_iskelet.json', encoding='utf-8'))
assert all(len(ISK['%d:%d' % k]) == len(z.W[k]) for k in z.W)
def kel(s, a): return list(enumerate(ISK['%d:%d' % (s, a)], start=1))
KAPSAM = collections.defaultdict(set)
for ob, v in NKJ['obek'].items():
    s = int(ob.split('|')[0]); kal = ob.split('|', 1)[1].split(' ')
    for a, t in v['gecisler']:
        kk = kel(s, a); L = len(kal)
        bas = [i for i in range(len(kk) - L + 1) if [x for w, x in kk[i:i + L]] == kal]
        assert bas, (ob, s, a)
        for i in bas:
            for w, x in kk[i:i + L]: KAPSAM[(s, a, w)].add(ob)
def nakarat(C):
    ix = np.where(C)[0]; M = np.zeros(N, bool); say = kel_ = ar = 0
    for a, b in zip(ix[:-1], ix[1:]):
        if SURE[a] != SURE[b]: continue
        ar += 1
        if KAPSAM.get(WID[a], set()) & KAPSAM.get(WID[b], set()):
            say += 1; kel_ += int(b - a - 1); M[a + 1:b] = True
    return M, dict(sure_ici_aralik=ar, isaretli_aralik=say, isaretli_kelime=kel_, kelime_payi=round(kel_ / N, 6))
# kontrol: K0 çapasıyla Ek C'nin dondurulmuş sayıları
assert nakarat(LAF)[1]['isaretli_aralik'] == 13 and nakarat(LAF)[1]['isaretli_kelime'] == 410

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

adlar = [x['kavram'] for x in json.load(open(GRADYAN, encoding='utf-8'))['gradyan_cetveli']]
assert len(adlar) == 35 and len(set(adlar)) == 35
def hedef(ad):
    ar = bool(ARAP.search(ad))
    return [t for t in d._hedef_indeksler(kok=ad if ar else None, kavram_ad=None if ar else ad)]


def katman(K, kavramlar, P, yapay=False):
    C = CAPA[K]; G, I_ = yonlu(C); YON = {0: G, 1: I_}; NAK, nmeta = nakarat(C)
    TAB = KOK & ~C & ~DIS                                               # 43i / 45d / 45c
    KOL = {'ana': np.zeros(N, bool), 'muhur': MUHUR_IX, 'nakarat': NAK}
    meta = dict(capa=int(C.sum()), olcum_disi_ayet=len(DIS_AYET), belirsiz_kelime=sum(1 for v in P1['nihai'].values() if v == 'B'),
                olcum_disi_kelime=int(DIS.sum()), taban=int(TAB.sum()), nakarat=nmeta,
                yon_tanimsiz=dict(geri=int((TAB & (G < 0)).sum()), ileri=int((TAB & (I_ < 0)).sum())))
    out = []
    for k, (ad, ix) in enumerate(kavramlar):
        ix = np.array(ix, dtype=np.int64)
        r = dict(ad=ad, gecis=len(ix), capa_dislanan=int(C[ix].sum()) if len(ix) else 0, olcum_disi_dislanan=int((DIS[ix] & ~C[ix]).sum()) if len(ix) else 0,
                 koksuz_dislanan=int((~KOK[ix] & ~C[ix] & ~DIS[ix]).sum()) if len(ix) else 0)          # denetim 23/5
        tum = ix[TAB[ix]] if len(ix) else ix
        for y in (0, 1):
            M = YON[y]; gec = TAB & (M >= 0); kav = tum[gec[tum]] if len(tum) else tum
            e = dict(yon_tanimsiz_dislanan=int(len(tum) - len(kav)))
            for kol, cik in KOL.items():
                kk = kav[~cik[kav]] if len(kav) else kav
                e[kol] = (test(kk, gec & ~cik, M, P, np.random.default_rng([TOHUM, 2, K, k, y])) if len(kk) else dict(n=0, not_='token kalmadı'))
                e[kol]['dislanan'] = int(len(kav) - len(kk))
            a = e['ana']; a['anlamli'] = bool(a['p_iki_yonlu'] <= ESIK) if a.get('n') else None
            for kol in ('muhur', 'nakarat'):
                b = e[kol]; b['korunuyor'] = None if not a.get('n') or not b.get('n') else bool(b['p_iki_yonlu'] <= ESIK) == a['anlamli']
                if kol == 'muhur' and MUHUR_IX[C].sum() == MUHUR_IX.sum(): b['korunuyor'] = 'ozdes'      # md. 48g: bütün mühür tokenleri çapa
            e['vokatif_komsulugu'] = int(sum(1 for t in kav for v in VOK if (t - M[t] < v < t if y == 0 else t < v < t + M[t])))
            r['geri' if y == 0 else 'ileri'] = e
        out.append(r)
    return meta, out

if KIP == '--yapay':
    print('çapa: lafız %d · Rab %d · T1P %d · PASS %d (ham %d, mâte −6, sahte −4) · esmâ ilâhî %d · ölçüm dışı kelime %d' % (
        LAF.sum(), RAB.sum(), T1P.sum(), PAS.sum(), PAS_HAM.sum(), ESM.sum(), DIS.sum()))
    rng0 = np.random.default_rng(77)
    for K in (1, 2, 3):
        C = CAPA[K]; G, I_ = yonlu(C); TAB = KOK & ~C & ~DIS; NAK, nm = nakarat(C)
        print('K%d: çapa %d · taban %d · tanımsız geri %d ileri %d · nakarat %s' % (K, C.sum(), TAB.sum(), (TAB & (G < 0)).sum(), (TAB & (I_ < 0)).sum(), nm))
        hv = np.where(TAB & (G >= 0) & (I_ >= 0))[0]
        yapay = [('yapay%d' % j, rng0.choice(hv, int(rng0.integers(30, 400)), replace=False).tolist()) for j in range(12)]
        yakin = np.where(TAB & (G >= 1) & (G <= 2))[0]; yapay.append(('ekili_yakin', rng0.choice(yakin, 80, replace=False).tolist()))
        yapay.append(('capa_icerir', np.where(C)[0][:50].tolist() + hv[:50].tolist()))
        meta, out = katman(K, yapay, 2000)
        ps = [r[y]['ana']['p_iki_yonlu'] for r in out[:12] for y in ('geri', 'ileri')]
        print('   null-doğru 12×2: p<0,05 %d/24 · ekili geri p %.4f %s · çapa içeren kavram: çapa_dislanan %d' % (
            sum(p < 0.05 for p in ps), out[12]['geri']['ana']['p_iki_yonlu'], out[12]['geri']['ana']['yon'], out[13]['capa_dislanan']))
    t0 = time.time(); katman(3, [('sure', rng0.choice(hv, 900, replace=False).tolist())], 20000)
    print('süre: K3, n≈900, 2 yön × 3 kol × P=20.000 → %.1f sn (katman hazırlığı dahil; Ek A koşusu 70 test × 3 kol = 308 sn idi)' % (time.time() - t0))
    sys.exit(0)

t0 = time.time()
KAV = [(ad, hedef(ad)) for ad in adlar]
for ad, ix in KAV: assert ix, ad
sonuc = {}
for K in (1, 2, 3):
    meta, out = katman(K, KAV, P_B); sonuc['K%d' % K] = dict(meta=meta, kavramlar=out)
    for r in out:
        g, i_ = r['geri']['ana'], r['ileri']['ana']
        print('K%d %-12s geri n=%4d med %4s null %6.1f p2=%.5f %s | ileri n=%4d med %4s null %6.1f p2=%.5f %s | %.0f sn' % (
            K, r['ad'], g.get('n', 0), g.get('gozlenen_medyan'), g.get('null_medyan', -1), g.get('p_iki_yonlu', 1), '*' if g.get('anlamli') else '-',
            i_.get('n', 0), i_.get('gozlenen_medyan'), i_.get('null_medyan', -1), i_.get('p_iki_yonlu', 1), '*' if i_.get('anlamli') else '-', time.time() - t0))
NOTLAR = ['K3 mühür kolu: mühür tokenleri (987) ⊂ ilâhî esmâ ⊂ K3 çapası; K3 mühür kolu ana kolla özdeştir (denetim 23/2).',
          'Sen / O zamir göndergesi araç olmadığı için hiçbir katmana girmez (§3).',
          '45d gereği kavramın çapa biçimli tokenleri (T1P, esmâ, PASS) katmana göre çıkar; K0→K3 farkı çapa genişlemesi ile kavram bileşimi değişimini birlikte taşır (denetim 23/8).',
          'Ana kolda n = 0 → anlamli None (ek435_AC: False).']
json.dump(dict(tanim='ONKAYIT_435_ek.md §3, §8.5; KARARLAR md. 43, 45-48', betik_sha=BETIK_SHA, bulasma_notu=BULASMA, notlar=NOTLAR, girdi_sha=GIRDI_SHA,
               perm=P_B, tohum=TOHUM, D=D, aile=AILE, esik=ESIK, muhur_tokeni=len(MUHUR_TOK),
               capa_bilesen=dict(lafiz=int(LAF.sum()), rab=int(RAB.sum()), t1p=int(T1P.sum()), pass_=int(PAS.sum()), esma_ilahi=int(ESM.sum())),
               sure_sn=round(time.time() - t0, 1), sonuc=sonuc),
          open('ek435_B.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('yazıldı: ek435_B.json')
