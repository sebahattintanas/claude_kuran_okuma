# -*- coding: utf-8 -*-
"""k3_ortusme.py — ONKAYIT_K3_H1k2 sürüm 1 için YALNIZ KOVARYAT / ÜYELİK sayımı (ölçü değil):
(1) denetim K3: ciktilar/h1_kontrol.json'daki lemma ADLARI ile K-3 havuzlarının kesişimi (değerler okunmaz, yalnız anahtarlar);
(2) denetim K4: hitap kelimelerinin lemmaları ile havuz lemmalarının kelime / ayet örtüşmesi ve AÇIK seçeneklerinde K.
k3_havuz.py runpy ile içe alınır (sürüm 2'den beri __main__ değilken json yazmaz; denetim 1 C6). Havuzu kurulamayan merkez atlanır. Çıktı ciktilar/kesif/matematikci/k3_ortusme.json"""
import io, json, runpy, contextlib, collections
from pathlib import Path
DEPO = Path(__file__).resolve().parents[3]
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(DEPO / 'betikler/k3_havuz.py'))
W, lem, HITAP_KEL, kel, EVR = g['W'], g['lem'], g['HITAP_KEL'], g['kel'], g['EVRENLER']
H = json.load(open(DEPO / 'tablolar/k3_havuz_taslak.json', encoding='utf-8'))
h1 = json.load(open(DEPO / 'ciktilar/h1_kontrol.json', encoding='utf-8'))
H1_ADLAR = sorted(h1['ana']['lemmalar'].keys()); del h1                       # yalnız anahtarlar
out = {'_meta': dict(etiket='kovaryat / üyelik sayımı; K-3 ölçüsü ve H1 değeri okunmadı/hesaplanmadı'), 'h1_kesisim': {}, 'hitap_ortusme': {}}
for ev in ('ham6236', 'tekil6133'):
    AY = EVR[ev]
    out['h1_kesisim'][ev] = {m: dict(K=d['K'], kesisim=len(set(d['havuz']) & set(H1_ADLAR)), adlar=sorted(set(d['havuz']) & set(H1_ADLAR)))
                             for m, d in H[ev]['merkez'].items() if d.get('havuz')}
    if not H[ev]['merkez']['hitap'].get('havuz'):
        out['hitap_ortusme'][ev] = 'hitap havuzu kurulamadı (k3_havuz_taslak.json _meta.durum)'; continue
    hk = {t for t in HITAP_KEL if (t[0], t[1]) in AY}
    hay = {(s, a) for s, a, w in hk}
    havuz = H[ev]['merkez']['hitap']['havuz']
    satir = {}
    for L in havuz:
        ortak = {t for t in kel[L] if t in hk and (t[0], t[1]) in AY}
        if not ortak: continue
        ay_L = {(s, a) for s, a, w in kel[L] if (s, a) in AY}
        ay_L_b = {(s, a) for s, a, w in kel[L] if (s, a) in AY and (s, a, w) not in hk}       # seçenek (b): hitap konumları düşülünce
        satir[L] = dict(ortak_kelime=len(ortak), v=len(ay_L), ortak_ayet=len(ay_L & hay), v_b=len(ay_L_b))
    tavan = H[ev]['bilgi']['hitap']['tavan_altinda_en_cok_K']
    out['hitap_ortusme'][ev] = dict(lemma_sayisi=len(satir), lemmalar=satir, K_a=len(havuz), K_c=len(havuz) - len(satir),
                                    K_c_tavan=tavan - len(satir), dpsiz_ortusen=sorted(set(satir) & set(H[ev]['alternatif_dpsiz']['hitap']['havuz'])))
json.dump(out, open(DEPO / 'ciktilar/kesif/matematikci/k3_ortusme.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for ev in out['h1_kesisim']:
    print(ev, {m: (d['kesisim'], d['K']) for m, d in out['h1_kesisim'][ev].items()}, '| hitap örtüşme:',
          out['hitap_ortusme'][ev] if isinstance(out['hitap_ortusme'][ev], str) else
          ({L: (d['ortak_kelime'], d['ortak_ayet'], d['v'], d['v_b']) for L, d in out['hitap_ortusme'][ev]['lemmalar'].items()},
           'K_a', out['hitap_ortusme'][ev]['K_a'], 'K_c', out['hitap_ortusme'][ev]['K_c'], 'K_c tavan', out['hitap_ortusme'][ev]['K_c_tavan']))
print('ناس h1 listesinde:', 'ناس' in H1_ADLAR)
