# -*- coding: utf-8 -*-
"""havuz_betimleme.py — K-3 / H1-k2 eşleşik rastgele lemma havuzu seçenekleri için YALNIZ BETİMLEYİCİ sayım.
Matematikçi kartı (tur 3; KARARLAR md. 67g). Ölçüm DEĞİL.

Hesaplar: her seçenek için havuz büyüklüğü + eşleşme kovaryatlarının (sınıf, kelime sıklığı n, ayet-varlık v,
kök DP) dağılımı ve eşleşme kalitesi (log v ve log n farkları).
HESAPLAMAZ: K-3 test ölçüleri (sûre yayılımı / H1 istatistiği, birlikte-geçiş merkezliliği, aralık kümelenmesi)
hiçbir merkez ya da havuz lemması için. Merkezler için lemma düzeyi DP hesaplanmaz (kök DP dosyadan okunur,
kriptoloğun tanımı); kok_profil 'cv' alanı okunmaz.

Girdi: veri/morph.txt (ham; morph_duzeltme UYGULANMAZ — çatal), tablolar/kok_profil.json (dagilim.DP),
tablolar/esma_listesi.json, tablolar/aktor_tablosu.json. Lemma anahtarları çapa konumundan / dosyalardan NFC.
Birim: kelime (s:a:w) — bir kelimede lemmanın birden çok bölütü tek sayılır; ayet evreni 6236 (tekilleştirme yok — çatal).
Çalıştırma: depo kökünden  PYTHONHASHSEED=0 python3 betikler/kesif/matematikci/havuz_betimleme.py
"""
import json, math, re, unicodedata, collections, statistics as st
from pathlib import Path
import numpy as np

DEPO = Path(__file__).resolve().parents[3]
nfc = lambda s: unicodedata.normalize('NFC', s)
HAR = re.compile(r'[ؐ-ًؚ-ٰٟۖ-ۭ]')
isk = lambda s: HAR.sub('', nfc(s)).replace('ى', 'ي')
ISLEV = {'PRON', 'DEM', 'REL', 'T', 'LOC', 'COND', 'INTG', 'NV', 'ADDR'}   # h1_kontrol DISLA_ETIKET ile aynı küme
rng = np.random.default_rng([20261206, 67, 7])                          # yalnız seyreltme örneği için (sayım, ölçü değil)

# ---------------- morph
W = collections.defaultdict(dict)
for l in open(DEPO / 'veri/morph.txt', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) < 4 or p[0].count(':') != 3: continue
    s, a, w, _ = map(int, p[0].split(':'))
    W[(s, a)].setdefault(w, []).append((p[2], p[3].split('|')))
lem = lambda f: next((nfc(x[4:]) for x in f if x.startswith('LEM:')), None)
kok = lambda f: next((nfc(x[5:]) for x in f if x.startswith('ROOT:')), None)
capa = lambda s, a, w: next(lem(f) for t, f in W[(s, a)][w] if t == 'N' and lem(f))
ALLAH, RAB = capa(1, 1, 2), capa(1, 2, 3)
ALLAHUMME = capa(3, 26, 2)
assert ALLAHUMME != ALLAH

def sinif(t, f):
    if 'PN' in f: return 'PN'
    if t == 'P' or set(f) & ISLEV: return 'islev'
    if t == 'V': return 'fiil'
    return 'isim'

kel = collections.defaultdict(set)      # lemma -> {(s,a,w)}
ayt = collections.defaultdict(set)      # lemma -> {(s,a)}
sinif_say = collections.defaultdict(collections.Counter)
lem_kok = collections.defaultdict(collections.Counter)
sure_kel = collections.Counter()
for (s, a), ay in W.items():
    for w, segs in ay.items():
        sure_kel[s] += 1
        for t, f in segs:
            L = lem(f)
            if not L: continue
            kel[L].add((s, a, w)); ayt[L].add((s, a))
            sinif_say[L][sinif(t, f)] += 1
            k = kok(f)
            if k: lem_kok[L][k] += 1
AYET = len(W); assert AYET == 6236
n = {L: len(v) for L, v in kel.items()}
v = {L: len(x) for L, x in ayt.items()}
cls = {L: c.most_common(1)[0][0] for L, c in sinif_say.items()}
lkok = {L: c.most_common(1)[0][0] for L, c in lem_kok.items()}

# esmâ SET (esma_suzgec.py mantığı, aynen)
EL = [nfc(x) for x in json.load(open(DEPO / 'tablolar/esma_listesi.json', encoding='utf-8'))['lemmalar']]
NLEM = {L for (s, a), ay in W.items() for segs in ay.values() for t, f in segs if t == 'N' and lem(f) for L in [lem(f)]}
SET = set(x for x in EL if x in NLEM)
for x in EL:
    if x not in NLEM:
        ad = [L for L in NLEM if isk(L) == isk(x)]; assert len(ad) == 1; SET.add(ad[0])
