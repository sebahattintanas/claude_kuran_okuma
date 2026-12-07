# -*- coding: utf-8 -*-
"""k3_havuz.py — K-3 / H1-k2 birleşik ön-kaydı (notlar/ONKAYIT_K3_H1k2.md, sürüm 0 TASLAK) için eşleşik havuz listesi.
KARARLAR md. 71i, j, l, m, n, o. DONDURULMADI.

YALNIZ KOVARYAT OKUR: sözcük sınıfı (bölüt çoğunluğu), ayet-varlık v, lemma düzeyi Gries DP (114 sûre, kelime payı).
HESAPLAMAZ: K-3 ölçüleri (sûre yayılımı, birlikte-geçiş merkezliliği, aralık kümelenmesi) ve H1 istatistiği — hiçbir merkez
ya da lemma için. `tablolar/kok_profil.json` OKUNMAZ. Ekrana yalnız havuz büyüklükleri ve adım sayıları basılır; merkezlerin
DP değerleri ne ekrana ne dosyaya yazılır (dosyada yalnız havuzun |ΔDP| özeti).

Kural (md. 71l = KART matematikci-1 ek, R4):
  tür şartı gevşemez (lafız → isim [md. 71n], Rab → isim, hitap → isim + fiil); havuz evreni v ≥ 20;
  |DP_L − DP_m| ≤ 0,10 (sabit tavan; lemma düzeyi DP);
  adım k = 0, 1, 2, …: t_v = 0,25·1,25^k; v bandı log-simetrik  v_m / (1 + t_v) ≤ v_L ≤ v_m·(1 + t_v);
  durma: K ≥ hedef olan ilk k (lafız 20, Rab 20, hitap 59 — md. 71j, m); havuz = o adımda banttaki BÜTÜN lemmalar.
Havuz dışı (her merkezde): lafız, Allâhümme, Rab, 72 esmâ lemması (esma_suzgec mantığı), 61 aktör (aktor_tablosu.json).
Hitap merkezi: okuyucu kuralı (sunum/okuyucu/uret.py hitap_kelimeleri) — TASLAK; dilbilimci kararına bağlı (ön-kayıt AÇIK).
Rab merkezi: rab_gonderge.json'un bütün anahtarları (= morph LEM رَبّ tokenları; assert) — md. 64 tablo aynen.
Ayet evreni çatalı (ön-kayıt AÇIK): ham 6236 ve tekil 6133 (nakarat3 rol_ilk == 'tekrar' 103 ayet çıkar; esma_h14 'ilk').
Morfoloji ham (veri/morph.txt; morph_duzeltme uygulanmaz — ön-kayıt AÇIK). Rastgelelik yok.
Çalıştırma: depo kökünden  PYTHONHASHSEED=0 python3 betikler/k3_havuz.py   → tablolar/k3_havuz_taslak.json
"""
import json, math, re, sys, hashlib, platform, unicodedata, collections, statistics as st
from pathlib import Path

DEPO = Path(__file__).resolve().parents[1]
nfc = lambda s: unicodedata.normalize('NFC', s)
HAR = re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed]')        # esma_suzgec.py HAR ile aynı küme
isk = lambda s: HAR.sub('', nfc(s)).replace('\u0649', '\u064A')
ISLEV = {'PRON', 'DEM', 'REL', 'T', 'LOC', 'COND', 'INTG', 'NV', 'ADDR'}      # h1_kontrol DISLA_ETIKET
HEDEF = {'lafiz': 20, 'rab': 20, 'hitap': 59}
TABAKA = {'lafiz': {'isim'}, 'rab': {'isim'}, 'hitap': {'isim', 'fiil'}}
DP_TAVAN, V_ALT, KMAX = 0.10, 20, 80
GIRDI = ['betikler/k3_havuz_kural.py', 'veri/morph.txt', 'tablolar/rab_gonderge.json', 'tablolar/esma_listesi.json', 'tablolar/aktor_tablosu.json',
         'tablolar/nakarat_katmani.json']
sha = lambda p: hashlib.sha256(open(DEPO / p, 'rb').read()).hexdigest()

