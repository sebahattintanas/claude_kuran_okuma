"""Aile 3 — Aşama 1: T3 (Kasiski / periyot) ön-kayıt betiği — İSKELET, SÜRÜM 2, DONDURULMADI.
Ön-kayıt: notlar/ONKAYIT_aile3_asama1.md (sürüm 2). Kararlar: md. 58b, 71c–h, 77a, 78, 79, 83, 83a, 86, 90, 106.

KÖRLÜK / KİP: Bu sürümde YALNIZ SENTETİK kip çalışır. Kur'an kipi KAPALIDIR: `kuran_parcalari()` NotImplementedError
fırlatır ve `--kuran` bayrağı betiği durdurur. Betik veri/ altındaki hiçbir dosyayı açmaz; metin_taban / aile3_taban
modüllerini içe aktarmaz. Gerçek koşu: ön-kayıt dondurulduktan (Seviye 3) ve T2'den sonra (md. 71c), ayrı Seviye 3 kararıyla.

T3 istatistiği `betikler/aile3_t14_guc.py`'den BİREBİR içe aktarılır (t3_A, DMAX = 100, PMAX = 25; yerel taban ±3).
Sürüm 1: gecikme alt sınırı D_MIN (matematikçi M1). t3_A_dmin(c, D_MIN): A_P yalnız d ≥ D_MIN katlarından,
yerel taban yalnız e ≥ D_MIN komşulardan. D_MIN = 1 ⇔ T14 t3_A (öz-sınama birebir denetler).
Sürüm 2 (md. 106a, kullanıcı: "(c) İkinci karşılaştırma"): D_MIN = 1 (d ≥ 1, md. 78 tanımı); D_MIN > 1 SEÇİLMEDİ, kodu yalnız
sürüm 1 duman çıktılarının yeniden üretimi için kalır (--dmin isteğe bağlı, varsayılan 1). İKİNCİ NULL: parça (sûre) içi sözcük
karıştırma vekili — parçanın token'ları (boşlukla ayrılmış; Kur'an kipinde rasm-2 token) düzgün rastgele permütasyonla yeniden dizilir,
token içi harf sırası korunur, harfler birleştirilir (ön-kayıt §6.3). İki null'un kararı KESİŞİM: ikisinde de p ≤ α_T3
(q · (r + 1) ≤ B + 1); kesişimin biçimi (yalnız iki p · + aynı P* · + aynı ya da katı P*) SEÇİLMEDİ (ön-kayıt AÇIK-11): iki null
kipinde --kesisim zorunlu, Kur'an kipi kapalı. Tek null kipi (--null markov) sürüm 1.1 çıktısını BAYT EŞİT üretir.
Tek fark (ön-kayıt §5.2): c_d sûre (parça) sınırını aşan çiftleri saymaz — c_d = Σ_s eşleşme_s(d) / Σ_s (n_s − d).
Tek parçada c_havuzlu() ≡ otokor() (öz-sınama --oz-sinama bunu denetler).
Öz-vekil null (ön-kayıt §6): 2. derece Markov, 29 sembol (28 rasm-2 harfi + sözcük arası boşluk; iskelet kolunda 19), sayımlar
yalnız parça içi üçlülerden; düzeltme T14'teki gibi 1e-9 × tek-sembol sıklığı; her parçanın vekili gözlenen parçanın ilk iki
sembolünden başlar ve gözlenen parçanın HARF boyuna eşit kesilir (denetim N2). Standartlaştırma T14 öz-vekil bloğundaki gibi
simetrik (gözlenen + B vekilin ortak ortalaması / ss, ddof 1); S = max_P |z_P|.
p = (r + 1) / (B + 1), r = #{b : S_b ≥ S_0 − tol}; eşitlik gözlenen aleyhine. B = 19'da p ≤ 0,05 ⇔ S_0 > max S_b (T14 kuralı).
Karar kesirli (sürüm 1, matematikçi M4): α_T3 = 1/q; p ≤ α_T3 ⇔ q · (r + 1) ≤ B + 1 (q = 20: α 0,05; q = 40: α 0,025).
Sürüm 1 (denetim D-10): duvar saati süresi (sure_sn) SHA'ya giren çıktıya YAZILMAZ; ayrı `<ad>.gunluk.json` dosyasına gider.
Sürüm 1.1 (denetim Ö-1, Ö-2): öz-sınamada atlama denetimi −1 dolgusuyla kesin (sayı = k, aralık kümesi = {a}); --dmin 1..DMIN_UST (25)
dışında durur; (B + 1) < q iken red tanım gereği imkânsızdır → stderr'e uyarı (SHA'ya giren çıktı değişmez).

Kipler:
  --oz-sinama                                 birebirlik ve karar kuralı sınamaları (veri okumaz)
  --sentetik [--null iki|markov|sozcuk] [--kesisim iki_p|ayni_P|kat_P] [--dmin D] --dil D1|D2 --sema S --oran ρ --R n --B b
        [--atlama a] [--q q] [--tek | --parca-sayisi k] [--lmin L] [--cikti ad]
        --null varsayılanı iki (md. 106a); iki iken --kesisim zorunlu (AÇIK-11 seçilmedi). --dmin varsayılanı 1.
        şema S2_ELS_atlama (sürüm 1, denetim B-4 / D-12): atlama a orandan BAĞIMSIZ; ρN harf, a aralıkla, uzunluğu ρNa olan
        bitişik bir pencerede (ρ·a ≤ 1 şart). Öteki şemalar aile3_t14_guc gom() ile aynı.
        sentetik metin (aile3_t14_guc D1 / D2) → gömme (aynı gom()) → parçalara kes → T3 öz-vekil testi.
        Parça boyları SENTETİKTİR (log-düzgün, toplamı N_HARF); Kur'an'ın sûre boyları kullanılmaz.
  --kuran                                     KAPALI (durur).
Tohum kökü 20261208; PYTHONHASHSEED=0 zorunlu. Sentetik tohum bileşenleri: 90 metin, 91 gömme, 92 parça boyu, 93 Markov vekili,
95 sözcük karıştırma vekili (sürüm 2); kapı / güç kökü 94 (ön-kayıt §6.2, §8.2). Kur'an kipi tohumu: 31 Markov, 32 sözcük karıştırma.
Kriptolog, 2026-12-08 (Mercek Oturum 22). Etiket: Aşama 1 iskeleti; bulgu değil.
"""
import importlib.util, json, math, os, sys, time
import numpy as np

