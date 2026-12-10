#!/usr/bin/env python3
"""md. 131 uygulaması (kullanıcı: "(c) 51 + fark kümesi 30"): gölge karşılaştırmasının ikincil kolu olan fark kümesi.

Fark kümesi (30) = Q-26 diff çoğunluk "yalnız ajan" kümesi (ciktilar/kor/q26/diff.json `toplu.cogunluk.yalniz_ajan`, 78; eşik n > R/2,
planlanan R = 3) EKSİ donmuş gölge liste (tablolar/okuma2/k_tetik_listesi.json `golge_liste`, 51). Karşılaştırma `lemma` alanıyla (NFC).
Her satır: `lemma` (NFC), `envanter_anahtari` (tablolar/kok_envanteri.json `lemmalar` anahtarının ham kopyası), çoğunluk sınıfı (diff `sinif_ajan`),
tekrar başına sınıf, seçilme sayısı ve seçen tekrarlar; `tetikler: false`, `kaynak: "Q-26 çoğunluk − gölge"`.
Girdiler tam SHA ile denetlenir; uyuşmazsa betik durur. Zaman damgası yok, rastgelelik yok (deterministik).
Kur'an metni / morph okunmaz; ölçüm yapılmaz (yalnız küme işlemi).

Kullanım (depo kökünden):  PYTHONHASHSEED=0 python3 betikler/okuma2/golge_fark30.py [--cikti YOL] [--sina]
"""
import argparse, hashlib, json, os, sys, unicodedata

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NFC = lambda s: unicodedata.normalize("NFC", s)
SURUM = "1.0.0"

GIRDILER = {
    "q26_diff": ("ciktilar/kor/q26/diff.json",
                 "073dc5244cfcd20cfb8a7d344b133e2af0a01acad93402a6d67b6e736d5c365a"),
    "k_tetik_listesi": ("tablolar/okuma2/k_tetik_listesi.json",
                        "9bc96018638e44a291eea5d3e4e2ab0f68c76de98b4c99c52daedcbddf640bc8"),
    "kok_envanteri": ("tablolar/kok_envanteri.json",
                      "9c79c3ac89f9588667589b56d1d5d7fca3fccf7e0c958f91d138ad20cb9c2126"),
}
BEKLENEN = {"cogunluk_yalniz_ajan": 78, "golge": 51, "ortak_cogunluk_golge": 48, "fark": 30, "golge_cogunluk_disi": 3}


def dur(msg):
    print(f"DUR: {msg}", file=sys.stderr)
    sys.exit(2)


