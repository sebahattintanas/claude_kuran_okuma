#!/usr/bin/env python3
"""Aile 3 Aşama 1 — K7 "liste ayetleri çıkarılmış" kolu için liste ayeti TASLAĞI (dilbilimci).

Yalnız kelime / morfoloji düzeyinde çalışır: POS, i'râb (NOM / ACC / GEN), ال, cinsiyet-sayı, bağlaç.
Harf dizisi, harf aralığı, periyot, otokorelasyon, entropi HESAPLAMAZ; Aile 3 / T3 çıktılarını okumaz.

Girdi : veri/morph.txt (+ tablolar/morph_duzeltme.json üst katmanı, cikar → yaz),
        veri/kuran_veri.json (yalnız Arapça örnek metni kopyalamak için),
        tablolar/esma_listesi.json (yalnız liste TÜRÜ etiketi için).
Çıktı : tablolar/aile3_k7_liste_TASLAK.json
Rastgelelik yok → tohum / PYTHONHASHSEED gerekmez (çıktı deterministiktir; sözlükler sıralı yazılır).

Kullanım: python3 betikler/aile3_k7_liste.py   (depo kökünden)
"""
import json, re, sys, unicodedata
from collections import OrderedDict, Counter

KOK = sys.argv[1] if len(sys.argv) > 1 else '.'
SURUM = 'taslak-1'
TARIH = '2026-12-08'

# ---------------------------------------------------------------- morfoloji
duz = {}
for x in json.load(open(f'{KOK}/tablolar/morph_duzeltme.json', encoding='utf-8'))['duzeltmeler']:
    duz.setdefault(x['token'], []).append(x)

kelimeler = OrderedDict()          # (s, a) -> [ [seg, ...], ... ] (kelime sırasıyla)
for satir in open(f'{KOK}/veri/morph.txt', encoding='utf-8'):
    satir = satir.rstrip('\n')
    if not satir:
        continue
    yer, bicim, pos, etiket = satir.split('\t')
    for d in duz.get(yer, []):
        if d['cikar'] in etiket:
            etiket = etiket.replace(d['cikar'], d['yaz'], 1)
    s, a, w, g = map(int, yer.split(':'))
    ayet = kelimeler.setdefault((s, a), [])
    while len(ayet) < w:
        ayet.append([])
    ayet[w - 1].append({'bicim': bicim, 'pos': pos, 'et': etiket.split('|')})

DURUM = ('NOM', 'ACC', 'GEN')
SIFAT = ('ADJ', 'ACT_PCPL', 'PASS_PCPL')
ISIM_DISI = ('PRON', 'REL', 'DEM', 'T', 'LOC', 'COND', 'INTG')
BAGIMSIZ_BAGLAC = {'أَو', 'ثُمَّ', 'أَم'}       # ayrı yazılan bağlaç kelimeleri (seçenek b)


def lem(et):
    for t in et:
        if t.startswith('LEM:'):
            return t[4:]
    return ''


def gn(et):
    for t in et:
        if t in ('M', 'F', 'MS', 'FS', 'MD', 'FD', 'MP', 'FP', 'P'):
            return {'M': 'MS', 'F': 'FS'}.get(t, t)
    return ''


def kelime_ozellik(segs):
    """Bir kelimenin bağlaç öneki, isim çekirdeği, durumu vb."""
    o = {'baglac': None, 'isim': False, 'durum': None, 'ال': False, 'onek_harf': False,
         'fiil': any(sg['pos'] == 'V' for sg in segs), 'sifat': False, 'pn': False,
         'lem': '', 'gn': '', 'harf_kelimesi': False, 'bagimsiz_baglac': None, 'yemin': False}
    for sg in segs:
        et = sg['et']
        if sg['pos'] == 'P' and 'PREF' in et:
            if et[0] == 'CONJ' and lem(et) in ('و', 'ف'):
                o['baglac'] = lem(et)
            elif et[0] == 'P' and lem(et) == 'و':
                o['yemin'] = True                      # kasem vâvı (morph: P|PREF|LEM:و)
            elif et[0] == 'DET':
                o['ال'] = True
            elif et[0] == 'P':
                o['onek_harf'] = True                  # ب / ل / ك harf-i cer öneki
            continue
        if sg['pos'] == 'N' and not o['isim']:
            if any(t in ISIM_DISI for t in et) or not any(t in DURUM for t in et):
                break
            o['isim'] = True
            o['durum'] = next(t for t in et if t in DURUM)
            o['sifat'] = any(t in SIFAT for t in et)
            o['pn'] = 'PN' in et
            o['lem'] = lem(et)
            o['gn'] = gn(et)
        break
    if len(segs) == 1 and segs[0]['pos'] == 'P':
        et = segs[0]['et']
        if et[0] == 'CONJ' and lem(et) in BAGIMSIZ_BAGLAC:
            o['bagimsiz_baglac'] = lem(et)
        elif et[0] == 'P':
            o['harf_kelimesi'] = True                  # ayrı yazılan harf-i cer (مِن، فِي، عَلَى …)
    return o


