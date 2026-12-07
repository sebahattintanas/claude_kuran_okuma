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
GIRDI = ['betikler/k3_havuz_kural.py', 'betikler/k3_hitap.py', 'tablolar/k3_hitap_kelimeleri.json', 'veri/morph.txt', 'tablolar/rab_gonderge.json', 'tablolar/esma_listesi.json', 'tablolar/aktor_tablosu.json',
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

# hitap merkezi (md. 72b, 72s): ANA = okuyucu + M1; donmuş liste tablolar/k3_hitap_kelimeleri.json; mekanik modül k3_hitap.py ile birebir olmalı
sys.path.insert(0, str(DEPO / 'betikler'))
import k3_hitap
_HJ = json.load(open(DEPO / 'tablolar/k3_hitap_kelimeleri.json', encoding='utf-8'))
HITAP_KEL = {tuple(map(int, x.split(':'))) for x in _HJ['kelimeler']}
if HITAP_KEL != k3_hitap.hitap_kelimeleri():
    sys.exit('HATA: tablolar/k3_hitap_kelimeleri.json k3_hitap.py çıktısıyla uyuşmuyor')
HITAP_KOL7 = {tuple(map(int, x.split(':'))) for x in _HJ['kol7_kelimeler']}   # md. 72s: kol 7 (betimleme) = ana ∪ M2
if HITAP_KOL7 != k3_hitap.hitap_kol7():
    sys.exit('HATA: kol7_kelimeler k3_hitap.py çıktısıyla uyuşmuyor')
KURUCU = {nfc('أَيّ'), nfc('بُنَىّ')}                        # md. 72g: kalıbın kurucu lemmaları hitap havuzu dışı (آدَم zaten aktör)
ANA_EVREN = 'ham6236'                                       # md. 72a

# ayet evrenleri
NK = json.load(open(DEPO / 'tablolar/nakarat_katmani.json', encoding='utf-8'))
TEKRAR = {tuple(map(int, k.split(':'))) for k, e in NK['nakarat3']['ayet'].items() if e['rol_ilk'] == 'tekrar'}
assert len(TEKRAR) == 103
EVRENLER = {'ham6236': set(W), 'tekil6133': set(W) - TEKRAR}

DISLA = {ALLAH, ALLAHUMME, RAB} | SET | AKTOR
DURUM = []                                                  # hedefe ulaşamayan havuzlar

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
from k3_havuz_kural import adim_havuz, tavan_alti, sure_ici_aralik_sayisi, EN_AZ_ARALIK   # tek kural tanımı (k3_olcum.py ile ortak)
DP_MOD = {'sabit': DP_TAVAN, 'dpsiz': None}

def havuz_kur(m, v, vm, dpm, DP, uygun, dp_kural='sabit'):
    el = [L for L in uygun if cls[L] in TABAKA[m] and not (m == 'hitap' and L in KURUCU)]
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
    onkayit='notlar/ONKAYIT_K3_H1k2.md sürüm 3', kararlar='md. 71i, j, l, m, n, o; 72a, b, g, m, s', ana_evren='ham6236 (md. 72a); tekil6133 kol 1 bilgi',
    kural='R4: tür sabit; v ≥ 20; |ΔDP| ≤ 0,10 sabit; t_v = 0,25·1,25^k log-simetrik; ilk k ki K ≥ hedef; banttaki bütün lemmalar',
    hedef=HEDEF, tabaka={k: sorted(x) for k, x in TABAKA.items()},
    havuz_disi='lafız, Allâhümme, Rab, 72 esmâ, 61 aktör; işlev ve PN sınıfı',
    morph='ham (morph_duzeltme uygulanmadı)', hitap_kurali='md. 72s: ANA = okuyucu kuralı + M1; M2 kol 7 betimleme (tablolar/k3_hitap_kelimeleri.json; betikler/k3_hitap.py)', hitap_kurucu_disi='أَيّ, بُنَىّ (md. 72g)',
    rab='rab_gonderge.json bütün anahtarlar (975) — md. 64 aynen',
    betik_sha=sha('betikler/k3_havuz.py'), girdi_sha={p: sha(p) for p in GIRDI},
    surum=dict(python=platform.python_version()), siralama='Python sorted() (NFC kod noktası)')}
