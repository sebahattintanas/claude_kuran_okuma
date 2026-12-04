# -*- coding: utf-8 -*-
"""kok_turkce.json'a sûre 8 (Enfâl) blokları için yeni kök karşılıkları ekler.
ANAHTAR KURALI: anahtar ELLE YAZILMAZ — kok_envanteri.json içinden NFC
eşlemesiyle bulunup KOPYALANIR."""
import json, unicodedata

env = json.load(open('kok_envanteri.json', encoding='utf-8'))
kt = json.load(open('kok_turkce.json', encoding='utf-8'))

ISTEK = [
    # sûre 8 (Enfâl) — blok blok eklenir (2026-12-02); korpus geçişleri kok_envanteri ayet_sayisi ile
    # blok 2
    ('شوك', 'diken, silah gücü (şevke, korpusta 1 kelime)'),
    # blok 5
    ('زحف', 'sürünerek ilerleme, toplu yürüyüş (zahf, korpusta 1 kelime)'),
    ('حوز', 'bir yere katılma, yönelme (mütehayyiz, korpusta 1 kelime)'),
    # blok 11
    ('مكو', 'ıslık çalma (mukâ, korpusta 1 kelime)'),
    # blok 20
    ('شرد', 'dağıtma, ürkütüp kaçırma (şerrid, korpusta 1 kelime)'),
]

def nfc(s): return unicodedata.normalize('NFC', s)
korpus = {nfc(k): k for k in env}

eklendi, bulunamadi = [], []
for ara, tr in ISTEK:
    k = korpus.get(nfc(ara))
    if k is None:
        bulunamadi.append(ara); continue
    if k in kt: continue
    kt[k] = tr
    eklendi.append((k, tr))

json.dump(kt, open('kok_turkce.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, sort_keys=True)
print("eklenen:", len(eklendi))
for k, v in eklendi: print("  ", k, "->", v)
print("bulunamayan:", bulunamadi)
assert not bulunamadi, "NFC eşleşmesi yok — koşu DURDU"
print("toplam kök:", len(kt))