sys.dont_write_bytecode = True
K = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
OUT = f"{K}/ciktilar/aile3"
TOHUM_A1 = 20261208
Q_VARSAYILAN = 20                       # α_T3 = 1/q; sentetik çıktıda red_q alanı bu q ile (AÇIK-1/2 kararına göre --q)
D_MIN = 1                               # md. 106a: d ≥ 1 kalır (md. 78 tanımı). D_MIN > 1 seçilmedi (md. 106a); kod yalnız yeniden üretim için.
NULLER = ("markov", "sozcuk")           # md. 106a: öz-vekil Markov-2 + parça içi sözcük karıştırma vekili; karar kesişim
KESISIM_KURALLARI = ("iki_p", "ayni_P", "kat_P")   # ön-kayıt AÇIK-11 (SEÇİLMEDİ); "iki_p" md. 106a lafzı
KESISIM = None                          # SEÇİLMEDİ (AÇIK-11). Kur'an kipinde seçilen değer buraya yazılır ve parmak izine girer.
SEMA_ATLAMA = "S2_ELS_atlama"
DMIN_UST = 25                           # ön-kayıt §5.1: D_MIN ≤ 25 iken her P'nin ≤ 100 katı var (Ö-2; Kur'an kipinde de assert)


def _t14():
    sp = importlib.util.spec_from_file_location("aile3_t14_guc", f"{K}/betikler/aile3_t14_guc.py")
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m


T14 = _t14()
t3_A, otokor, DMAX, PMAX = T14.t3_A, T14.otokor, T14.DMAX, T14.PMAX
L_MIN = DMAX + 1                         # taslak varsayılan (ön-kayıt AÇIK-1 alt sorusu)


def rng_(*k):
    return np.random.default_rng([TOHUM_A1, *k])

# ------------------------------------------------------------------ T3 (parça içi havuzlu c_d)
class Parcalar:
    """Harf akışı + parça kimliği. Paydalar (parça içi çift sayısı) yapıya bağlıdır, gözlenen ile vekilde aynıdır."""
    def __init__(s, boylar):
        s.boylar = np.asarray(boylar, np.int64)
        s.kimlik = np.repeat(np.arange(len(s.boylar)), s.boylar)
        s.ayni = [s.kimlik[:-d] == s.kimlik[d:] for d in range(1, DMAX + 1)]
        s.payda = np.array([np.count_nonzero(m) for m in s.ayni], float)


