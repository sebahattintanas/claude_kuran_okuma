#!/usr/bin/env python3
"""Aile 3 Aşama 1 — K7 "liste ayetleri çıkarılmış" kolu için liste ayetleri (dilbilimci).

Ölçüt: seçenek (b) (KARARLAR md. 116) + harf-i cer geniş okuması (md. 117). Seçenek (a) ve (c) bu betikte YOK
(seçilmedi, md. 116; taslak-1 sürümünde, 00f83fe9…, karşılaştırma için üretilmişti).

Yalnız kelime / morfoloji düzeyinde çalışır: POS, i'râb (NOM / ACC / GEN), ال, cinsiyet-sayı, bağlaç.
Harf dizisi, harf aralığı, periyot, otokorelasyon, entropi HESAPLAMAZ; Aile 3 / T3 çıktılarını okumaz.

Girdi : veri/morph.txt (+ tablolar/morph_duzeltme.json üst katmanı, cikar → yaz; her düzeltme assert'le doğrulanır),
        veri/kuran_veri.json (yalnız Arapça örnek metni kopyalamak için),
        tablolar/esma_listesi.json (yalnız `tur` bilgi etiketi için; listeye girişi etkilemez).
Çıktı : tablolar/aile3_k7_liste.json
Rastgelelik yok → tohum / PYTHONHASHSEED gerekmez (çıktı deterministiktir).

Kullanım: python3 betikler/aile3_k7_liste.py [DEPO_KOKU]   (varsayılan kök betiğin konumundan türetilir)
"""
import hashlib, json, os, re, sys, unicodedata
from collections import OrderedDict, Counter

KOK = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # Ö-3
SURUM = 'k7-1.1'
TARIH = '2026-12-08'
GIRDILER = ['veri/morph.txt', 'tablolar/morph_duzeltme.json', 'veri/kuran_veri.json', 'tablolar/esma_listesi.json']


def sha(yol):
    return hashlib.sha256(open(yol, 'rb').read()).hexdigest()


# ---------------------------------------------------------------- morfoloji ham satırları
ham = OrderedDict()                 # token -> (bicim, pos, etiket)
for satir in open(f'{KOK}/veri/morph.txt', encoding='utf-8'):
    satir = satir.rstrip('\n')
    if not satir:
        continue
    yer, bicim, pos, etiket = satir.split('\t')
    assert yer not in ham, yer
    ham[yer] = (bicim, pos, etiket)

# ---------------------------------------------------------------- üst katman (Ö-4: her düzeltme uygulanmalı, kayıt morph ile eşleşmeli)
duz = {}
for x in json.load(open(f'{KOK}/tablolar/morph_duzeltme.json', encoding='utf-8'))['duzeltmeler']:
    duz.setdefault(x['token'], []).append(x)
uygulanan = 0
for tok, liste_d in duz.items():
    assert tok in ham, f'üst katman: token morph\'ta yok: {tok}'
    bicim, pos, etiket = ham[tok]
    assert liste_d[0]['etiket'] == etiket, f'üst katman: etiket morph ile eşleşmiyor: {tok}'
    assert liste_d[0]['bicim'] == bicim, f'üst katman: biçim morph ile eşleşmiyor: {tok}'
    for d in liste_d:
        assert d['cikar'] in etiket, f'üst katman: cikar bulunamadı: {tok}'
        etiket = etiket.replace(d['cikar'], d['yaz'], 1)
        uygulanan += 1
    ham[tok] = (bicim, pos, etiket)
TOPLAM_DUZ = sum(len(v) for v in duz.values())
assert uygulanan == TOPLAM_DUZ

kelimeler = OrderedDict()          # (s, a) -> [ [seg, ...], ... ] (kelime sırasıyla)
for yer, (bicim, pos, etiket) in ham.items():
    s, a, w, g = map(int, yer.split(':'))
    ayet = kelimeler.setdefault((s, a), [])
    while len(ayet) < w:
        ayet.append([])
    ayet[w - 1].append({'bicim': bicim, 'pos': pos, 'et': etiket.split('|')})


def lem(et):
    for t in et:
        if t.startswith('LEM:'):
            return t[4:]
    return ''


# ---------------------------------------------------------------- Arapça lemma sabitleri: morph'tan kopya (Z-1; elle yazılmaz)
LEMMA_KUMESI = {lem(v[2].split('|')) for v in ham.values()} - {''}


