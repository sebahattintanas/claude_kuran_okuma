# -*- coding: utf-8 -*-
"""esma_suzgec.py — ön-kayıt (notlar/ONKAYIT_esma_katmanlari.md) §4.2 `e_suzgec`: otomatik konum süzgeci.
Yalnız morph.txt + esma_listesi.json okur (cwd = calisma). El kararı OKUMAZ. Lemma sabiti yazılmaz; kök anmaları
korpus kök biçimindedir; Allah / Rab lemmaları çapa konumundan alınır.
kullanım: import esma_suzgec; esma_suzgec.karar(s, a, w) → 'ilahi' | 'degil'
          esma_suzgec.tokenlar(s, a) → [(w, lemma)]"""
import re, json, unicodedata, collections
nfc = lambda s: unicodedata.normalize('NFC', s)
HAR = re.compile(r'[ؐ-ًؚ-ٰٟۖ-ۭ]')
isk = lambda s: HAR.sub('', nfc(s)).replace('\u0649', '\u064A')
KOK_KANE, KOK_KEFA, KOK_DUN, KOK_GAYR = 'كون', 'كفي', 'دون', 'غير'
W = collections.defaultdict(dict)
for l in open('morph.txt', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) < 4 or p[0].count(':') != 3: continue
    s, a, w, _ = map(int, p[0].split(':'))
    W[(s, a)].setdefault(w, []).append((p[2], p[3].split('|')))
def lem(f): return next((nfc(x[4:]) for x in f if x.startswith('LEM:')), None)
def kok(f): return next((x[5:] for x in f if x.startswith('ROOT:')), None)
def capa(s, a, w): return next(lem(f) for t, f in W[(s, a)][w] if t == 'N' and lem(f))
ALLAH, RAB = capa(1, 1, 2), capa(1, 2, 3)
EL = [nfc(x) for x in json.load(open('esma_listesi.json', encoding='utf-8'))['lemmalar']]
NLEM = collections.Counter(lem(f) for ay in W.values() for segs in ay.values() for t, f in segs if t == 'N' and lem(f))
SET = set(x for x in EL if x in NLEM)
for x in EL:
    if x not in NLEM:
        ad = [L for L in NLEM if isk(L) == isk(x)]; assert len(ad) == 1; SET.add(ad[0])
assert len(SET) == 72
COGUL = {'MP', 'FP', 'MD', 'FD', 'P', 'D'}
def esma_seg(segs): return next(((t, f) for t, f in segs if t == 'N' and lem(f) in SET), None)
def tokenlar(s, a): return [(w, lem(esma_seg(g)[1])) for w, g in sorted(W[(s, a)].items()) if esma_seg(g)]
def durum(f): return next((x for x in f if x in ('NOM', 'ACC', 'GEN')), None)
def zamir3ms(f): return 'PRON' in f and '3MS' in f
ISLEV = {'PRON', 'REL', 'DEM', 'T', 'LOC', 'COND', 'INTG'}
def icerik(segs): return [f for t, f in segs if t == 'N' and lem(f) and not (set(f) & ISLEV)]
def belirli(segs): return any('DET' in f for t, f in segs)
ISLEV = {'PRON', 'REL', 'DEM', 'T', 'LOC', 'COND', 'INTG'}
def icerik(segs): return [f for t, f in segs if t == 'N' and lem(f) and not (set(f) & ISLEV)]
def belirlilik(segs):
    if any('DET' in f for t, f in segs): return 'bel'
    if any('INDEF' in f for f in icerik(segs)): return 'nek'
    return 'muzaf'
def cer(segs): return any(t == 'P' and 'P' in f for t, f in segs)
def tur(segs):
    """kelimenin süzgeç için türü"""
    adlar = icerik(segs)
    if any(lem(f) == ALLAH for f in adlar): return 'LAFIZ'
    if any(lem(f) == RAB and not (set(f) & COGUL) for f in adlar): return 'RAB'
    if any(t == 'V' for t, f in segs):
        return 'KANE' if any(t == 'V' and kok(f) == KOK_KANE for t, f in segs) else 'FIIL'
    if esma_seg(segs): return 'ESMA'
    if any('NEG' in f for t, f in segs): return 'NEG'
    if any(t == 'P' and 'ACC' in f for t, f in segs):      # inne ailesi
        z = [f for t, f in segs if 'PRON' in f]
        if not z: return 'INNE'
        return 'INNEHU' if any(zamir3ms(f) for f in z) else 'INNE_Z'
    if adlar:
        return 'AD_GEN' if all(durum(f) == 'GEN' for f in adlar) else 'AD'
    if any('PRON' in f for t, f in segs) and not cer(segs):
        if any(zamir3ms(f) for t, f in segs): return 'HUVE'
        return 'ZAMIR12' if any('PRON' in f and any(x[:1] in '12' and x[1:] in ('S', 'MS', 'FS', 'P', 'MP') for x in f) for t, f in segs) else 'ZAMIR'
    if any('REL' in f for t, f in segs): return 'REL'
    if any('DEM' in f for t, f in segs): return 'DEM'
    return 'EDAT'