def t3_A_dmin(c, dmin):
    """A_P, P = 2..PMAX, yalnız d ≥ dmin katları ve e ≥ dmin yerel taban komşuları (T14 t3_A ile aynı formül; dmin = 1 ⇔ t3_A)."""
    out = []
    for P in range(2, PMAX + 1):
        ex = []
        for d in range(P, DMAX + 1, P):
            if d < dmin:
                continue
            nb = [e for e in range(d - 3, d + 4) if max(1, dmin) <= e <= DMAX and e != d and e % P != 0]
            if nb:
                ex.append(c[d - 1] - np.mean([c[e - 1] for e in nb]))
        if not ex:
            raise ValueError(f"P={P}: d >= {dmin} katı yok")
        out.append(np.mean(ex))
    return np.array(out)


def c_havuzlu(L, yapi):
    return np.array([np.count_nonzero((L[:-d] == L[d:]) & yapi.ayni[d - 1]) for d in range(1, DMAX + 1)]) / yapi.payda


def S_simetrik(Am):
    """Am: (B+1, PMAX-1), satır 0 gözlenen. T14 öz-vekil bloğuyla aynı simetrik standartlaştırma."""
    z = np.abs((Am - Am.mean(0)) / Am.std(0, ddof=1))
    return z.max(1)


def p_sira(S):
    tol = 1e-9 * max(1.0, abs(S[0]))
    r = int(np.count_nonzero(S[1:] >= S[0] - tol))
    return (r + 1) / len(S), r


def karar(r, B, q=Q_VARSAYILAN):
    """α_T3 = 1/q; p = (r+1)/(B+1) ≤ 1/q ⇔ q · (r + 1) ≤ B + 1 (tam sayı aritmetiği)."""
    return q * (r + 1) <= B + 1

# ------------------------------------------------------------------ öz-vekil (Markov-2)
def markov2(akislar, S):
    """akislar: parça başına sembol akışı (0..S-1). Yalnız parça içi üçlüler sayılır."""
    c = np.zeros(S ** 3)
    uni = np.zeros(S)
    for x in akislar:
        x = x.astype(np.int64)
        c += np.bincount((x[:-2] * S + x[1:-1]) * S + x[2:], minlength=S ** 3)
        uni += np.bincount(x, minlength=S)
    c = c.reshape(S * S, S) + 1e-9 * (uni / uni.sum())
    cu = np.cumsum(c / c.sum(1, keepdims=True), axis=1); cu[:, -1] = 1.0
    return cu


def vekil_parca(cu, x0, x1, n_harf, B, r, S, BOS, parti=250):
    """B vekil; her biri x0, x1'den başlar, ilk n_harf HARFE kesilir (boşluk sembolü atılır). (B, n_harf) int8."""
    out = np.empty((B, n_harf), np.int8)
    for b0 in range(0, B, parti):
        M = min(parti, B - b0)
        n = int(n_harf * 1.5) + 50
        X = np.empty((M, n), np.int8); X[:, 0] = x0; X[:, 1] = x1
        a = np.full(M, x0, np.int64); b = np.full(M, x1, np.int64)
        t = 2
        while True:
            for t in range(t, n):
                c = (r.random(M)[:, None] > cu[a * S + b]).sum(1)
                X[:, t] = c; a, b = b, c
            say = (X != BOS).sum(1)
            if say.min() >= n_harf:
                break
            ek = int(n_harf * 0.5) + 50
            X = np.concatenate([X, np.empty((M, ek), np.int8)], axis=1); t, n = n, n + ek
        for i in range(M):
            out[b0 + i] = X[i][X[i] != BOS][:n_harf]
    return out


def sozcuk_vekil(x, B, r, BOS):
    """Sözcük karıştırma vekili (ön-kayıt §6.3; md. 106a). x: tek parçanın sembol akışı (harf + BOS). Token = iki BOS arası
    (boş token'lar harf taşımaz; düzgün permütasyonda yerleri harf akışını etkilemez). Her vekil: token sırası r.permutation(m),
    token içi harf sırası korunur, harfler birleştirilir. Dönüş (B, n_harf) int8; harf çok-kümesi ve boy gözlenenle birebir."""
    x = np.asarray(x)
    harf = x != BOS
    L = x[harf].astype(np.int8)
    tid = np.cumsum(~harf)[harf]                      # harfin token kimliği (0..m-1)
    m = int(np.count_nonzero(~harf)) + 1
    ln = np.bincount(tid, minlength=m).astype(np.int64)
    st = np.cumsum(ln) - ln
    n = len(L); ar = np.arange(n)
    out = np.empty((B, n), np.int8)
    for b in range(B):
        pm = r.permutation(m)
        l2 = ln[pm]; s2 = np.cumsum(l2) - l2
        out[b] = L[np.repeat(st[pm] - s2, l2) + ar]
    return out


