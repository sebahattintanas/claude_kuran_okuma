# -*- coding: utf-8 -*-
"""havuz_A_genisleme.py — KARARLAR md. 67i–k: A kuralı (tür + ayet-varlık ±%25 + DP ±0,05) altında bant genişletme
senaryoları. YALNIZ BETİMLEYİCİ: havuz büyüklüğü + eşleşme kalitesi. K-3 ölçüleri / H1 istatistiği hesaplanmaz;
kok_profil.json OKUNMAZ (DP lemma düzeyinde, Gries DP, 114 sûre, kelime payı). Merkezlerin DP değeri yalnız
eşleştirmede kullanılır, ekrana / dosyaya yazılmaz (yalnız |ΔDP| dağılımı yazılır).
Veri ve dışlamalar havuz_betimleme.py ile aynı (ham morph, 6236 ayet, kelime birimi; merkezler, Allâhümme, 72 esmâ,
61 aktör havuz dışı). Rastgelelik yok.
Genişletme adımı k = 0, 1, 2, …:  t_v(k) = 0,25·1,25^k,  t_dp(k) = 0,05·1,25^k
  v bandı log-simetrik: v_m / (1 + t_v) ≤ v ≤ v_m · (1 + t_v)   (k = 0'da alt sınır v_m/1,25 = v_m·0,80 ≈ ±%25'in alt ucu −%20)
  DP bandı: |DP − DP_m| ≤ t_dp.   Durma: ilk k ki K ≥ hedef.  Tür şartı hiç gevşemez.
Kurallar: R1 ortak (ikisi birlikte), R2 yalnız v genişler (DP ±0,05 sabit), R3 yalnız DP genişler (v ±%25 sabit).
Çalıştırma: depo kökünden  PYTHONHASHSEED=0 python3 betikler/kesif/matematikci/havuz_A_genisleme.py"""
import io, json, math, runpy, contextlib, collections, statistics as st
from pathlib import Path
DEPO = Path(__file__).resolve().parents[3]
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(DEPO / 'betikler/kesif/matematikci/havuz_betimleme.py'))
TUM, cls, n, v, kel, sure_kel, AKTOR, hk, ha = (g[x] for x in ('TUM', 'cls', 'n', 'v', 'kel', 'sure_kel', 'AKTOR', 'hk', 'ha'))
ALLAH, RAB = g['ALLAH'], g['RAB']
N_all = sum(sure_kel.values())
def dp_say(c, tot): return 0.5 * sum(abs(c[s] / tot - sure_kel[s] / N_all) for s in sure_kel)
DP = {L: dp_say(collections.Counter(s for (s, a, w) in kel[L]), n[L]) for L in TUM}
dp_m = {'lafiz': dp_say(collections.Counter(s for (s, a, w) in kel[ALLAH]), n[ALLAH]),
        'rab': dp_say(collections.Counter(s for (s, a, w) in kel[RAB]), n[RAB]),
        'hitap': dp_say(collections.Counter(s for (s, a, w) in hk), len(hk))}
vm = {'lafiz': v[ALLAH], 'rab': v[RAB], 'hitap': len(ha)}
EVREN = [L for L in TUM if L not in AKTOR]
TABAKA = {'lafiz_PN': {'PN'}, 'lafiz_isim': {'isim'}, 'rab': {'isim'}, 'hitap': {'isim', 'fiil'}, 'hitap_hepsi': {'isim', 'fiil', 'islev', 'PN'}}
MERKEZ_OF = {'lafiz_PN': 'lafiz', 'lafiz_isim': 'lafiz', 'rab': 'rab', 'hitap': 'hitap', 'hitap_hepsi': 'hitap'}

def havuz(tab, k, kural):
    m = MERKEZ_OF[tab]
    tv = .25 * 1.25 ** (k if kural in ('R1', 'R2') else 0)
    td = .05 * 1.25 ** (k if kural in ('R1', 'R3') else 0)
    return [L for L in EVREN if cls[L] in TABAKA[tab] and vm[m] / (1 + tv) <= v[L] <= vm[m] * (1 + tv)
            and abs(DP[L] - dp_m[m]) <= td], tv, td

def q(xs, p):
    xs = sorted(xs); return xs[min(len(xs) - 1, int(p * (len(xs) - 1) + .5))]