# ---------------------------------------------------------------- seçenekler
SECENEK = OrderedDict([
    ('a', dict(ad='DAR — yalnız و ile bağlanmış, aynı i\'râb durumunda eş öğeler',
               baglaclar={'و'}, bagimsiz=False, baglacsiz=False, ara=1, harf_ara=False, N=5)),
    ('b', dict(ad='ORTA — و / ف / أو / ثم / أم ya da bağlaçsız sıfat dizisi; aynı i\'râb durumu',
               baglaclar={'و', 'ف'}, bagimsiz=True, baglacsiz=True, ara=2, harf_ara=True, N=4)),
    ('c', dict(ad='GENİŞ — (b) + ayetler arası yemin dizileri (her ayet bir öğe)',
               baglaclar={'و', 'ف'}, bagimsiz=True, baglacsiz=True, ara=2, harf_ara=True, N=4,
               yemin=True)),
])

OLCUT_METNI = {
    'a': ("Ayette, aynı i'râb durumunda (NOM / ACC / GEN) en az 5 isim öğesinin art arda sayıldığı bir dizi varsa ayet liste ayetidir. "
          "Öğe = isim çekirdekli kelime (zamir, ism-i mevsûl, işaret ismi, zarf hariç). İlk öğeden sonraki her öğe و (CONJ) önekiyle başlar. "
          "İki öğe arasında en çok 1 bağımlı kelime olabilir: tamlayan (GEN isim) ya da aynı durumda sıfat. "
          "Fiil, başka bağlaç, ayrı yazılmış harf-i cer veya durumu farklı bir bağlaçlı kelime diziyi keser."),
    'b': ("Ayette, aynı i'râb durumunda en az 4 isim öğesinin art arda sayıldığı bir dizi varsa ayet liste ayetidir. "
          "İlk öğeden sonraki her öğe ya bağlaçla (و / ف öneki ya da ayrı yazılan أو / ثم / أم) başlar ya da bağlaçsızdır; "
          "bağlaçsız öğe yalnız bir önceki öğeye bitişikse, ikisi de sıfat sınıfındaysa (ADJ / ism-i fâil / ism-i mef'ûl) ve ال durumu ile "
          "cinsiyet-sayısı aynıysa sayılır (esmâ dizisi 59:23, 9:112, 66:5 türü). İki öğe arasında en çok 2 bağımlı kelime olabilir: "
          "tamlayan (GEN isim), aynı durumda sıfat, ayrı yazılmış harf-i cer. Fiil, başka bağlaç veya durumu farklı bağlaçlı kelime diziyi keser."),
    'c': ("(b) ölçütü + yemin dizileri: kasem vâvıyla başlayan bir ayet (morph P|PREF|LEM:و; ya da sûrenin 1. ayeti و + GEN isimle başlıyorsa; ya da ayette "
          "قسم kökünden 1. tekil fiil varsa) ve onu izleyen, و / ف bağlacı + GEN isim (ya da mevsûl / işaret ismi) ile başlayan ardışık ayetler; dizi en az 3 ayetse "
          "dizideki bütün ayetler liste ayetidir (her ayet bir öğe)."),
}


def zincirler(oz, p):
    """Ayetin bütün başlangıç noktalarından en uzun eş-öğe dizisini döndürür: (öğe sayısı, [kelime indisleri], bağlaç sayacı)."""
    en = (0, [], Counter())
    n = len(oz)
    for i in range(n):
        if not oz[i]['isim']:
            continue
        C = oz[i]['durum']
        ogeler = [i]
        bag = Counter()
        ara = 0
        bekleyen = None                       # ayrı yazılmış bağlaç kelimesi
        j = i + 1
        while j < n:
            w = oz[j]
            son = oz[ogeler[-1]]
            if w['bagimsiz_baglac']:
                if not p['bagimsiz'] or bekleyen:
                    break
                bekleyen = w['bagimsiz_baglac']
                j += 1
                continue
            if bekleyen:
                if w['isim'] and w['durum'] == C and not w['baglac']:
                    ogeler.append(j); bag[bekleyen] += 1; ara = 0; bekleyen = None; j += 1
                    continue
                break
            if w['baglac']:
                if w['baglac'] in p['baglaclar'] and w['isim'] and w['durum'] == C:
                    ogeler.append(j); bag[w['baglac']] += 1; ara = 0; j += 1
                    continue
                break
            if w['fiil'] or w['yemin']:
                break
            if (p['baglacsiz'] and ara == 0 and w['isim'] and w['durum'] == C and w['sifat'] and son['sifat']
                    and w['ال'] == son['ال'] and w['gn'] == son['gn'] and w['gn']):
                ogeler.append(j); bag['bağlaçsız'] += 1; j += 1
                continue
            bagimli = (w['isim'] and (w['durum'] == 'GEN' or (w['sifat'] and w['durum'] == C))) or \
                      (p['harf_ara'] and w['harf_kelimesi'])
            if bagimli and ara < p['ara']:
                ara += 1; j += 1
                continue
            break
        if len(ogeler) > en[0]:
            en = (len(ogeler), ogeler, bag)
    return en