def _ozet(Am, B, dmin, boylar, L0):
    Sv = S_simetrik(Am)
    p, r = p_sira(Sv)
    P_yildiz = int(np.argmax(np.abs((Am[0] - Am.mean(0)) / Am.std(0, ddof=1)))) + 2
    return {"S0": float(Sv[0]), "p": p, "r": r, "B": B, "dmin": dmin, "P_argmax": P_yildiz, "parca": len(boylar), "harf": int(len(L0))}


def karar_kesisim(oM, oS, q, kural):
    """md. 106a: iki null'da da p ≤ 1/q (kesir kuralı her null'da ayrı: q · (r + 1) ≤ B + 1). AÇIK-11 ek şartları yalnız daraltır
    (ret bölgesi iki_p bölgesinin alt kümesi → boyut ≤ α_T3 korunur): ayni_P: P*_M = P*_S; kat_P: biri ötekinin katı."""
    if kural not in KESISIM_KURALLARI:
        raise ValueError(f"kesişim kuralı {kural!r} tanımsız (AÇIK-11)")
    ok = karar(oM["r"], oM["B"], q) and karar(oS["r"], oS["B"], q)
    a, b = oM["P_argmax"], oS["P_argmax"]
    if kural == "ayni_P":
        ok = ok and a == b
    elif kural == "kat_P":
        ok = ok and (a % b == 0 or b % a == 0)
    return bool(ok)


def t3_test(parca_akislari, B, tohum, S, BOS, dmin=D_MIN, nuller=("markov",), tohum_s=None):
    """parca_akislari: gözlenen parçaların sembol akışları (harf + BOS). nuller = ("markov",) sürüm 1.1 ile bayt aynı yol ve
    aynı dönüş sözlüğü. nuller içinde "sozcuk" varsa tohum_s zorunlu; dönüş {"markov": ..., "sozcuk": ..., "p_kesisim": max p}.
    Her null kendi B vekiliyle ayrı standartlaştırılır (gözlenen + kendi B vekili); iki null aynı gözlenen c_d'yi kullanır."""
    yapi_harf = [x[x != BOS] for x in parca_akislari]
    boylar = [len(h) for h in yapi_harf]
    yapi = Parcalar(boylar)
    L0 = np.concatenate(yapi_harf)
    A0 = t3_A_dmin(c_havuzlu(L0, yapi), dmin)
    sonuc = {}
    if "markov" in nuller:
        cu = markov2(parca_akislari, S)
        V = np.empty((B, len(L0)), np.int8)
        ofs = 0
        for j, x in enumerate(parca_akislari):
            n = boylar[j]
            V[:, ofs:ofs + n] = vekil_parca(cu, int(x[0]), int(x[1]), n, B, rng_(*tohum, j + 1), S, BOS)
            ofs += n
        Am = np.empty((B + 1, PMAX - 1))
        Am[0] = A0
        for i in range(B):
            Am[i + 1] = t3_A_dmin(c_havuzlu(V[i], yapi), dmin)
        sonuc["markov"] = _ozet(Am, B, dmin, boylar, L0)
        del V
    if "sozcuk" in nuller:
        if tohum_s is None:
            raise ValueError("sözcük karıştırma null'u için tohum_s zorunlu")
        V = np.empty((B, len(L0)), np.int8)
        ofs = 0
        for j, x in enumerate(parca_akislari):
            n = boylar[j]
            V[:, ofs:ofs + n] = sozcuk_vekil(x, B, rng_(*tohum_s, j + 1), BOS)
            ofs += n
        Am = np.empty((B + 1, PMAX - 1))
        Am[0] = A0
        for i in range(B):
            Am[i + 1] = t3_A_dmin(c_havuzlu(V[i], yapi), dmin)
        sonuc["sozcuk"] = _ozet(Am, B, dmin, boylar, L0)
    if tuple(nuller) == ("markov",):
        return sonuc["markov"]                        # sürüm 1.1 dönüşüyle bayt aynı
    if tuple(nuller) == ("sozcuk",):
        return sonuc["sozcuk"]
    sonuc["p_kesisim"] = max(sonuc["markov"]["p"], sonuc["sozcuk"]["p"])
    return sonuc

