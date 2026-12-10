#!/usr/bin/env python3
"""uyum.py sentetik sınaması (taslak §8 denetim ölçütü: "iki taraf NFC; NFD sentetik test (DNy C-7); sentetik veride bilinen κ
geri bulunur; donmuş iki kod + aynı SHA şartı"). v0.2 sınamaları (md. 133, md. 134 S8, denetim `rapor_q48_q49_kart.md` B-2, B-10)
`v02_islev_sinamalari` ve ana koşudaki "v0.2" etiketli kontrollerdir (1.1.6 eki: `v02_islev_sinamalari` sonunda k = 1 kenarı, denetim
`rapor_sema_115_uyum_v02.md` H-d; uyum.py değişmedi); v0.1.1'in 35 sınaması korunur (biri md. 133 ile beklenen değer değiştirdi:
"md. 133: iki okuyucuda eksik veri ölçüyü değiştirmez", eski adı "MA2 B: eksik veri varsa α birincil"). YALNIZ SENTETİK: Kur'an verisi okunmaz (veri/, tablolar/, okuma kayıtları açılmaz).
Sentetik değerler Arapça harfli YAPAY dizgelerdir: kaynakta Arapça literal yoktur, dizgeler çalışma anında kod noktalarından kurulur
(`yapay`); her biri üç harf, ilk harf hemzeli (U+0622–U+0626: NFD'de ayrışsın diye), öteki harfler U+062B, U+0630, U+0636, U+0638, U+063A'dan. 20 dizgenin hiçbiri
morph.txt'in ROOT / LEM kümelerinde harekesiz olarak geçmez (2026-12-10 tek seferlik salt okur denetim; bu betik veri/ açmaz).
Kök değerleri de yapaydır; gerçek kök anahtarı değildir (kok_envanteri kuralı gerçek anahtarlar içindir).
Geçici dizinde çalışır, depoya yazmaz.

Kullanım (depo kökünden):  PYTHONHASHSEED=0 python3 betikler/okuma2/uyum_sinama.py   → rc 0 (hepsi geçti) / 1
"""
import hashlib, json, os, subprocess, sys, tempfile, unicodedata

import numpy as np

sys.dont_write_bytecode = True  # depoda __pycache__ bırakılmaz (denetim Ö2-5)
BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BURASI)
import uyum as U  # noqa: E402

BETIK = os.path.join(BURASI, "uyum.py")
def yapay(*kn):
    return "".join(chr(k) for k in kn)


Y = [yapay(*k) for k in (
    (0x624, 0x638, 0x63A), (0x626, 0x636, 0x62B), (0x623, 0x630, 0x638), (0x625, 0x63A, 0x636),
    (0x624, 0x62B, 0x638), (0x626, 0x638, 0x630), (0x623, 0x63A, 0x62B), (0x625, 0x636, 0x638),
    (0x622, 0x638, 0x636), (0x624, 0x63A, 0x630), (0x626, 0x62B, 0x63A), (0x623, 0x636, 0x630),
    (0x622, 0x62B, 0x630), (0x624, 0x636, 0x63A), (0x638, 0x638, 0x623), (0x63A, 0x63A, 0x624),
    (0x626, 0x63A, 0x638), (0x625, 0x630, 0x62B), (0x623, 0x62B, 0x636), (0x630, 0x630, 0x626))]
assert len(set(Y)) == 20
KAT = Y[0:4]                                  # 4 nominal kategori (yapay; hemzeli: NFD'de ayrışır)
SOY = {"kodkitabi_surum": "sentetik-0", "sema_surum": "sentetik-0", "girdi_sha": "0" * 64}
SONUC = []


def kontrol(ad, kosul, ayrinti=""):
    SONUC.append((ad, bool(kosul), ayrinti))
    print(f"[{'GEÇTİ' if kosul else 'KALDI'}] {ad}" + (f" — {ayrinti}" if ayrinti else ""))


def yaz_jsonl(yol, satirlar):
    with open(yol, "w", encoding="utf-8") as f:
        for s in satirlar:
            f.write(json.dumps(s, ensure_ascii=False, sort_keys=True) + "\n")


def yaz_json(yol, x):
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(x, f, ensure_ascii=False, sort_keys=True)


def nfd_agac(x):
    if isinstance(x, str):
        return unicodedata.normalize("NFD", x)
    if isinstance(x, list):
        return [nfd_agac(e) for e in x]
    if isinstance(x, dict):
        return {nfd_agac(k): nfd_agac(v) for k, v in x.items()}
    return x


def sha(yol):
    return hashlib.sha256(open(yol, "rb").read()).hexdigest()


def kos(d, args):
    env = dict(os.environ, PYTHONHASHSEED="0")
    p = subprocess.run([sys.executable, BETIK] + args, cwd=d, env=env, capture_output=True, text=True)
    return p.returncode, p.stderr