# ---------------- morph (ham)
W = collections.defaultdict(dict)
for l in open(DEPO / 'veri/morph.txt', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) < 4 or p[0].count(':') != 3: continue
    s, a, w, _ = map(int, p[0].split(':'))
    W[(s, a)].setdefault(w, []).append((p[2], p[3].split('|')))
assert len(W) == 6236
lem = lambda f: next((nfc(x[4:]) for x in f if x.startswith('LEM:')), None)
capa = lambda s, a, w: next(lem(f) for t, f in W[(s, a)][w] if t == 'N' and lem(f))
ALLAH, RAB, ALLAHUMME = capa(1, 1, 2), capa(1, 2, 3), capa(3, 26, 2)
assert len({ALLAH, RAB, ALLAHUMME}) == 3

def sinif(t, f):
    if 'PN' in f: return 'PN'
    if t == 'P' or set(f) & ISLEV: return 'islev'
    if t == 'V': return 'fiil'
    return 'isim'

sinif_say = collections.defaultdict(collections.Counter)
kel = collections.defaultdict(set)                         # lemma -> {(s,a,w)}
for (s, a), ay in W.items():
    for w, segs in ay.items():
        for t, f in segs:
            L = lem(f)
            if not L: continue
            kel[L].add((s, a, w)); sinif_say[L][sinif(t, f)] += 1
cls = {L: c.most_common(1)[0][0] for L, c in sinif_say.items()}

# esmâ SET (esma_suzgec mantığı) ve aktörler
EL = [nfc(x) for x in json.load(open(DEPO / 'tablolar/esma_listesi.json', encoding='utf-8'))['lemmalar']]
NLEM = {lem(f) for ay in W.values() for segs in ay.values() for t, f in segs if t == 'N' and lem(f)}
SET = {x for x in EL if x in NLEM}
for x in EL:
    if x not in NLEM:
        ad = [L for L in NLEM if isk(L) == isk(x)]; assert len(ad) == 1; SET.add(ad[0])
assert len(SET) == 72
AKTOR = {nfc(k) for k in json.load(open(DEPO / 'tablolar/aktor_tablosu.json', encoding='utf-8'))}
assert len(AKTOR) == 61

# Rab merkezi: tablo anahtarları = LEM رَبّ kelimeleri (md. 64: tablo aynen)
RG = json.load(open(DEPO / 'tablolar/rab_gonderge.json', encoding='utf-8')); RG.pop('_meta')
RAB_KEL = {tuple(map(int, k.split(':'))) for k in RG}
assert RAB_KEL == kel[RAB] and len(RAB_KEL) == 975

# hitap merkezi (okuyucu kuralı; TASLAK)
ayy, buny, adem = nfc('أَيّ'), nfc('بُنَىّ'), nfc('آدَم')
HITAP_KEL = set()
for (s, a), ay in W.items():
    ks = sorted(ay)
    for i, w in enumerate(ks):
        segs = ay[w]
        if not any('VOC' in f for t, f in segs): continue
        HITAP_KEL.add((s, a, w))
        lems = {lem(f) for t, f in segs}
        if i + 1 < len(ks):
            sl = {lem(f) for t, f in ay[ks[i + 1]] if t == 'N' and lem(f)}
            if ayy in lems or (buny in lems and adem in sl):
                HITAP_KEL.add((s, a, ks[i + 1]))

# ayet evrenleri
NK = json.load(open(DEPO / 'tablolar/nakarat_katmani.json', encoding='utf-8'))
TEKRAR = {tuple(map(int, k.split(':'))) for k, e in NK['nakarat3']['ayet'].items() if e['rol_ilk'] == 'tekrar'}
assert len(TEKRAR) == 103
EVRENLER = {'ham6236': set(W), 'tekil6133': set(W) - TEKRAR}

DISLA = {ALLAH, ALLAHUMME, RAB} | SET | AKTOR