# ------------------------------------------------------------------ Kur'an kipi: KAPALI
def kuran_parcalari(kol="ana"):
    raise NotImplementedError("Kur'an kipi KAPALI: ön-kayıt sürüm 2, DONDURULMADI, kesişim kuralı ve karıştırma kapsamı seçilmedi (AÇIK-10, AÇIK-11; md. 71c: gerçek koşu T2 sonrası; dondurma ve koşu Seviye 3).")

# ------------------------------------------------------------------ sentetik kip
def sentetik_boylar(N, k, lmin, r):
    """Log-düzgün sentetik parça boyları (Kur'an sûre boyları DEĞİL); toplam N; lmin altı parçalar sonra elenir."""
    w = np.exp(r.uniform(np.log(40), np.log(26000), k))
    b = np.maximum(1, np.floor(w / w.sum() * N)).astype(np.int64)
    b[np.argmax(b)] += N - b.sum()
    return b


def gom_atlama(L, wl, rho, atlama, r):
    """S2_ELS_atlama: round(ρN) harf, `atlama` aralıkla, bitişik bir pencerede düzgün rastgele harfle değişir; pencere başı düzgün rastgele."""
    if rho == 0:
        return L, wl
    N = len(L); k = max(1, round(rho * N)); w = (k - 1) * atlama + 1
    if w > N:
        raise ValueError(f"ρ·atlama > 1: pencere {w} > N {N}")
    st = r.integers(0, N - w + 1)
    y = L.copy(); p = st + np.arange(k) * atlama; y[p] = r.integers(0, T14.A, k)
    return y, wl


def kes(L, wl, boylar):
    """Gömülmüş sentetik metni (harf, sözcük boyları) harf boylarına göre parçalara keser → 29 sembollü akışlar."""
    x = T14.akisa(L, wl)
    pos = np.flatnonzero(x != T14.SP)
    uc = np.concatenate([[0], np.cumsum(boylar)])
    return [x[pos[uc[i]]:pos[uc[i + 1] - 1] + 1] for i in range(len(boylar))]


def oz_sinama():
    r = np.random.default_rng([TOHUM_A1, 1])
    L = r.integers(0, 28, 5000).astype(np.int8)
    tek = Parcalar([len(L)])
    f1 = float(np.max(np.abs(c_havuzlu(L, tek) - otokor(L))))
    f2 = float(np.max(np.abs(t3_A(c_havuzlu(L, tek)) - t3_A(otokor(L)))))
    ok_kural = True
    for _ in range(2000):
        S = r.normal(size=20)
        p, rr = p_sira(S)
        ok_kural &= (karar(rr, 19) == bool(S[0] > S[1:].max()))
    # üç parçada sınır aşan çift sayılmıyor mu: elle Σ_s eşleşme_s(d) / Σ_s (n_s − d) ile karşılaştır
    bl = [180, 250, 401]
    Lp = r.integers(0, 28, sum(bl)).astype(np.int8)
    uc = np.concatenate([[0], np.cumsum(bl)])
    parcs = [Lp[uc[i]:uc[i + 1]] for i in range(3)]
    elle = np.array([sum(np.count_nonzero(q[:-d] == q[d:]) for q in parcs) / sum(len(q) - d for q in parcs)
                     for d in range(1, DMAX + 1)])
    f3 = float(np.max(np.abs(c_havuzlu(Lp, Parcalar(bl)) - elle)))
    # D_MIN = 1 ⇔ T14 t3_A (birebir); D_MIN = 12, 21 tanımlı (her P için en az bir kat)
    f4 = max(float(np.max(np.abs(t3_A_dmin(c, 1) - t3_A(c)))) for c in [c_havuzlu(L, tek), r.random(DMAX), r.random(DMAX)])
    dmin_tanimli = all(np.all(np.isfinite(t3_A_dmin(r.random(DMAX), d))) for d in (12, 21))
    # S2_ELS_atlama: k harf, aralık tam `atlama` (Ö-1: −1 dolgusu; gömülen harfler 0..A−1 olduğundan her değişen konum görünür)
    Lx = np.full(20000, -1, np.int8); y, _ = gom_atlama(Lx, None, 0.02, 50, np.random.default_rng([TOHUM_A1, 2]))
    pz = np.flatnonzero(y != Lx)
    sonuc = {"c_havuzlu_tek_parca_esit_otokor": f1 == 0.0, "t3_A_fark": f2,
             "t3_A_dmin1_esit_t3_A_fark": f4, "dmin_12_21_tanimli": bool(dmin_tanimli),
             "atlama_sayi_tam_400_aralik_kumesi_50": bool(len(pz) == 400 and set(np.diff(pz).tolist()) == {50}),
             "karar_B19_esit_T14_kurali": bool(ok_kural),
             "sinir_asan_cift_sayilmaz_fark": f3,
             "karar_ornekleri": {"B999_q20_r49": karar(49, 999), "B999_q20_r50": karar(50, 999),
                                 "B999_q40_r24": karar(24, 999, 40), "B999_q40_r25": karar(25, 999, 40),
                                 "B999_q180_r4": karar(4, 999, 180), "B999_q180_r5": karar(5, 999, 180),
                                 "B99_q40_r1": karar(1, 99, 40), "B99_q40_r2": karar(2, 99, 40)}}
    sonuc |= oz_sinama_2()
    print(json.dumps(sonuc, ensure_ascii=False, indent=1))
    return sonuc