# ----------------------------------------------------------------------------- veri üreticileri
def tam_kappa_ciftleri(po, n_kat=400):
    """4 kategori, düzgün marjinaller, A her kategoride n_kat birim; tam po → κ = (po − 1/4)/(3/4) TAM."""
    ciftler = []
    for c in range(4):
        uyan = int(round(n_kat * po))
        kalan = n_kat - uyan
        assert kalan % 3 == 0
        ciftler += [(c, c)] * uyan
        for d in range(4):
            if d != c:
                ciftler += [(c, d)] * (kalan // 3)
    return ciftler


def ana_veri(d, rng):
    n = 1600
    birimler = [f"{i:06x}" for i in rng.permutation(np.arange(0x100000, 0x100000 + n))]
    # 40 küme × 40 birim; sûre = küme, sıra = küme içi konum (uç penceresi için)
    eslem = {b: {"kume": f"k{i // 40:02d}", "sure": i // 40 + 1, "sira": i % 40 + 1} for i, b in enumerate(birimler)}
    A = [dict(SOY, okuyucu="A", tekrar_no=1, birim_no=b, anlati={}, kavram={"ogeler": []}, mercek={}) for b in birimler]
    B = [dict(SOY, okuyucu="B", tekrar_no=1, birim_no=b, anlati={}, kavram={"ogeler": []}, mercek={}) for b in birimler]
    beklenen = {}
    # (1) tam κ alanları: 0,0 / 0,5 / 0,8 / 1,0
    for ad, kappa in (("k00", 0.0), ("k05", 0.5), ("k08", 0.8), ("k10", 1.0)):
        po = 0.25 + 0.75 * kappa
        ciftler = tam_kappa_ciftleri(po)
        sira = rng.permutation(len(ciftler))
        for i, s in enumerate(sira):
            A[i]["anlati"][ad] = KAT[ciftler[s][0]]
            B[i]["anlati"][ad] = KAT[ciftler[s][1]]
        N = 2 * n
        De = (N * N - 4 * (N / 4) ** 2) / (N * (N - 1))
        beklenen[ad] = {"kappa": kappa, "alfa": 1 - (1 - po) / De, "pabak": (4 * po - 1) / 3}
    # (2) olasılıksal κ: B, A'yı q olasılıkla kopyalar, yoksa düzgün rastgele → beklenen κ = q
    q = 0.6
    for i in range(n):
        a = int(rng.integers(4))
        b = a if rng.random() < q else int(rng.integers(4))
        A[i]["anlati"]["krnd"], B[i]["anlati"]["krnd"] = KAT[a], KAT[b]
    beklenen["krnd"] = {"kappa": q}
    # (3) seyrek ikili (PABAK): a = 10 (evet/evet), b = c = 5, d = 1580
    tablo = [("evet", "evet")] * 10 + [("evet", "hayir")] * 5 + [("hayir", "evet")] * 5 + [("hayir", "hayir")] * 1580
    sira = rng.permutation(n)
    for i, s in enumerate(sira):
        A[i]["mercek"]["tetik_gecerli"], B[i]["mercek"]["tetik_gecerli"] = tablo[s]
    po = 1590 / 1600
    pe = (15 / 1600) ** 2 + (1585 / 1600) ** 2
    beklenen["seyrek"] = {"pabak": 2 * po - 1, "kappa": (po - pe) / (1 - pe), "ppos": 20 / 30, "pneg": 3160 / 3170}
    # (4) çok etiketli: k08 değerlerinin tekil kümeleri → MASI-α = nominal α (k08)
    for i in range(n):
        A[i]["kavram"]["islev"] = {"birincil": A[i]["anlati"]["k08"], "ikincil": None}
        B[i]["kavram"]["islev"] = {"birincil": B[i]["anlati"]["k08"], "ikincil": None}
    # (5) eksik değer kolları (md. 103b): ilk 100 birimde A belirsiz_metin / B belirsiz_okuyucu; 100–149 kural uygulanmaz
    #     (ikisi de); 150–199 okuyucu seçimiyle uygulanmaz (ikisi de); geri kalanı aynı kategori
    for i in range(n):
        if i < 100:
            A[i]["anlati"]["eksik"], B[i]["anlati"]["eksik"] = "belirsiz_metin", "belirsiz_okuyucu"
        elif i < 150:
            A[i]["anlati"]["eksik"] = B[i]["anlati"]["eksik"] = {"deger": "uygulanmaz", "uretim": "kural"}
        elif i < 200:
            A[i]["anlati"]["eksik"] = B[i]["anlati"]["eksik"] = {"deger": "uygulanmaz", "uretim": "el"}
        else:
            A[i]["anlati"]["eksik"] = B[i]["anlati"]["eksik"] = KAT[i % 4]
    # (6) kapı: kip ∋ yemin ise cevap alanı; A'da 300 birimde kapı kapalı (B açık) → bu birimler çıkar
    for i in range(n):
        A[i]["anlati"]["kip"] = ["haber"] if i < 300 else ["yemin", "haber"]
        B[i]["anlati"]["kip"] = ["yemin"]
        A[i]["anlati"]["cevap"] = B[i]["anlati"]["cevap"] = KAT[i % 4] if i >= 300 or i % 2 else KAT[(i + 1) % 4]
    beklenen["kapi_n"] = n - 300
    # (7) uç: bilinen H1 / H2 / H3 sayıları
    uA, uB = [], []
    L = Y[4:12]                              # yapay kutup lemmaları
    def uc(o, bn, tok, la, lb, ka=None, kb=None, il="karsit", bulus="okuma"):
        return dict(SOY, okuyucu=o, tekrar_no=1, birim_no=bn, isaret_token=f"{bn}:{tok}", isaret_turu="iki_grup",
                    kutup_a={"lemma": la, "kok": ka}, kutup_b={"lemma": lb, "kok": kb}, iliski=il, yon="a_b", bulus=bulus)
    bk = {}  # (sûre, sıra) → birim
    for b, e in eslem.items():
        bk[(e["sure"], e["sira"])] = b
    for t in range(40):                      # 40 H1 (iliski 36 aynı, 4 farklı)
        bn = bk[(t + 1, 5)]
        uA.append(uc("A", bn, 2, L[0], L[1]))
        uB.append(uc("B", bn, 2, L[1], L[0], il="karsit" if t < 36 else "derece"))
    for t in range(10):                      # 10 H2: aynı çift, B 2 ayet ötede, başka token
        uA.append(uc("A", bk[(t + 1, 10)], 1, L[2], L[3]))
        uB.append(uc("B", bk[(t + 1, 12)], 4, L[3], L[2]))
    uA.append(uc("A", bk[(20, 10)], 1, L[2], L[3]))   # pencere dışı (|Δ| = 5): eşleşmez
    uB.append(uc("B", bk[(20, 15)], 1, L[2], L[3]))
    for t in range(8):                       # 8 H3: aynı kök çifti, farklı lemma, pencere içinde
        uA.append(uc("A", bk[(t + 1, 20)], 1, L[4], L[5], Y[14], Y[15]))
        uB.append(uc("B", bk[(t + 1, 21)], 3, Y[12], Y[13], Y[14], Y[15]))
    # Macar tuzağı (sûre 30): x1 sıra 10, x2 sıra 13; y1 sıra 12 (ikisine uygun), y2 sıra 8 (yalnız x1'e) → 2 eşleşme
    uA.append(uc("A", bk[(30, 10)], 1, L[6], L[7]))
    uA.append(uc("A", bk[(30, 13)], 1, L[6], L[7]))
    uB.append(uc("B", bk[(30, 12)], 2, L[6], L[7]))
    uB.append(uc("B", bk[(30, 8)], 2, L[6], L[7]))
    for t in range(5):                       # yalnız A
        uA.append(uc("A", bk[(35, 30 + t)], 1, L[0], L[5]))
    for t in range(7):                       # yalnız B
        uB.append(uc("B", bk[(36, 30 + t)], 1, L[1], L[4]))
    for t in range(3):                       # hafıza uçları (H1 eşleşir, birincil tablodan çıkar)
        uA.append(uc("A", bk[(37, 1 + t)], 1, L[0], L[3], bulus="hafiza"))
        uB.append(uc("B", bk[(37, 1 + t)], 1, L[0], L[3], bulus="hafiza"))
    beklenen["uc"] = {"A": 66, "B": 68, "H1": 40, "H2": 12, "H3": 8, "hafiza_H1": 3}
    # (8) öğe hizalaması (MA2 C): 30 H1, 5 H2 (aynı birim, başka token), 3 H3 (aynı birim, aynı kök, başka lemma)
    for t in range(30):
        bn = birimler[t]
        A[t]["kavram"]["ogeler"].append({"adres": f"{bn}:3", "lemma": Y[16]})
        B[t]["kavram"]["ogeler"].append({"adres": f"{bn}:3", "lemma": Y[16]})
    for t in range(30, 35):
        bn = birimler[t]
        A[t]["kavram"]["ogeler"].append({"adres": f"{bn}:2", "lemma": Y[17]})
        B[t]["kavram"]["ogeler"].append({"adres": f"{bn}:5", "lemma": Y[17]})
    for t in range(35, 38):
        bn = birimler[t]
        A[t]["kavram"]["ogeler"].append({"adres": f"{bn}:1", "lemma": Y[18]})
        B[t]["kavram"]["ogeler"].append({"adres": f"{bn}:1", "lemma": Y[17]})
    beklenen["oge"] = {"H1": 30, "H2": 5, "H3": 3, "A": 38, "B": 38}
    lemma_kok = {Y[18]: Y[19], Y[17]: Y[19], Y[16]: Y[16]}   # yapay kökler
    alanlar = [
        {"ad": "k00", "yol": "anlati.k00", "tur": "nominal", "deger_kumesi": KAT},
        {"ad": "k05", "yol": "anlati.k05", "tur": "nominal", "deger_kumesi": KAT},
        {"ad": "k08", "yol": "anlati.k08", "tur": "nominal", "deger_kumesi": KAT},
        {"ad": "k10", "yol": "anlati.k10", "tur": "nominal", "deger_kumesi": KAT},
        {"ad": "krnd", "yol": "anlati.krnd", "tur": "nominal", "deger_kumesi": KAT},
        {"ad": "tetik_gecerli", "yol": "mercek.tetik_gecerli", "tur": "nominal", "deger_kumesi": ["evet", "hayir"],
         "pozitif": "evet"},
        {"ad": "islev_kume", "yol": ["kavram.islev.birincil", "kavram.islev.ikincil"], "tur": "cok_etiketli"},
        {"ad": "eksik", "yol": "anlati.eksik", "tur": "nominal", "deger_kumesi": KAT},
        {"ad": "cevap", "yol": "anlati.cevap", "tur": "nominal", "deger_kumesi": KAT,
         "kapi": {"yol": "anlati.kip", "icerir": "yemin"}},
        {"ad": "kavram_oge", "tur": "hizalama", "liste": "kavram.ogeler"},
        # v0.2 (md. 134 S8): değer kümesinde üç eksik kod yazılı; gözlenmeyen eksik kod k'yı artırmamalı
        {"ad": "tetik_s8", "yol": "mercek.tetik_gecerli", "tur": "nominal", "deger_kumesi": ["evet", "hayir"] + list(U.EKSIK_KODLAR),
         "pozitif": "evet"},
        {"ad": "eksik_s8", "yol": "anlati.eksik", "tur": "nominal", "deger_kumesi": KAT + list(U.EKSIK_KODLAR)},
    ]
    return eslem, A, B, uA, uB, alanlar, lemma_kok, beklenen


def dosyalar(d, eslem, A, B, uA, uB, alanlar, lemma_kok, onek=""):
    yollar = {}
    for ad, x in (("A.jsonl", A), ("B.jsonl", B), ("ucA.jsonl", uA), ("ucB.jsonl", uB)):
        yaz_jsonl(os.path.join(d, onek + ad), x)
        yollar[ad] = onek + ad
    yaz_json(os.path.join(d, "eslem.json"), eslem)
    yaz_json(os.path.join(d, "alanlar.json"), alanlar)
    yaz_json(os.path.join(d, "lemma_kok.json"), lemma_kok)
    muhur = {"dosyalar": [{"ad": yollar[k], "sha256": sha(os.path.join(d, yollar[k]))} for k in sorted(yollar)]
             + [{"ad": "uyum.py", "sha256": sha(BETIK)}]}
    yaz_json(os.path.join(d, onek + "muhur.json"), muhur)
    return yollar


def argumanlar(y, cikti, onek="", tohum="2026,12,8", B="1000"):
    return ["--kayit", y["A.jsonl"], y["B.jsonl"], "--uc", y["ucA.jsonl"], y["ucB.jsonl"], "--eslem", "eslem.json",
            "--alanlar", "alanlar.json", "--lemma-kok", "lemma_kok.json", "--muhur", onek + "muhur.json",
            "--evre", "pilot", "--tohum", tohum, "--B", B, "--cikti", cikti]


def ihlal_var(d, cikti, parca):
    c = json.load(open(os.path.join(d, cikti), encoding="utf-8"))
    return any(parca in x for x in c["onkosul"]["ihlaller"])


def alan(c, ad):
    return next(x for x in c["alanlar"] if x["ad"] == ad)


# ----------------------------------------------------------------------------- işlev düzeyi sınamalar
def islev_sinamalari():
    # Krippendorff (2011) "Computing Krippendorff's alpha-reliability" örneği: 4 kodlayıcı, 12 birim
    veri = [[1, 2, 3, 3, 2, 1, 4, 1, 2, None, None, None],
            [1, 2, 3, 3, 2, 2, 4, 1, 2, 5, None, 3],
            [None, 3, 3, 3, 2, 3, 4, 2, 2, 5, 1, None],
            [1, 2, 3, 3, 2, 4, 4, 1, 2, 5, 1, None]]
    for metrik, bek in (("nominal", 0.743), ("sirali", 0.815)):
        birimler = []
        for u in range(12):
            vs = [str(veri[c][u]) for c in range(4) if veri[c][u] is not None]
            if len(vs) >= 2:
                birimler.append((0, vs))
        deg, diz, V, delta = U.alfa_hazirla(birimler, metrik, ["1", "2", "3", "4", "5"])
        T = sum(U.cakisma_matrisi(vs, diz, V) for _, vs in birimler)
        a = float(U.alfa_fn(V, delta)(T.ravel()[None, :])[0])
        kontrol(f"Krippendorff 2011 örneği α {metrik} = {bek}", abs(a - bek) < 5e-4, f"bulunan {a:.4f}")
    # MASI değerleri
    f = frozenset
    ok = (U.masi(f("ab"), f("ab")) == 1.0 and abs(U.masi(f("a"), f("ab")) - 1 / 3) < 1e-12
          and abs(U.masi(f("ab"), f("bc")) - 1 / 9) < 1e-12 and U.masi(f("a"), f("b")) == 0.0)
    kontrol("MASI: eşit 1, alt küme 1/3, kesişen 1/9, ayrık 0", ok)
    # Macar: en çok eşleşme
    C = [[2, 2], [1, U.BUYUK]]
    kontrol("Macar eşlemesi açgözlü tuzağa düşmez", sorted(U.macar(C)) == [0, 1] and U.macar(C)[1] == 0, str(U.macar(C)))
    # bant
    ok = (U.bant(0.85, 0.70, 100) == "guvenilir" and U.bant(0.85, 0.60, 100) == "sinirli" and U.bant(0.70, 0.5, 100) == "sinirli"
          and U.bant(0.5, 0.3, 100) == "guvenilmez" and U.bant(0.95, 0.9, 29) == "bant_yok")
    kontrol("bant etiketleri (0,80 / 0,67; n < 30 bant yok)", ok)
    # BCa: bilinen ortalama için GA kapsar (iid normal, 50 küme)
    rng = np.random.default_rng([2026, 12, 10, 1])
    x = rng.normal(0.5, 1.0, size=50)
    S = np.stack([x, np.ones(50)], axis=1)
    bs = U.bootstrap({"ort": (S, lambda T: T[:, 0] / T[:, 1])}, 50, 4000, np.random.default_rng([2026, 12, 10, 2]))
    g = bs["ort"]
    ok = g["ga_bca"][0] < x.mean() < g["ga_bca"][1] and abs(g["ga_bca"][0] - g["ga_yuzdelik"][0]) < 0.1
    kontrol("BCa ve yüzdelik GA tutarlı (ortalama)", ok, f"bca {g['ga_bca']} yüzdelik {g['ga_yuzdelik']}")


def ikili_veri(a, d, b, c, eksik_A=0, eksik_B_degeri="yok", kume_say=20):
    """Denetim `rapor_q48_q49_kart.md` §1 / Ek 1 sentetik verisi: a = ikisi var, d = ikisi yok, b = A var B yok, c = A yok B var;
    eksik_A birimde A kapıyı kapatır, B `eksik_B_degeri` der (asimetrik eksik birim)."""
    ciftler = [("var", "var")] * a + [("yok", "yok")] * d + [("var", "yok")] * b + [("yok", "var")] * c
    veri = {"A": {}, "B": {}}
    for i, (x, y) in enumerate(ciftler):
        bn, k = f"u{i:05d}", f"k{i % kume_say:02d}"
        veri["A"][bn], veri["B"][bn] = (k, (x, False), True), (k, (y, False), True)
    for i in range(eksik_A):
        bn, k = f"e{i:05d}", f"k{i % kume_say:02d}"
        veri["A"][bn], veri["B"][bn] = (k, ("var", False), False), (k, (eksik_B_degeri, False), True)
    kume_dizin = {f"k{i:02d}": i for i in range(kume_say)}
    return veri, kume_dizin


def v02_islev_sinamalari():
    ikili = {"ad": "x", "tur": "nominal", "deger_kumesi": ["var", "yok"], "pozitif": "var"}
    def kos_(veri, kd, al=ikili, kol="birincil", ok=("A", "B")):
        return U.alan_kol_uyumu(veri, list(ok), al, kol, kd, 2000, np.random.default_rng([2026, 12, 11]), "tum")
    # md. 133 — Örnek B (seyrek, 1600 birim): tek asimetrik eksik birim bandı değiştirmez
    v0, kd = ikili_veri(10, 1580, 5, 5)
    v1, _ = ikili_veri(10, 1580, 5, 5, eksik_A=1, eksik_B_degeri="yok")
    r0, r1 = kos_(v0, kd), kos_(v1, kd)
    b0, b1 = r0["birincil"], r1["birincil"]
    ayni = {k: v for k, v in b0.items() if k != "yaninda"} == {k: v for k, v in b1.items() if k != "yaninda"}
    eski_bant = U.bant(b1["yaninda"]["alfa"], r1["alfa"]["ga_yuzdelik"][0], r1["alfa"]["n_birim"])   # v0.1.1 bu α'yı birincil yapardı
    ok = (ayni and b1["olcu"] == "pabak" and abs(b1["nokta"] - 0.9875) < 1e-9 and b1["bant"] == "guvenilir"
          and b0["yaninda"]["eksik_veri_birim"] == 0 and b1["yaninda"]["eksik_veri_birim"] == 1
          and abs(b1["yaninda"]["alfa"] - 0.663617) < 1e-6 and eski_bant == "guvenilmez"
          and r1["alfa"]["n_birim"] == r1["cift"]["A~B"]["n_birim"] == 1600)
    kontrol("md. 133: seyrek alanda (1600 birim) tek asimetrik eksik birim bandı değiştirmez (PABAK 0,9875 guvenilir; α 0,6636 yanında)",
            ok, f"{b0['olcu']} {b0['nokta']} {b0['bant']} → {b1['olcu']} {b1['nokta']} {b1['bant']}; α {b1['yaninda']['alfa']} "
                f"(birincil olsaydı {eski_bant}); n(α) {r1['alfa']['n_birim']} n(κ) {r1['cift']['A~B']['n_birim']}")
    # md. 133 — Örnek A (yaygın, 36 + 4 eksik): κ birincil, α yanında; eksik birimler α'ya veri kazandırmaz
    va, kda = ikili_veri(15, 15, 3, 3, eksik_A=4, eksik_B_degeri="var")
    va0, _ = ikili_veri(15, 15, 3, 3)
    ra, ra0 = kos_(va, kda), kos_(va0, kda)
    ba = ra["birincil"]
    ok = (ba["olcu"] == "kappa" and abs(ba["nokta"] - 2 / 3) < 1e-6 and ba["bant"] == "guvenilmez" and ba["n_birim"] == 36
          and ba["yaninda"]["eksik_veri_birim"] == 4 and abs(ba["yaninda"]["alfa"] - 0.671296) < 1e-6
          and ra["alfa"]["nokta"] == ra0["alfa"]["nokta"] and ra["alfa"]["n_birim"] == ra["cift"]["A~B"]["n_birim"] == 36)
    kontrol("md. 133: yaygın alanda 4 asimetrik eksik birimle κ birincil (0,667 guvenilmez); α 0,6713 yanında ve eksiksiz veriyle aynı",
            ok, f"{ba['olcu']} {ba['nokta']} {ba['bant']} α {ba['yaninda']['alfa']} eksik {ba['yaninda']['eksik_veri_birim']}")
    # md. 134 S8 — değer kümesinde üç eksik kod yazılı, hiçbiri gözlenmemiş: k = 2, PABAK 0,667 (v0.1.1: k = 4 / 5, 0,778 / 0,792)
    s8 = dict(ikili, deger_kumesi=["var", "yok"] + list(U.EKSIK_KODLAR))
    rk = {kol: kos_(va0, kda, s8, kol)["cift"]["A~B"] for kol in U.KOLLAR}
    ok = all(rk[kol]["kategori_sayisi"] == 2 and abs(rk[kol]["pabak"]["nokta"] - 2 / 3) < 1e-6 and "ppos" in rk[kol] for kol in U.KOLLAR)
    kontrol("md. 134 S8: değer kümesinde gözlenmemiş eksik kod k'yı artırmaz (ikili alan k = 2, PABAK 0,667, üç kol; ppos / pneg hesaplanır)",
            ok, str({kol: (rk[kol]["kategori_sayisi"], rk[kol]["pabak"]["nokta"]) for kol in U.KOLLAR}))
    # md. 133 son cümle — üç okuyucuda ve sıralı / çok etiketli alanda α birincil
    v3 = {o: {bn: (k, (x if o != "C" else ("var" if i % 7 else "yok"), False), True) for i, (bn, (k, (x, _), _)) in enumerate(va0["A"].items())}
          for o in ("A", "B", "C")}
    r3 = kos_(v3, kda, ok=("A", "B", "C"))
    sir = {"ad": "s", "tur": "sirali", "deger_kumesi": ["var", "yok"]}
    rs = kos_(va, kda, sir)
    ok = (r3["birincil"]["olcu"] == "alfa" and r3["birincil"]["nokta"] == r3["alfa"]["nokta"] and rs["birincil"]["olcu"] == "sirali_alfa")
    kontrol("md. 133: üç okuyucuda nominal ve iki okuyucuda sıralı alanda α birincil kalır", ok,
            f"3 okuyucu {r3['birincil']['olcu']}; sıralı {rs['birincil']['olcu']}")
    # md. 134 S8, k = 1 kenarı (denetim `rapor_sema_115_uyum_v02.md` §3 (ii), H-d; şema 1.1.6 §4): değer kümesinde tek eksik-olmayan
    # değer + üç eksik kod yazılı (gözlenmemiş), iki okuyucu 40 birimin hepsinde aynı değer → k = 1, PABAK / κ tanımsız, bant `kestirilemedi`
    # (n ≥ 30); n < 30'da `bant_yok`. v0.1.1'de gözlenmemiş eksik kod k'yı 2 yapar, PABAK 1,0 `guvenilir` verirdi. uyum.py davranışı değişmedi.
    tek = {"ad": "t", "tur": "nominal", "deger_kumesi": ["var"] + list(U.EKSIK_KODLAR), "pozitif": "var"}
    v40, kd40 = ikili_veri(40, 0, 0, 0)
    v20, kd20 = ikili_veri(20, 0, 0, 0)
    r40 = {kol: kos_(v40, kd40, tek, kol) for kol in U.KOLLAR}
    r20 = kos_(v20, kd20, tek)
    ok = (all(r40[kol]["cift"]["A~B"]["kategori_sayisi"] == 1 and r40[kol]["cift"]["A~B"]["pabak"]["nokta"] is None
              and r40[kol]["cift"]["A~B"]["kappa"]["nokta"] is None and r40[kol]["birincil"]["olcu"] == "pabak"
              and r40[kol]["birincil"]["nokta"] is None and r40[kol]["birincil"]["n_birim"] == 40
              and r40[kol]["birincil"]["bant"] == "kestirilemedi" for kol in U.KOLLAR)
          and r20["birincil"]["bant"] == "bant_yok" and r20["birincil"]["nokta"] is None)
    b40 = r40["birincil"]["birincil"]
    kontrol("md. 134 S8 k = 1 kenarı: tek eksik-olmayan değer + oybirliği → k = 1, PABAK yok, bant kestirilemedi (n 40, üç kol); n 20 → bant_yok",
            ok, f"k {r40['birincil']['cift']['A~B']['kategori_sayisi']} {b40['olcu']} {b40['nokta']} {b40['bant']}; n 20 → {r20['birincil']['bant']}")


def main():
    if os.environ.get("PYTHONHASHSEED") != "0":
        sys.exit("PYTHONHASHSEED=0 ile çalıştırın.")
    islev_sinamalari()
    v02_islev_sinamalari()
    rng = np.random.default_rng([2026, 12, 10, 6])
    eslem, A, B, uA, uB, alanlar, lemma_kok, bek = ana_veri(None, rng)
    with tempfile.TemporaryDirectory() as d:
        y = dosyalar(d, eslem, A, B, uA, uB, alanlar, lemma_kok)
        rc, err = kos(d, argumanlar(y, "c1.json"))
        kontrol("ana koşu rc 0", rc == 0, err.strip()[-300:])
        if rc != 0:
            return son()
        c = json.load(open(os.path.join(d, "c1.json"), encoding="utf-8"))
        # bilinen κ / α / PABAK
        for ad in ("k00", "k05", "k08", "k10"):
            k = alan(c, ad)["kollar"]["birincil"]
            cf = k["cift"]["A~B"]
            ok = (abs(cf["kappa"]["nokta"] - bek[ad]["kappa"]) < 1e-6 and abs(k["alfa"]["nokta"] - bek[ad]["alfa"]) < 1e-6
                  and abs(cf["pabak"]["nokta"] - bek[ad]["pabak"]) < 1e-6)
            kontrol(f"bilinen κ = {bek[ad]['kappa']} tam geri bulunur (κ, α, PABAK)", ok,
                    f"κ {cf['kappa']['nokta']} α {k['alfa']['nokta']} (bek. {bek[ad]['alfa']:.6f}) GA(BCa) {cf['kappa']['ga_bca']} bant {k['birincil']['bant']}")
        k = alan(c, "k10")["kollar"]["birincil"]
        kontrol("κ = 1: GA [1, 1], bant güvenilir", k["cift"]["A~B"]["kappa"]["ga_bca"] == [1.0, 1.0] and k["birincil"]["bant"] == "guvenilir")
        k = alan(c, "k00")["kollar"]["birincil"]
        kontrol("κ = 0: bant güvenilmez, GA 0'ı kapsar", k["birincil"]["bant"] == "guvenilmez"
                and k["cift"]["A~B"]["kappa"]["ga_bca"][0] <= 0 <= k["cift"]["A~B"]["kappa"]["ga_bca"][1])
        k = alan(c, "krnd")["kollar"]["birincil"]["cift"]["A~B"]["kappa"]
        kontrol("olasılıksal κ (q = 0,6) tolerans 0,05 içinde ve GA kapsar", abs(k["nokta"] - 0.6) < 0.05
                and k["ga_bca"][0] <= 0.6 <= k["ga_bca"][1], f"κ̂ {k['nokta']} GA {k['ga_bca']}")
        s = alan(c, "tetik_gecerli")["kollar"]["birincil"]
        cf = s["cift"]["A~B"]
        ok = (cf["seyrek"] and s["birincil"]["olcu"] == "pabak" and abs(cf["pabak"]["nokta"] - bek["seyrek"]["pabak"]) < 1e-6
              and abs(cf["kappa"]["nokta"] - bek["seyrek"]["kappa"]) < 1e-6 and abs(cf["ppos"]["nokta"] - bek["seyrek"]["ppos"]) < 1e-6
              and abs(cf["pneg"]["nokta"] - bek["seyrek"]["pneg"]) < 1e-6)
        kontrol("seyrek ikili: PABAK birincil, κ / PABAK / ppos / pneg tam", ok,
                f"PABAK {cf['pabak']['nokta']} κ {cf['kappa']['nokta']} ppos {cf['ppos']['nokta']}")
        m = alan(c, "islev_kume")["kollar"]["birincil"]
        kontrol("tekil kümelerde MASI-α = nominal α", abs(m["alfa"]["nokta"] - bek["k08"]["alfa"]) < 1e-6
                and m["birincil"]["olcu"] == "masi_alfa", f"MASI-α {m['alfa']['nokta']}")
        e = alan(c, "eksik")["kollar"]
        b1, b2, b3 = (e[k]["cift"]["A~B"] for k in ("birincil", "ikincil_ayri", "ikincil_bo_eksik"))
        ok = (b1["n_birim"] == 1550 and b1["po"]["nokta"] == 1.0 and b2["n_birim"] == 1550
              and abs(b2["po"]["nokta"] - 1450 / 1550) < 1e-6 and b3["n_birim"] == 1450 and b3["po"]["nokta"] == 1.0)
        kontrol("md. 103b kolları: kural uygulanmaz dışarıda; belirsizler birincilde tek, ayrıda farklı, bo_eksik'te eksik", ok,
                f"n {b1['n_birim']}/{b2['n_birim']}/{b3['n_birim']} po {b1['po']['nokta']}/{b2['po']['nokta']}/{b3['po']['nokta']}")
        kp = alan(c, "cevap")["kollar"]["birincil"]["cift"]["A~B"]
        kontrol("kapı: kapısı kapalı birimler çıkar", kp["n_birim"] == bek["kapi_n"], f"n {kp['n_birim']}")
        # md. 133 (Q-49 (c)): iki okuyuculu nominal alanda asimetrik eksik birim ölçüyü değiştirmez; α + eksik birim `yaninda`.
        # v0.1.1'de bu sınama "MA2 B: eksik veri varsa α birincil (kapı 300, bo_eksik 100), yoksa κ" idi; beklenen ölçü
        # kapı (300 eksik) ve bo_eksik (100 eksik) için α → κ oldu (iki alan seyrek değil: 4 kategori, düzgün). Eksik birim sayıları aynı.
        e3 = alan(c, "eksik")["kollar"]
        cv = alan(c, "cevap")["kollar"]["birincil"]
        ok = (cv["birincil"]["olcu"] == "kappa" and cv["eksik_veri_birim"] == 300
              and cv["birincil"]["yaninda"]["eksik_veri_birim"] == 300 and cv["birincil"]["yaninda"]["alfa"] == cv["alfa"]["nokta"]
              and e3["birincil"]["birincil"]["olcu"] == "kappa" and e3["birincil"]["eksik_veri_birim"] == 0
              and e3["ikincil_bo_eksik"]["birincil"]["olcu"] == "kappa" and e3["ikincil_bo_eksik"]["eksik_veri_birim"] == 100
              and alan(c, "k08")["kollar"]["birincil"]["birincil"]["olcu"] == "kappa")
        kontrol("md. 133: iki okuyucuda eksik veri ölçüyü değiştirmez (kapı 300, bo_eksik 100 → κ; α ve eksik birim yanında)", ok,
                f"cevap {cv['birincil']['olcu']} eksik {cv['eksik_veri_birim']}; bo_eksik {e3['ikincil_bo_eksik']['birincil']['olcu']}")
        # v0.2 (denetim B-2): iki okuyucuda α ve κ aynı birimlerden — bütün nominal alanlar, üç kol
        fark = []
        for x in c["alanlar"]:
            if x["tur"] != "nominal":
                continue
            for kol, kx in x["kollar"].items():
                if kx["alfa"]["n_birim"] != kx["cift"]["A~B"]["n_birim"] or kx["birincil"]["yaninda"]["alfa_n_birim"] != kx["alfa"]["n_birim"]:
                    fark.append((x["ad"], kol, kx["alfa"]["n_birim"], kx["cift"]["A~B"]["n_birim"]))
        n_nom = sum(1 for x in c["alanlar"] if x["tur"] == "nominal")
        kontrol("v0.2: iki okuyucuda n(α) = n(κ) (bütün nominal alanlar × 3 kol; kapı 1300, bo_eksik 1450 dahil)", not fark and n_nom == 10
                and alan(c, "cevap")["kollar"]["birincil"]["alfa"]["n_birim"] == 1300, f"{n_nom} alan; farklı: {fark}")
        # v0.2 (md. 134 S8): değer kümesindeki gözlenmemiş eksik kod k'yı artırmaz; gözlenen sayılır
        ts, tg = alan(c, "tetik_s8")["kollar"], alan(c, "tetik_gecerli")["kollar"]
        es_, eg = alan(c, "eksik_s8")["kollar"], alan(c, "eksik")["kollar"]
        kk = {kol: (ts[kol]["cift"]["A~B"]["kategori_sayisi"], es_[kol]["cift"]["A~B"]["kategori_sayisi"]) for kol in U.KOLLAR}
        ok = (all(ts[kol]["cift"]["A~B"]["kategori_sayisi"] == 2 and ts[kol]["cift"]["A~B"]["pabak"]["nokta"] == tg[kol]["cift"]["A~B"]["pabak"]["nokta"]
                  and "ppos" in ts[kol]["cift"]["A~B"] for kol in U.KOLLAR)
              and ts["birincil"]["birincil"]["olcu"] == "pabak" and ts["birincil"]["birincil"]["bant"] == tg["birincil"]["birincil"]["bant"]
              and kk["birincil"][1] == 6 and kk["ikincil_ayri"][1] == 7 and kk["ikincil_bo_eksik"][1] == 5
              and all(es_[kol]["cift"]["A~B"]["pabak"]["nokta"] == eg[kol]["cift"]["A~B"]["pabak"]["nokta"] for kol in U.KOLLAR))
        kontrol("v0.2 S8: değer kümesinde gözlenmemiş eksik kod k'yı artırmaz (ikili alan k = 2 üç kolda; gözlenen eksik kod sayılır: 6 / 7 / 5)",
                ok, f"k (tetik_s8, eksik_s8) {kk}; PABAK {ts['birincil']['cift']['A~B']['pabak']['nokta']}")
        # v0.2 (B-10): belgedeki tohum akışları kodla birebir — alan (birincil + ikincil kol) ve uç akışı dışarıdan yeniden kurulur
        tohum = [2026, 12, 8]
        kume_dizin = {k: i for i, k in enumerate(sorted({e["kume"] for e in eslem.values()}, key=str))}
        sira = next(i for i, x in enumerate(alanlar) if x["ad"] == "krnd")
        al = alanlar[sira]
        veri = {o: U.birim_degerleri(rows, al, eslem, set()) for o, rows in (("A", A), ("B", B))}
        r0 = U.alan_kol_uyumu(veri, ["A", "B"], al, "birincil", kume_dizin, 1000, np.random.default_rng(tohum + [sira]), "pilot")
        r1 = U.alan_kol_uyumu(veri, ["A", "B"], al, "ikincil_ayri", kume_dizin, 1000, np.random.default_rng(tohum + [sira, 1]), "pilot")
        ok_alan = (r0["cift"]["A~B"]["kappa"]["ga_bca"] == alan(c, "krnd")["kollar"]["birincil"]["cift"]["A~B"]["kappa"]["ga_bca"]
                   and r1["alfa"]["ga_bca"] == alan(c, "krnd")["kollar"]["ikincil_ayri"]["alfa"]["ga_bca"])
        uAo = [U.uc_ogesi(u, eslem, lemma_kok) for u in uA if u["bulus"] != "hafiza"]
        uBo = [U.uc_ogesi(u, eslem, lemma_kok) for u in uB if u["bulus"] != "hafiza"]
        es, _, _ = U.uc_hizala(uAo, uBo, 3)
        ru = U.esleme_ozeti(uAo, uBo, es, kume_dizin, 1000, np.random.default_rng(tohum + [900 + 0, 0]), "pilot", "birincil",
                            ("iliski", "yon", "isaret_turu"))
        ok_uc = (ru["F1"]["F1_H1"]["ga_bca"] == c["uc"]["A~B"]["birincil"]["F1"]["F1_H1"]["ga_bca"]
                 and ru["kosullu_H1"]["iliski"]["cift"]["A~B"]["po"]["ga_bca"]
                 == c["uc"]["A~B"]["birincil"]["kosullu_H1"]["iliski"]["cift"]["A~B"]["po"]["ga_bca"])
        kontrol("v0.2 B-10: belgedeki tohum akışlarıyla GA'lar dışarıdan birebir yeniden üretilir (alan [t, sıra], kol [t, sıra, 1], uç [t, 900 + j, 0] + çocuk akış)",
                ok_alan and ok_uc, f"alan {ok_alan} uç {ok_uc}")
        u = c["uc"]["A~B"]
        ub, uh = u["birincil"], u["hafiza"]
        be = bek["uc"]
        ok = (ub["A"] == be["A"] and ub["B"] == be["B"] and ub["H1"] == be["H1"] and ub["H2"] == be["H2"]
              and ub["H3"] == be["H3"] and uh["H1"] == be["hafiza_H1"]
              and abs(ub["F1"]["F1_H1"]["nokta"] - 2 * be["H1"] / (be["A"] + be["B"])) < 1e-6)
        kontrol("uç H1 / H2 / H3 sayıları, Macar tuzağı, hafıza ayrımı, Uç-F1(H1)", ok,
                f"A {ub['A']} B {ub['B']} H1 {ub['H1']} H2 {ub['H2']} H3 {ub['H3']} F1 {ub['F1']['F1_H1']['nokta']}")
        il = ub["kosullu_H1"]["iliski"]["cift"]["A~B"]
        kontrol("H1 koşullu iliski uyumu: po = 36/40", abs(il["po"]["nokta"] - 0.9) < 1e-9 and il["n_birim"] == 40)
        og = alan(c, "kavram_oge")["ciftler"]["A~B"]
        bo = bek["oge"]
        kontrol("öğe hizalaması H1 / H2 / H3 (MA2 C)", (og["H1"], og["H2"], og["H3"], og["A"], og["B"]) ==
                (bo["H1"], bo["H2"], bo["H3"], bo["A"], bo["B"]), f"{og['H1']}/{og['H2']}/{og['H3']}")
        kontrol("çıktıda girdi SHA'ları ve betik SHA'sı", all(len(g["sha256"]) == 64 for g in c["girdiler"])
                and c["betik"]["sha256"] == sha(BETIK))
        # determinizm
        rc2, _ = kos(d, argumanlar(y, "c2.json"))
        kontrol("aynı tohumla iki koşu bayt-eşit", rc2 == 0 and open(os.path.join(d, "c1.json"), "rb").read()
                == open(os.path.join(d, "c2.json"), "rb").read())
        rc3, _ = kos(d, argumanlar(y, "c3.json", tohum="2026,12,9"))
        c3 = json.load(open(os.path.join(d, "c3.json"), encoding="utf-8"))
        g1 = alan(c, "krnd")["kollar"]["birincil"]["cift"]["A~B"]["kappa"]
        g3 = alan(c3, "krnd")["kollar"]["birincil"]["cift"]["A~B"]["kappa"]
        kontrol("başka tohum: nokta aynı, GA farklı (tohum gerçekten etkili)", rc3 == 0 and g1["nokta"] == g3["nokta"]
                and g1["ga_bca"] != g3["ga_bca"])
        # NFD: B tarafı (kayıt + uç) NFD yazılır
        Bn, uBn = nfd_agac(B), nfd_agac(uB)
        yn = dosyalar(d, eslem, A, Bn, uA, uBn, alanlar, lemma_kok, onek="nfd_")
        yn = dict(yn, **{"A.jsonl": y["A.jsonl"], "ucA.jsonl": y["ucA.jsonl"]})
        muhur = {"dosyalar": [{"ad": yn[k], "sha256": sha(os.path.join(d, yn[k]))} for k in sorted(yn)]
                 + [{"ad": "uyum.py", "sha256": sha(BETIK)}]}
        yaz_json(os.path.join(d, "nfd_muhur.json"), muhur)
        farkli = open(os.path.join(d, y["B.jsonl"]), "rb").read() != open(os.path.join(d, yn["B.jsonl"]), "rb").read()
        rcn, errn = kos(d, argumanlar(yn, "cn.json", onek="nfd_"))
        cn = json.load(open(os.path.join(d, "cn.json"), encoding="utf-8"))
        def govde(x):
            return {k: v for k, v in x.items() if k not in ("girdiler", "nfc_degisen_dizge")}
        kontrol("NFD yazılmış taraf NFC sonrası aynı sonucu verir", rcn == 0 and farkli and cn["nfc_degisen_dizge"] > 0
                and govde(cn) == govde(c), f"NFD dosya farklı: {farkli}; NFC'de değişen dizge {cn.get('nfc_degisen_dizge')}")
        # NFC'siz karşılaştırma gerçekten farklı olurdu (sınama boş değil)
        kontrol("denetim: NFD dizgesi ham hâliyle NFC dizgesine eşit değil", unicodedata.normalize("NFD", KAT[0]) != KAT[0])
        # önkoşullar
        A2 = [dict(x) for x in A]
        A2[0]["kodkitabi_surum"] = "sentetik-1"
        y2 = dosyalar(d, eslem, A2, B, uA, uB, alanlar, lemma_kok, onek="ks_")
        rc, _ = kos(d, argumanlar(y2, "ck.json", onek="ks_"))
        kontrol("önkoşul: kod kitabı sürümü farklı → rc 2", rc == 2)
        os.remove(os.path.join(d, "ks_muhur.json"))
        yaz_json(os.path.join(d, "ks_muhur.json"), {"dosyalar": []})
        y3 = dosyalar(d, eslem, A, B, uA, uB, alanlar, lemma_kok, onek="m_")
        yaz_json(os.path.join(d, "m_muhur.json"), {"dosyalar": [{"ad": "A.jsonl", "sha256": sha(os.path.join(d, y3["A.jsonl"]))},
                                                                {"ad": "uyum.py", "sha256": sha(BETIK)}]})
        rc, _ = kos(d, argumanlar(y3, "cm.json", onek="m_"))
        kontrol("önkoşul: mühürsüz kod dosyası → rc 2", rc == 2 and ihlal_var(d, "cm.json", "mühürsüz kod dosyası")
                and not ihlal_var(d, "cm.json", "hizalama betiği"))
        # Y2-2: mühürde hizalama betiği SHA'sı yok / farklı → rc 2
        y8 = dosyalar(d, eslem, A, B, uA, uB, alanlar, lemma_kok, onek="b_")
        mh = json.load(open(os.path.join(d, "b_muhur.json"), encoding="utf-8"))
        mh["dosyalar"] = [x for x in mh["dosyalar"] if x["ad"] != "uyum.py"] + [{"ad": "uyum.py", "sha256": "f" * 64}]
        yaz_json(os.path.join(d, "b_muhur.json"), mh)
        rc, _ = kos(d, argumanlar(y8, "cb.json", onek="b_"))
        kontrol("önkoşul: mühürdeki hizalama betiği SHA'sı çalışan betikle uyuşmuyor → rc 2", rc == 2
                and ihlal_var(d, "cb.json", "hizalama betiği") and len(json.load(open(os.path.join(d, "cb.json")))["onkosul"]["ihlaller"]) == 1)
        # Ö2-3: öğe düzeyinde yinelenen anahtar → rc 2
        A9 = json.loads(json.dumps(A))
        A9[0]["kavram"]["ogeler"] = [{"adres": f"{A9[0]['birim_no']}:1", "islev": KAT[0]}] * 2
        al9 = alanlar + [{"ad": "oge_islev", "yol": "islev", "tur": "nominal", "duzey": "oge", "liste": "kavram.ogeler",
                          "anahtar": "adres"}]
        y9 = dosyalar(d, eslem, A9, B, uA, uB, al9, lemma_kok, onek="y_")
        rc, _ = kos(d, argumanlar(y9, "cy.json", onek="y_"))
        yaz_json(os.path.join(d, "alanlar.json"), alanlar)
        kontrol("önkoşul: yinelenen öğe anahtarı → rc 2", rc == 2 and ihlal_var(d, "cy.json", "yinelenen öğe anahtarı"))
        # Ö2-4: önceden belirlenmiş birincil tekrar bir okuyucuda yok → rc 2
        B10 = [dict(x, tekrar_no=2) for x in B]
        y10 = dosyalar(d, eslem, A, B10, uA, uB, alanlar, lemma_kok, onek="t_")
        rc, _ = kos(d, argumanlar(y10, "ct.json", onek="t_"))
        kontrol("önkoşul: birincil tekrar bir okuyucuda yok → rc 2", rc == 2 and ihlal_var(d, "ct.json", "birincil tekrar"))
        A4 = [dict(x) for x in A]
        A4[5]["hakem_karar"] = KAT[0]
        y4 = dosyalar(d, eslem, A4, B, uA, uB, alanlar, lemma_kok, onek="h_")
        rc, _ = kos(d, argumanlar(y4, "ch.json", onek="h_"))
        kontrol("önkoşul: hakem_karar dolu → rc 2", rc == 2)
        # iki paket: girdi_sha paketler arasında farklı, okuyucular arasında aynı → geçer; bir birimde okuyucular farklı → rc 2
        A6, B6 = [dict(x) for x in A], [dict(x) for x in B]
        paket2 = set()
        for i in range(800):
            A6[i]["girdi_sha"] = B6[i]["girdi_sha"] = "1" * 64
            paket2.add(A6[i]["birim_no"])
        uA6 = [dict(x, girdi_sha="1" * 64) if x["birim_no"] in paket2 else x for x in uA]   # uç kaydı birimin paketini taşır
        uB6 = [dict(x, girdi_sha="1" * 64) if x["birim_no"] in paket2 else x for x in uB]
        y6 = dosyalar(d, eslem, A6, B6, uA6, uB6, alanlar, lemma_kok, onek="p_")
        rc6, _ = kos(d, argumanlar(y6, "cp.json", onek="p_"))
        B6[3]["girdi_sha"] = "2" * 64
        y7 = dosyalar(d, eslem, A6, B6, uA6, uB6, alanlar, lemma_kok, onek="q_")
        rc7, _ = kos(d, argumanlar(y7, "cq.json", onek="q_"))
        kontrol("önkoşul: girdi SHA birim başına (iki paket geçer; okuyucular farklıysa rc 2)", rc6 == 0 and rc7 == 2,
                f"rc {rc6} / {rc7}")
        # v0.2 (B-10): alan sayısı ≥ 900 → akış çakışma koruması, kullanım hatası (rc 1)
        yaz_json(os.path.join(d, "alanlar.json"), [alanlar[0]] * 900)
        rc900, err900 = kos(d, argumanlar(y, "c900.json"))
        yaz_json(os.path.join(d, "alanlar.json"), alanlar)
        kontrol("v0.2 B-10: alan sayısı ≥ 900 → rc 1 (tohum akışı çakışma koruması)", rc900 == 1 and "900" in err900, err900.strip()[-120:])
        # kararlılık (md. 97a): A üç tekrar özdeş; B t2 = t1, t3'te 160 birim değişik
        Ak = [dict(x, tekrar_no=t) for t in (1, 2, 3) for x in A]
        Bk = []
        for t in (1, 2, 3):
            for i, x in enumerate(B):
                z = json.loads(json.dumps(x))
                z["tekrar_no"] = t
                if t == 3 and i < 160:
                    z["anlati"]["k08"] = KAT[(KAT.index(x["anlati"]["k08"]) + 1) % 4]
                Bk.append(z)
        al_k = [a for a in alanlar if a["ad"] == "k08"]
        y5 = dosyalar(d, eslem, Ak, Bk, uA, uB, al_k, lemma_kok, onek="r_")
        yaz_json(os.path.join(d, "alanlar.json"), al_k)
        rc, err = kos(d, argumanlar(y5, "cr.json", onek="r_"))
        yaz_json(os.path.join(d, "alanlar.json"), alanlar)
        cr = json.load(open(os.path.join(d, "cr.json"), encoding="utf-8"))
        kr = alan(cr, "k08")["kararlilik"]
        # bağımsız beklenen K_B: 3 kodlayıcı, 160 birimde (x, x, y), 1440 birimde (x, x, x); marjinaller hesaplanır
        n_deg = {}
        for t in (1, 2, 3):
            for i, x in enumerate(B):
                v = x["anlati"]["k08"] if not (t == 3 and i < 160) else KAT[(KAT.index(x["anlati"]["k08"]) + 1) % 4]
                n_deg[v] = n_deg.get(v, 0) + 1
        N = sum(n_deg.values())
        Do = 160 * (2 * 2 * 1 / 2) / N          # birim başına uyuşmayan sıralı çift 4, (m − 1) = 2
        De = (N * N - sum(v * v for v in n_deg.values())) / (N * (N - 1))
        KB = 1 - Do / De
        U_ = alan(cr, "k08")["kollar"]["birincil"]["alfa"]["nokta"]
        ok = (rc == 0 and kr["okuyucu"]["A"]["K_alfa"]["nokta"] == 1.0 and abs(kr["okuyucu"]["B"]["K_alfa"]["nokta"] - KB) < 1e-6
              and abs(kr["okuyucu"]["B"]["tam_eslesme_orani"] - 0.9) < 1e-9 and abs(U_ - bek["k08"]["alfa"]) < 1e-6
              and abs(kr["okuyucu"]["A"]["delta_K_eksi_U"] - (1 - U_)) < 1e-6 and abs(kr["ikincil_U_cogunluk_alfa"] - U_) < 1e-6)
        kontrol("kararlılık: K (3 tekrar α), tam eşleşme, birincil U = 1. tekrarlar, Δ = K − U, çoğunluk U", ok,
                f"K_A {kr['okuyucu']['A']['K_alfa']['nokta']} K_B {kr['okuyucu']['B']['K_alfa']['nokta']} (bek. {KB:.6f}) U {U_}")
    return son()


def son():
    kalan = [a for a, ok, _ in SONUC if not ok]
    print(f"\n{len(SONUC) - len(kalan)}/{len(SONUC)} sınama geçti." + (f" Kalanlar: {kalan}" if kalan else ""))
    return 0 if not kalan else 1


if __name__ == "__main__":
    sys.exit(main())