def kopya(adres, bas):
    """Morph'taki belirli bir token'ın LEM değerini NFC ile kopyalar; etiketin ilk alanı `bas` olmalı."""
    et = ham[adres][2].split('|')
    assert et[0] == bas, (adres, et)
    l = lem(et)
    assert l == unicodedata.normalize('NFC', l)
    return l


VAV = kopya('1:5:3:1', 'CONJ')          # وَ  (CONJ|PREF)
FA = kopya('2:18:4:1', 'CONJ')          # فَ  (CONJ|PREF)
EV = kopya('2:19:1:1', 'CONJ')          # أَوْ (ayrı yazılan)
SUMME = kopya('2:28:7:1', 'CONJ')       # ثُمَّ (ayrı yazılan; morph lemması ثُمّ)
EM = kopya('2:6:7:1', 'CONJ')           # أَمْ (ayrı yazılan)
KASEM_VAV = kopya('4:65:2:1', 'P')      # kasem vâvı (P|PREF|LEM:و)

ONEK_BAGLAC = {VAV, FA}
BAGIMSIZ_BAGLAC = {EV, SUMME, EM}
ARAPCA_LEMMA_SABITLERI = ONEK_BAGLAC | BAGIMSIZ_BAGLAC | {KASEM_VAV}
assert ARAPCA_LEMMA_SABITLERI <= LEMMA_KUMESI, ARAPCA_LEMMA_SABITLERI - LEMMA_KUMESI   # tam eşleme
# her sabit morph'ta beklenen etiketle gerçekten geçiyor mu (sayım > 0)
_gecis = Counter()
for v in ham.values():
    et = v[2].split('|')
    if et[0] == 'CONJ':
        _gecis[('CONJ', 'PREF' in et, lem(et))] += 1
    elif et[0] == 'P' and 'PREF' in et and lem(et) == KASEM_VAV:
        _gecis['kasem'] += 1
for l in ONEK_BAGLAC:
    assert _gecis[('CONJ', True, l)] > 0, l
for l in BAGIMSIZ_BAGLAC:
    assert _gecis[('CONJ', False, l)] > 0, l
assert _gecis['kasem'] > 0

DURUM = ('NOM', 'ACC', 'GEN')
SIFAT = ('ADJ', 'ACT_PCPL', 'PASS_PCPL')
ISIM_DISI = ('PRON', 'REL', 'DEM', 'T', 'LOC', 'COND', 'INTG')


def gn(et):
    for t in et:
        if t in ('M', 'F', 'MS', 'FS', 'MD', 'FD', 'MP', 'FP', 'P'):
            return {'M': 'MS', 'F': 'FS'}.get(t, t)
    return ''


def zamir_ekli_harf(segs):
    """md. 117 geniş okuma: kelime = bir harf-i cer segmenti (etiket P; ayrı yazılan ya da ب / ل / ك öneki) + yalnız zamir segment(ler)i (PRON).
    Morph ayrı yazılan harfte zamiri PRON|SUFF (عَلَيْهَا), önek biçiminde PRON (SUFF'suz; لَهُمْ، بِهِ) etiketler; ikisi de sayılır (denetim K7-2 Z-5)."""
    harf = [sg for sg in segs if sg['pos'] == 'P' and sg['et'][0] == 'P']
    ek = [sg for sg in segs if sg['pos'] == 'N' and 'PRON' in sg['et']]
    return len(harf) == 1 and len(ek) >= 1 and len(harf) + len(ek) == len(segs) and lem(harf[0]['et']) != KASEM_VAV


