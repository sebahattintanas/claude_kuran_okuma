"""Aile 3 — Aşama 1: T3 (Kasiski / periyot) ön-kayıt betiği — İSKELET, SÜRÜM 1.1, DONDURULMADI.
Ön-kayıt: notlar/ONKAYIT_aile3_asama1.md (sürüm 1.1). Kararlar: md. 58b, 71c–h, 77a, 78, 79, 83, 83a, 86, 90.

KÖRLÜK / KİP: Bu sürümde YALNIZ SENTETİK kip çalışır. Kur'an kipi KAPALIDIR: `kuran_parcalari()` NotImplementedError
fırlatır ve `--kuran` bayrağı betiği durdurur. Betik veri/ altındaki hiçbir dosyayı açmaz; metin_taban / aile3_taban
modüllerini içe aktarmaz. Gerçek koşu: ön-kayıt dondurulduktan (Seviye 3) ve T2'den sonra (md. 71c), ayrı Seviye 3 kararıyla.

T3 istatistiği `betikler/aile3_t14_guc.py`'den BİREBİR içe aktarılır (t3_A, DMAX = 100, PMAX = 25; yerel taban ±3).
Sürüm 1: gecikme alt sınırı D_MIN (ön-kayıt AÇIK-7; matematikçi M1). t3_A_dmin(c, D_MIN): A_P yalnız d ≥ D_MIN katlarından,
yerel taban yalnız e ≥ D_MIN komşulardan. D_MIN = 1 ⇔ T14 t3_A (öz-sınama birebir denetler). D_MIN SEÇİLMEDİ: varsayılan YOK;
sentetik kipte --dmin zorunlu, Kur'an kipi kapalı.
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
  --sentetik --dmin D --dil D1|D2 --sema S --oran ρ --R n --B b [--atlama a] [--q q] [--tek | --parca-sayisi k] [--lmin L] [--cikti ad]
        şema S2_ELS_atlama (sürüm 1, denetim B-4 / D-12): atlama a orandan BAĞIMSIZ; ρN harf, a aralıkla, uzunluğu ρNa olan
        bitişik bir pencerede (ρ·a ≤ 1 şart). Öteki şemalar aile3_t14_guc gom() ile aynı.
        sentetik metin (aile3_t14_guc D1 / D2) → gömme (aynı gom()) → parçalara kes → T3 öz-vekil testi.
        Parça boyları SENTETİKTİR (log-düzgün, toplamı N_HARF); Kur'an'ın sûre boyları kullanılmaz.
  --kuran                                     KAPALI (durur).
Tohum kökü 20261208; PYTHONHASHSEED=0 zorunlu. Kriptolog, 2026-12-08 (Mercek Oturum 22). Etiket: Aşama 1 iskeleti; bulgu değil.
"""
import importlib.util, json, math, os, sys, time
import numpy as np

sys.dont_write_bytecode = True
K = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/..")
OUT = f"{K}/ciktilar/aile3"
TOHUM_A1 = 20261208
Q_VARSAYILAN = 20                       # α_T3 = 1/q; sentetik çıktıda red_q alanı bu q ile (AÇIK-1/2 kararına göre --q)
D_MIN = None                            # SEÇİLMEDİ (ön-kayıt AÇIK-7). Kur'an kipinde seçilen değer buraya yazılır ve parmak izine girer.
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