def geri(ay, w):
    """w'den geriye yürü; ilk belirleyici kelimenin (tür, konum) ikilisi"""
    v = w - 1
    while v >= 1 and v in ay:
        k = tur(ay[v])
        if k == 'FIIL':                                   # 'bi-mâ ta'melûne' türü: harf-i cer + REL + tek fiil
            if tur(ay.get(v - 1, [])) == 'REL' and cer(ay[v - 1]): v -= 2; continue
            return k, v
        if k in ('EDAT', 'AD_GEN', 'INNE', 'KANE'): v -= 1; continue
        return k, v
    return 'BAS', v
def sifat_mi(ay, w, f):
    """ADJ bayraklı token bir önceki adın sıfatı mı: durum ve belirlilik uyumu"""
    g = ay.get(w - 1, []); k = tur(g)
    if k not in ('LAFIZ', 'RAB', 'ESMA', 'AD', 'AD_GEN'): return None
    of = icerik(g)[-1]
    if durum(of) and durum(f) and durum(of) != durum(f): return None
    b, ob = belirlilik(ay[w]), belirlilik(g)
    if k in ('LAFIZ', 'RAB'): return k if b == 'bel' else None
    if k == 'ESMA': return k if b == ob else None
    if not (b == ob and b != 'muzaf'): return None
    if 'ADJ' in of: return sifat_mi(ay, w - 1, f) or k                  # sıfat zinciri: baştaki ada kadar
    return k
def karar(s, a, w): return karar2(s, a, w)[0]
def karar2(s, a, w):
    ay = W[(s, a)]; segs = ay[w]; t, f = esma_seg(segs); b = belirlilik(segs)
    if set(f) & COGUL: return 'degil', 'cogul'
    if 'FS' in f or 'F' in f: return 'degil', 'disil'
    if 'ADJ' in f:                                                       # (iii) sıfat: nitelediği ada bakılır
        k = sifat_mi(ay, w, f)
        if k in ('LAFIZ', 'RAB'): return 'ilahi', 'sifat_ilahi_ad'
        if k == 'ESMA': return karar2(s, a, w - 1)[0], 'sifat_zincir'
        if k: return 'degil', 'sifat_baska_ad'
    cerli = cer(segs) or (cer(ay.get(w - 1, [])) and not any(tt == 'N' for tt, ff in ay.get(w - 1, [])))
    k, v = geri(ay, w)
    if k in ('LAFIZ', 'RAB'):
        d = durum(icerik(ay[v])[-1])
        if any(kok(ff) in (KOK_DUN, KOK_GAYR) for tt, ff in ay.get(v - 1, [])): return 'degil', 'dun_gayr'
        if d == 'GEN':
            if any(tt == 'V' and kok(ff) == KOK_KEFA for x in (v - 1, v - 2) for tt, ff in ay.get(x, [])): return 'ilahi', 'kefa'
            return 'degil', 'ad_GEN_' + k
        if cerli: return 'degil', 'cerli_ad'
        return 'ilahi', 'ad_' + k
    if cerli:
        g = ay.get(w + 1)
        if b == 'nek' and g and esma_seg(g) and 'ADJ' in esma_seg(g)[1] and belirlilik(g) == 'nek' and durum(esma_seg(g)[1]) == durum(f):
            return 'ilahi', 'cerli_cift'                                 # 'min ğafûrin rahîm' türü çift ad
        return 'degil', 'cerli_' + k + '_' + b
    if k in ('HUVE', 'INNEHU'): return 'ilahi', k
    if k == 'ESMA': return karar2(s, a, v)[0], 'zincir'
    if k == 'INNE_Z': return 'ilahi', 'inne_zamir12'                     # 'inneke ente', 'innî' — hitap / tanrısal 1. şahıs
    if b == 'bel' and k in ('FIIL', 'ZAMIR12', 'ZAMIR', 'BAS'): return 'ilahi', 'bagimsiz_bel_' + k   # (iv) belirli bağımsız ad
    if b == 'muzaf' and k == 'BAS': return 'ilahi', 'bas_muzaf'          # ayet başı muzâf ('bedî'u's-semâvât')
    if k == 'AD' and b == 'bel' and durum(f) == 'GEN' and belirlilik(ay[v]) == 'muzaf' and v == w - 1: return 'ilahi', 'izafet_bel'   # (iv) belirli ad muzâfun ileyh ('tenzîlu'l-'azîz')
    return 'degil', 'yok_' + k + '_' + b