def kelime_ozellik(segs):
    """Bir kelimenin bağlaç öneki, isim çekirdeği, durumu vb."""
    o = {'baglac': None, 'isim': False, 'durum': None, 'ال': False, 'onek_harf': False,
         'fiil': any(sg['pos'] == 'V' for sg in segs), 'sifat': False, 'pn': False,
         'lem': '', 'gn': '', 'harf_kelimesi': False, 'harf_zamirli': False, 'bagimsiz_baglac': None, 'yemin': False}
    for sg in segs:
        et = sg['et']
        if sg['pos'] == 'P' and 'PREF' in et:
            if et[0] == 'CONJ' and lem(et) in ONEK_BAGLAC:
                o['baglac'] = lem(et)
            elif et[0] == 'P' and lem(et) == KASEM_VAV:
                o['yemin'] = True                      # kasem vâvı (morph: P|PREF|LEM:و)
            elif et[0] == 'DET':
                o['ال'] = True
            elif et[0] == 'P':
                o['onek_harf'] = True                  # ب / ل / ك harf-i cer öneki
            continue                                   # REM / CIRC / SUP / RSLT / CAUS / COM … önekleri atlanır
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
            o['harf_kelimesi'] = True                  # ayrı yazılan eksiz harf-i cer (مِن، فِي، عَلَى …)
    elif not o['baglac'] and zamir_ekli_harf(segs):
        o['harf_zamirli'] = True                       # md. 117: zamir ekli harf-i cer (عَلَيْهَا)
    return o


# ---------------------------------------------------------------- ölçüt (b) + md. 117
P_B = dict(baglaclar=ONEK_BAGLAC, ara=2, N=4)

OLCUT_METNI = (
    "Seçenek (b) (md. 116) + harf-i cer geniş okuması (md. 117). "
    "[1. Öğe] Öğe, isim çekirdekli bir kelimedir: kelimenin önekler atlandıktan sonraki ilk segmenti morph'ta N etiketli, i'râb durumu (NOM / ACC / GEN) taşıyan "
    "ve PRON, REL, DEM, T, LOC, COND, INTG etiketlerinden hiçbirini taşımayan bir isimdir. Zamir, ism-i mevsûl, işaret ismi, zaman / mekân zarfı, şart ve soru isimleri öğe olamaz. "
    "Öğenin durumu bu segmentin morfolojik durumudur; \"aynı durum\" morfolojik durum eşitliğidir, atıf düzeyi değildir. "
    "[2. Bağlaç] Bağlaç yalnız morph'ta CONJ etiketli kelime ya da önektir: CONJ etiketli و / ف öneki ve ayrı yazılan CONJ kelimeleri أَو، ثُمّ، أَم. "
    "REM, CIRC, SUP, RSLT, CAUS, COM vb. etiketli و / ف önekleri (ve öteki bütün önekler: ال, ب / ل / ك harf-i cer öneki, vurgu / soru önekleri) bağlaç sayılmaz; "
    "atlanır ve kelime kalan segmentlerine göre öğe, bağımlı kelime ya da kesici olur (bu yüzden böyle bir kelime dizi başı da olabilir: 2:215, 59:7). "
    "[3. Dizi] Dizi bir öğeyle başlar; sonraki her öğe ilk öğeyle aynı durumdadır ve şu üç yoldan biriyle bağlanır: "
    "(i) CONJ و / ف önekiyle; (ii) hemen önündeki ayrı yazılmış أَو / ثُمّ / أَم kelimesiyle — bağlaç kelimesinden hemen sonraki kelime bağlaç öneki taşımayan, aynı durumda bir öğe olmalıdır, değilse dizi kesilir; "
    "(iii) bağlaçsız sıfat dizisi: kelime bir önceki öğeye bitişikse (son öğeden beri bağımlı kelime girmemişse), kendisi ve önceki öğe sıfat sınıfındaysa "
    "(ADJ / ACT_PCPL ism-i fâil / PASS_PCPL ism-i mef'ûl), ال durumları aynıysa ve cinsiyet-sayı etiketleri aynı ve boş değilse (59:23, 9:112, 66:5 türü). "
    "[4. Bağımlı kelime] İki öğe arasında en çok 2 bağımlı kelime bulunabilir (sayaç her yeni öğede sıfırlanır; bağlaç kelimesi bağımlı sayılmaz). Bağlaç öneki taşımayan şu kelimeler bağımlıdır: "
    "(a) durumu GEN olan her isim (tamlayan da, harf-i cer önekiyle mecrûr isim de: 5:97 لِّلنَّاسِ، 9:112 بِٱلْمَعْرُوفِ); "
    "(b) dizinin durumunda sıfat sınıfı isim; (c) ayrı yazılmış harf-i cer: eksiz tek kelime (مِن، فِي، عَنِ) ya da yalnız zamir eki taşıyan harf-i cer "
    "(عَلَيْهَا، لَهُمْ، بِهِ — md. 117 geniş okuma; 9:60 bu yüzden içeride). "
    "[5. Öncelik] Bağlaçsız sıfat kuralının (3-iii) şartlarını tutan kelime öğedir, bağımlı sayılmaz (2:125 / 22:26 ٱلرُّكَّعِ ٱلسُّجُودِ iki öğe). "
    "[6. Kesme] Şunlardan biri diziyi keser: fiil segmenti içeren kelime; kasem vâvı (morph P|PREF|LEM:و) taşıyan kelime (dizinin içinde keser; isim çekirdeği öğe olabiliyorsa dizi başı olabilir); CONJ و / ف önekli olup öğe olamayan kelime "
    "(isim çekirdeği yok ya da durumu farklı); ayrı yazılmış ve kümede olmayan CONJ kelimesi (بَل); art arda iki ayrı bağlaç kelimesi; bağımlı sayısını 2'nin üstüne çıkaracak kelime; "
    "öğe ya da bağımlı olmayan öteki her kelime (zamir, mevsûl, işaret ismi, olumsuzluk / istisna / öteki edatlar, durumu farklı ve sıfat olmayan isim). "
    "[7. Karar] Dizi ayetin her olası başlangıç öğesinden aranır ve ayet sınırını geçmez; ayetin en uzun dizisi en az 4 öğeyse ayetin tamamı liste ayetidir "
    "(§9.2 ortak kural 2: kesimli kol). Morfoloji `veri/morph.txt` + `tablolar/morph_duzeltme.json` üst katmanıdır.")


