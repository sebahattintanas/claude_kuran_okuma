# -*- coding: utf-8 -*-
"""kok_turkce.json'a sûre 7 (A'râf) blokları için yeni kök karşılıkları ekler.
ANAHTAR KURALI: anahtar ELLE YAZILMAZ — kok_envanteri.json içinden NFC
eşlemesiyle bulunup KOPYALANIR."""
import json, unicodedata

env = json.load(open('kok_envanteri.json', encoding='utf-8'))
kt = json.load(open('kok_turkce.json', encoding='utf-8'))

ISTEK = [
    # sûre 7 (A'râf) — blok blok eklenir (2026-11-24); korpus geçişleri kok_envanteri ayet_sayisi ile
    # blok 4
    ('ذأم', "yerme, kınama (ze'm; mez'ûm)"),
    # blok 7
    ('ريش', 'tüy; süs giysisi (rîş)'),
    # blok 16
    ('حثث', 'hızlı, ivedi (hasîs)'),
    # blok 17
    ('نكد', 'kıt, güçlükle çıkan (nekid)'),
    # blok 21
    ('سهل', 'düzlük, ova (sehl)'),
    # blok 33
    ('قمل', 'haşere, bit (qummal; korpusta 1)'),
    ('ضفدع', "kurbağa (dafâdi; korpusta 1)"),
    # blok 38
    ('جرر', 'çekme, sürükleme (yecurru; korpusta 1)'),
    ('شمت', 'düşmanı sevindirme (tuşmit; korpusta 1)'),
    # blok 39
    ('سكت', 'susma, dinme (sekete; korpusta 1)'),
    # blok 42
    ('بجس', 'fışkırma, kaynayıp akma (inbecese; korpusta 1)'),
    # blok 45
    ('نتق', 'sarsıp koparma, yerinden söküp kaldırma (nataqnâ; korpusta 1)'),
    # blok 47
    ('لهث', 'dil sarkıtıp soluma (yelhes; korpusta 2 kelime)'),
    # blok 51
    ('صمت', 'susma (sâmitûn; korpusta 1 kelime)'),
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