def sha(yol):
    with open(yol, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def girdi_sha():
    kayit = {}
    for ad, (yol, tam) in sorted(GIRDILER.items()):
        h = sha(os.path.join(KOK, yol))
        if h != tam:
            dur(f"{ad}: SHA beklenen değerle eşleşmiyor ({h} ≠ {tam})")
        kayit[ad] = {"yol": yol, "sha256": h}
    return kayit


def envanter_dizini():
    env = json.load(open(os.path.join(KOK, GIRDILER["kok_envanteri"][0]), encoding="utf-8"))
    dizin = {}
    for kok, v in env.items():
        for lemma in v.get("lemmalar", {}):
            dizin.setdefault(lemma, []).append(kok)
    return dizin


def envanterden(l, dizin):
    adaylar = [k for k in dizin if NFC(k) == NFC(l)]
    if len(adaylar) != 1:
        dur(f"envanter: {l} için {len(adaylar)} anahtar")
    k = adaylar[0]
    return {"lemma": NFC(k), "envanter_anahtari": k, "envanter_anahtari_nfc_mi": k == NFC(k), "kokler": sorted(dizin[k])}


def uret():
    girdi = girdi_sha()
    diff = json.load(open(os.path.join(KOK, GIRDILER["q26_diff"][0]), encoding="utf-8"))
    liste = json.load(open(os.path.join(KOK, GIRDILER["k_tetik_listesi"][0]), encoding="utf-8"))
    dizin = envanter_dizini()

    toplu = diff["toplu"]
    R = toplu["planlanan_r"]
    if R != 3 or toplu["gecerli_tekrar"] != 3:
        dur(f"planlanan R {R}, geçerli tekrar {toplu['gecerli_tekrar']}")
    cog = toplu["cogunluk"]["yalniz_ajan"]
    if len(cog) != BEKLENEN["cogunluk_yalniz_ajan"]:
        dur(f"çoğunluk yalnız-ajan {len(cog)}")
    golge = {o["lemma"] for o in liste["golge_liste"]}
    tetik = {o["lemma"] for o in liste["tetik_listesi"]}
    t1 = {NFC(o["lemma"]) for o in diff["tekrarlar"][0]["yalniz_ajan"]}
    if golge != t1:
        dur("liste dosyasının gölge kümesi diff 1. tekrar yalnız-ajan kümesiyle aynı değil")

    secilme = {NFC(k): v for k, v in toplu["secilme_sayisi"].items()}
    satirlar = []
    for o in cog:
        l = NFC(o["lemma"])
        if l in golge:
            continue
        secen, sinif_t = [], {}
        for r in diff["tekrarlar"]:
            for z in r["yalniz_ajan"]:
                if NFC(z["lemma"]) == l:
                    secen.append(r["tekrar_no"])
                    sinif_t[str(r["tekrar_no"])] = z["sinif_ajan"]
        satirlar.append({**envanterden(l, dizin), "sinif_cogunluk": o["sinif_ajan"], "sinif_tekrar": sinif_t,
                         "secen_tekrarlar": sorted(secen), "secilme_sayisi": secilme[l], "secilme_payda": R,
                         "tetikler": False, "kaynak": "Q-26 çoğunluk − gölge"})
    satirlar.sort(key=lambda o: o["lemma"])
    cog_set = {NFC(o["lemma"]) for o in cog}
    return {
        "tur": "golge_fark30",
        "surum": SURUM,
        "karar": "md. 131",
        "kullanici_sozu": "(c) 51 + fark kümesi 30",
        "bagli_kararlar": ["md. 98b", "md. 126a", "md. 130", "md. 131"],
        "betik": "betikler/okuma2/golge_fark30.py",
        "betik_sha256": sha(os.path.abspath(__file__)),
        "girdi_sha256": girdi,
        "tanim": ("fark = diff toplu.cogunluk.yalniz_ajan (78; çoğunluk eşiği n > R/2, R = 3, diff'ten önce belirlenmişti) − "
                  "k_tetik_listesi.json golge_liste (51); `lemma` (NFC) ile. İkincil kol; birincil gölge liste 51'dir (md. 131)."),
        "sayimlar": {"cogunluk_yalniz_ajan": len(cog_set), "golge": len(golge), "ortak_cogunluk_golge": len(cog_set & golge),
                     "fark": len(satirlar), "golge_cogunluk_disi": len(golge - cog_set),
                     "fark_sinif_cogunluk": {s: sum(o["sinif_cogunluk"] == s for o in satirlar) for s in ("A1", "A2", "A3", "A4")},
                     "fark_secilme": {str(n): sum(o["secilme_sayisi"] == n for o in satirlar) for n in range(1, R + 1)}},
        "golge_cogunluk_disi": sorted(golge - cog_set),
        "fark_kumesi": satirlar,
        "diff_sonrasi_tasarim": True,
        "diff_sonrasi_tasarim_notu": ("30'luk küme Q-26 diff görüldükten sonra ortaya çıktı (78 − 51) ve tamamen 2. ve 3. tekrarın ortak seçimidir; "
                                      "1. tekrar başka bir çekiliş olsaydı küme farklı olurdu (md. 131; denetim rapor_golge_kart.md B-4 (iii))."),
        "golge_notu": ("Fark kümesi TETİKLEMEZ (tetikler: false). Okuyuculara, `kacirilan` sınama ajanına ve öteki kör rollere gitmez; "
                       "okuma paketlerine girmez. Yalnız pilot sonrası gölge karşılaştırmasının ikincil kolunda sayılır."),
        "siralama": "lemma alanına göre Python dizge sırası (NFC kod noktası).",
        "dizge_notu": ("`lemma` NFC; `envanter_anahtari` envanter anahtarının ham kopyası. Eşleştirme morph LEM'i NFC'ye çevrilerek "
                       "`lemma` ile yapılır; `envanter_anahtari` eşleştirmede kullanılmaz."),
        "nfc_olmayan_envanter_anahtari": sum(not o["envanter_anahtari_nfc_mi"] for o in satirlar),
    }


def sina(d):
    fark = {o["lemma"] for o in d["fark_kumesi"]}
    return {
        "fark_30": len(d["fark_kumesi"]) == BEKLENEN["fark"] == len(fark),
        "ortak_48": d["sayimlar"]["ortak_cogunluk_golge"] == BEKLENEN["ortak_cogunluk_golge"],
        "golge_cogunluk_disi_3": d["golge_cogunluk_disi"] == sorted(map(NFC, ["حِجَج", "رَجْفَة", "مَطْلَع"])),
        "78_esit_48_arti_30": d["sayimlar"]["cogunluk_yalniz_ajan"] == 78 == d["sayimlar"]["ortak_cogunluk_golge"] + len(fark),
        "hepsi_A1": all(o["sinif_cogunluk"] == "A1" and set(o["sinif_tekrar"].values()) == {"A1"} for o in d["fark_kumesi"]),
        "hepsi_2_3": all(o["secilme_sayisi"] == 2 and o["secen_tekrarlar"] == [2, 3] for o in d["fark_kumesi"]),
        "bayraklar": all(o["tetikler"] is False and o["kaynak"] == "Q-26 çoğunluk − gölge" for o in d["fark_kumesi"]),
        "nfc": all(o["lemma"] == NFC(o["lemma"]) == NFC(o["envanter_anahtari"]) for o in d["fark_kumesi"]),
        "sirali": [o["lemma"] for o in d["fark_kumesi"]] == sorted(fark),
    }


def kanonik(d):
    return (json.dumps(d, sort_keys=True, ensure_ascii=False, indent=1) + "\n").encode("utf-8")


def main():
    if os.environ.get("PYTHONHASHSEED") != "0":
        sys.exit("PYTHONHASHSEED=0 ile çalıştırın.")
    ap = argparse.ArgumentParser()
    ap.add_argument("--cikti", default=os.path.join(KOK, "tablolar", "okuma2", "golge_fark30.json"))
    ap.add_argument("--sina", action="store_true", help="yalnız sınama; dosya yazılmaz")
    a = ap.parse_args()
    d = uret()
    # tetik listesiyle kesişim yok (çoğunluk "yalnız ajan" tanım gereği KZ2 dışı) — ayrıca denetlenir
    liste = json.load(open(os.path.join(KOK, GIRDILER["k_tetik_listesi"][0]), encoding="utf-8"))
    s = sina(d)
    s["tetikle_kesisim_bos"] = not ({o["lemma"] for o in d["fark_kumesi"]} & {o["lemma"] for o in liste["tetik_listesi"]})
    for k, v in s.items():
        print(f"  {'GEÇER' if v else 'KALIR'}  {k}")
    if not all(s.values()):
        dur("sınama geçmedi; dosya yazılmadı")
    b = kanonik(d)
    if not a.sina:
        os.makedirs(os.path.dirname(a.cikti), exist_ok=True)
        with open(a.cikti, "wb") as f:
            f.write(b)
    print(f"fark {d['sayimlar']['fark']}; çıktı sha256 {hashlib.sha256(b).hexdigest()}")


if __name__ == "__main__":
    main()