def zincirler(oz, p, harf_zamirli=True):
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
                if bekleyen:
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
            if (ara == 0 and w['isim'] and w['durum'] == C and w['sifat'] and son['sifat']
                    and w['ال'] == son['ال'] and w['gn'] == son['gn'] and w['gn']):
                ogeler.append(j); bag['bağlaçsız'] += 1; j += 1
                continue
            bagimli = (w['isim'] and (w['durum'] == 'GEN' or (w['sifat'] and w['durum'] == C))) or \
                      w['harf_kelimesi'] or (harf_zamirli and w['harf_zamirli'])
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


def tur(oz, idx):
    k = [oz[i] for i in idx]
    if sum(x['lem'] in esma for x in k) * 2 >= len(k):
        return 'esmâ / ilâhî sıfat dizisi'
    if sum(x['pn'] for x in k) * 2 >= len(k):
        return 'özel isim dizisi'
    if sum(x['sifat'] for x in k) * 2 >= len(k):
        return 'nitelik dizisi (sıfat / ism-i fâil)'
    return 'isim dizisi'


def gerekce(oz, idx, bag, p):
    C = oz[idx[0]]['durum']
    b = ', '.join(f'{k} ×{v}' for k, v in sorted(bag.items()))
    return f"{len(idx)} öğe, hepsi {C}; bağlaçlar: {b or '—'}; öğe arası en çok {p['ara']} bağımlı kelime"


# ---------------------------------------------------------------- uygula
ozellik = {k: [kelime_ozellik(w) for w in v] for k, v in kelimeler.items()}

kayit = []
uzunluk = {}
dar = []                                   # md. 117 (a) dar okuma: yalnız denetim assert'i için
for (s, a), oz in ozellik.items():
    n, idx, bag = zincirler(oz, P_B)
    uzunluk[(s, a)] = n
    if zincirler(oz, P_B, harf_zamirli=False)[0] >= P_B['N']:
        dar.append(f'{s}:{a}')
    if n >= P_B['N']:
        orn, kay = ornek(s, a, idx, kelimeler[(s, a)])
        kayit.append(OrderedDict([
            ('ayet', f'{s}:{a}'), ('tur', tur(oz, idx)), ('oge_sayisi', n),
            ('ornek_ar', orn), ('ornek_kaynak', kay), ('gerekce', gerekce(oz, idx, bag, P_B))]))