def oz_sinama_2():
    """Sürüm 2 sınamaları (md. 106a): sözcük karıştırma vekili, D_MIN varsayılanı, kesişim kararı, tek null yolunun değişmezliği.
    Ayrı tohum akışı ([TOHUM_A1, 3, ·]) → sürüm 1.1 öz-sınama alanları değişmez."""
    r = np.random.default_rng([TOHUM_A1, 3])
    BOS = 28
    # (1) token çok-kümesi, harf çok-kümesi ve boy korunur; token içi sıra korunur; boş token ve baştaki / sondaki BOS
    x = r.integers(0, 28, 3000).astype(np.int8)
    x[r.random(3000) < 0.22] = BOS
    x[0] = BOS; x[10] = BOS; x[11] = BOS; x[-1] = BOS          # baştaki BOS, ardışık BOS (boş token), sondaki BOS
    def tokenlar(y):
        t, cur = [], []
        for v in y.tolist():
            if v == BOS:
                t.append(tuple(cur)); cur = []
            else:
                cur.append(v)
        t.append(tuple(cur))
        return sorted(u for u in t if u)
    Vs = sozcuk_vekil(x, 20, np.random.default_rng([TOHUM_A1, 3, 1]), BOS)
    L = x[x != BOS]
    ok_tok, ok_harf = True, True
    for v in Vs:
        ok_harf &= bool(len(v) == len(L) and np.array_equal(np.sort(v), np.sort(L)))
        # vekilin token sınırları bilinmiyor: tokenları gözlenen token boylarından değil, permütasyonu yeniden üreterek denetle
    rr = np.random.default_rng([TOHUM_A1, 3, 1])
    harf = x != BOS; tid = np.cumsum(~harf)[harf]; m = int(np.count_nonzero(~harf)) + 1
    tok = [tuple(L[tid == k].tolist()) for k in range(m)]
    for v in Vs:
        pm = rr.permutation(m)
        ok_tok &= bool(list(v) == [h for k in pm for h in tok[k]])
    ok_tok &= tokenlar(x) == sorted(u for u in tok if u)
    # (2) belirlenimcilik: aynı tohum → aynı vekil
    ok_det = bool(np.array_equal(Vs, sozcuk_vekil(x, 20, np.random.default_rng([TOHUM_A1, 3, 1]), BOS)))
    # (3) tek token'lı parça: vekil gözlenene eşit (permütasyon yok)
    y = r.integers(0, 28, 150).astype(np.int8)
    ok_tek = bool(np.array_equal(sozcuk_vekil(y, 3, np.random.default_rng([TOHUM_A1, 3, 2]), BOS), np.tile(y, (3, 1))))
    # (4) D_MIN varsayılanı 1 ve t3_A ile birebir
    c = r.random(DMAX)
    f_dmin = float(np.max(np.abs(t3_A_dmin(c, D_MIN) - t3_A(c))))
    # (5) kesişim kararı (q = 20; B = 999 → r ≤ 49; B = 99 → r ≤ 4)
    o = lambda rr_, B_, P_: {"r": rr_, "B": B_, "P_argmax": P_}
    kk = {"iki_p_B999_49_49": karar_kesisim(o(49, 999, 7), o(49, 999, 5), 20, "iki_p"),
          "iki_p_B999_49_50": karar_kesisim(o(49, 999, 7), o(50, 999, 7), 20, "iki_p"),
          "iki_p_B99_4_4": karar_kesisim(o(4, 99, 3), o(4, 99, 3), 20, "iki_p"),
          "iki_p_B99_5_0": karar_kesisim(o(5, 99, 3), o(0, 99, 3), 20, "iki_p"),
          "ayni_P_7_7": karar_kesisim(o(0, 99, 7), o(0, 99, 7), 20, "ayni_P"),
          "ayni_P_7_14": karar_kesisim(o(0, 99, 7), o(0, 99, 14), 20, "ayni_P"),
          "kat_P_7_14": karar_kesisim(o(0, 99, 7), o(0, 99, 14), 20, "kat_P"),
          "kat_P_14_7": karar_kesisim(o(0, 99, 14), o(0, 99, 7), 20, "kat_P"),
          "kat_P_6_4": karar_kesisim(o(0, 99, 6), o(0, 99, 4), 20, "kat_P")}
    beklenen = {"iki_p_B999_49_49": True, "iki_p_B999_49_50": False, "iki_p_B99_4_4": True, "iki_p_B99_5_0": False,
                "ayni_P_7_7": True, "ayni_P_7_14": False, "kat_P_7_14": True, "kat_P_14_7": True, "kat_P_6_4": False}
    # (6) iki null kipinde Markov kolu tek null kipiyle aynı (aynı tohum akışı; sözcük akışı ayrı)
    xs = []
    for k in range(3):
        z = r.integers(0, 28, 400).astype(np.int8); z[r.random(400) < 0.2] = BOS; z[:2] = r.integers(0, 28, 2)
        xs.append(z)
    tek = t3_test(xs, 5, (900, 1), 29, BOS, 1, ("markov",))
    iki = t3_test(xs, 5, (900, 1), 29, BOS, 1, ("markov", "sozcuk"), (901, 1))
    sadece_s = t3_test(xs, 5, (900, 1), 29, BOS, 1, ("sozcuk",), (901, 1))
    return {"s2_sozcuk_vekil_harf_cok_kumesi_ve_boy_korunur": ok_harf,
            "s2_sozcuk_vekil_token_permutasyonu_token_ici_sira_korunur": bool(ok_tok),
            "s2_sozcuk_vekil_ayni_tohum_ayni_vekil": ok_det,
            "s2_tek_tokenli_parca_vekil_esit_gozlenen": ok_tek,
            "s2_D_MIN_varsayilan": D_MIN, "s2_t3_A_dmin_varsayilan_esit_t3_A_fark": f_dmin,
            "s2_kesisim_ornekleri_dogru": kk == beklenen, "s2_kesisim_ornekleri": kk,
            "s2_iki_null_markov_kolu_tek_null_ile_ayni": iki["markov"] == tek,
            "s2_iki_null_sozcuk_kolu_tek_null_ile_ayni": iki["sozcuk"] == sadece_s,
            "s2_p_kesisim_max": iki["p_kesisim"] == max(iki["markov"]["p"], iki["sozcuk"]["p"])}


