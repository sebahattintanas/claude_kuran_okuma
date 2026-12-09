#!/usr/bin/env python3
"""q26_diff.py sentetik sınaması (denetim Ö-4). TASLAK. Kur'an ölçümü değil: seçimler kurala göre, anlamdan bağımsız kurulur
(KZ2 A listesinin dosya sırası + paket listesinin alfabetik sırası). API yok, ağ yok. Geçici dizinde çalışır, depoya yazmaz.

Kullanım (depo kökünden):  PYTHONHASHSEED=0 python3 betikler/kor/q26_diff_sinama.py   → rc 0 (hepsi beklenen) / 1
"""
import hashlib, json, os, subprocess, sys, tempfile, unicodedata

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BURASI)
import q26_diff as D  # noqa: E402

KOK = D.KOK
KOZ_MD = os.path.join(KOK, "notlar", "ekip_masasi", "okuma2_tur2", "kozmolog.md")
PAKET = os.path.join(KOK, "ciktilar", "kor", "q26", "paket", "paket.json")
MANIFEST = os.path.join(KOK, "ciktilar", "kor", "q26", "manifest.json")
NFC = D.NFC


def kayit(metin, gonderilen):
    return {"tur": "kor_okuma", "model_istenen": "claude-opus-5-5", "gonderilen_sha256": gonderilen, "metin": metin}


def cit(y):
    return "```json\n" + json.dumps(y, ensure_ascii=False) + "\n```"


