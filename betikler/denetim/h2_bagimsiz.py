# -*- coding: utf-8 -*-
"""h2_bagimsiz.py — H2a / H2b / birlesik H2'nin BAGIMSIZ yeniden yazimi (Denetim 12).
Kaynak: notlar/TANIM_esma_h14.md surum 2, §4 (havuz, tablolar, null, §5 Notu, raporlananlar), §2.3 (p), §2.5 (tohum).
esma_h14.py'den HICBIR sey import etmez. Girdi: ayet duzeyi duz diziler.
  sure  : sure numarasi
  sinif : 0 A, 1 R, 2 AR, 3 E, 4 '0'
  muhur : bool
  ton   : 0 muhursuz, 1 cemal, 2 denge, 3 celal, 4 karma, 5 belirsiz, 6 eksik
  kismi : bool (ton_kismi)
Uygulama yolu ana betikten bilerek farklidir: hucreler sozlukle sayilir, log math.log ile alinir, karistirma sure sure
rng.permutation ile acik dongude yapilir (argsort(tabaka + U) hilesi yok).
"""
import math
from collections import Counter, defaultdict
import numpy as np

CEMAL, DENGE, CELAL = 1, 2, 3
SAF = (CEMAL, DENGE, CELAL)
A_SINIFI, R_SINIFI = 0, 1


# ------------------------------------------------------------------ havuz (TANIM §4 madde 1)
def havuz_sec(sure, sinif, muhur, ton):
    """Havuzdaki ayetlerin (girdi dizisindeki) konumlari: muhurlu VE ton saf VE sinif A ya da R."""
    return [i for i in range(len(sure))
            if bool(muhur[i]) and int(ton[i]) in SAF and int(sinif[i]) in (A_SINIFI, R_SINIFI)]


def tablo_disi(sinif, muhur, ton):
    """Havuz disinda kalan MUHURLU ayetler; ayrik bolumleme: once ton (karma / belirsiz / eksik), sonra saf tonlularin sinifi."""
    c = Counter()
    for i in range(len(sinif)):
        if not bool(muhur[i]): continue
        t, s = int(ton[i]), int(sinif[i])
        if t == 4: c['karma'] += 1
        elif t == 5: c['belirsiz'] += 1
        elif t == 6: c['eksik'] += 1
        elif t in SAF:
            if s == 2: c['AR'] += 1
            elif s == 3: c['E'] += 1
            elif s == 4: c['sifir'] += 1
            else: c['havuz'] += 1
        else: c['tonsuz_muhur'] += 1          # olmamali
    return {k: c[k] for k in ('karma', 'belirsiz', 'eksik', 'AR', 'E', 'sifir', 'havuz', 'tonsuz_muhur')}


# ------------------------------------------------------------------ tablo ve oranlar (TANIM §4 madde 2)
def tablo_say(tonlar, a_mi):
    """3×2 tablo, sozluk: (ton, 'A' | 'R') -> sayi"""
    t = {(k, c): 0 for k in SAF for c in 'AR'}
    for k, a in zip(tonlar, a_mi):
        t[(int(k), 'A' if a else 'R')] += 1
    return t


def ln_or(xA, xR, cemA, cemR):
    """OR = [(X,A)+0,5]·[(cemal,R)+0,5] / ([(X,R)+0,5]·[(cemal,A)+0,5])"""
    return math.log(((xA + 0.5) * (cemR + 0.5)) / ((xR + 0.5) * (cemA + 0.5)))


def uc_istatistik(t):
    """(H2a: celal ↔ cemal, H2b: denge ↔ cemal, birlesik: celal ∪ denge ↔ cemal)"""
    cA, cR = t[(CEMAL, 'A')], t[(CEMAL, 'R')]
    return (ln_or(t[(CELAL, 'A')], t[(CELAL, 'R')], cA, cR),
            ln_or(t[(DENGE, 'A')], t[(DENGE, 'R')], cA, cR),
            ln_or(t[(CELAL, 'A')] + t[(DENGE, 'A')], t[(CELAL, 'R')] + t[(DENGE, 'R')], cA, cR))


def not_tetik(t):
    """§5 Notu: H2a ve H2b tablolarinin (0,5 eklenmeden) sekiz hucresinden biri < 5 (alti ayri hucre; cemal satiri ortak)."""
    h2a = [t[(CELAL, 'A')], t[(CELAL, 'R')], t[(CEMAL, 'A')], t[(CEMAL, 'R')]]
    h2b = [t[(DENGE, 'A')], t[(DENGE, 'R')], t[(CEMAL, 'A')], t[(CEMAL, 'R')]]
    return any(x < 5 for x in h2a + h2b)


# ------------------------------------------------------------------ etkin orneklem (TANIM §4 madde 5)
def etkin_orneklem(h_sure, h_ton, h_a, birlesik):
    g = defaultdict(list)
    for s, k, a in zip(h_sure, h_ton, h_a): g[int(s)].append((int(k), bool(a)))
    ns = na = 0
    for s, uye in g.items():
        if birlesik: tonlar = {('cemal' if k == CEMAL else 'oteki') for k, _ in uye}
        else: tonlar = {k for k, _ in uye}
        siniflar = {a for _, a in uye}
        if len(tonlar) >= 2 and len(siniflar) == 2: ns += 1; na += len(uye)
    return ns, na


