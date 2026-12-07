# -*- coding: utf-8 -*-
"""k3_hitap_havuz_tani.py — md. 72b hitap tanımıyla hitap havuzunun md. 71l kuralında K = 59'a ulaşamaması üzerine YALNIZ KOVARYAT tanısı
(ölçü değil; merkez DP'si yazılmaz). Hangi bileşen (O, M1, M2, kurucu dışlaması) ve hangi DP tavanı K'yı belirliyor.
Çıktı ciktilar/kesif/matematikci/k3_hitap_havuz_tani.json"""
import io, json, runpy, contextlib
from pathlib import Path
DEPO = Path(__file__).resolve().parents[3]
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(DEPO / 'betikler/k3_havuz.py'))            # __main__ değil → json yazmaz (k3_havuz C6 koruması)
import sys; sys.path.insert(0, str(DEPO / 'betikler'))
import k3_hitap
from k3_havuz_kural import adim_havuz, tavan_alti
K = k3_hitap.hitap_kumeleri(k3_hitap.morph_oku())
ek = g['evren_kovaryat']; G = ek.__globals__; cls, TAB = g['cls'], g['TABAKA']['hitap']
TANIMLAR = {'O (okuyucu)': K['O'], 'O+M1': K['O'] | K['M1'], 'O+M2': K['O'] | K['M2'], 'O+M1+M2 (md. 72b)': K['O'] | K['M1'] | K['M2']}
out = {}
for ev in ('ham6236', 'tekil6133'):
    out[ev] = {}
    for ad, HK in TANIMLAR.items():
        G['HITAP_KEL'] = HK
        v, vm, dpm, DP, uygun = ek(g['EVRENLER'][ev])
        for kur_ad, kurucu in (('kurucu_disi', g['KURUCU']), ('kurucu_icinde', set())):
            el = [L for L in uygun if cls[L] in TAB and L not in kurucu]
            r = adim_havuz(vm['hitap'], dpm['hitap'], el, v, DP, 59)
            en_kucuk_tavan = next((t / 100 for t in range(10, 101) if adim_havuz(vm['hitap'], dpm['hitap'], el, v, DP, 59, dp_tavan=t / 100)), None)
            out[ev][f'{ad} / {kur_ad}'] = dict(v_m=vm['hitap'], K_59=(len(r[2]) if r else None), k=(r[0] if r else None),
                                               tavan_alti_en_cok=len(tavan_alti(dpm['hitap'], el, v, DP)), K59_icin_en_kucuk_DP_tavani=en_kucuk_tavan)
json.dump(out, open(DEPO / 'ciktilar/kesif/matematikci/k3_hitap_havuz_tani.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for ev, d in out.items():
    for k, x in d.items(): print(ev, k, x)

# ---- seçenek havuzları için kalite ölçütü (md. 72m) ve merkez–havuz örtüşmesi (md. 72g) — yalnız ham ana evren
import statistics as st
kel = g['kel']; sec = {}
for ad, HK, tavan in (('72b tanımı, DP ≤ 0,10 (tavan altı hepsi)', TANIMLAR['O+M1+M2 (md. 72b)'], 'hepsi'),
                      ('72b tanımı, DP ≤ 0,13 (sapma)', TANIMLAR['O+M1+M2 (md. 72b)'], 0.13),
                      ('O+M1, DP ≤ 0,10', TANIMLAR['O+M1'], 0.10)):
    G['HITAP_KEL'] = HK
    v, vm, dpm, DP, uygun = ek(g['EVRENLER']['ham6236'])
    el = [L for L in uygun if cls[L] in TAB and L not in g['KURUCU']]
    if tavan == 'hepsi': h, k = tavan_alti(dpm['hitap'], el, v, DP), None
    else:
        r = adim_havuz(vm['hitap'], dpm['hitap'], el, v, DP, 59, dp_tavan=tavan); h, k = r[2], r[0]
    oran = [v[L] / vm['hitap'] for L in h]; d = [abs(DP[L] - dpm['hitap']) for L in h]
    ort = {L: len({t for t in kel[L] if t in HK}) for L in h if any(t in HK for t in kel[L])}
    sec[ad] = dict(K=len(h), k=k, v_2kat_payi=round(sum(.5 <= x <= 2 for x in oran) / len(h), 3), dDP_med=round(st.median(d), 3),
                   kalite_tuttu=bool(st.median(d) <= .10 and sum(.5 <= x <= 2 for x in oran) / len(h) >= .33), ortusme=ort)
out['secenek_havuzlari_ham'] = sec
json.dump(out, open(DEPO / 'ciktilar/kesif/matematikci/k3_hitap_havuz_tani.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for ad, x in sec.items(): print(ad, x)