def evren_kovaryat(AY):
    sure_kel = collections.Counter(s for (s, a) in AY for w in W[(s, a)])
    N = sum(sure_kel.values())
    def dp(kelimeler):
        c = collections.Counter(s for (s, a, w) in kelimeler if (s, a) in AY); tot = sum(c.values())
        return 0.5 * sum(abs(c[s] / tot - sure_kel[s] / N) for s in sure_kel)
    v = {L: len({(s, a) for (s, a, w) in K if (s, a) in AY}) for L, K in kel.items()}
    merkez_kel = {'lafiz': kel[ALLAH], 'rab': RAB_KEL, 'hitap': HITAP_KEL}
    vm = {m: len({(s, a) for (s, a, w) in K if (s, a) in AY}) for m, K in merkez_kel.items()}
    dpm = {m: dp(K) for m, K in merkez_kel.items()}                  # yalnız eşleştirmede; yazılmaz
    uygun = sorted(L for L in kel if L not in DISLA and cls[L] in ('isim', 'fiil') and v[L] >= V_ALT)
    DP = {L: dp(kel[L]) for L in uygun}
    return v, vm, dpm, DP, uygun

def q(xs, p):
    xs = sorted(xs); return xs[min(len(xs) - 1, int(p * (len(xs) - 1) + .5))]

sys.path.insert(0, str(DEPO / 'betikler'))
from k3_havuz_kural import adim_havuz, tavan_alti                 # tek kural tanımı (k3_olcum.py ile ortak)
DP_MOD = {'sabit': DP_TAVAN, 'dpsiz': None}

def havuz_kur(m, v, vm, dpm, DP, uygun, dp_kural='sabit'):
    el = [L for L in uygun if cls[L] in TABAKA[m]]
    if dp_kural == 'kademeli':                                         # bilgi: t_dp = min(0,05·1,25^k; 0,10)
        for k in range(KMAX + 1):
            tv = .25 * 1.25 ** k; td = min(.05 * 1.25 ** k, DP_TAVAN)
            h = [L for L in el if v[L] >= V_ALT and vm[m] / (1 + tv) <= v[L] <= vm[m] * (1 + tv) and abs(DP[L] - dpm[m]) <= td]
            if len(h) >= HEDEF[m]: return k, tv, h
        return None
    return adim_havuz(vm[m], dpm[m], el, v, DP, HEDEF[m], dp_tavan=DP_MOD[dp_kural], v_alt=V_ALT, kmax=KMAX)

out = {'_meta': dict(
    etiket='TASLAK — DONDURULMADI. Yalnız kovaryat (tür, v, lemma DP). K-3 ölçüleri ve H1 istatistiği hesaplanmadı. '
           'kok_profil.json okunmadı. Merkez DP değerleri yazılmadı.',
    onkayit='notlar/ONKAYIT_K3_H1k2.md sürüm 0', kararlar='md. 71i, j, l, m, n, o',
    kural='R4: tür sabit; v ≥ 20; |ΔDP| ≤ 0,10 sabit; t_v = 0,25·1,25^k log-simetrik; ilk k ki K ≥ hedef; banttaki bütün lemmalar',
    hedef=HEDEF, tabaka={k: sorted(x) for k, x in TABAKA.items()},
    havuz_disi='lafız, Allâhümme, Rab, 72 esmâ, 61 aktör; işlev ve PN sınıfı',
    morph='ham (morph_duzeltme uygulanmadı)', hitap_kurali='okuyucu kuralı (VOC; أَيّ sonrası; يَٰبَنِىٓ ءَادَمَ) — TASLAK, dilbilimci',
    rab='rab_gonderge.json bütün anahtarlar (975) — md. 64 aynen',
    betik_sha=sha('betikler/k3_havuz.py'), girdi_sha={p: sha(p) for p in GIRDI},
    surum=dict(python=platform.python_version()), siralama='Python sorted() (NFC kod noktası)')}
