# -*- coding: utf-8 -*-
"""k3_hitap.py — K-3 / H1-k2 hitap (nidâ) merkezinin TEK mekanik tanımı (KARARLAR md. 72b, 72s; ONKAYIT_K3_H1k2 §4.3).
ANA TANIM (md. 72s; md. 72b'yi değiştirir) = O ∪ M1. M2 (harfsiz Rab nidâsı) ana tanım DIŞI; ayrı betimleme kolu (kol 7), json'da ayrı alan.
Girdi yalnız veri/morph.txt (ham; md. 72k). Dondurulacak çıktı: tablolar/k3_hitap_kelimeleri.json (parmak listesine girer).

md. 72b tanımı (d) = okuyucu kuralı + M1 + M2; md. 72s ile ana = O + M1, M2 kol 7. Allâhümme içeride.
  O  okuyucu kuralı (sunum/okuyucu/uret.py hitap_kelimeleri ile aynı mantık): VOC bölütlü kelime; o kelimede LEM أَيّ varsa sonraki
     kelime (münâdâ); VOC + بُنَىّ ve sonraki kelimenin gövde lemması آدَم ise o da.
  M1 yâ'sız أَيُّهَا: VOC'suz kelime; N bölütü LEM أَيّ + ACC; ATT|SUFF bölütü (ه). O kuralıyla tutarlı olarak sonraki kelime (münâdâ) da girer.
  M2 harfsiz Rab nidâsı: VOC'suz kelime; N bölütü LEM رَبّ + ACC; PRON|SUFF bölütü 1P ya da 1S. Dışarıda:
     (i) yâ'lı رَبِّى (1S sonekinin yüzeyi ى ile yazılmış; mef'ûl / bedel) — mekanik; md. 72b'nin 6 kelimesiyle birebir olduğu assert edilir;
     (ii) önceki kelime fiil / إِنّ olup Rab'ın mef'ûl / ism-i inne olduğu 2 kelime (25:21:12, 35:34:9) — dilbilimci i'râb kararı (md. 72b), sabit liste;
          "önceki kelime fiil" mekanik olarak uygulanamaz (قالَ رَبِّ ve 2:286 ٱكْتَسَبَتْ ۗ رَبَّنَا nidâdır).
  El kalıntısı (12:29, 12:101, 3:26 مَٰلِكَ, 39:46 فَاطِرَ, 44:18, 12:46 يُوسُفُ) ana tanıma girmez; yalnız betimleme notu (md. 72b, 72s).
Çalıştırma: depo kökünden  PYTHONHASHSEED=0 python3 betikler/k3_hitap.py   (okuyucu uret.py ile farkı da raporlar)"""
import sys, json, hashlib, unicodedata, collections
from pathlib import Path

DEPO = Path(__file__).resolve().parents[1]
nfc = lambda s: unicodedata.normalize('NFC', s)
M2_ILRAB_DISI = {(25, 21, 12), (35, 34, 9)}                                  # md. 72b (dilbilimci i'râb)
M2_YALI_BEKLENEN = {(5, 72), (5, 117), (6, 15), (19, 47), (19, 48), (72, 20)}   # md. 72b

def morph_oku(yol=DEPO / 'veri/morph.txt'):
    W = collections.defaultdict(dict)
    for l in open(yol, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) < 4 or p[0].count(':') != 3: continue
        s, a, w, _ = map(int, p[0].split(':'))
        W[(s, a)].setdefault(w, []).append((nfc(p[1]), p[2], p[3].split('|')))
    return W

def _lem(f): return next((nfc(x[4:]) for x in f if x.startswith('LEM:')), None)

def hitap_kumeleri(W):
    ayy, buny, adem, rab = nfc('أَيّ'), nfc('بُنَىّ'), nfc('آدَم'), nfc('رَبّ')
    O, M1, M2, yali, ilrab = set(), set(), set(), set(), set()
    for (s, a), ay in W.items():
        ks = sorted(ay)
        for i, w in enumerate(ks):
            segs = ay[w]
            voc = any('VOC' in f for _, _, f in segs)
            lems = {_lem(f) for _, _, f in segs}
            sonraki = ay[ks[i + 1]] if i + 1 < len(ks) else None
            if voc:
                O.add((s, a, w))
                if sonraki is not None:
                    govde = next((_lem(f) for _, t, f in sonraki if t == 'N' and _lem(f) and not ({'PRON', 'DET'} & set(f))), None)
                    if ayy in lems or (buny in lems and govde == adem):
                        O.add((s, a, ks[i + 1]))
                continue
            if any(t == 'N' and _lem(f) == ayy and 'ACC' in f for _, t, f in segs) and any('ATT' in f and 'SUFF' in f for _, _, f in segs):
                M1.add((s, a, w))
                if sonraki is not None: M1.add((s, a, ks[i + 1]))
            if any(t == 'N' and _lem(f) == rab and 'ACC' in f for _, t, f in segs):
                suf = [(y, f) for y, _, f in segs if 'PRON' in f and 'SUFF' in f and ('1P' in f or '1S' in f)]
                if not suf: continue
                y, f = suf[0]
                if '1S' in f and y.rstrip('ٓ').endswith('ى'):
                    yali.add((s, a, w)); continue
                if (s, a, w) in M2_ILRAB_DISI:
                    ilrab.add((s, a, w)); continue
                M2.add((s, a, w))
    if {(s, a) for s, a, w in yali} != M2_YALI_BEKLENEN:
        sys.exit('HATA: yâ\'lı رَبِّى kümesi md. 72b listesiyle uyuşmuyor: %s' % sorted(yali))
    if ilrab != M2_ILRAB_DISI:
        sys.exit('HATA: M2 i\'râb dışlama listesindeki kelimeler aday değil: %s' % sorted(M2_ILRAB_DISI - ilrab))
    return dict(O=O, M1=M1, M2=M2, M2_disi_yali=yali, M2_disi_irab=ilrab)