# ---------------------------------------------------------------- Arapça metin (yalnız kopya)
kv = json.load(open(f'{KOK}/veri/kuran_veri.json', encoding='utf-8'))
VAKF = re.compile(r'^[ۖ-ۭ۞۩]+$')
ar_kelime = {}
for su in kv['sureler']:
    for ay in su['ayetler']:
        t = ay['ar'].replace('﻿', '').split()
        ar_kelime[(su['no'], ay['no'])] = [x for x in t if not VAKF.match(x)]


def ornek(s, a, idx, segs_ayet):
    """Dizinin ilk öğesinden son öğesine kadar olan kelimeler; uzunsa ilk 4 kelime + ' …'. Korpustan kopya."""
    ilk, son = idx[0], idx[-1]
    ak = ar_kelime.get((s, a), [])
    if len(ak) == len(segs_ayet):
        parca = ak[ilk:son + 1]
        kaynak = 'kuran_veri.json ar'
    else:
        parca = [''.join(sg['bicim'] for sg in segs_ayet[k]) for k in range(ilk, son + 1)]
        kaynak = 'morph.txt biçimleri'
    metin = ' '.join(parca[:4]) + (' …' if len(parca) > 4 else '')
    return unicodedata.normalize('NFC', metin), kaynak


esma = set(json.load(open(f'{KOK}/tablolar/esma_listesi.json', encoding='utf-8'))['lemmalar'])


def tur(oz, idx, bag):
    k = [oz[i] for i in idx]
    if sum(x['lem'] in esma for x in k) * 2 >= len(k):
        t = 'esmâ / ilâhî sıfat dizisi'
    elif sum(x['pn'] for x in k) * 2 >= len(k):
        t = 'özel isim dizisi'
    elif sum(x['sifat'] for x in k) * 2 >= len(k):
        t = 'nitelik dizisi (sıfat / ism-i fâil)'
    else:
        t = 'isim dizisi'
    return t


def gerekce(oz, idx, bag, p):
    C = oz[idx[0]]['durum']
    b = ', '.join(f'{k} ×{v}' for k, v in sorted(bag.items()))
    return f"{len(idx)} öğe, hepsi {C}; bağlaçlar: {b or '—'}; öğe arası en çok {p['ara']} bağımlı kelime"


# ---------------------------------------------------------------- yemin dizisi (seçenek c)
def yemin_basi(s, a):
    """Yemin dizisinin ilk ayeti: (i) ayette kasem vâvı + isim taşıyan bir kelime var (morph P|PREF|LEM:و; 74:32 كَلَّا وَٱلْقَمَرِ), ya da
    (ii) sûrenin 1. ayeti و + GEN isimle başlıyor (morph 51:1, 52:1 kasem vâvını CONJ etiketler; araç açığı, md. 54k üst katmanına önerilebilir), ya da
    (iii) ayette قسم kökünden 1. tekil fiil var (لَآ أُقْسِمُ dizileri: 84:16, 90:1 …)."""
    oz = ozellik[(s, a)]
    if not oz:
        return False
    if any(w['yemin'] and w['isim'] for w in oz):
        return True
    if a == 1 and oz[0]['baglac'] == 'و' and oz[0]['isim'] and oz[0]['durum'] == 'GEN':
        return True
    return any(sg['pos'] == 'V' and 'ROOT:قسم' in sg['et'] and '1S' in sg['et'] for w in kelimeler[(s, a)] for sg in w)


def yemin_devami(s, a):
    """Devam ayeti: ilk kelime و / ف (CONJ) + isim segmenti (GEN isim ya da durumsuz mevsûl / işaret ismi: 92:3 وَمَا، 95:3 وَهَٰذَا)."""
    segs = kelimeler[(s, a)][0]
    oz = ozellik[(s, a)][0]
    if oz['baglac'] not in ('و', 'ف'):
        return False
    if oz['isim']:
        return oz['durum'] == 'GEN'
    return any(sg['pos'] == 'N' and ('REL' in sg['et'] or 'DEM' in sg['et']) for sg in segs)


