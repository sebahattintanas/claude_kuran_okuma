#!/usr/bin/env python3
"""md. 130 uygulaması (kullanıcı: "(d) KZ2 + gölge liste"): 🜂 tetik listesi + gölge liste dondurma dosyası.

Tetik  : KZ2 A (notlar/ekip_masasi/okuma2_tur2/kozmolog.md satır 8–11) 26 ad lemması, KZ2 sınıfıyla; tetikler: true.
Gölge  : Q-26 diff (ciktilar/kor/q26/diff.json) birincil 1. tekrar "yalnız ajan" lemmaları (51), ajanın 1. tekrar
         sınıfı ve 3 tekrardaki seçilme sayısıyla; tetikler: false. Okuyuculara ve `kacirilan` rolüne gitmez.
Lemma dizgeleri tablolar/kok_envanteri.json `lemmalar` anahtarlarından kopyalanır (NFC); envanterde yoksa betik durur.
morph.txt ve morph_duzeltme.json yalnız SHA kaydı için okunur; yeni ölçüm yapılmaz. Zaman damgası yazılmaz (deterministik).

Kullanım (depo kökünden):  PYTHONHASHSEED=0 python3 betikler/okuma2/k_tetik_dondur.py [--cikti YOL] [--sina]
"""
import argparse, hashlib, json, os, re, sys, unicodedata

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NFC = lambda s: unicodedata.normalize("NFC", s)
SINIFLAR = ("A1", "A2", "A3", "A4")
SURUM = "1.0.0"

# Kapanış notundaki (OTURUM_2026-12-10_KAPANIS.md, Bekleyen 1) önekler + tam değerler (dosyalardan hesaplandı, 2026-12-10)
GIRDILER = {
    "morph": ("veri/morph.txt", "742bfac5",
              "742bfac59941b2cb09736d5b7aae694af50792261fb8450cbf6afafcc340645f"),
    "morph_duzeltme": ("tablolar/morph_duzeltme.json", "f0ab7100",
                       "f0ab71003bf76d2a8d7d359f1a433d2e257c87819714c832664c824ae459c7b8"),
    "kok_envanteri": ("tablolar/kok_envanteri.json", "9c79c3ac",
                      "9c79c3ac89f9588667589b56d1d5d7fca3fccf7e0c958f91d138ad20cb9c2126"),
    "kz2": ("notlar/ekip_masasi/okuma2_tur2/kozmolog.md", "0b568c85",
            "0b568c85aa19b0aa03e6afcdd4b4ba0c4b4a3468f602ac60112d4d348b1a1ebf"),
    "q26_diff": ("ciktilar/kor/q26/diff.json", "073dc524",
                 "073dc5244cfcd20cfb8a7d344b133e2af0a01acad93402a6d67b6e736d5c365a"),
}
KZ2_SATIRLAR = [8, 9, 10, 11]
BEKLENEN = {"tetik": 26, "golge": 51, "ortak": 18, "yalniz_kozmolog": 8, "ajan_t1": 69}


def dur(msg):
    print(f"DUR: {msg}", file=sys.stderr)
    sys.exit(2)


