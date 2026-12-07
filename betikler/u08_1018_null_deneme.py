# -*- coding: utf-8 -*-
"""
u08_1018_null_deneme.py — md. 66x: aday 1018 için döngüyü hesaba katan null adaylarının YALNIZ YAPAY sınaması.
Gerçek veri açılmaz. u08_kontrol.py DEĞİŞTİRİLMEZ (yalnız yardımcı fonksiyonları içe aktarılır).

Ölçüt (sınamadan önce notlar/U08_BETIK_RAPORU.md "§ 1018 null düzeltmesi (md. 66x)" bölümüne yazıldı):
  blok yapılı kurulumda (yapay_korpus_null(default_rng([555, r])), r = 0…199; B = 2.000) α = 0,05 ret oranı ≤ 0,075.

Gösterge (ön-kayıt §7, kol 0): son blok = sondaki maksimal koşu (L); gösterge = L ≥ 3, n − L ≥ 3, koşunun sınıfı önceki kısımda yok.

Adaylar
  N0  mevcut döngüsel kaydırma: kaydırılmış DOĞRUSAL dizide ön-kayıt göstergesi (karşılaştırma için).
  N1  döngüsel koşu birleştirmeli kaydırma: dizi döngüsel sayılır (son ile baş komşu); kesim k'da gösterge
      I1(k) = [c(k−1) ≠ c(k)] ∧ L ≥ 3 ∧ n − L ≥ 3 ∧ (c(k−1)'in sınıfı döngüsel dizide tek koşu), L = k−1'de biten döngüsel koşunun boyu.
      Gözlenen I1(0) ön-kayıt göstergesiyle ÖZDEŞ (assert edilir). Null: k ~ U{0..n−1}.
      Geçerlilik: H0 "dizinin dağılımı döngüsel kaydırmaya göre değişmez" (döngüsel değiştirilebilirlik) altında kesin.
  N2  gözlenen ve null aynı döngüsel uzayda: kesim k'da j = k−1; L = j'yi içeren döngüsel koşunun j'ye kadarki (kesimden geriye)
      parçası; gösterge I2(k) = L ≥ 3 ∧ n − L ≥ 3 ∧ (sınıf döngüsel dizide tek koşu: j'yi içeren koşu). Gözlenen I2(0)
      (ön-kayıttan tek fark: sûre aynı sınıfla başlayıp bitiyor ve sınıf başka yerde yoksa I2 = 1, ön-kayıt 0).
      Geçerlilik: döngüsel değiştirilebilirlik altında kesin; durağan süreçte yaklaşık (kesim noktasının koşuyu bölmesi iki tarafta
      aynı biçimde ele alınır; kalan fark yapay baş–son kavşağının "geri kalan" kısımda bulunması).
  N3  zaman tersinme: sûre başına null değeri {I(dizi), I(ters dizi)} eşit olasılıkla (I(ters) = "sûre, başka yerde geçmeyen
      sınıfın ≥ 3 ayetlik bloğuyla başlar"). Geçerlilik: H0 "dizi ile tersi aynı dağılımlı" (tersinir durağan süreç; iid ve tersinir
      Markov) altında kesin; tersinir olmayan Markov'da yaklaşık. Null "son, baştan farklı değil" sorusunu sınar.
"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import u08_kontrol as U  # noqa: E402

KOK = U.KOK
B = 2000
TEKRAR = 200
ESIK_OLCUT = 0.075


def dongu_kosulari(x):
    """Döngüsel koşular: her konum için koşu başı, koşu boyu, geri parça boyu; sınıf başına döngüsel koşu sayısı."""
    n = len(x)
    sinir = np.nonzero(x != np.roll(x, 1))[0]          # koşu başları (x[i] ≠ x[i−1], döngüsel)
    if sinir.size == 0:
        return None
    i = np.arange(n)
    idx = np.searchsorted(sinir, i, side='right') - 1   # −1 → son koşu (başa sarar)
    bas = sinir[idx]                                     # idx = −1 için sinir[−1] doğru (sarma)
    son_bas = np.roll(sinir, -1)                         # sonraki koşunun başı
    boy_k = (son_bas - sinir) % n
    boy_k[boy_k == 0] = n
    boy = boy_k[idx]
    geri = (i - bas) % n + 1
    kac = np.bincount(x[sinir], minlength=int(x.max()) + 1)
    return {'bas': bas, 'boy': boy, 'geri': geri, 'kac': kac}


def gosterge_N1(x):
    n = len(x)
    d = dongu_kosulari(x)
    if d is None:
        return np.zeros(n, dtype=np.int64)
    k = np.arange(n)
    j = (k - 1) % n
    sinirda = x[j] != x[k]
    L = d['boy'][j]
    tek = d['kac'][x[j]] == 1
    return (sinirda & (L >= 3) & (n - L >= 3) & tek).astype(np.int64)


def gosterge_N2(x):
    n = len(x)
    d = dongu_kosulari(x)
    if d is None:
        return np.zeros(n, dtype=np.int64)
    k = np.arange(n)
    j = (k - 1) % n
    L = d['geri'][j]
    tek = d['kac'][x[j]] == 1
    return ((L >= 3) & (n - L >= 3) & tek).astype(np.int64)


def st1018_s4(X, sayim, Lmin, Pmin, mod):
    """Ön-kayıt SÜRÜM 4 göstergesi (doğrusal; u08_kontrol.py sürüm 5'te md. 66y ile değişti). Bu deneme betiğinin sonuçları
    sürüm 4 tanımına göredir; tekrar üretilebilirlik için kopya burada tutulur (yalnız mod 'yok' kullanılır)."""
    B, n = X.shape
    last = X[:, -1]
    neq = X != last[:, None]
    var = neq.any(axis=1)
    j = n - 1 - np.argmax(neq[:, ::-1], axis=1)
    L = np.where(var, n - 1 - j, n)
    once = sayim[last] - L
    return ((L >= Lmin) & (n - L >= Pmin) & (once == 0)).astype(np.int64)


def ilk_gosterge(x):
    return int(st1018_s4(x[None, :], np.bincount(x), 3, 3, 'yok')[0])


def null_tablolari(x):
    """Her aday için (gözlenen, null değer tablosu). Çekim: tablodan düzgün indeks."""
    n0 = st1018_s4(U.dongu_hepsi(x), np.bincount(x), 3, 3, 'yok')
    i1 = gosterge_N1(x)
    assert i1[0] == ilk_gosterge(x), 'N1 gözlenen ≠ ön-kayıt göstergesi'
    assert n0[0] == i1[0]
    i2 = gosterge_N2(x)
    g, t = ilk_gosterge(x), ilk_gosterge(x[::-1].copy())
    return {'N0': (int(n0[0]), n0), 'N1': (int(i1[0]), i1), 'N2': (int(i2[0]), i2), 'N3': (g, np.array([g, t]))}


def korpus_p(korpus, tohum, ek):
    G = {a: 0 for a in ('N0', 'N1', 'N2', 'N3')}
    Gn = {a: np.zeros(B, dtype=np.int64) for a in G}
    for s, x in korpus.items():
        if len(x) < 6:                                   # uygunluk n_s ≥ 6 (§7)
            continue
        tab = null_tablolari(x)
        for ai, a in enumerate(G):
            obs, v = tab[a]
            rng = tohum.rng([1018, s, 0, 900 + ai] + list(ek))
            G[a] += obs
            Gn[a] += v[rng.integers(0, len(v), size=B)]
    return {a: (G[a], (int((Gn[a] >= G[a]).sum()) + 1) / (B + 1), float(Gn[a].mean())) for a in G}


def markov_korpus(rng, kal_alt, kal_ust, dondur=False, iid=False, ekim=0.0):
    k = {}
    for s in range(1, 101):
        n = int(rng.integers(3, 201))
        K = int(rng.integers(2, 9))
        if iid:
            x = rng.integers(0, K, size=n)
        else:
            x = U.markov_dizi(n, K, float(rng.uniform(kal_alt, kal_ust)), rng)
        if dondur:
            x = np.roll(x, -int(rng.integers(0, n)))
        if ekim > 0 and rng.random() < ekim:
            L = int(rng.integers(4, 7))
            if n >= L + 6:
                x = x.copy()
                x[-L:] = K                               # önceki kısımda olmayan yeni sınıf
        k[s] = x
    return k


KURULUMLAR = {
    # ad: (kurulum no, üreteç)
    'S1_blok_kalici_Markov (birincil; §5-ii aynen)': (1, lambda r: {s: d['ana'] for s, d in U.yapay_korpus_null(np.random.default_rng([555, r])).items()}),
    'S2_dondurulmus (döngüsel değiştirilebilir)': (2, lambda r: {s: d['ana'] for s, d in U.yapay_korpus_null(np.random.default_rng([556, r]), dondur=True).items()}),
    'S3_az_kalici_Markov (kalıcılık U(0, 0,3))': (3, lambda r: markov_korpus(np.random.default_rng([558, r]), 0.0, 0.3)),
    'S4_bagimsiz (iid)': (4, lambda r: markov_korpus(np.random.default_rng([557, r]), 0, 0, iid=True)),
    'S5_cok_kalici_Markov (kalıcılık U(0,6, 0,9))': (5, lambda r: markov_korpus(np.random.default_rng([559, r]), 0.6, 0.9)),
    'G30_guc_%30_ekim (taban kalıcı Markov U(0, 0,8))': (6, lambda r: markov_korpus(np.random.default_rng([560, r]), 0.0, 0.8, ekim=0.30)),
    'G10_guc_%10_ekim (taban kalıcı Markov U(0, 0,8))': (7, lambda r: markov_korpus(np.random.default_rng([561, r]), 0.0, 0.8, ekim=0.10)),
}


def kesin_p(korpus):
    """Kesin null p (çekimsiz): N2 için Poisson-binom (sûre başına q_s = tablodaki 1'lerin payı), N3 için Binom(d, 1/2)
    (d = son ve baş göstergesi farklı sûre sayısı). Küresel eşiğe (0,05/1040) ulaşılabilirliği görmek için."""
    from math import comb
    dag = np.array([1.0])
    G2, d, e1 = 0, 0, 0
    for s, x in korpus.items():
        if len(x) < 6:
            continue
        tab = null_tablolari(x)
        obs, v = tab['N2']
        q = v.mean()
        G2 += obs
        dag = np.convolve(dag, [1 - q, q])
        g, t = tab['N3'][1]
        if g != t:
            d += 1
            e1 += g
    p2 = float(dag[G2:].sum())
    p3 = sum(comb(d, i) for i in range(e1, d + 1)) / 2 ** d if d else 1.0
    return p2, p3, d, (0.5 ** d if d else 1.0)


def main():
    U.ortam_kontrol()
    t0 = time.time()
    sonuc, satir = {}, []
    for ad, (no, uret) in KURULUMLAR.items():
        ps = {a: [] for a in ('N0', 'N1', 'N2', 'N3')}
        for r in range(TEKRAR):
            k = uret(r)
            res = korpus_p(k, U.TohumKaydi(), (no, r + 1))
            for a in ps:
                ps[a].append(res[a][1])
        sonuc[ad] = {}
        for a, v in ps.items():
            v = np.array(v)
            sonuc[ad][a] = {'ret_0.05': float((v <= 0.05).mean()), 'ret_0.01': float((v <= 0.01).mean()),
                            'ort_p': float(v.mean())}
            m = '%-52s %s: ret(0,05) = %.3f  ret(0,01) = %.3f  ort p = %.3f' % (ad, a, sonuc[ad][a]['ret_0.05'],
                                                                             sonuc[ad][a]['ret_0.01'], v.mean())
            print(m, flush=True)
            satir.append(m)
    # Küresel eşik (0,05/1040) gücü ve N3'ün ulaşılabilir en küçük p'si — kesin p ile
    esik_guc = {}
    for ad, (no, uret) in KURULUMLAR.items():
        if not (ad.startswith('G') or ad.startswith('S1') or ad.startswith('S5')):
            continue
        r2, r3, ds, pmin = [], [], [], []
        for r in range(TEKRAR):
            p2, p3, d, pm = kesin_p(uret(r))
            r2.append(p2); r3.append(p3); ds.append(d); pmin.append(pm)
        r2, r3 = np.array(r2), np.array(r3)
        esik_guc[ad] = {'N2_ret_kuresel_esik': float((r2 <= U.ESIK).mean()), 'N3_ret_kuresel_esik': float((r3 <= U.ESIK).mean()),
                        'N2_ret_0.05_kesin': float((r2 <= 0.05).mean()), 'N3_ret_0.05_kesin': float((r3 <= 0.05).mean()),
                        'N3_d_medyan': float(np.median(ds)), 'N3_d_min': int(min(ds)),
                        'N3_ulasilabilir_en_kucuk_p_medyan': float(np.median(pmin))}
        m = '%-52s kesin p: küresel eşikte ret N2 = %.3f, N3 = %.3f; α=0,05 N2 = %.3f, N3 = %.3f; N3 d medyan %.0f (en küçük p medyan %.2e)' % (
            ad, esik_guc[ad]['N2_ret_kuresel_esik'], esik_guc[ad]['N3_ret_kuresel_esik'], esik_guc[ad]['N2_ret_0.05_kesin'],
            esik_guc[ad]['N3_ret_0.05_kesin'], esik_guc[ad]['N3_d_medyan'], esik_guc[ad]['N3_ulasilabilir_en_kucuk_p_medyan'])
        print(m, flush=True)
        satir.append(m)
    S1 = next(k for k in sonuc if k.startswith('S1'))
    olcut = {a: sonuc[S1][a]['ret_0.05'] <= ESIK_OLCUT for a in ('N0', 'N1', 'N2', 'N3')}
    m = 'Ölçüt (S1, ret(0,05) ≤ 0,075): ' + ', '.join('%s %s' % (a, 'GEÇTİ' if o else 'KALDI') for a, o in olcut.items())
    print(m)
    satir.append(m)
    out = {'B': B, 'tekrar': TEKRAR, 'olcut_esik': ESIK_OLCUT, 'sonuc': sonuc, 'olcut': olcut, 'kuresel_esik_kesin': esik_guc,
           'numpy': np.__version__, 'sure_s': time.time() - t0}
    json.dump(out, open(os.path.join(KOK, 'ciktilar', 'u08_1018_null_deneme.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    open(os.path.join(KOK, 'ciktilar', 'u08_1018_null_deneme.txt'), 'w', encoding='utf-8').write('\n'.join(satir) + '\n')


if __name__ == '__main__':
    main()