# ---------------------------------------------------------------- uygula
ozellik = {k: [kelime_ozellik(w) for w in v] for k, v in kelimeler.items()}

sonuc = OrderedDict()
esik_duyarlilik = OrderedDict()
for anahtar, p in SECENEK.items():
    kayit = []
    uzunluk = {}
    for (s, a), oz in ozellik.items():
        n, idx, bag = zincirler(oz, p)
        uzunluk[(s, a)] = n
        if n >= p['N']:
            orn, kay = ornek(s, a, idx, kelimeler[(s, a)])
            kayit.append(OrderedDict([
                ('ayet', f'{s}:{a}'), ('tur', tur(oz, idx, bag)), ('oge_sayisi', n),
                ('ornek_ar', orn), ('ornek_kaynak', kay), ('gerekce', gerekce(oz, idx, bag, p))]))
    if p.get('yemin'):
        mevcut = {r['ayet'] for r in kayit}
        anahtarlar = list(ozellik)
        i = 0
        while i < len(anahtarlar):
            s, a = anahtarlar[i]
            oz = ozellik[(s, a)]
            if yemin_basi(s, a):
                dizi = [(s, a)]
                j = i + 1
                while j < len(anahtarlar) and anahtarlar[j][0] == s:
                    if yemin_devami(*anahtarlar[j]):
                        dizi.append(anahtarlar[j]); j += 1
                    else:
                        break
                if len(dizi) >= 3:
                    for (ss, aa) in dizi:
                        if f'{ss}:{aa}' in mevcut:
                            continue
                        orn, kay = ornek(ss, aa, [0, 0], kelimeler[(ss, aa)])
                        kayit.append(OrderedDict([
                            ('ayet', f'{ss}:{aa}'), ('tur', 'yemin dizisi (ayetler arası)'), ('oge_sayisi', len(dizi)),
                            ('ornek_ar', orn), ('ornek_kaynak', kay),
                            ('gerekce', f'{dizi[0][0]}:{dizi[0][1]}–{dizi[-1][1]} yemin dizisi, {len(dizi)} ayet; her ayet bir öğe')]))
                i = j
            else:
                i += 1
        kayit.sort(key=lambda r: tuple(map(int, r['ayet'].split(':'))))
    sonuc[anahtar] = kayit
    esik_duyarlilik[anahtar] = OrderedDict(
        (f'N>={k}', sum(1 for v in uzunluk.values() if v >= k)) for k in (3, 4, 5, 6, 8))

cikti = OrderedDict([
    ('_meta', OrderedDict([
        ('ad', 'Aile 3 Aşama 1 — K7 liste ayetleri (TASLAK)'),
        ('durum', 'DONDURULMADI — kullanıcı ölçüt kararını bekliyor'),
        ('surum', SURUM), ('tarih', TARIH),
        ('uretici', 'betikler/aile3_k7_liste.py (dilbilimci)'),
        ('dayanak', 'ONKAYIT_aile3_asama1.md §9.1 madde 3, §9.2 K7; KARARLAR md. 111'),
        ('korluk', "Yalnız kelime / morfoloji düzeyi (POS, i'râb, ال, cinsiyet-sayı, bağlaç). Harf istatistiği hesaplanmadı; aile3_t3.py ve ciktilar/aile3/ okunmadı."),
        ('girdi', ['veri/morph.txt', 'tablolar/morph_duzeltme.json (cikar → yaz)', 'veri/kuran_veri.json (yalnız örnek metin)',
                   'tablolar/esma_listesi.json (yalnız tür etiketi)']),
        ('rastgelelik', 'yok — tohum / PYTHONHASHSEED gerekmez'),
        ('egilim', 'b'),
        ('olcut', OLCUT_METNI),
        ('secenek_adlari', {k: v['ad'] for k, v in SECENEK.items()}),
        ('ayet_sayisi', {k: len(v) for k, v in sonuc.items()}),
        ('esik_duyarlilik_ayet_sayisi', esik_duyarlilik),
        ('tur_dagilimi', {k: dict(Counter(r['tur'] for r in v)) for k, v in sonuc.items()}),
        ('not', 'Ana liste = egilim anahtarı (b). Öteki seçenekler karşılaştırma içindir. Ayet bütünüyle çıkarılır (§9.2 ortak kural 2: kesimli kol).'),
    ])),
    ('liste', sonuc['b']),
    ('secenek_a', sonuc['a']),
    ('secenek_c', sonuc['c']),
])
yol = f'{KOK}/tablolar/aile3_k7_liste_TASLAK.json'
with open(yol, 'w', encoding='utf-8') as f:
    json.dump(cikti, f, ensure_ascii=False, indent=1)
    f.write('\n')
print({k: len(v) for k, v in sonuc.items()})
print(json.dumps(esik_duyarlilik, ensure_ascii=False))