def hitap_kelimeleri(W=None):
    """ANA hitap kelime kümesi (md. 72s): O ∪ M1."""
    K = hitap_kumeleri(W or morph_oku())
    return K['O'] | K['M1']

def hitap_kol7(W=None):
    """kol 7 (betimleme; md. 72s): md. 72b tanımı O ∪ M1 ∪ M2."""
    K = hitap_kumeleri(W or morph_oku())
    return K['O'] | K['M1'] | K['M2']

def okuyucu_ile_karsilastir(O):
    """sunum/okuyucu/uret.py hitap_kelimeleri ile O kümesini karşılaştırır (ham morph, düzeltme yok)."""
    sys.path.insert(0, str(DEPO / 'sunum/okuyucu'))
    import uret
    _, kel, _ = uret.morph_oku(str(DEPO / 'veri/morph.txt'), {})
    U = {tuple(map(int, x.split(':'))) for x in uret.hitap_kelimeleri(kel)}
    return dict(okuyucu=len(U), O=len(O), yalniz_okuyucu=sorted(U - O), yalniz_O=sorted(O - U))

if __name__ == '__main__':
    W = morph_oku(); K = hitap_kumeleri(W)
    ana = K['O'] | K['M1']; kol7 = ana | K['M2']
    ay = lambda X: len({(s, a) for s, a, w in X})
    kar = okuyucu_ile_karsilastir(K['O'])
    rabK = {(s, a, w) for (s, a), d in W.items() for w, segs in d.items() if any(t == 'N' and _lem(f) == nfc('رَبّ') for _, t, f in segs)}
    k = lambda X: ['%d:%d:%d' % t for t in sorted(X)]
    out = {'_meta': dict(karar='KARARLAR md. 72b, 72s', betik='betikler/k3_hitap.py', betik_sha=hashlib.sha256(open(__file__, 'rb').read()).hexdigest(),
                         morph_sha=hashlib.sha256(open(DEPO / 'veri/morph.txt', 'rb').read()).hexdigest(),
                         tanim='ANA (md. 72s): O (okuyucu kuralı) ∪ M1 (yâ\'sız أَيُّهَا + münâdâ); Allâhümme içeride. '
                               'kol 7 (betimleme): ANA ∪ M2 (harfsiz Rab nidâsı; md. 72b tanımı). El kalıntısı yok.',
                         sayilar=dict(ana_kelime=len(ana), ana_ayet=ay(ana), O=len(K['O']), O_ayet=ay(K['O']), M1=len(K['M1']), M1_ayet=ay(K['M1']),
                                      M2=len(K['M2']), M2_ayet=ay(K['M2']), kol7_kelime=len(kol7), kol7_ayet=ay(kol7),
                                      M2_disi_yali=len(K['M2_disi_yali']), M2_disi_irab=len(K['M2_disi_irab']),
                                      hitap_rab_ortak_kelime_ana=len(ana & rabK), hitap_rab_ortak_kelime_kol7=len(kol7 & rabK)),
                         okuyucu_karsilastirma=dict(okuyucu=kar['okuyucu'], O=kar['O'], yalniz_okuyucu=k(kar['yalniz_okuyucu']), yalniz_O=k(kar['yalniz_O'])),
                         el_kalintisi_betimleme='12:29, 12:101, 3:26 مَٰلِكَ, 39:46 فَاطِرَ, 44:18, 12:46 يُوسُفُ (harfsiz münâdâ, PN/aktör) — ana tanıma girmez (md. 72b, 72s)'),
           'kelimeler': k(ana), 'kol7_kelimeler': k(kol7), 'O': k(K['O']), 'M1': k(K['M1']), 'M2': k(K['M2']),
           'M2_disi': dict(yali=k(K['M2_disi_yali']), irab=k(K['M2_disi_irab']))}
    yol = DEPO / 'tablolar/k3_hitap_kelimeleri.json'
    json.dump(out, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(out['_meta']['sayilar'], ensure_ascii=False))
    print('okuyucu karşılaştırması:', out['_meta']['okuyucu_karsilastirma'])
    print('yazıldı:', yol.relative_to(DEPO), hashlib.sha256(open(yol, 'rb').read()).hexdigest())
