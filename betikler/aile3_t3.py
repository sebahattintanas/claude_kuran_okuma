"""Aile 3 — Aşama 1: T3 (Kasiski / periyot) ön-kayıt betiği — İSKELET, SÜRÜM 3.2, DONDURULMADI.
Ön-kayıt: notlar/ONKAYIT_aile3_asama1.md (sürüm 3.2). Kararlar: md. 58b, 71c–h, 77a, 78, 79, 83, 83a, 86, 90, 106, 107, 108, 109.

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
Sürüm 3 (denetim rapor_aile3_asama1_2 Z-3, Ö-3; matematikçi kartı 3 S4-1, S4-3):
  - KOŞULAMADI (ön-kayıt §7.3, Z-3): bir null'da herhangi bir P için ss_P = 0 ya da sonlu olmayan değer çıkarsa o null'un özeti
    {"kosulamadi": True, p = r = S0 = P_argmax = None} olur; karar(…) / karar_kesisim(…) None döner (True ya da False DEĞİL; red sayılmaz).
    NaN yokken dönüş sözlükleri sürüm 2 ile bayt aynı.
  - KOMŞU SINIF KORUMALI karıştırma (ön-kayıt §6.3 seçenek (b); AÇIK-10 SEÇİLMEDİ): token sınıfı = (başta ال var mı [tek harflik
    و / ف / ب / ل önekinden sonra da], son harf); sınıf dizisi komşu sınıf çiftleri ve ilk sınıf korunarak düzgün rastgele yeniden
    dizilir (Euler yolu: Wilson algoritmasıyla düzgün rastgele son çıkış ağacı + düzgün kenar sıraları; Altschul ve Erickson 1985,
    Kandel ve ark. 1996, Jiang ve ark. 2008 uShuffle), sonra her sınıfın tokenları kendi içinde düzgün permüte edilir.
    Yalnız seçenek (--karistirma komsu_sinif); varsayılan "serbest" yol sürüm 2 ile bayt aynı.
  - KENAR SABİT (matematikçi S4-3; yalnız sentetik kapı için önerilen kural, V paketi): --kenar-sabit iken parçanın ilk ve son tokenı
    yerinde kalır, karıştırma iç tokenlarda yapılır. Varsayılan kapalı.
  - parca_no (Ö-3): t3_test vekil tohumunun son bileşeni varsayılan j + 1 (eşiği geçen parçalar arasındaki sıra); Kur'an kipinde
    sûre numarası listesi verilir (sürüm 4). Varsayılan yol sürüm 2 ile bayt aynı.
Sürüm 3.1 (denetim rapor_aile3_asama1_3 Z-4, Ö-1, Ö-3):
  - KOŞULAMADI, tam eşitlik (Z-4): `_ozet` dejenereliği ss'ye EK olarak tam eşitlikle denetler — bir sütunun bütün satırları kayan
    noktada birebir aynıysa (np.ptp(Am, 0) == 0) o null koşulamadı. Matematiksel olarak sabit bir sütunun ss'si kayan noktada çoğu
    zaman tam 0 çıkmaz (≈ 1e-17); sürüm 3 bu durumda p = 1, karar False veriyordu. Dejenerelik yokken dönüşler sürüm 3 ile bayt aynı.
  - Öz-sınama `oz_sinama_3_1` (ayrı tohum akışı [TOHUM_A1, 5, ·]): hiçbir sütununda ss tam 0 olmayan tam dejenere örnek
    (np.tile(default_rng(0).normal(0, 0.01, 24), (1000, 1)), B = 999) → koşulamadı, karar None; tek satırı bozulmuş eşi koşulur;
    komşu sınıf düzgünlüğü 8 tokenlık dizide dört ek tohumla (Ö-1).
  - Ö-3: kapı çıktısına (sürüm 4) `karistirma` ve `kenar_sabit` alanları HER ZAMAN yazılacak (ön-kayıt §8.2); sentetik duman kipinde
    bayt eşitlik için yalnız varsayılan dışı kipte yazılmaya devam eder.
Sürüm 3.2 (KARARLAR md. 108, md. 109; kullanıcı kararları, sonuç görülmeden):
  - md. 108 (Kart 11, kullanıcı: "(c) Aynı ya da katı periyot") → KARAR_KESISIM = "kat_P"; md. 109 (Kart 10, kullanıcı: "(b) Komşu tür
    korunarak") → KARAR_KARISTIRMA = "komsu_sinif". KESISIM / KARISTIRMA bu sabitlere bağlandı; Kur'an kipi (sürüm 4) ve kapı / güç
    kipi YALNIZ bu değerlerle koşulur (ön-kayıt §6.3, §6.4, §8.2, §8.3).
  - Sentetik duman kipinin komut satırı VARSAYILANLARI BİLEREK DEĞİŞTİRİLMEDİ (--karistirma varsayılanı "serbest", --kesisim iki null
    kipinde zorunlu): sürüm 1 / 2 duman çıktılarının bayt eşit yeniden üretimi bu varsayılanlara bağlıdır. Seçilmeyen kipler
    ("serbest", "iki_p", "ayni_P") yalnız yeniden üretim ve öz-sınama içindir; kapı / güç / Kur'an kipinde kullanılmaz.
  - Öz-sınama `oz_sinama_3_2`: sabitlerin karar değerlerine eşitliği ve seçenek listelerinde bulunması; kat_P kuralının kart
    örnekleri (7 / 14 geçer, 7 / 21 geçer, 14 / 21 geçmez — "katı" geçişli değil; 7 / 7 geçer). Veri okumaz, rastgelelik yok.

Kipler:
  --oz-sinama                                 birebirlik ve karar kuralı sınamaları (veri okumaz)
  --sentetik [--null iki|markov|sozcuk] [--kesisim iki_p|ayni_P|kat_P] [--karistirma serbest|komsu_sinif] [--kenar-sabit]
        [--dmin D] --dil D1|D2 --sema S --oran ρ --R n --B b
        [--atlama a] [--q q] [--tek | --parca-sayisi k] [--lmin L] [--cikti ad]
        --null varsayılanı iki (md. 106a); iki iken --kesisim zorunlu (karar md. 108: kat_P; varsayılan yok). --karistirma varsayılanı
        "serbest" yalnız bayt eşit yeniden üretim içindir (karar md. 109: komsu_sinif). --dmin varsayılanı 1.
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
KESISIM_KURALLARI = ("iki_p", "ayni_P", "kat_P")   # ön-kayıt AÇIK-11 seçenekleri; "iki_p" md. 106a lafzı (seçilmedi, md. 108)
KARAR_KESISIM = "kat_P"                 # md. 108 (Kart 11, kullanıcı: "(c) Aynı ya da katı periyot"); kapı / güç / Kur'an kipinde YALNIZ bu
KESISIM = KARAR_KESISIM                 # Kur'an kipi (sürüm 4) bu değeri kullanır ve parmak izine yazar
KARISTIRMA_KIPLERI = ("serbest", "komsu_sinif")    # ön-kayıt §6.3, AÇIK-10 (Kart 10) seçenekleri (a), (b); (c) seçilmedi (md. 109), betikte yok
KARAR_KARISTIRMA = "komsu_sinif"        # md. 109 (Kart 10, kullanıcı: "(b) Komşu tür korunarak"); kapı / güç / Kur'an kipinde YALNIZ bu
KARISTIRMA = KARAR_KARISTIRMA           # Kur'an kipi (sürüm 4) bu değeri kullanır ve parmak izine (`KARISTIRMA`) yazar
# Sentetik duman kipinin komut satırı varsayılanları (--karistirma serbest; --kesisim zorunlu) bayt eşit yeniden üretim için DEĞİŞMEDİ (sürüm 3.2).
# Komşu sınıf tanımı için harf kodları. Sentetik kip: mt_sentetik.py satır 48 (AL, LL, WW, …, BB, FF = 0, 1, 2, …, 8, 9) ile aynı
# indis uzayı (D1 / D2 harfleri soyuttur; aynı indisler kullanılır). Kur'an kipinde (sürüm 4) aile3_taban rasm-2 tip listesinden
# karakterle kurulur: ا (elif), ل (lam), önekler و ف ب ل.
SINIF_KOD_SENTETIK = {"elif": 0, "lam": 1, "onek": (2, 9, 8, 1)}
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


def token_sinifi(tok, kod):
    """Komşu sınıf (ön-kayıt §6.3 (b); matematikçi kartı 3 S4-1): (başta ال var mı, son harf). ال = (elif, lam) başta ya da tek harflik
    önekten (kod["onek"]) hemen sonra. Boş (harfsiz) token ayrı sınıf. Dönüş tam sayı: al · 64 + son harf; boş token −1."""
    if len(tok) == 0:
        return -1
    e, l = kod["elif"], kod["lam"]
    al = (len(tok) >= 2 and tok[0] == e and tok[1] == l) or \
         (len(tok) >= 3 and tok[0] in kod["onek"] and tok[1] == e and tok[2] == l)
    return int(al) * 64 + int(tok[-1])


def komsu_sinif_sirasi(cs, r):
    """cs: sınıf dizisi (tam sayı). Komşu sınıf çiftlerinin sayıları ve ilk sınıf korunarak düzgün rastgele yeni sınıf dizisi
    (Euler yolu; Altschul–Erickson 1985 / Kandel ve ark. 1996 / uShuffle). (1) Wilson algoritması: son sınıfa yönelik düzgün rastgele
    son çıkış ağacı (her düğümde çıkış kenarı örnekleri arasından düzgün seçim → etiketli ağaçlar arasında düzgün). (2) Her düğümün
    öteki çıkış kenarları düzgün rastgele sıralanır, ağaç kenarı en sona. (3) İlk sınıftan yürünür. Dönüş: yeni sınıf dizisi (list)."""
    m = len(cs)
    if m <= 2:
        return list(cs)
    cik = {}
    for a, b in zip(cs[:-1], cs[1:]):
        cik.setdefault(a, []).append(b)
    son = cs[-1]
    agac, sec = {son}, {}
    for v in sorted(cik):
        u = v
        while u not in agac:
            sec[u] = int(r.integers(len(cik[u]))); u = cik[u][sec[u]]
        u = v
        while u not in agac:
            agac.add(u); u = cik[u][sec[u]]
    sira = {}
    for v in sorted(cik):
        kn = cik[v]
        if v == son:
            sira[v] = [kn[i] for i in r.permutation(len(kn))]
        else:
            k = sec[v]; obur = kn[:k] + kn[k + 1:]
            sira[v] = [obur[i] for i in r.permutation(len(obur))] + [kn[k]]
    ptr = {v: 0 for v in sira}
    yeni, u = [cs[0]], cs[0]
    while u in sira and ptr[u] < len(sira[u]):
        w = sira[u][ptr[u]]; ptr[u] += 1; yeni.append(w); u = w
    if len(yeni) != m:
        raise RuntimeError("Euler yolu tamamlanamadı")
    return yeni


def token_permutasyonu(tok, r, karistirma="serbest", kenar_sabit=False, sinif_kod=None):
    """Token sırası pm (tok[pm] = vekil). serbest: düzgün permütasyon; komsu_sinif: komşu sınıf çiftleri korunur, sınıf içi düzgün.
    kenar_sabit: ilk ve son token yerinde, karıştırma iç tokenlarda (S4-3)."""
    m = len(tok)
    if kenar_sabit:
        if m <= 3:
            return np.arange(m)
        ic = token_permutasyonu(tok[1:-1], r, karistirma, False, sinif_kod)
        return np.concatenate([[0], ic + 1, [m - 1]]).astype(np.int64)
    if karistirma == "serbest":
        return r.permutation(m)
    if karistirma != "komsu_sinif":
        raise ValueError(f"karıştırma kipi {karistirma!r} tanımsız (AÇIK-10)")
    cs = [token_sinifi(t, sinif_kod) for t in tok]
    yeni = komsu_sinif_sirasi(cs, r)
    havuz = {}
    for i, c in enumerate(cs):
        havuz.setdefault(c, []).append(i)
    for c in sorted(havuz):
        h = havuz[c]; havuz[c] = [h[i] for i in r.permutation(len(h))]
    ptr = {c: 0 for c in havuz}
    pm = np.empty(m, np.int64)
    for j, c in enumerate(yeni):
        pm[j] = havuz[c][ptr[c]]; ptr[c] += 1
    return pm


def sozcuk_vekil(x, B, r, BOS, karistirma="serbest", kenar_sabit=False, sinif_kod=None):
    """Sözcük karıştırma vekili (ön-kayıt §6.3; md. 106a). x: tek parçanın sembol akışı (harf + BOS). Token = iki BOS arası
    (boş token'lar harf taşımaz; düzgün permütasyonda yerleri harf akışını etkilemez). Her vekil: token sırası r.permutation(m),
    token içi harf sırası korunur, harfler birleştirilir. Dönüş (B, n_harf) int8; harf çok-kümesi ve boy gözlenenle birebir.
    Sürüm 3: karistirma = "komsu_sinif" ya da kenar_sabit iken token_permutasyonu(…); varsayılan yol sürüm 2 ile bayt aynı."""
    x = np.asarray(x)
    if karistirma != "serbest" or kenar_sabit:
        harf = x != BOS
        L = x[harf].astype(np.int8)
        tid = np.cumsum(~harf)[harf]
        m = int(np.count_nonzero(~harf)) + 1
        ln = np.bincount(tid, minlength=m).astype(np.int64)
        st = np.cumsum(ln) - ln
        tok = [L[st[k]:st[k] + ln[k]].tolist() for k in range(m)]
        n = len(L); ar = np.arange(n)
        out = np.empty((B, n), np.int8)
        for b in range(B):
            pm = token_permutasyonu(tok, r, karistirma, kenar_sabit, sinif_kod)
            l2 = ln[pm]; s2 = np.cumsum(l2) - l2
            out[b] = L[np.repeat(st[pm] - s2, l2) + ar]
        return out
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
    sd = Am.std(0, ddof=1)
    if not (np.all(np.isfinite(Am)) and np.all(np.isfinite(sd)) and np.all(sd > 0) and not np.any(np.ptp(Am, 0) == 0)):
        # ön-kayıt §7.3 (Z-3): ss_P = 0 ya da sonlu olmayan değer → bu null "koşulamadı"; p / r yok, karar None
        # sürüm 3.1 (Z-4): dejenerelik ayrıca TAM EŞİTLİKLE (sütunun bütün satırları aynı → ptp == 0); kayan noktada ss ≈ 1e-17 kaçmasın
        return {"kosulamadi": True, "S0": None, "p": None, "r": None, "B": B, "dmin": dmin, "P_argmax": None,
                "parca": len(boylar), "harf": int(len(L0))}
    Sv = S_simetrik(Am)
    p, r = p_sira(Sv)
    P_yildiz = int(np.argmax(np.abs((Am[0] - Am.mean(0)) / Am.std(0, ddof=1)))) + 2
    return {"S0": float(Sv[0]), "p": p, "r": r, "B": B, "dmin": dmin, "P_argmax": P_yildiz, "parca": len(boylar), "harf": int(len(L0))}


def kosulamadi(o):
    return bool(o.get("kosulamadi", False))


def karar_null(o, q=Q_VARSAYILAN):
    """Tek null kararı; koşulamadıysa None (red de, ret-yok da değil; Z-3)."""
    return None if kosulamadi(o) else karar(o["r"], o["B"], q)


def karar_kesisim(oM, oS, q, kural):
    """md. 106a: iki null'da da p ≤ 1/q (kesir kuralı her null'da ayrı: q · (r + 1) ≤ B + 1). AÇIK-11 ek şartları yalnız daraltır
    (ret bölgesi iki_p bölgesinin alt kümesi → boyut ≤ α_T3 korunur): ayni_P: P*_M = P*_S; kat_P: biri ötekinin katı."""
    if kural not in KESISIM_KURALLARI:
        raise ValueError(f"kesişim kuralı {kural!r} tanımsız (AÇIK-11)")
    if kosulamadi(oM) or kosulamadi(oS):
        return None                                   # §7.3 / Z-3: koşulamadı — karar yok (True OLMAZ, red sayılmaz)
    ok = karar(oM["r"], oM["B"], q) and karar(oS["r"], oS["B"], q)
    a, b = oM["P_argmax"], oS["P_argmax"]
    if kural == "ayni_P":
        ok = ok and a == b
    elif kural == "kat_P":
        ok = ok and (a % b == 0 or b % a == 0)
    return bool(ok)


def t3_test(parca_akislari, B, tohum, S, BOS, dmin=D_MIN, nuller=("markov",), tohum_s=None,
            karistirma="serbest", kenar_sabit=False, sinif_kod=None, parca_no=None):
    """parca_akislari: gözlenen parçaların sembol akışları (harf + BOS). nuller = ("markov",) sürüm 1.1 ile bayt aynı yol ve
    aynı dönüş sözlüğü. nuller içinde "sozcuk" varsa tohum_s zorunlu; dönüş {"markov": ..., "sozcuk": ..., "p_kesisim": max p}.
    Her null kendi B vekiliyle ayrı standartlaştırılır (gözlenen + kendi B vekili); iki null aynı gözlenen c_d'yi kullanır.
    Sürüm 3: parca_no (Ö-3) verilirse tohumun son bileşeni parca_no[j] (Kur'an kipinde sûre no), yoksa j + 1; koşulamadı → p_kesisim None."""
    pno = [j + 1 for j in range(len(parca_akislari))] if parca_no is None else [int(v) for v in parca_no]
    if len(pno) != len(parca_akislari) or len(set(pno)) != len(pno) or min(pno) < 1:
        raise ValueError("parca_no: parça başına tekil, ≥ 1 numara (tohumda 0 yok)")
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
            V[:, ofs:ofs + n] = vekil_parca(cu, int(x[0]), int(x[1]), n, B, rng_(*tohum, pno[j]), S, BOS)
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
            V[:, ofs:ofs + n] = sozcuk_vekil(x, B, rng_(*tohum_s, pno[j]), BOS, karistirma, kenar_sabit, sinif_kod)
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
    if kosulamadi(sonuc["markov"]) or kosulamadi(sonuc["sozcuk"]):
        sonuc["p_kesisim"] = None                    # §7.3 / Z-3
    else:
        sonuc["p_kesisim"] = max(sonuc["markov"]["p"], sonuc["sozcuk"]["p"])
    return sonuc

# ------------------------------------------------------------------ Kur'an kipi: KAPALI
def kuran_parcalari(kol="ana"):
    raise NotImplementedError("Kur'an kipi KAPALI: ön-kayıt sürüm 3, DONDURULMADI, kesişim kuralı ve karıştırma kapsamı seçilmedi (AÇIK-10, AÇIK-11; md. 71c: gerçek koşu T2 sonrası; dondurma ve koşu Seviye 3).")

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
    sonuc |= oz_sinama_3()
    sonuc |= oz_sinama_3_1()
    sonuc |= oz_sinama_3_2()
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


def oz_sinama_3():
    """Sürüm 3 sınamaları (ayrı tohum akışı [TOHUM_A1, 4, ·] → sürüm 1.1 / 2 alanları değişmez). Sentetik GÜÇ / KAPI koşusu DEĞİLDİR.
    (1) Z-3: boşluksuz 3 parça (tek token) + sözcük null'u → ss_P = 0 → koşulamadı; karar None (True değil); p_kesisim None.
    (2) komşu sınıf: komşu sınıf çift sayımları ve ilk / son sınıf korunur; token çok-kümesi ve token içi harf sırası korunur; aynı tohum →
        aynı vekil; küçük bir dizide geçerli bütün dizilişler kaba kuvvetle sayılır, örneklem düzgünlüğü ki-kare ile; geçersiz diziliş çıkmaz.
    (3) kenar_sabit: ilk ve son token yerinde (iki kipte). (4) parca_no = [1..k] ⇔ varsayılan (j + 1)."""
    from collections import Counter
    from itertools import permutations
    BOS = 28
    r = np.random.default_rng([TOHUM_A1, 4])
    # (1) koşulamadı
    xs = [r.integers(0, 28, n).astype(np.int8) for n in (150, 160, 170)]
    iki = t3_test(xs, 19, (910, 1), 29, BOS, 1, ("markov", "sozcuk"), (911, 1))
    oS = iki["sozcuk"]
    k1 = {"sozcuk_kosulamadi": kosulamadi(oS), "sozcuk_p_None": oS["p"] is None,
          "karar_null_None": karar_null(oS, 20) is None,
          "karar_kesisim_None_iki_p": karar_kesisim(iki["markov"], oS, 20, "iki_p") is None,
          "karar_kesisim_None_kat_P": karar_kesisim(iki["markov"], oS, 20, "kat_P") is None,
          "karar_kesisim_None_ters_sira": karar_kesisim(oS, iki["markov"], 20, "ayni_P") is None,
          "p_kesisim_None": iki["p_kesisim"] is None,
          "markov_kolu_kosuldu": not kosulamadi(iki["markov"]) and iki["markov"]["p"] is not None}
    ok_nan = all(v is True for v in k1.values())
    # (2) komşu sınıf: rastgele akış, D3 tarzı ال önekli tokenlarla
    kod = SINIF_KOD_SENTETIK
    tl = []
    for _ in range(700):
        g = list(r.integers(2, 28, int(r.integers(1, 6))))
        u = r.random()
        if u < 0.3: g = [0, 1] + g
        elif u < 0.4: g = [int(r.choice([2, 9, 8, 1])), 0, 1] + g
        tl.append(g)
    x = np.array(sum(([BOS] + t for t in tl), [])[1:] + [BOS], np.int8)    # sondaki BOS → boş token
    harf = x != BOS; L = x[harf]; tid = np.cumsum(~harf)[harf]; m = int(np.count_nonzero(~harf)) + 1
    ln = np.bincount(tid, minlength=m); st = np.cumsum(ln) - ln
    tok = [L[st[k]:st[k] + ln[k]].tolist() for k in range(m)]
    cs = [token_sinifi(t, kod) for t in tok]
    cift0 = Counter(zip(cs[:-1], cs[1:]))
    ok_cift, ok_uc, ok_tok, ok_harf = True, True, True, True
    rr = np.random.default_rng([TOHUM_A1, 4, 1])
    for _ in range(30):
        pm = token_permutasyonu(tok, rr, "komsu_sinif", False, kod)
        c2 = [cs[i] for i in pm]
        ok_cift &= Counter(zip(c2[:-1], c2[1:])) == cift0
        ok_uc &= c2[0] == cs[0] and c2[-1] == cs[-1]
        ok_tok &= sorted(pm.tolist()) == list(range(m))
    Vs = sozcuk_vekil(x, 20, np.random.default_rng([TOHUM_A1, 4, 2]), BOS, "komsu_sinif", False, kod)
    rr = np.random.default_rng([TOHUM_A1, 4, 2])
    for v in Vs:
        pm = token_permutasyonu(tok, rr, "komsu_sinif", False, kod)
        ok_harf &= v.tolist() == [h for k in pm for h in tok[k]]
    ok_det = bool(np.array_equal(Vs, sozcuk_vekil(x, 20, np.random.default_rng([TOHUM_A1, 4, 2]), BOS, "komsu_sinif", False, kod)))
    ornek_sinif = {"ال+x": token_sinifi([0, 1, 5], kod), "و+ال+x": token_sinifi([2, 0, 1, 5], kod), "x": token_sinifi([5], kod),
                   "ل+ا (ال değil)": token_sinifi([1, 0, 5], kod), "boş": token_sinifi([], kod)}
    ok_sinif = ornek_sinif == {"ال+x": 69, "و+ال+x": 69, "x": 5, "ل+ا (ال değil)": 5, "boş": -1}
    # düzgünlük: 8 token, sınıf dizisi A B A B A C A B (A = (ال, 3), B = (yok, 4), C = (yok, 0); token içerikleri ayrı)
    # → geçerli dizilişler (ilk sınıf ve komşu çift sayımları aynı) kaba kuvvetle: 3 sınıf dizisi × 4! × 3! = 432
    tk = [[0, 1, 3], [4], [0, 1, 5, 3], [6, 4], [0, 1, 7, 3], [12, 0], [0, 1, 9, 3], [7, 4]]
    cs8 = [token_sinifi(t, kod) for t in tk]
    c08 = Counter(zip(cs8[:-1], cs8[1:]))
    gecerli = set()
    for pmt in permutations(range(8)):
        c2 = [cs8[i] for i in pmt]
        if c2[0] == cs8[0] and Counter(zip(c2[:-1], c2[1:])) == c08:
            gecerli.add(pmt)
    rr = np.random.default_rng([TOHUM_A1, 4, 3])
    say = Counter(tuple(token_permutasyonu(tk, rr, "komsu_sinif", False, kod).tolist()) for _ in range(30000))
    gecersiz = sum(v for k_, v in say.items() if k_ not in gecerli)
    from scipy.stats import chisquare
    f = np.array([say.get(k_, 0) for k_ in sorted(gecerli)])
    p_ki = float(chisquare(f).pvalue)
    # (3) kenar_sabit
    rr = np.random.default_rng([TOHUM_A1, 4, 4])
    ok_kenar = all((lambda pm: pm[0] == 0 and pm[-1] == m - 1 and sorted(pm.tolist()) == list(range(m)))(
        token_permutasyonu(tok, rr, kip, True, kod)) for kip in KARISTIRMA_KIPLERI for _ in range(10))
    # (4) parca_no = 1..k ⇔ varsayılan
    ys = []
    for _ in range(3):
        z = r.integers(0, 28, 300).astype(np.int8); z[r.random(300) < 0.2] = BOS; z[:2] = r.integers(0, 28, 2); ys.append(z)
    a1 = t3_test(ys, 5, (920, 1), 29, BOS, 1, ("markov", "sozcuk"), (921, 1))
    a2 = t3_test(ys, 5, (920, 1), 29, BOS, 1, ("markov", "sozcuk"), (921, 1), parca_no=[1, 2, 3])
    a3 = t3_test(ys, 5, (920, 1), 29, BOS, 1, ("markov", "sozcuk"), (921, 1), parca_no=[7, 2, 3])
    return {"s3_kosulamadi_dogru": ok_nan, "s3_kosulamadi_ayrinti": k1,
            "s3_komsu_sinif_tanim_ornekleri_dogru": ok_sinif,
            "s3_komsu_sinif_cift_sayimlari_korunur": bool(ok_cift), "s3_komsu_sinif_ilk_son_sinif_korunur": bool(ok_uc),
            "s3_komsu_sinif_token_permutasyonu": bool(ok_tok),
            "s3_komsu_sinif_token_ici_sira_ve_harf_akisi_dogru": bool(ok_harf),
            "s3_komsu_sinif_ayni_tohum_ayni_vekil": ok_det,
            "s3_komsu_sinif_8_token_gecerli_dizilis": len(gecerli), "s3_komsu_sinif_8_token_gecersiz_ornek": int(gecersiz),
            "s3_komsu_sinif_8_token_gorulen_dizilis": len(say), "s3_komsu_sinif_8_token_ki_kare_p": round(p_ki, 4),
            "s3_komsu_sinif_duzgunluk_gecer_p_ust_0_001": bool(gecersiz == 0 and len(say) == len(gecerli) and p_ki > 0.001),
            "s3_kenar_sabit_ilk_son_yerinde": bool(ok_kenar),
            "s3_parca_no_1_k_esit_varsayilan": a1 == a2, "s3_parca_no_farkli_tohum_farkli_vekil": a1 != a3}


def oz_sinama_3_1():
    """Sürüm 3.1 sınamaları (ayrı tohum akışı [TOHUM_A1, 5, ·] → sürüm 1.1 / 2 / 3 alanları değişmez). Sentetik GÜÇ / KAPI koşusu DEĞİLDİR.
    (1) Z-4: hiçbir sütununda ss tam 0 olmayan tam dejenere Am (denetçinin örneği) → koşulamadı, p None, karar None; eski kural (yalnız ss > 0)
        bunu yakalamıyordu (alan: tam 0 ss'li sütun sayısı). Tek satırı bozulmuş eşi dejenere değil → koşulur.
    (2) Ö-1: komşu sınıf düzgünlüğü, oz_sinama_3'teki 8 tokenlık dizide dört ek tohumla (her biri 30 000 çekiliş; eşik 0,001)."""
    from collections import Counter
    from itertools import permutations
    from scipy.stats import chisquare
    # (1) Z-4
    Am = np.tile(np.random.default_rng(0).normal(0, 0.01, 24), (1000, 1))
    sd = Am.std(0, ddof=1)
    o = _ozet(Am, 999, 1, [1000], np.zeros(1000))
    Am2 = Am.copy(); Am2[0] += np.random.default_rng([TOHUM_A1, 5, 1]).normal(0, 0.01, 24)
    o2 = _ozet(Am2, 999, 1, [1000], np.zeros(1000))
    k1 = {"tam_0_ss_sutun_sayisi": int(np.count_nonzero(sd == 0)), "eski_kural_ss_pozitif_yakalamazdi": bool(np.all(sd > 0)),
          "kosulamadi": kosulamadi(o), "p_None": o["p"] is None, "karar_null_None": karar_null(o, 20) is None,
          "karar_kesisim_None": karar_kesisim(o, o2, 20, "iki_p") is None, "bozulmus_es_kosulur": not kosulamadi(o2) and o2["p"] is not None}
    ok_z4 = (k1["kosulamadi"] and k1["p_None"] and k1["karar_null_None"] and k1["karar_kesisim_None"] and k1["bozulmus_es_kosulur"])
    # (2) Ö-1: aynı 8 tokenlık dizi (oz_sinama_3), dört ek tohum
    kod = SINIF_KOD_SENTETIK
    tk = [[0, 1, 3], [4], [0, 1, 5, 3], [6, 4], [0, 1, 7, 3], [12, 0], [0, 1, 9, 3], [7, 4]]
    cs8 = [token_sinifi(t, kod) for t in tk]
    c08 = Counter(zip(cs8[:-1], cs8[1:]))
    gecerli = sorted(pmt for pmt in permutations(range(8))
                     if cs8[pmt[0]] == cs8[0] and Counter(zip([cs8[i] for i in pmt][:-1], [cs8[i] for i in pmt][1:])) == c08)
    gs = set(gecerli)
    ps, gecersiz, gorulen = [], 0, []
    for t in range(1, 5):
        rr = np.random.default_rng([TOHUM_A1, 5, 2, t])
        say = Counter(tuple(token_permutasyonu(tk, rr, "komsu_sinif", False, kod).tolist()) for _ in range(30000))
        gecersiz += sum(v for k_, v in say.items() if k_ not in gs)
        gorulen.append(len(say))
        ps.append(round(float(chisquare(np.array([say.get(k_, 0) for k_ in gecerli])).pvalue), 4))
    return {"s31_dejenere_kosulamadi_dogru": bool(ok_z4), "s31_dejenere_ayrinti": k1,
            "s31_komsu_sinif_coklu_tohum_ki_kare_p": ps, "s31_komsu_sinif_coklu_tohum_gorulen": gorulen,
            "s31_komsu_sinif_coklu_tohum_gecersiz": int(gecersiz),
            "s31_komsu_sinif_coklu_tohum_gecer_p_ust_0_001": bool(gecersiz == 0 and all(g == len(gecerli) for g in gorulen)
                                                                and all(p_ > 0.001 for p_ in ps))}


def oz_sinama_3_2():
    """Sürüm 3.2 sınamaları (md. 108, 109): karar sabitleri ve kat_P kuralının kart örnekleri. Veri okumaz, rastgelelik yok → önceki alanlar değişmez."""
    def o(r, B, P):
        return {"r": r, "B": B, "P_argmax": P}
    ornek = {f"kat_P_{a}_{b}": karar_kesisim(o(0, 99, a), o(0, 99, b), 20, KARAR_KESISIM)
             for a, b in ((7, 7), (7, 14), (7, 21), (14, 21), (21, 14), (2, 25))}
    beklenen = {"kat_P_7_7": True, "kat_P_7_14": True, "kat_P_7_21": True, "kat_P_14_21": False, "kat_P_21_14": False, "kat_P_2_25": False}
    ornek_p = {"kat_P_7_14_r5_B99": karar_kesisim(o(5, 99, 7), o(0, 99, 14), 20, KARAR_KESISIM)}   # p > 0,05 → katı olsa da geçmez
    ok = (KARAR_KESISIM == "kat_P" and KARAR_KARISTIRMA == "komsu_sinif" and KESISIM == KARAR_KESISIM and KARISTIRMA == KARAR_KARISTIRMA
          and KARAR_KESISIM in KESISIM_KURALLARI and KARAR_KARISTIRMA in KARISTIRMA_KIPLERI and ornek == beklenen and ornek_p["kat_P_7_14_r5_B99"] is False)
    return {"s32_karar_sabitleri_md108_md109_dogru": bool(ok), "s32_KARAR_KESISIM": KARAR_KESISIM, "s32_KARAR_KARISTIRMA": KARAR_KARISTIRMA,
            "s32_kat_P_ornekleri": ornek | ornek_p}


def arg(ad, vars_):
    return sys.argv[sys.argv.index(ad) + 1] if ad in sys.argv else vars_


if __name__ == "__main__":
    if os.environ.get("PYTHONHASHSEED") != "0":
        sys.exit("PYTHONHASHSEED=0 gerekli")
    if "--kuran" in sys.argv:
        sys.exit("DURDU: Kur'an kipi kapalı (ön-kayıt sürüm 3.2, DONDURULMADI; AÇIK-10 md. 109, AÇIK-11 md. 108 ile karara bağlandı, Kur'an kipi sürüm 4'te; md. 71c, 79, 58c, 106a, 107).")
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
    kar = arg("--karistirma", "serbest"); kenar = "--kenar-sabit" in sys.argv
    if kar not in KARISTIRMA_KIPLERI:
        sys.exit(f"--karistirma {' | '.join(KARISTIRMA_KIPLERI)} (ön-kayıt AÇIK-10: md. 109 → {KARAR_KARISTIRMA})")
    if nul == "markov" and (kar != "serbest" or kenar):
        sys.exit("--karistirma / --kenar-sabit yalnız sözcük null'u içeren kiplerde")
    if nul == "iki" and kural not in KESISIM_KURALLARI:
        sys.exit(f"--null iki iken --kesisim zorunlu: {' | '.join(KESISIM_KURALLARI)} (ön-kayıt AÇIK-11: md. 108 → {KARAR_KESISIM})")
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
    ret, ayrinti, kosulamayan = 0, [], 0
    for i, (L, wl) in enumerate(metinler):
        re = rng_(91, di, si + 1, int(round(rho * 1000)) + 1, i + 1, *ek)
        Lg, wg = gom_atlama(L, wl, rho, atlama, re) if atlama else T14.gom(L, wl, sema, rho, re)
        boy = np.array([len(Lg)]) if k == 1 else sentetik_boylar(len(Lg), k, lmin, rng_(92, di, i + 1))
        ak = [a for a in kes(Lg, wg, boy) if (a != T14.SP).sum() >= lmin]
        oran_t = int(round(rho * 1000)) + 1
        o = t3_test(ak, B, (93, di, si + 1, oran_t, i + 1, *ek), T14.A + 1, T14.SP, dmin, nuller,
                    (95, di, si + 1, oran_t, i + 1, *ek), kar, kenar, SINIF_KOD_SENTETIK)
        if nul == "iki":
            o["red_markov"] = karar_null(o["markov"], q); o["red_sozcuk"] = karar_null(o["sozcuk"], q)
            o["red_q"] = karar_kesisim(o["markov"], o["sozcuk"], q, kural)
        else:
            o["red_q"] = karar_null(o, q)
        if o["red_q"] is None:
            kosulamayan += 1                            # Z-3: koşulamadı — red sayılmaz, ayrıca sayılır
        else:
            ret += o["red_q"]
        ayrinti.append(o)
        print(i, o, round(time.time() - t0), "sn", flush=True)
    ozet = {"etiket": "SENTETİK (Aşama 1 iskelet duman denemesi); Kur'an verisi OKUNMADI; bulgu değil",
            "dil": dsec, "sema": sema, "oran": rho, "atlama": atlama or None, "dmin": dmin, "q": q,
            "R": R, "B": B, "parca_sayisi_istenen": k, "lmin": lmin,
            "red_orani": ret / R, "mc_hata": round(math.sqrt(max(ret / R * (1 - ret / R), 1 / R) / R), 3),
            "ayrinti": ayrinti, "numpy": np.__version__}
    if nul != "markov":                                  # tek null (markov) kipinde alan eklenmez: sürüm 1.1 çıktısıyla bayt eşitlik
        ozet |= {"null": nul, "kesisim": kural if nul == "iki" else None, "surum": 2}   # "surum": çıktı biçimi (betik 3 aynı biçim)
    if kar != "serbest" or kenar:                        # varsayılan karıştırmada alan eklenmez: sürüm 2 çıktısıyla bayt eşitlik
        ozet |= {"karistirma": kar, "kenar_sabit": kenar, "betik_surum": 3}
    if kosulamayan:                                      # Z-3: koşulamayan tekrar sayısı (yalnız varsa; bayt eşitlik)
        ozet |= {"kosulamadi_sayisi": kosulamayan}
    gunluk = {"sure_sn": round(time.time() - t0)}      # D-10: SHA'ya giren çıktının dışında
    print(json.dumps({k_: v for k_, v in ozet.items() if k_ != "ayrinti"} | gunluk, ensure_ascii=False))
    ad = arg("--cikti", None)
    if ad:
        os.makedirs(OUT, exist_ok=True)
        json.dump(ozet, open(f"{OUT}/{ad}.json", "w"), ensure_ascii=False, indent=1)
        json.dump(gunluk, open(f"{OUT}/{ad}.gunluk.json", "w"), ensure_ascii=False, indent=1)