# ------------------------------------------------------------------ null (TANIM §4 madde 3) ve p (§2.3)
def sure_ici_karistir(h_sure, h_ton, rng):
    """Bir permutasyon: uc ton birlikte, her surenin havuz uyeleri arasinda karistirilir (acik dongu)."""
    yeni = list(h_ton)
    g = defaultdict(list)
    for j, s in enumerate(h_sure): g[int(s)].append(j)
    for s in sorted(g):
        uye = g[s]
        if len(uye) < 2: continue
        sira = rng.permutation(len(uye))
        eski = [h_ton[j] for j in uye]
        for hedef, kaynak in zip(uye, sira): yeni[hedef] = eski[kaynak]
    return yeni


def null_uret(h_sure, h_ton, h_a, P, rng):
    """P permutasyon; donen (P × 3) liste: H2a, H2b, birlesik — ucunu de AYNI karistirmadan."""
    g = defaultdict(list)
    for j, s in enumerate(h_sure): g[int(s)].append(j)
    gruplar = [g[s] for s in sorted(g) if len(g[s]) >= 2]
    sabit = [g[s][0] for s in sorted(g) if len(g[s]) == 1]
    ton = [int(k) for k in h_ton]; harf = ['A' if a else 'R' for a in h_a]
    taban = {(k, c): 0 for k in SAF for c in 'AR'}
    for j in sabit: taban[(ton[j], harf[j])] += 1
    out = []
    for _ in range(P):
        t = dict(taban)
        for uye in gruplar:
            sira = rng.permutation(len(uye))
            for hedef, kaynak in zip(uye, sira): t[(ton[uye[kaynak]], harf[hedef])] += 1
        out.append(uc_istatistik(t))
    return out


def p_deger(goz, nul):
    """p = (#{null ≥ gozlenen} + 1) / (P + 1), 1e-9 goreli tolerans; iki yonlu = min(1, 2·min(p_buyuk, p_kucuk))."""
    tol = 1e-9 * max(1.0, abs(goz)); P = len(nul)
    buyuk = sum(1 for x in nul if x >= goz - tol); kucuk = sum(1 for x in nul if x <= goz + tol)
    pb, pk = (buyuk + 1) / (P + 1), (kucuk + 1) / (P + 1)
    return dict(sayim_buyuk_esit=buyuk, sayim_kucuk_esit=kucuk, P=P, p=pb, p_iki_yonlu=min(1.0, 2 * min(pb, pk)))


# ------------------------------------------------------------------ tam H2
def h2_tam(sure, sinif, muhur, ton, kismi=None, P=0, rng=None, birlesik=None):
    """birlesik=None ise §5 Notu bu verinin kendi tablosundan tetiklenir (ana analiz davranisi)."""
    hv = havuz_sec(sure, sinif, muhur, ton)
    h_sure = [int(sure[i]) for i in hv]; h_ton = [int(ton[i]) for i in hv]; h_a = [int(sinif[i]) == A_SINIFI for i in hv]
    t = tablo_say(h_ton, h_a); goz = uc_istatistik(t); tetik = not_tetik(t)
    if birlesik is None: birlesik = tetik
    es, ea = etkin_orneklem(h_sure, h_ton, h_a, birlesik)
    d = tablo_disi(sinif, muhur, ton)
    out = dict(havuz=hv, tablo={'%d%s' % k: v for k, v in t.items()}, gozlenen=dict(H2a=goz[0], H2b=goz[1], H2=goz[2]), not_tetik=tetik,
               birlesik=birlesik, havuz_ayet=len(hv), havuz_sure=len(set(h_sure)), etkin_sure=es, etkin_ayet=ea,
               tablo_disi={k: d[k] for k in ('karma', 'belirsiz', 'eksik', 'AR', 'E', 'sifir')},
               ton_kismi=(None if kismi is None else sum(1 for i in hv if bool(kismi[i]))))
    if P:
        nul = null_uret(h_sure, h_ton, h_a, P, rng)
        out['null'] = dict(H2a=[x[0] for x in nul], H2b=[x[1] for x in nul], H2=[x[2] for x in nul])
        out['test'] = {}
        for ad in (['H2'] if birlesik else ['H2a', 'H2b']):
            r = p_deger(out['gozlenen'][ad], out['null'][ad]); n = out['null'][ad]
            r.update(gozlenen=out['gozlenen'][ad], null_ortalama=sum(n) / len(n), isaret=(out['gozlenen'][ad] > 0) - (out['gozlenen'][ad] < 0))
            out['test'][ad] = r
    return out


# ------------------------------------------------------------------ disaridan verilen permutasyon indeksleriyle sayim
def indeksle_say(h_sure, h_ton, h_a, taban, Pm_satir):
    """Ana betigin (taban, P) gosterimi: yeni[taban[j]] = eski[taban[P[j]]]. Etiketi ACIK dongude kurar, sure ici oldugunu
    dogrular, kendi sozluk sayimiyla uc istatistigi doner."""
    n = len(h_ton); yeni = [None] * n
    for j in range(n):
        hedef, kaynak = int(taban[j]), int(taban[int(Pm_satir[j])])
        assert int(h_sure[hedef]) == int(h_sure[kaynak]), 'sure disi yer degistirme'
        yeni[hedef] = int(h_ton[kaynak])
    assert sorted(yeni) == sorted(int(k) for k in h_ton)
    t = tablo_say(yeni, h_a)
    return uc_istatistik(t), t