def sha(yol):
    with open(yol, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def girdi_sha():
    kayit = {}
    for ad, (yol, onek, tam) in sorted(GIRDILER.items()):
        h = sha(os.path.join(KOK, yol))
        if not h.startswith(onek):
            dur(f"{ad}: SHA kapanış notu önekiyle eşleşmiyor ({h[:8]} ≠ {onek})")
        if h != tam:
            dur(f"{ad}: SHA beklenen tam değerle eşleşmiyor ({h} ≠ {tam})")
        kayit[ad] = {"yol": yol, "sha256": h, "kapanis_oneki": onek, "onek_eslesti": True}
    return kayit


def kz2_oku():
    satirlar = open(os.path.join(KOK, GIRDILER["kz2"][0]), encoding="utf-8").read().splitlines()
    desen = re.compile(r"^- \*\*(A[1-4])\b[^*]*\*\*\s*(.+)$")
    liste, bulunan = {}, []
    for no in KZ2_SATIRLAR:
        m = desen.match(satirlar[no - 1].strip())
        if not m:
            dur(f"KZ2 satır {no} A-sınıf satırı değil")
        bulunan.append(m.group(1))
        govde = re.sub(r"\([^)]*\)", "", m.group(2))  # "(فُلْك değil)" açıklaması alınmaz
        for p in re.split(r"[،,]", govde):
            l = NFC(p.strip())
            if not l:
                continue
            if l in liste:
                dur(f"KZ2: {l} yinelenmiş")
            liste[l] = m.group(1)
    if bulunan != list(SINIFLAR):
        dur(f"KZ2 satır 8–11 sınıf sırası {bulunan}")
    return liste


def envanter_dizini():
    env = json.load(open(os.path.join(KOK, GIRDILER["kok_envanteri"][0]), encoding="utf-8"))
    dizin = {}
    for kok, v in env.items():
        for lemma in v.get("lemmalar", {}):
            dizin.setdefault(lemma, []).append(kok)
    return dizin


def envanterden(l, dizin):
    """Envanter anahtarını kopyalar: NFC eşleşen tek anahtar olmalı; anahtarın kendisi NFC olmalı."""
    adaylar = [k for k in dizin if NFC(k) == NFC(l)]
    if len(adaylar) != 1:
        dur(f"envanter: {l} için {len(adaylar)} anahtar")
    k = adaylar[0]
    # Envanterde 609 lemma anahtarı NFC değil (NFC'de çakışma yok). Anahtar aynen `envanter_anahtari`na kopyalanır,
    # `lemma` = NFC(anahtar). Eşleştirici morph lemmasını NFC'ye çevirip `lemma` ile karşılaştırmalıdır.
    return {"lemma": NFC(k), "envanter_anahtari": k, "envanter_anahtari_nfc_mi": k == NFC(k), "kokler": sorted(dizin[k])}


def uret():
    girdi = girdi_sha()
    dizin = envanter_dizini()
    diff = json.load(open(os.path.join(KOK, GIRDILER["q26_diff"][0]), encoding="utf-8"))

    kz2 = kz2_oku()
    diff_koz = {l: s for s, ls in diff["kozmolog_tarafi"]["liste"].items() for l in ls}
    if diff["kozmolog_tarafi"]["sha256"] != GIRDILER["kz2"][2] or kz2 != diff_koz:
        dur("KZ2 ayrıştırması diff'teki kozmolog tarafıyla aynı değil")

    t1 = diff["tekrarlar"][0]
    if t1["tekrar_no"] != 1 or "hata" in t1:
        dur("diff 1. tekrar bulunamadı ya da hatalı")
    t1_yol = os.path.join(KOK, "ciktilar", "kor", "q26", t1["dosya"])
    if sha(t1_yol) != t1["dosya_sha256"]:
        dur("yanit_t1.json SHA'sı diff kaydıyla eşleşmiyor")
    if t1["sayilar"]["ajan"] != BEKLENEN["ajan_t1"]:
        dur(f"1. tekrar ajan sayısı {t1['sayilar']['ajan']}")
    if t1["ortak_sinif_farkli"] != [NFC("فَلَك")]:
        dur(f"1. tekrar sınıf farkı beklenenden farklı: {t1['ortak_sinif_farkli']}")
    secilme = diff["toplu"]["secilme_sayisi"]
    R = diff["toplu"]["planlanan_r"]

    tetik = []
    for l, s in kz2.items():
        tetik.append({**envanterden(l, dizin), "sinif": s, "tetikler": True, "kaynak": "KZ2 A"})
    tetik.sort(key=lambda o: o["lemma"])

    golge = []
    for o in t1["yalniz_ajan"]:
        golge.append({**envanterden(o["lemma"], dizin), "sinif_ajan_t1": o["sinif_ajan"], "secilme_sayisi": secilme[o["lemma"]],
                      "secilme_payda": R, "tetikler": False, "kaynak": "Q-26 ajan t1"})
    golge.sort(key=lambda o: o["lemma"])

    ortak = sorted(NFC(o["lemma"]) for o in t1["ortak"])
    yk = sorted(NFC(o["lemma"]) for o in t1["yalniz_kozmolog"])
    sinif_farki = [{"lemma": NFC(o["lemma"]), "sinif_kozmolog_kz2": o["sinif_kozmolog"], "sinif_ajan_t1": o["sinif_ajan"],
                    "tetik_listesinde_kullanilan": o["sinif_kozmolog"]}
                   for o in t1["ortak"] if o["sinif_ajan"] != o["sinif_kozmolog"]]

    return {
        "tur": "k_tetik_listesi",
        "surum": SURUM,
        "karar": "md. 130",
        "kullanici_sozu": "(d) KZ2 + gölge liste",
        "bagli_kararlar": ["md. 98b", "md. 98c", "md. 130"],
        "betik": "betikler/okuma2/k_tetik_dondur.py",
        "betik_sha256": sha(os.path.abspath(__file__)),
        "girdi_sha256": girdi,
        "ek_girdi": {"yanit_t1": {"yol": os.path.relpath(t1_yol, KOK), "sha256": t1["dosya_sha256"], "diff_kaydiyla_eslesti": True}},
        "olcut": "KZ2 A: fiziksel evrenin bir öğesini, bir zaman birimini ya da bir gök/yer olayını adlandıran ad lemması; kök tetiklemez; eşlikçi fiiller tek başına tetiklemez (listede yok).",
        "sayimlar": {"tetik": len(tetik), "golge": len(golge),
                     "tetik_sinif": {s: sum(o["sinif"] == s for o in tetik) for s in SINIFLAR},
                     "golge_sinif_ajan_t1": {s: sum(o["sinif_ajan_t1"] == s for o in golge) for s in SINIFLAR},
                     "golge_secilme": {str(n): sum(o["secilme_sayisi"] == n for o in golge) for n in range(1, R + 1)},
                     "q26_t1": dict(t1["sayilar"])},
        "q26_t1_ortak": ortak,
        "q26_t1_yalniz_kozmolog": yk,
        "q26_t1_sinif_farki": sinif_farki,
        "tetik_listesi": tetik,
        "golge_liste": golge,
        "golge_notu": ("Gölge liste TETİKLEMEZ (tetikler: false). Okuyuculara ve `kacirilan` rolüne gitmez; okuma paketlerine girmez. "
                       "Pilottan sonra gölge eşleşmeleri `kacirilan` bulgularıyla yalnız betimsel olarak karşılaştırılır; "
                       "karşılaştırma tanımı ayrı Seviye 3 kararıdır (şema ön-kaydı pilot bölümü)."),
        "diff_sonrasi_tasarim": True,
        "diff_sonrasi_tasarim_notu": ("Gölge liste ve onun karşılaştırması Q-26 diff görüldükten sonra tasarlandı (md. 130). "
                                      "Tetik listesi (KZ2 A) diff'ten önce SHA ile kilitlenmişti (0b568c85…)."),
        "bilinen_sinirlar": [
            "A1 ölçüt belirsizliği (pilot sonrası Seviye 2).",
            "37 sızıntısı ölçülmedi.",
            "Aynı model ailesi ve Kur'an önbilgisi (Q-26 ajanı ile kozmolog).",
            "Ardından Q-27 (md. 98c).",
        ],
        "siralama": "lemma alanına göre Python dizge sırası (NFC kod noktası).",
        "dizge_notu": ("`lemma` = envanter anahtarının NFC biçimi; `envanter_anahtari` = tablolar/kok_envanteri.json `lemmalar` "
                       "anahtarının aynen kopyası (envanterde bazı anahtarlar NFC değil; NFC'de çakışma yok). "
                       "Tetik eşleştirmesi morph lemması NFC'ye çevrilerek `lemma` ile yapılır."),
        "nfc_olmayan_envanter_anahtari": {"tetik": sum(not o["envanter_anahtari_nfc_mi"] for o in tetik),
                                          "golge": sum(not o["envanter_anahtari_nfc_mi"] for o in golge)},
    }


def sina(d):
    tet = {o["lemma"] for o in d["tetik_listesi"]}
    gol = {o["lemma"] for o in d["golge_liste"]}
    sonuc = {
        "tetik_26": len(d["tetik_listesi"]) == BEKLENEN["tetik"] == len(tet),
        "golge_51": len(d["golge_liste"]) == BEKLENEN["golge"] == len(gol),
        "kesisim_bos": not (tet & gol),
        "ortak_18_tetikte": len(d["q26_t1_ortak"]) == BEKLENEN["ortak"] and set(d["q26_t1_ortak"]) <= tet,
        "yalniz_kozmolog_8_tetikte": len(d["q26_t1_yalniz_kozmolog"]) == BEKLENEN["yalniz_kozmolog"]
                                     and set(d["q26_t1_yalniz_kozmolog"]) <= tet,
        "tetik_ortak_arti_yk": tet == set(d["q26_t1_ortak"]) | set(d["q26_t1_yalniz_kozmolog"]),
        "felek_A2": any(o["lemma"] == NFC("فَلَك") and o["sinif"] == "A2" for o in d["tetik_listesi"]),
        "tetik_bayraklari": all(o["tetikler"] is True and o["kaynak"] == "KZ2 A" for o in d["tetik_listesi"]),
        "golge_bayraklari": all(o["tetikler"] is False and o["kaynak"] == "Q-26 ajan t1" for o in d["golge_liste"]),
        "nfc": all(o["lemma"] == NFC(o["lemma"]) == NFC(o["envanter_anahtari"]) for o in d["tetik_listesi"] + d["golge_liste"]),
        "sirali": [o["lemma"] for o in d["tetik_listesi"]] == sorted(tet) and [o["lemma"] for o in d["golge_liste"]] == sorted(gol),
        "secilme_1_3": all(1 <= o["secilme_sayisi"] <= 3 for o in d["golge_liste"]),
    }
    return sonuc


def kanonik(d):
    return (json.dumps(d, sort_keys=True, ensure_ascii=False, indent=1) + "\n").encode("utf-8")


def main():
    if os.environ.get("PYTHONHASHSEED") != "0":
        sys.exit("PYTHONHASHSEED=0 ile çalıştırın.")
    ap = argparse.ArgumentParser()
    ap.add_argument("--cikti", default=os.path.join(KOK, "tablolar", "okuma2", "k_tetik_listesi.json"))
    ap.add_argument("--sina", action="store_true", help="yalnız sınama; dosya yazılmaz")
    a = ap.parse_args()
    d = uret()
    s = sina(d)
    for k, v in s.items():
        print(f"  {'GEÇER' if v else 'KALIR'}  {k}")
    if not all(s.values()):
        dur("sınama geçmedi; dosya yazılmadı")
    b = kanonik(d)
    if not a.sina:
        os.makedirs(os.path.dirname(a.cikti), exist_ok=True)
        with open(a.cikti, "wb") as f:
            f.write(b)
    print(f"tetik {d['sayimlar']['tetik']} / gölge {d['sayimlar']['golge']}; çıktı sha256 {hashlib.sha256(b).hexdigest()}")


if __name__ == "__main__":
    main()