for ev, AY in EVRENLER.items():
    v, vm, dpm, DP, uygun = evren_kovaryat(AY)
    E = {'ayet': len(AY), 'uygun_isim_fiil_v20': len(uygun), 'merkez': {}, 'alternatif_dp_kademeli': {}, 'bilgi': {}}
    for m in HEDEF:
        r_ = havuz_kur(m, v, vm, dpm, DP, uygun)
        el_t = tavan_alti(dpm[m], [L for L in uygun if cls[L] in TABAKA[m] and not (m == 'hitap' and L in KURUCU)], v, DP, DP_TAVAN, V_ALT)
        if r_ is None:                                                  # havuz listesi YAZILMAZ; durum açıkça kaydedilir (kısmi liste yok)
            E['merkez'][m] = dict(durum='ULAŞILAMADI', hedef_K=HEDEF[m], v_merkez=vm[m], tavan_altinda_en_cok_K=len(el_t), havuz=None)
            DURUM.append('%s/%s: hedef K = %d, DP tavanı altında en çok %d' % (ev, m, HEDEF[m], len(el_t)))
            r3 = havuz_kur(m, v, vm, dpm, DP, uygun, 'dpsiz')
            E.setdefault('alternatif_dpsiz', {})[m] = (dict(k=r3[0], K=len(r3[2]), carpan=round(1 + r3[1], 3),
                                                            med_v_orani=round(st.median(v[L] / vm[m] for L in r3[2]), 3)) if r3 else dict(ulasilamadi=True))
            E['alternatif_dp_kademeli'][m] = dict(ulasilamadi=True); E['bilgi'][m] = dict(tavan_altinda_en_cok_K=len(el_t))
            continue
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
        E['bilgi'][m] = dict(tavan_altinda_en_cok_K=len(tavan_alti(dpm[m], [L for L in uygun if cls[L] in TABAKA[m] and not (m == 'hitap' and L in KURUCU)], v, DP, DP_TAVAN, V_ALT)))
    AKT = sorted(L for L in AKTOR if L in v and v[L] >= V_ALT)
    E['aktorler_betimleme'] = AKT
    E['evren_betimleme'] = uygun
    E['birlesik_havuz'] = sorted(set().union(*(set(x['havuz'] or []) for x in E['merkez'].values())))
    if E['merkez']['hitap'].get('durum') == 'ULAŞILAMADI':
        E['kalite_olcutu_hitap'] = dict(tuttu=None, not_='havuz kurulamadı'); E['hitap_havuz_ortusme'] = None
        out[ev] = E; continue
    kh = E['merkez']['hitap']['kalite']                                 # md. 72m: test hücresi kalite ölçütü
    E['kalite_olcutu_hitap'] = dict(olcut='|ΔDP| medyanı ≤ 0,10 ve v-2-kat payı ≥ 0,33 (md. 72m)', dDP_med=kh['dDP_med'],
                                    v_2kat_payi=kh['v_2kat_payi'], tuttu=bool(kh['dDP_med'] <= 0.10 and kh['v_2kat_payi'] >= 0.33))
    hk = {t for t in HITAP_KEL if (t[0], t[1]) in AY}; hay = {(s_, a_) for s_, a_, w_ in hk}
    ort = {}
    for L in E['merkez']['hitap']['havuz']:                             # md. 72g: kalan örtüşme — hitap konumları göstergeden düşülür
        o = {t for t in kel[L] if t in hk}
        if o:
            ort[L] = dict(ortak_kelime=len(o), ortak_ayet=len({(s_, a_) for s_, a_, w_ in kel[L] if (s_, a_) in AY} & hay), v=v[L],
                          v_dusulmus=len({(s_, a_) for s_, a_, w_ in kel[L] if (s_, a_) in AY and (s_, a_, w_) not in hk}))
    E['hitap_havuz_ortusme'] = ort
    out[ev] = E

# ---- ölçüm öncesi NaN denetimi (denetim 2 N1; ONKAYIT §7.1): ölçü 3'ün "< 5 sûre içi aralık" koşulu yalnız konum sayımıyla.
# Havuz = ANA evrenin (ham) listesi, bütün kollarda sabit. Hitap havuz lemmalarında hitap kelime konumları düşülmüş gösterge (md. 72g).
A_AYET = {(s_, a_) for s_, a_, w_ in kel[ALLAH]}
KOLLAR_NAN = {'kol0_ham': EVRENLER['ham6236'], 'kol1_tekil': EVRENLER['tekil6133'], 'kol2_lafiz_disi': EVRENLER['ham6236'] - A_AYET}
def _ayetler(kelimeler, AY): return {(s_, a_) for s_, a_, w_ in kelimeler if (s_, a_) in AY}
merkez_kel_tum = {'lafiz': kel[ALLAH], 'rab': RAB_KEL, 'hitap': HITAP_KEL, 'hitap_kol7': HITAP_KOL7}
NAN = {}
for kol, AY in KOLLAR_NAN.items():
    NAN[kol] = {}
    for m in ('lafiz', 'rab', 'hitap'):
        d = out[ANA_EVREN]['merkez'][m]
        if not d.get('havuz'): NAN[kol][m] = dict(havuz='yok'); continue
        hk = {t for t in HITAP_KEL if (t[0], t[1]) in AY} if m == 'hitap' else set()
        say = {L: sure_ici_aralik_sayisi(_ayetler({t for t in kel[L] if t not in hk}, AY)) for L in d['havuz']}
        merk = {mm: sure_ici_aralik_sayisi(_ayetler(merkez_kel_tum[mm], AY)) for mm in ((m, 'hitap_kol7') if m == 'hitap' else (m,))}
        if kol == 'kol2_lafiz_disi' and m == 'lafiz': merk = {'lafiz': 'kolda yok'}
        alt = sorted(L for L, n in say.items() if n < EN_AZ_ARALIK)
        NAN[kol][m] = dict(K=len(say), havuz_en_az_aralik=min(say.values()), esik_alti_havuz=alt, K_eff=len(say) - len(alt), merkez_aralik=merk)