kimlikler = [r['ayet'] for r in kayit]
# md. 117 denetimi: geniş okuma = 68 ayet; dar okumadan (67) farkı yalnız 9:60
assert len(dar) == 67, len(dar)
assert set(dar) <= set(kimlikler), sorted(set(dar) - set(kimlikler))
assert sorted(set(kimlikler) - set(dar)) == ['9:60'], sorted(set(kimlikler) - set(dar))
assert len(kimlikler) == 68 == len(set(kimlikler))
BEKLENEN_OZET = '52b0cfbc543a6b7a5fad4b7b62fc75092a62248c07ac290260227ac084a3a976'   # k7-1.0 listesi (denetim K7-2: Z-5 listeyi değiştirmemeli)

esik = OrderedDict((f'N>={k}', sum(1 for v in uzunluk.values() if v >= k)) for k in (3, 4, 5, 6, 8))
liste_ozeti = hashlib.sha256('\n'.join(kimlikler).encode('utf-8')).hexdigest()
assert liste_ozeti == BEKLENEN_OZET, liste_ozeti

# SINIR ve OLCUT_METNI içindeki Arapça dizeler yalnız açıklama / örnektir, mantıkta kullanılmaz; kelimeler kuran_veri.json ya da morph.txt biçimlerinden kopyadır.
SINIR = OrderedDict([
    ('4:75', "سَبِيلِ dizi başı; iki atıf düzeyi karışık; gerçek paralel dizi ٱلرِّجَالِ وَٱلنِّسَآءِ وَٱلْوِلْدَٰنِ = 3"),
    ('3:190', "iki ikili (ٱلسَّمَٰوَٰتِ وَٱلْأَرْضِ / ٱلَّيْلِ وَٱلنَّهَارِ) ve خَلْقِ … وَٱخْتِلَٰفِ; 4 öğe iki düzeyden"),
    ('66:4', "جِبْرِيلُ (و + جِبْرِيلُ, morph 66:4:15:2 biçimi) atfı tartışmalı"),
    ('24:26', "dört isim cümlesi; isim listesi değil"),
    ('6:99', "وَغَيْرَ öğe sayılıyor"),
    ('6:141', "وَغَيْرَ öğe sayılıyor"),
    ('9:70', "dizi başı sahte (مِن قَبْلِهِمْ); öğe sayısı tesadüfen doğru"),
    ('7:54', "حَثِيثًا (hâl) dizi başı; gerçek dizi 3"),
    ('2:155', "بِشَىْءٍ dizi başı; iki atıf düzeyi karışır"),
    ('5:97', "ٱلْحَرَامَ dizi başı; قِيَٰمًا ACC sıfat sayılıp bağımlı olur; sayı gerçek ma'tûf sayısıyla aynı (4)"),
    ('4:23', "eksik sayım: ٱلَّٰتِىٓ أَرْضَعْنَكُمْ diziyi keser (8 sayılır, gerçek ≈ 13); listeye giriş etkilenmez"),
    ('5:3', "eksik sayım: وَمَآ أُهِلَّ diziyi böler (4 sayılır); listeye giriş etkilenmez"),
    ('2:125', "ٱلرُّكَّعِ ٱلسُّجُودِ bağlaçsız iki öğe (ٱلسُّجُود morph'ta ADJ); sıfat okumasıyla dizi 3'e iner"),
    ('22:26', "ٱلرُّكَّعِ ٱلسُّجُودِ bağlaçsız iki öğe (ٱلسُّجُود morph'ta ADJ); sıfat okumasıyla dizi 3'e iner"),
    ('9:60', "öğe sayısı 4: قُلُوبُهُمْ (NOM) diziyi keser; gerçek sayım 8 sınıf; giriş etkilenmez (md. 117 ile giren tek ayet)"),
    ('11:24', "`tur` etiketi 'esmâ' (lemma eşleşmesi) yanlış; temsil dizisi. Girişi etkilemez"),
])