for ev, AY in EVRENLER.items():
    v, vm, dpm, DP, uygun = evren_kovaryat(AY)
    E = {'ayet': len(AY), 'uygun_isim_fiil_v20': len(uygun), 'merkez': {}, 'alternatif_dp_kademeli': {}, 'bilgi': {}}
    for m in HEDEF:
        r_ = havuz_kur(m, v, vm, dpm, DP, uygun)
        if r_ is None:
            sys.exit('DURDU: %s havuzu hedef K = %d\'ya ulaşamadı (%s) — sessiz kısmi liste yazılmaz' % (m, HEDEF[m], ev))
        k, tv, h = r_
        r = [v[L] / vm[m] for L in h]; d = [abs(DP[L] - dpm[m]) for L in h]
        E['merkez'][m] = dict(tabaka=sorted(TABAKA[m]), hedef_K=HEDEF[m], v_merkez=vm[m], k=k, carpan=round(1 + tv, 3),
                              v_bandi=[math.ceil(vm[m] / (1 + tv) - 1e-9), math.floor(vm[m] * (1 + tv) + 1e-9)],
                              K=len(h), havuz=sorted(h),
                              kalite=dict(med_v_orani=round(st.median(r), 3), v_2kat_icinde=sum(.5 <= x <= 2 for x in r),
                                          v_2kat_payi=round(sum(.5 <= x <= 2 for x in r) / len(r), 3),
                                          v_orani_min=round(min(r), 3), v_orani_max=round(max(r), 3),
                                          dDP_med=round(st.median(d), 3), dDP_q90=round(q(d, .9), 3),
                                          sinif=dict(collections.Counter(cls[L] for L in h))))
        r2 = havuz_kur(m, v, vm, dpm, DP, uygun, 'kademeli')
        E['alternatif_dp_kademeli'][m] = dict(k=r2[0], K=len(r2[2])) if r2 else dict(ulasilamadi=True)
        r3 = havuz_kur(m, v, vm, dpm, DP, uygun, 'dpsiz')              # BİLGİ (AÇIK-3 (b)): DP şartı yok, yalnız v bandı
        E.setdefault('alternatif_dpsiz', {})[m] = (dict(k=r3[0], K=len(r3[2]), carpan=round(1 + r3[1], 3),
                                                        med_v_orani=round(st.median(v[L] / vm[m] for L in r3[2]), 3), havuz=sorted(r3[2]))
                                                   if r3 else dict(ulasilamadi=True))
        E['bilgi'][m] = dict(tavan_altinda_en_cok_K=len(tavan_alti(dpm[m], [L for L in uygun if cls[L] in TABAKA[m]], v, DP, DP_TAVAN, V_ALT)))
    AKT = sorted(L for L in AKTOR if L in v and v[L] >= V_ALT)
    E['aktorler_betimleme'] = AKT
    E['evren_betimleme'] = uygun
    E['birlesik_havuz'] = sorted(set().union(*(set(x['havuz']) for x in E['merkez'].values())))
    out[ev] = E

yol = DEPO / 'tablolar/k3_havuz_taslak.json'
json.dump(out, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for ev in EVRENLER:
    E = out[ev]
    print(f'[{ev}] ayet {E["ayet"]} · uygun isim+fiil (v≥20) {E["uygun_isim_fiil_v20"]} · aktör (v≥20) {len(E["aktorler_betimleme"])} · birleşik havuz {len(E["birlesik_havuz"])}')
    for m, d in E['merkez'].items():
        print(f'   {m:6s} hedef {d["hedef_K"]:2d} → K = {d["K"]:3d} · adım k = {d["k"]} · çarpan ×{d["carpan"]} · '
              f'(kademeli DP: k = {E["alternatif_dp_kademeli"][m]["k"]}, K = {E["alternatif_dp_kademeli"][m]["K"]}) · tavan altında en çok {E["bilgi"][m]["tavan_altinda_en_cok_K"]}'
              f' · DP şartsız: k = {E["alternatif_dpsiz"][m]["k"]}, K = {E["alternatif_dpsiz"][m]["K"]}, ×{E["alternatif_dpsiz"][m]["carpan"]}, med v oranı {E["alternatif_dpsiz"][m]["med_v_orani"]}')
print('yazıldı:', yol.relative_to(DEPO), 'sha256', hashlib.sha256(open(yol, 'rb').read()).hexdigest())