out['nan_on_denetim'] = dict(tanim='sûre içi ardışık geçiş çifti sayısı (konum sayımı; ölçü değil); eşik %d (ölçü 3 T5)' % EN_AZ_ARALIK,
                             not_='kol 3–4 yalnız Rab merkezini, kol 7 yalnız hitap merkezini değiştirir (havuz aynı); kol 5 (morfoloji) 1 kelime farkı — ayrıca sayılmadı',
                             kollar=NAN)
TEST_KOSULABILIR = (out[ANA_EVREN]['merkez']['hitap'].get('havuz') is not None
                    and NAN['kol0_ham']['hitap']['K_eff'] >= HEDEF['hitap'] and NAN['kol0_ham']['hitap']['merkez_aralik']['hitap'] >= EN_AZ_ARALIK)
out['_meta']['test_kosulabilir_on_denetim'] = TEST_KOSULABILIR
if out[ANA_EVREN]['kalite_olcutu_hitap'].get('tuttu') is False:
    DURUM.append('ham6236/hitap: kalite ölçütü (md. 72m) tutmadı')
if not TEST_KOSULABILIR:
    DURUM.append('ham6236/hitap: ölçüm öncesi NaN denetimi — K_eff < %d ya da merkez aralığı < %d' % (HEDEF['hitap'], EN_AZ_ARALIK))

if __name__ == '__main__':                                  # runpy ile içe alınınca yazmaz / basmaz (denetim 1 C6)
    out['_meta']['durum'] = ('DURDU — md. 72m gereği kullanıcıya dönülür, ölçüm yok: ' + ' · '.join(DURUM)) if DURUM else 'tamam'
    yol = DEPO / 'tablolar/k3_havuz_taslak.json'
    json.dump(out, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for ev in EVRENLER:
        E = out[ev]
        print(f'[{ev}] ayet {E["ayet"]} · uygun isim+fiil (v≥20) {E["uygun_isim_fiil_v20"]} · aktör (v≥20) {len(E["aktorler_betimleme"])} · birleşik havuz {len(E["birlesik_havuz"])}')
        for m, d in E['merkez'].items():
            if d.get('durum'):
                print(f'   {m:6s} hedef {d["hedef_K"]} → ULAŞILAMADI · v_m {d["v_merkez"]} · DP tavanı altında en çok {d["tavan_altinda_en_cok_K"]} · DP şartsız: {E["alternatif_dpsiz"][m]}'); continue
            print(f'   {m:6s} hedef {d["hedef_K"]:2d} → K = {d["K"]:3d} · adım k = {d["k"]} · çarpan ×{d["carpan"]} · '
                  f'(kademeli DP: k = {E["alternatif_dp_kademeli"][m]["k"]}, K = {E["alternatif_dp_kademeli"][m]["K"]}) · tavan altında en çok {E["bilgi"][m]["tavan_altinda_en_cok_K"]}'
                  f' · DP şartsız: k = {E["alternatif_dpsiz"][m]["k"]}, K = {E["alternatif_dpsiz"][m]["K"]}, ×{E["alternatif_dpsiz"][m]["carpan"]}, med v oranı {E["alternatif_dpsiz"][m]["med_v_orani"]}')
        if E['hitap_havuz_ortusme'] is None: continue
        print('   hitap kalite ölçütü:', E['kalite_olcutu_hitap'])
        print('   hitap havuz örtüşmesi:', {L: (d['ortak_kelime'], d['ortak_ayet'], d['v'], d['v_dusulmus']) for L, d in E['hitap_havuz_ortusme'].items()})
    for kol, d in NAN.items(): print('NaN ön-denetimi', kol, {m: (x.get('K'), x.get('K_eff'), x.get('havuz_en_az_aralik'), x.get('merkez_aralik')) for m, x in d.items()})
    print('DURUM:', out['_meta']['durum'])
    print('yazıldı:', yol.relative_to(DEPO), 'sha256', hashlib.sha256(open(yol, 'rb').read()).hexdigest())