def main():
    if os.environ.get("PYTHONHASHSEED") != "0":
        sys.exit("PYTHONHASHSEED=0 ile çalıştırın.")
    koz, _ = D.kozmolog_md(KOZ_MD)
    koz_sira = list(koz)                       # dosya sırası
    paket = json.load(open(PAKET, encoding="utf-8"))["lemmalar"]
    beklenen = json.load(open(MANIFEST, encoding="utf-8"))["beklenen_gonderilen_sha256"]["deger"]
    koz_sha = D.sha_dosya(KOZ_MD)

    kept = koz_sira[:20]
    kalan = koz_sira[20:]
    nfd_one = next(l for l in kalan if unicodedata.normalize("NFD", l) != l)
    a9_hedef = next(l for l in kalan if l != nfd_one)
    ekstra = [l for l in paket if l not in koz][:4]
    kaydir = {"A1": "A2", "A2": "A3", "A3": "A4", "A4": "A1"}

    t1 = [{"lemma": l, "sinif": (kaydir[koz[l]] if i < 3 else koz[l]), "not": ""} for i, l in enumerate(kept)]
    t1 += [{"lemma": l, "sinif": "A1", "not": "sentetik"} for l in ekstra]
    t1 += [{"lemma": "\u0632" * 4, "sinif": "A1"}, {"lemma": a9_hedef, "sinif": "A9"}, dict(t1[0]),
           {"lemma": unicodedata.normalize("NFD", nfd_one), "sinif": koz[nfd_one]}]
    y1 = {"secilen": t1, "sinirda": [], "baglam_beyani": "yok"}
    y2 = {"secilen": [{"lemma": l, "sinif": koz[l]} for l in koz_sira], "sinirda": [], "baglam_beyani": "yok"}

    beklenti = {}
    with tempfile.TemporaryDirectory() as t:
        def yaz(ad, nesne):
            yol = os.path.join(t, ad)
            json.dump(nesne, open(yol, "w", encoding="utf-8"), ensure_ascii=False)
            return yol
        # t1: ayrıca JSON olmayan ikinci bir çitli blok (açgözlü olmayan ayıklama sınaması)
        f1 = yaz("t1.json", kayit("Açıklama.\n```text\nnot { değil }\n```\n" + cit(y1), beklenen))
        f2 = yaz("t2.json", kayit(cit(y2), beklenen))
        f3 = yaz("t3.json", kayit("bozuk yanıt { değil", beklenen))
        f4 = yaz("t4.json", kayit(cit(y2), "0" * 64))
        f5 = yaz("t5.json", kayit(cit(y2) + "\n" + cit(y1), beklenen))
        f6 = yaz("t6.json", y2)
        ortak = ["--kozmolog-sha", koz_sha, "--manifest", MANIFEST, "--paket", PAKET]

        r6 = D.main(ortak + ["--planlanan-r", "6", "--ajan", f1, f2, f3, f4, f5, f6, "--cikti", os.path.join(t, "d6.json")])
        r6b = D.main(ortak + ["--planlanan-r", "6", "--ajan", f1, f2, f3, f4, f5, f6, "--cikti", os.path.join(t, "d6b.json")])
        r2 = D.main(ortak + ["--planlanan-r", "2", "--ajan", f1, f2, "--cikti", os.path.join(t, "d2.json")])
        rk = D.main(ortak + ["--planlanan-r", "1", "--kilitsiz-yanit", "--ajan", f6, "--cikti", os.path.join(t, "dk.json")])
        kilit = subprocess.run([sys.executable, os.path.join(BURASI, "q26_diff.py"), "--kozmolog-sha", "f" * 64,
                                "--manifest", MANIFEST, "--paket", PAKET, "--planlanan-r", "1", "--ajan", f2, "--cikti", os.path.join(t, "dx.json")],
                               capture_output=True, env={**os.environ, "PYTHONHASHSEED": "0"})
        eksik_r = subprocess.run([sys.executable, os.path.join(BURASI, "q26_diff.py"), "--kozmolog-sha", koz_sha,
                                  "--manifest", MANIFEST, "--paket", PAKET, "--ajan", f2, "--cikti", os.path.join(t, "dy.json")],
                                 capture_output=True, env={**os.environ, "PYTHONHASHSEED": "0"})
        sha = lambda ad: hashlib.sha256(open(os.path.join(t, ad), "rb").read()).hexdigest()
        ayni = sha("d6.json") == sha("d6b.json")

    T = r6["tekrarlar"]
    s1 = T[0]
    beklenti["t1 sayılar"] = (s1["sayilar"], {"ajan": 25, "kozmolog": 26, "ortak": 21, "ortak_sinif_farkli": 3, "ortak_beraberlik": 0,
                                              "yalniz_ajan": 4, "yalniz_kozmolog": 5})
    beklenti["t1 sorunlar"] = ((len(s1["sorunlar"]["paket_disi_dizge"]), len(s1["sorunlar"]["gecersiz_sinif"]),
                                len(s1["sorunlar"]["yinelenen"]), s1["sorunlar"]["nfc_cevrilen_sayi"]), (1, 1, 1, 1))
    beklenti["t2 sayılar"] = (T[1]["sayilar"], {"ajan": 26, "kozmolog": 26, "ortak": 26, "ortak_sinif_farkli": 0, "ortak_beraberlik": 0,
                                                "yalniz_ajan": 0, "yalniz_kozmolog": 0})
    beklenti["t3 bozuk JSON → hata"] = ("hata" in T[2], True)
    beklenti["t4 gonderilen_sha256 farklı → hata"] = ("gonderilen_sha256" in T[3].get("hata", ""), True)
    beklenti["t5 iki JSON nesnesi → hata"] = ("tek değil" in T[4].get("hata", ""), True)
    beklenti["t6 çıplak yanıt kilitsiz değil → hata"] = ("çıplak" in T[5].get("hata", ""), True)
    beklenti["t6 --kilitsiz-yanit → kabul"] = (rk["tekrarlar"][0]["sayilar"]["ortak"], 26)
    tp = r6["toplu"]
    beklenti["R=6 geçerli / hatalı"] = ((tp["gecerli_tekrar"], tp["hatali_tekrar"]), (2, 4))
    beklenti["R=6 çoğunluk"] = (tp["cogunluk"]["sayilar"]["ajan"], 0)
    beklenti["R=6 kesişim"] = (tp["kesisim"]["sayilar"]["ajan"], 0)
    beklenti["R=6 birleşim"] = (tp["birlesim"]["sayilar"], {"ajan": 30, "kozmolog": 26, "ortak": 26, "ortak_sinif_farkli": 0,
                                                           "ortak_beraberlik": 3, "yalniz_ajan": 4, "yalniz_kozmolog": 0})
    beklenti["R=2 çoğunluk (beraberlik ayrı)"] = (r2["toplu"]["cogunluk"]["sayilar"], {"ajan": 21, "kozmolog": 26, "ortak": 21,
                                                  "ortak_sinif_farkli": 0, "ortak_beraberlik": 3, "yalniz_ajan": 0, "yalniz_kozmolog": 5})
    beklenti["kozmolog SHA kilidi bozuk → rc 2"] = (kilit.returncode, 2)
    beklenti["--planlanan-r verilmezse durur (Ö-11)"] = (eksik_r.returncode != 0, True)
    beklenti["iki koşu aynı çıktı SHA"] = (ayni, True)

    hatali = 0
    print("\n== q26_diff sentetik sınama ==")
    for ad, (bulunan, beklenen_d) in beklenti.items():
        ok = bulunan == beklenen_d
        hatali += not ok
        print(f"{'GEÇER' if ok else 'KALIR'}  {ad}" + ("" if ok else f"  bulunan={bulunan} beklenen={beklenen_d}"))
    print(f"sonuç: {len(beklenti) - hatali}/{len(beklenti)} beklenen")
    sys.exit(0 if hatali == 0 else 1)


if __name__ == "__main__":
    main()