def arg(ad, vars_):
    return sys.argv[sys.argv.index(ad) + 1] if ad in sys.argv else vars_


if __name__ == "__main__":
    if os.environ.get("PYTHONHASHSEED") != "0":
        sys.exit("PYTHONHASHSEED=0 gerekli")
    if "--kuran" in sys.argv:
        sys.exit("DURDU: Kur'an kipi kapalı (ön-kayıt sürüm 2, DONDURULMADI, AÇIK-10 / AÇIK-11 seçilmedi; md. 71c, 79, 58c, 106a).")
    if "--oz-sinama" in sys.argv:
        oz_sinama(); sys.exit()
    if "--sentetik" not in sys.argv:
        sys.exit(__doc__)
    dmin = int(arg("--dmin", str(D_MIN))); q = int(arg("--q", str(Q_VARSAYILAN)))
    nul = arg("--null", "iki")
    if nul not in ("iki", "markov", "sozcuk"):
        sys.exit("--null iki | markov | sozcuk")
    nuller = NULLER if nul == "iki" else (nul,)
    kural = arg("--kesisim", None)
    if nul == "iki" and kural not in KESISIM_KURALLARI:
        sys.exit(f"--null iki iken --kesisim zorunlu: {' | '.join(KESISIM_KURALLARI)} (ön-kayıt AÇIK-11 seçilmedi)")
    if not 1 <= dmin <= DMIN_UST:
        sys.exit(f"--dmin 1..{DMIN_UST} aralığında olmalı (ön-kayıt §5.1; denetim Ö-2)")
    dsec = arg("--dil", "D2"); sema = arg("--sema", "S1_VIG_blok"); rho = float(arg("--oran", "0"))
    atlama = int(arg("--atlama", "0"))
    R = int(arg("--R", "10")); B = int(arg("--B", "19")); lmin = int(arg("--lmin", str(L_MIN)))
    if B + 1 < q:
        print(f"UYARI: (B + 1) = {B + 1} < q = {q}: p ≤ 1/q ulaşılamaz, red tanım gereği imkânsız (denetim Ö-2); red_q bilgi taşımaz.",
              file=sys.stderr, flush=True)
    k = 1 if "--tek" in sys.argv else int(arg("--parca-sayisi", "114"))
    di = 1 if dsec == "D1" else 2
    si = len(T14.SEMALAR) if sema == SEMA_ATLAMA else T14.SEMALAR.index(sema)
    if (sema == SEMA_ATLAMA) != (atlama > 0):
        sys.exit("--atlama yalnız ve zorunlu olarak S2_ELS_atlama ile")
    ek = (atlama,) if atlama else ()
    t0 = time.time()
    dil = T14.D1() if dsec == "D1" else T14.D2()
    metinler = dil.uret(R, rng_(90, di))
    ret, ayrinti = 0, []
    for i, (L, wl) in enumerate(metinler):
        re = rng_(91, di, si + 1, int(round(rho * 1000)) + 1, i + 1, *ek)
        Lg, wg = gom_atlama(L, wl, rho, atlama, re) if atlama else T14.gom(L, wl, sema, rho, re)
        boy = np.array([len(Lg)]) if k == 1 else sentetik_boylar(len(Lg), k, lmin, rng_(92, di, i + 1))
        ak = [a for a in kes(Lg, wg, boy) if (a != T14.SP).sum() >= lmin]
        oran_t = int(round(rho * 1000)) + 1
        o = t3_test(ak, B, (93, di, si + 1, oran_t, i + 1, *ek), T14.A + 1, T14.SP, dmin, nuller,
                    (95, di, si + 1, oran_t, i + 1, *ek))
        if nul == "iki":
            o["red_markov"] = karar(o["markov"]["r"], B, q); o["red_sozcuk"] = karar(o["sozcuk"]["r"], B, q)
            o["red_q"] = karar_kesisim(o["markov"], o["sozcuk"], q, kural)
        else:
            o["red_q"] = karar(o["r"], B, q)
        ret += o["red_q"]; ayrinti.append(o)
        print(i, o, round(time.time() - t0), "sn", flush=True)
    ozet = {"etiket": "SENTETİK (Aşama 1 iskelet duman denemesi); Kur'an verisi OKUNMADI; bulgu değil",
            "dil": dsec, "sema": sema, "oran": rho, "atlama": atlama or None, "dmin": dmin, "q": q,
            "R": R, "B": B, "parca_sayisi_istenen": k, "lmin": lmin,
            "red_orani": ret / R, "mc_hata": round(math.sqrt(max(ret / R * (1 - ret / R), 1 / R) / R), 3),
            "ayrinti": ayrinti, "numpy": np.__version__}
    if nul != "markov":                                  # tek null (markov) kipinde alan eklenmez: sürüm 1.1 çıktısıyla bayt eşitlik
        ozet |= {"null": nul, "kesisim": kural if nul == "iki" else None, "surum": 2}
    gunluk = {"sure_sn": round(time.time() - t0)}      # D-10: SHA'ya giren çıktının dışında
    print(json.dumps({k_: v for k_, v in ozet.items() if k_ != "ayrinti"} | gunluk, ensure_ascii=False))
    ad = arg("--cikti", None)
    if ad:
        os.makedirs(OUT, exist_ok=True)
        json.dump(ozet, open(f"{OUT}/{ad}.json", "w"), ensure_ascii=False, indent=1)
        json.dump(gunluk, open(f"{OUT}/{ad}.gunluk.json", "w"), ensure_ascii=False, indent=1)