assert len(SET) == 72
AKTOR = {nfc(k) for k in json.load(open(DEPO / 'tablolar/aktor_tablosu.json', encoding='utf-8'))}
AKTOR_MORPH = {a for a in AKTOR if a in n}
KP = json.load(open(DEPO / 'tablolar/kok_profil.json', encoding='utf-8'))
kdp = lambda k: (KP.get(k) or {}).get('dagilim', {}) and KP[k]['dagilim'].get('DP')

# hitap kalıbı (sunum/okuyucu/uret.py hitap_kelimeleri mantığı; VOC + أَيّ sonrası + يَٰبَنِىٓ ءَادَمَ)
ayy, buny, adem = nfc('أَيّ'), nfc('بُنَىّ'), nfc('آدَم')
hk, ha = set(), set()
for (s, a), ay in W.items():
    ks = sorted(ay)
    for i, w in enumerate(ks):
        segs = ay[w]
        if not any('VOC' in f for t, f in segs): continue
        hk.add((s, a, w)); ha.add((s, a))
        lems = {lem(f) for t, f in segs}
        if i + 1 < len(ks):
            sl = {lem(f) for t, f in ay[ks[i + 1]] if t == 'N' and lem(f)}
            if ayy in lems or (buny in lems and adem in sl):
                hk.add((s, a, ks[i + 1]))

MERKEZ = {'lafiz': dict(n=n[ALLAH], v=v[ALLAH], sinif=cls[ALLAH], kok=lkok.get(ALLAH)),
          'rab': dict(n=n[RAB], v=v[RAB], sinif=cls[RAB], kok=lkok.get(RAB)),
          'hitap': dict(n=len(hk), v=len(ha), sinif='kalip', kok=None)}
DISLA_HEP = {ALLAH, ALLAHUMME, RAB} | SET            # her havuzdan
TUM = [L for L in n if L not in DISLA_HEP]

def ozet(xs):
    xs = sorted(xs)
    if not xs: return None
    q = lambda p: xs[min(len(xs) - 1, int(p * (len(xs) - 1) + 0.5))]
    return dict(K=len(xs), min=xs[0], q25=q(.25), med=q(.5), q75=q(.75), max=xs[-1])

def kalite(havuz, m):
    """eşleşme kalitesi: log v ve log n farkı (havuz − merkez); |SMD| havuz-içi sd ile değil, doğal log ölçekte verilir."""
    if not havuz: return None
    dv = [math.log(v[L] / m['v']) for L in havuz]; dn = [math.log(n[L] / m['n']) for L in havuz]
    return dict(K=len(havuz), ort_log_v_orani=round(st.mean(dv), 3), ort_log_n_orani=round(st.mean(dn), 3),
                med_v_orani=round(math.exp(st.median(dv)), 3), en_kotu_v_orani=round(math.exp(max(dv, key=abs)), 3),
                sinif=dict(collections.Counter(cls[L] for L in havuz)))

out = {'_meta': dict(etiket='BETİMLEYİCİ — K-3 test ölçüleri hesaplanmadı; çatal: morph ham, ayet 6236, birim kelime',
                     tohum='default_rng([20261206, 67, 7]) yalnız seyreltme örneği', ayet=AYET,
                     lemma_toplam=len(n), esma_set=len(SET), aktor_tablo=len(AKTOR), aktor_morphta=len(AKTOR_MORPH)),
       'merkez_kovaryat': {k: {x: m[x] for x in ('n', 'v', 'sinif')} for k, m in MERKEZ.items()}}

# evren betimlemesi
evr = collections.defaultdict(list)
for L in TUM: evr[cls[L]].append(v[L])
out['evren_v_sinif'] = {c: dict(toplam=len(xs), v_ge20=sum(x >= 20 for x in xs), v_ge50=sum(x >= 50 for x in xs),
                                 v_ge200=sum(x >= 200 for x in xs), v_ge400=sum(x >= 400 for x in xs)) for c, xs in evr.items()}
isimler = sorted((L for L in TUM if cls[L] == 'isim' and L not in AKTOR), key=lambda L: -v[L])
out['en_yaygin_10_icerik_isim_v'] = [v[L] for L in isimler[:10]]
out['en_yaygin_10_fiil_v'] = sorted((v[L] for L in TUM if cls[L] == 'fiil'), reverse=True)[:10]
out['pn_v_en_yuksek_5'] = sorted((v[L] for L in TUM if cls[L] == 'PN'), reverse=True)[:5]