def t3_test(parca_akislari, B, tohum, S, BOS, dmin):
    """parca_akislari: gözlenen parçaların sembol akışları (harf + BOS). Dönüş: S_0, p, r, S vektörü özeti."""
    yapi_harf = [x[x != BOS] for x in parca_akislari]
    boylar = [len(h) for h in yapi_harf]
    yapi = Parcalar(boylar)
    L0 = np.concatenate(yapi_harf)
    cu = markov2(parca_akislari, S)
    V = np.empty((B, len(L0)), np.int8)
    ofs = 0
    for j, x in enumerate(parca_akislari):
        n = boylar[j]
        V[:, ofs:ofs + n] = vekil_parca(cu, int(x[0]), int(x[1]), n, B, rng_(*tohum, j + 1), S, BOS)
        ofs += n
    Am = np.empty((B + 1, PMAX - 1))
    Am[0] = t3_A_dmin(c_havuzlu(L0, yapi), dmin)
    for i in range(B):
        Am[i + 1] = t3_A_dmin(c_havuzlu(V[i], yapi), dmin)
    Sv = S_simetrik(Am)
    p, r = p_sira(Sv)
    P_yildiz = int(np.argmax(np.abs((Am[0] - Am.mean(0)) / Am.std(0, ddof=1)))) + 2
    return {"S0": float(Sv[0]), "p": p, "r": r, "B": B, "dmin": dmin, "P_argmax": P_yildiz, "parca": len(boylar), "harf": int(len(L0))}

# ------------------------------------------------------------------ Kur'an kipi: KAPALI
def kuran_parcalari(kol="ana"):
    raise NotImplementedError("Kur'an kipi KAPALI: ön-kayıt sürüm 1.1, DONDURULMADI, D_MIN seçilmedi (md. 71c: gerçek koşu T2 sonrası; dondurma ve koşu Seviye 3).")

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
    print(json.dumps(sonuc, ensure_ascii=False, indent=1))
    return sonuc


def arg(ad, vars_):
    return sys.argv[sys.argv.index(ad) + 1] if ad in sys.argv else vars_


if __name__ == "__main__":
    if os.environ.get("PYTHONHASHSEED") != "0":
        sys.exit("PYTHONHASHSEED=0 gerekli")
    if "--kuran" in sys.argv:
        sys.exit("DURDU: Kur'an kipi kapalı (ön-kayıt sürüm 1.1, DONDURULMADI, D_MIN seçilmedi; md. 71c, 79, 58c).")
    if "--oz-sinama" in sys.argv:
        oz_sinama(); sys.exit()
    if "--sentetik" not in sys.argv:
        sys.exit(__doc__)
    if "--dmin" not in sys.argv:
        sys.exit("--dmin zorunlu (D_MIN seçilmedi; ön-kayıt AÇIK-7). Sürüm 0 tanımı için --dmin 1.")
    dmin = int(arg("--dmin", None)); q = int(arg("--q", str(Q_VARSAYILAN)))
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
        o = t3_test(ak, B, (93, di, si + 1, int(round(rho * 1000)) + 1, i + 1, *ek), T14.A + 1, T14.SP, dmin)
        o["red_q"] = karar(o["r"], B, q); ret += o["red_q"]; ayrinti.append(o)
        print(i, o, round(time.time() - t0), "sn", flush=True)
    ozet = {"etiket": "SENTETİK (Aşama 1 iskelet duman denemesi); Kur'an verisi OKUNMADI; bulgu değil",
            "dil": dsec, "sema": sema, "oran": rho, "atlama": atlama or None, "dmin": dmin, "q": q,
            "R": R, "B": B, "parca_sayisi_istenen": k, "lmin": lmin,
            "red_orani": ret / R, "mc_hata": round(math.sqrt(max(ret / R * (1 - ret / R), 1 / R) / R), 3),
            "ayrinti": ayrinti, "numpy": np.__version__}
    gunluk = {"sure_sn": round(time.time() - t0)}      # D-10: SHA'ya giren çıktının dışında
    print(json.dumps({k_: v for k_, v in ozet.items() if k_ != "ayrinti"} | gunluk, ensure_ascii=False))
    ad = arg("--cikti", None)
    if ad:
        os.makedirs(OUT, exist_ok=True)
        json.dump(ozet, open(f"{OUT}/{ad}.json", "w"), ensure_ascii=False, indent=1)
        json.dump(gunluk, open(f"{OUT}/{ad}.gunluk.json", "w"), ensure_ascii=False, indent=1)
