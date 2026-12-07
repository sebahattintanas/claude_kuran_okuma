"""Kriptolog tur 3 — YALNIZ BETİMLEYİCİ envanter (test değil, hipotez sınaması yok).
Etiket: aranırken bulundu / betimleyici. Çıktı: ciktilar/kesif/kriptolog/envanter.json
Sayılanlar: ayet/kelime/segment sayıları, alfabe büyüklüğü (iki normalleştirme = 2 çatal),
defter alanlarının doluluğu, besmele gömülü ayet sayısı, VOC segment sayısı.
Hiçbir dağılım, frekans profili, entropi, IC ya da p değeri HESAPLANMAZ (körlük korunur).
Çalıştırma: PYTHONHASHSEED=0 python3 betikler/kesif/kriptolog/envanter.py
"""
import json, unicodedata as u, os
K = os.path.dirname(os.path.abspath(__file__)) + "/../../.."
v = json.load(open(f"{K}/veri/kuran_veri.json"))
A = [(s["no"], a) for s in v["sureler"] for a in s["ayetler"]]
d = json.load(open(f"{K}/ciktilar/defter.json"))
out = {"etiket": "aranırken bulundu / betimleyici; test değil", "catal": 2}
out["ayet"] = len(A)
out["sure"] = len(v["sureler"])
out["kelime_ar_saf_bosluk"] = sum(len(a["ar_saf"].replace("﻿", "").split()) for _, a in A)
# besmele gömülü (ar alanı; 1 ve 9 hariç; şeddeli varyant dahil)
emb = [s for s, a in A if a["no"] == 1 and s not in (1, 9)
       and a["ar"].replace("﻿", "").replace("ّ", "").startswith("بِسْمِ")]
out["besmele_gomulu_ar"] = len(emb)
out["besmele_gomulu_ar_saf"] = sum(1 for s, a in A if a["no"] == 1 and s not in (1, 9)
                                   and a["ar_saf"].replace("﻿", "").replace("ّ", "").startswith("بِسْمِ"))
harfler = set(); isaret = set(); diger = set()
for _, a in A:
    for ch in a["ar_saf"]:
        c = u.category(ch)
        (harfler if c.startswith("L") else isaret if c.startswith("M") else diger).add(ch)
out["ar_saf_L_tipi"] = len(harfler)
out["ar_saf_M_tipi"] = len(isaret)
out["ar_saf_diger"] = sorted(u.name(c, hex(ord(c))) for c in diger)
# Çatal 1: rasm-1 (yalnız L kategorisi; tatwil, küçük vav/ye düşer)
r1 = harfler - {"ـ", "ۥ", "ۦ"}
out["alfabe_rasm1_L_tatwilsiz"] = len(r1)
# Çatal 2: rasm-2 (hemze/elif varyantları ve ة→ه, ى→ي birleştirilir; noktasız rasm DEĞİL)
nmap = {"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ؤ": "و", "ئ": "ي", "ى": "ي", "ة": "ه", "ء": None}
r2 = {nmap.get(c, c) for c in r1} - {None}
out["alfabe_rasm2_birlesik"] = len(r2)
# morph
seg = 0; kel = set(); voc = 0
for line in open(f"{K}/veri/morph.txt", encoding="utf-8"):
    p = line.rstrip("\n").split("\t")
    if len(p) < 4 or ":" not in p[0]:
        continue
    seg += 1
    s, a, w, _ = p[0].split(":")
    kel.add((s, a, w))
    if "VOC" in p[3]:
        voc += 1
out["morph_segment"] = seg
out["morph_kelime"] = len(kel)
out["morph_VOC_segment"] = voc
# defter doluluk
alan = {}
for k in d[0]:
    alan[k] = sum(1 for x in d if x[k] not in (None, "", [], {}, 0))
out["defter_kayit"] = len(d)
out["defter_alan_dolu"] = alan
json.dump(out, open(f"{K}/ciktilar/kesif/kriptolog/envanter.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "defter_alan_dolu"}, ensure_ascii=False, indent=1))