# ---- Seçenek A: kriptolog (aynı ana tür + v ±%25 + kök DP ±0,05); K<20 → bantlar orantılı genişler
def secA(m, tol_v=.25, tol_dp=.05, sinif_kural=True):
    dpm = kdp(m['kok']) if m['kok'] else None
    h = []
    for L in TUM:
        if L in AKTOR and m is not None and False: pass
        if sinif_kural and m['sinif'] != 'kalip' and cls[L] != m['sinif']: continue
        if not (m['v'] * (1 - tol_v) <= v[L] <= m['v'] * (1 + tol_v)): continue
        if dpm is not None:
            d = kdp(lkok.get(L)) if lkok.get(L) else None
            if d is None or abs(d - dpm) > tol_dp: continue
        h.append(L)
    return h
A = {}
for k, m in MERKEZ.items():
    m2 = dict(m); 
    if k == 'lafiz': m2['sinif'] = 'PN'
    h0 = secA(m2)
    g = 1.0; h = h0
    while len(h) < 20 and g < 64:
        g *= 1.25; h = secA(m2, .25 * g, .05 * g)
    hI = secA(dict(m2, sinif='isim')) if k == 'lafiz' else None
    A[k] = dict(K_dar=len(h0), genisletme_carpani_K20=round(g, 2) if len(h) >= 20 else None,
                v_bandi_K20=[round(m['v'] * (1 - .25 * g)), round(m['v'] * (1 + .25 * g))] if len(h) >= 20 else None,
                kalite_K20=kalite(h, m), lafiz_isim_sinifi_ile_K_dar=len(hI) if hI is not None else None)
out['A_kriptolog'] = A

# ---- Seçenek B: okuyucu bandı (kelime sıklığı ¼×–4×, tür serbest)
B = {}
for k, m in MERKEZ.items():
    h = [L for L in TUM if m['n'] / 4 <= n[L] <= m['n'] * 4]
    B[k] = kalite(h, m)
out['B_okuyucu_bandi'] = B

# ---- Seçenek C: tabakalı en yakın k (tam tabaka + (log v, log n/v) uzaklığı), v ≥ 20, merkez / esmâ / aktör dışı
def tabaka(k):
    return {'lafiz': 'isim', 'rab': 'isim', 'hitap': None}[k]
def secC(m, strat, kk):
    aday = [L for L in TUM if v[L] >= 20 and L not in AKTOR and (strat is None or cls[L] == strat)
            and (strat is not None or cls[L] in ('isim', 'fiil'))]
    X = np.array([[math.log(v[L]), math.log(n[L] / v[L])] for L in aday])
    sd = X.std(0)
    z0 = np.array([math.log(m['v']), math.log(m['n'] / m['v'])])
    d = np.sqrt((((X - z0) / sd) ** 2).sum(1))
    o = np.argsort(d, kind='stable')[:kk]
    return [aday[i] for i in o], len(aday)
C = {}
for k, m in MERKEZ.items():
    C[k] = {}
    for kk in (19, 39, 99, 199):
        h, N = secC(m, tabaka(k), kk)
        C[k][f'k{kk}'] = dict(aday_evreni=N, **kalite(h, m))
    # kaliper: v oranı [1/2, 2] içinde, aynı tabaka
    st_ = tabaka(k)
    hk2 = [L for L in TUM if v[L] >= 20 and L not in AKTOR and (st_ is None and cls[L] in ('isim', 'fiil') or cls[L] == st_)
           and m['v'] / 2 <= v[L] <= m['v'] * 2]
    C[k]['kaliper_v_x2'] = kalite(hk2, m) or dict(K=0)
out['C_tabakali_kNN'] = C

# ---- Seçenek D: regresyon / kovaryat düzeltmesi — tüm uygun içerik lemmaları (isim + fiil; PN ve işlev ayrı tanılama)
D = {}
for esik in (20, 50):
    pop = [L for L in TUM if v[L] >= esik and L not in AKTOR and cls[L] in ('isim', 'fiil')]
    D[f'v_ge{esik}'] = dict(K=len(pop), sinif=dict(collections.Counter(cls[L] for L in pop)),
                            v=ozet([v[L] for L in pop]), n_bolu_v=ozet([round(n[L] / v[L], 3) for L in pop]))
    for k, m in MERKEZ.items():
        D[f'v_ge{esik}'][f'{k}_destek'] = dict(v_merkezden_buyuk=sum(v[L] >= m['v'] for L in pop),
                                               v_merkezin_yarisindan_buyuk=sum(v[L] >= m['v'] / 2 for L in pop))
out['D_regresyon'] = D

# ---- Seçenek E: seyreltme (yalnız lafız için): lafız ayetlerinden rastgele alt küme, hedef v = C-k39 havuzunun medyan v'si
hC, _ = secC(MERKEZ['lafiz'], 'isim', 39)
hedef = int(st.median(v[L] for L in hC))
out['E_seyreltme_lafiz'] = dict(hedef_v=hedef, oran=round(hedef / MERKEZ['lafiz']['v'], 3),
                                not_='lafız ayetlerinin %d / %d alt kümesi; tekrar sayısı ön-kayıtta (öneri 200). Örnek seçim yapılmadı-ölçü yok.' % (hedef, MERKEZ['lafiz']['v']))