cikti = OrderedDict([
    ('_meta', OrderedDict([
        ('ad', 'Aile 3 Aşama 1 — K7 liste ayetleri'),
        ('durum', 'donma adayı (k7-1.1). Donmuş sayılması yalnız KARARLAR\'daki dondurma kararı ve ön-kayıt parmak izindeki bu dosyanın SHA256\'sı ile olur; bu alan dondurmadan sonra da değişmez.'),
        ('dondurma', None),
        ('dondurma_notu', 'null = dondurma kararı yok. Dondurma kaydı (KARARLAR md. no, tarih, parmak izi) yönetici / kullanıcı kararıyla ön-kayıtta tutulur; bu dosya değiştirilmez.'),
        ('surum', SURUM), ('tarih', TARIH),
        ('secim', 'b + md. 117 geniş okuma (kullanıcı)'),
        ('kullanici_sozu', OrderedDict([('md. 116', '(b) Orta — 67 ayet'), ('md. 117', '(b) Geniş okuma — 68 ayet')])),
        ('dayanak', 'ONKAYIT_aile3_asama1.md §9.1 madde 3, §9.2 K7; KARARLAR md. 111, md. 116, md. 117; denetim rapor_aile3_k7_1.md (Z-1…Z-3, Ö-1, Ö-3, Ö-4), rapor_aile3_k7_2.md (Z-5, Z-6, Ö-2, Ö-7, Ö-8)'),
        ('uretici', 'betikler/aile3_k7_liste.py (dilbilimci)'),
        ('betik_sha256', sha(os.path.abspath(__file__))),
        ('girdi_sha256', OrderedDict((g, sha(f'{KOK}/{g}')) for g in GIRDILER)),
        ('girdi_rolleri', OrderedDict([
            ('veri/morph.txt', 'morfoloji (değiştirilmedi)'),
            ('tablolar/morph_duzeltme.json', f'üst katman, cikar → yaz; {uygulanan}/{TOPLAM_DUZ} düzeltme uygulandı (assert)'),
            ('veri/kuran_veri.json', 'yalnız ornek_ar kopyası'),
            ('tablolar/esma_listesi.json', 'yalnız tur bilgi etiketi')])),
        ('korluk', "Yalnız kelime / morfoloji düzeyi (POS, i'râb, ال, cinsiyet-sayı, bağlaç). Harf istatistiği hesaplanmadı; aile3_t3.py ve ciktilar/aile3/ okunmadı."),
        ('rastgelelik', 'yok — tohum / PYTHONHASHSEED gerekmez'),
        ('olcut', OLCUT_METNI),
        ('arapca_lemma_sabitleri', "morph token'larından NFC kopya (Z-1): و 1:5:3:1, ف 2:18:4:1, أَو 2:19:1:1, ثُمّ 2:28:7:1, أَم 2:6:7:1, kasem و 4:65:2:1; "
                                   "hepsi morph lemma kümesinde tam eşleşir (assert)"),
        ('ayet_sayisi', len(kayit)),
        ('liste_kimlik_ozeti', OrderedDict([
            ('sha256', liste_ozeti),
            ('tanim', "sha256( liste[*].ayet kimliklerinin mushaf sırasıyla '\\n' ile birleştirilmiş UTF-8 metni; sonda satır sonu yok )")])),
        ('kolun_okuyacagi_alan', 'liste[*].ayet'),
        ('md117_denetimi', 'dar okuma (zamir ekli harf-i cer keser) 67 ayet = taslak-1 listesi; geniş okuma 68; fark yalnız 9:60 (betik içi assert)'),
        ('esik_duyarlilik_ayet_sayisi', esik),
        ('tur_notu', '`tur` alanı bilgidir, ölçüt değildir; listeye girişi etkilemez (11:24 yanlış etiket).'),
        ('tur_dagilimi', dict(sorted(Counter(r['tur'] for r in kayit).items()))),
        ('bilinen_sinir_vakalari', SINIR),
        ('secilmeyen_secenekler', "seçilmedi, md. 116 — kol okumaz: (a) dar, 24 ayet; (c) geniş + yemin dizileri, 113 ayet. "
                                  "Bu dosyada yok; kalıcı kaynak: git 9f3cbe78, tablolar/aile3_k7_liste_TASLAK.json, SHA256 fc097bb315cd4f545be4b1e3e2bc0f595abf655b6baf39f89cc199579f131a51 (taslak-1)."),
        ('not', 'Ayet bütünüyle çıkarılır (§9.2 ortak kural 2: kesimli kol). oge_sayisi / gerekce / ornek_ar bilgi alanlarıdır.'),
    ])),
    ('liste', kayit),
])
yol = f'{KOK}/tablolar/aile3_k7_liste.json'
with open(yol, 'w', encoding='utf-8') as f:
    json.dump(cikti, f, ensure_ascii=False, indent=1)
    f.write('\n')
print(len(kayit), liste_ozeti)
print(json.dumps(esik, ensure_ascii=False))