def kalite(h, m):
    r = [v[L] / vm[m] for L in h]; d = [abs(DP[L] - dp_m[m]) for L in h]
    return dict(K=len(h), med_v_orani=round(st.median(r), 3), v_2kat_icinde=sum(.5 <= x <= 2 for x in r),
                islev_payi=round(sum(cls[L] == 'islev' for L in h) / len(h), 3),
                dDP_med=round(st.median(d), 3), dDP_q90=round(q(d, .9), 3), dDP_max=round(max(d), 3),
                sinif=dict(collections.Counter(cls[L] for L in h)))

HEDEF = {'K20_betimleme': 20, 'K59_olcu1x3': 59, 'K119_2olcux3': 119, 'K179_9test': 179}
out = {'_meta': dict(etiket='BETİMLEYİCİ — K-3 ölçüleri hesaplanmadı; kok_profil okunmadı; merkez DP yazılmadı',
                     adim='t_v = 0,25·1,25^k (log-simetrik v bandı), t_dp = 0,05·1,25^k; tür gevşemez', kmax=40),
       'k0': {}, 'senaryo': {}}
for tab in TABAKA:
    h, _, _ = havuz(tab, 0, 'R1'); out['k0'][tab] = len(h)
    for ad, K in HEDEF.items():
        for kural in ('R1', 'R2', 'R3'):
            res = None
            for k in range(41):
                h, tv, td = havuz(tab, k, kural)
                if len(h) >= K:
                    res = dict(k=k, carpan=round(1.25 ** k, 2), v_bandi=[round(vm[MERKEZ_OF[tab]] / (1 + tv)), round(vm[MERKEZ_OF[tab]] * (1 + tv))],
                               t_dp=round(td, 3), **kalite(h, MERKEZ_OF[tab]))
                    break
            out['senaryo'].setdefault(ad, {}).setdefault(tab, {})[kural] = res or dict(ulasilamadi=True, en_cok_K=len(havuz(tab, 40, kural)[0]))
# aktör satırı için: v ≥ 20 aktör sayısı
out['aktor_v_ge20'] = sum(v[a] >= 20 for a in AKTOR if a in v)
yol = DEPO / 'ciktilar/kesif/matematikci/havuz_A_genisleme.json'
json.dump(out, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out['k0'], ensure_ascii=False))
for ad in HEDEF:
    print('==', ad)
    for tab, d in out['senaryo'][ad].items():
        for kural, r in d.items():
            if r.get('ulasilamadi'): print(f'  {tab:12s} {kural} ULAŞILAMADI (k=40: K={r["en_cok_K"]})'); continue
            print(f'  {tab:12s} {kural} k={r["k"]:2d} ×{r["carpan"]:6} v{r["v_bandi"]} tdp={r["t_dp"]} K={r["K"]} medv={r["med_v_orani"]} '
                  f'2kat={r["v_2kat_icinde"]} islev={r["islev_payi"]} dDP med/q90/max={r["dDP_med"]}/{r["dDP_q90"]}/{r["dDP_max"]} {r["sinif"]}')
print('aktor v>=20:', out['aktor_v_ge20'])

# ---- R4: DP tavanlı (|ΔDP| ≤ 0,05 / 0,10 / 0,15 sabit), yalnız v genişler; ulaşılabilecek en büyük K ve hedeflerde kalite
R4 = {}
for tab in ('lafiz_isim', 'rab', 'hitap'):
    m = MERKEZ_OF[tab]
    for cap in (.05, .10, .15):
        el = [L for L in EVREN if cls[L] in TABAKA[tab] and abs(DP[L] - dp_m[m]) <= cap and v[L] >= 20]
        el.sort(key=lambda L: abs(math.log(v[L] / vm[m])))
        d = dict(en_cok_K_v20=len(el))
        for K in (20, 59):
            if len(el) >= K: d[f'K{K}'] = kalite(el[:K], m)
        R4[f'{tab}_dp{cap}'] = d
out['R4_dp_tavanli'] = R4
json.dump(out, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for k_, d in R4.items():
    print(k_, d['en_cok_K_v20'], {K: (r['med_v_orani'], r['v_2kat_icinde'], r['dDP_med']) for K, r in d.items() if K != 'en_cok_K_v20'})