# ---- aktörler: her aktör için A ve C havuz büyüklüğü (özet)
akt = []
for L in sorted(AKTOR_MORPH):
    m = dict(n=n[L], v=v[L], sinif=cls[L], kok=lkok.get(L))
    a_ = len(secA(m))
    c2 = [x for x in TUM if v[x] >= 20 and x not in AKTOR and cls[x] in ('isim', 'PN') and m['v'] / 2 <= v[x] <= m['v'] * 2]
    akt.append(dict(sinif=cls[L], v=v[L], A_K=a_, C_kaliper_isim_PN=len(c2)))
out['aktorler'] = dict(sayi=len(akt), sinif=dict(collections.Counter(x['sinif'] for x in akt)),
                       v=ozet([x['v'] for x in akt]), v_lt20=sum(x['v'] < 20 for x in akt),
                       A_K=ozet([x['A_K'] for x in akt]), A_K_lt20=sum(x['A_K'] < 20 for x in akt),
                       C_kaliper=ozet([x['C_kaliper_isim_PN'] for x in akt]))

# ---- veri sorunu: kök DP (kriptolog tanımı) ile lemma DP farkı — YALNIZ havuz evreni (v ≥ 50, isim+fiil), merkezler hariç
N_all = sum(sure_kel.values())
def lemma_dp(L):
    c = collections.Counter(s for (s, a, w) in kel[L])
    return 0.5 * sum(abs(c[s] / n[L] - sure_kel[s] / N_all) for s in sure_kel)
pop = [L for L in TUM if v[L] >= 50 and L not in AKTOR and cls[L] in ('isim', 'fiil') and lkok.get(L) and kdp(lkok[L]) is not None]
fark = [abs(lemma_dp(L) - kdp(lkok[L])) for L in pop]
cokl = sum(1 for L in pop if len([x for x in TUM if lkok.get(x) == lkok[L]]) > 1)
out['veri_kok_dp_lemma_dp'] = dict(K=len(pop), med_mutlak_fark=round(st.median(fark), 3),
                                   fark_gt_005=sum(f > .05 for f in fark), coklu_lemmali_kok=cokl)

# hitap için desen havuzu: kelime düzeyi biçim etiketleri (ham morph) — ayet-varlık ±%50
etk = collections.defaultdict(set)
ATLA = re.compile(r'^(LEM:|ROOT:|VF:|MOOD:|SP:|[123]?[MF]?[SDP]$|NOM$|ACC$|GEN$|INDEF$|DEF$)')
for (s, a), ay in W.items():
    for w, segs in ay.items():
        for t, f in segs:
            for x in f:
                if not ATLA.match(x): etk[x].add((s, a))
hv = MERKEZ['hitap']['v']
out['hitap_desen_havuzu'] = dict(etiket_tipi=len(etk), v_pm50=sum(1 for x, a in etk.items() if x != 'VOC' and hv / 1.5 <= len(a) <= hv * 1.5),
                                 v_x2=sum(1 for x, a in etk.items() if x != 'VOC' and hv / 2 <= len(a) <= hv * 2))

yol = DEPO / 'ciktilar/kesif/matematikci/havuz_betimleme.json'
json.dump(out, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))

# ---- Ek (aynı oturum, ikinci çatal grubu): seçenek E-simetrik (ortak hedef v*'a seyreltme) havuz büyüklükleri
A_AYET = ayt[ALLAH]
E2 = {}
for vs in (20, 30, 40, 50, 75):
    pop = [L for L in TUM if v[L] >= vs and L not in AKTOR and cls[L] in ('isim', 'fiil')]
    popx = [L for L in TUM if len(ayt[L] - A_AYET) >= vs and L not in AKTOR and cls[L] in ('isim', 'fiil')]
    E2[f'v*={vs}'] = dict(K=len(pop), isim=sum(cls[L] == 'isim' for L in pop), fiil=sum(cls[L] == 'fiil' for L in pop),
                          min_p=round(1 / (len(pop) + 1), 4), K_lafiz_dislamali=len(popx),
                          aktor_merkez_olabilir=sum(v[a] >= vs for a in AKTOR_MORPH),
                          islev_negatif_kontrol=sum(v[L] >= vs for L in TUM if cls[L] == 'islev'))
E2['rab_v_lafiz_dislamali'] = len(ayt[RAB] - A_AYET)
E2['hitap_v_lafiz_dislamali'] = len(ha - A_AYET)
out['E2_simetrik_seyreltme'] = E2
json.dump(out, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(E2, ensure_ascii=False, indent=1))
