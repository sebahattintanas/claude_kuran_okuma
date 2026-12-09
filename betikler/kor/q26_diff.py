#!/usr/bin/env python3
"""Q-26 diff (KARARLAR md. 98c: "diff raporlanır"). TASLAK. Yalnız kayıt; yorum yok, API yok, ağ yok.

Karşılaştırır:
  ajan tarafı     — kor_api.py `oku` kayıt(lar)ı (alan `metin` içinde JSON yanıt) ya da doğrudan yanıt JSON'u; birden çok
                    dosya = birden çok tekrar (her biri ayrı, geçmişsiz çağrı)
  kozmolog tarafı — varsayılan: KZ2 A listesi (notlar/ekip_masasi/okuma2_tur2/kozmolog.md, "- **A1 …:**" … "- **A4 …:**"
                    satırları; eşlikçi fiil satırı alınmaz) ya da --kozmolog-json {"A1": [...], ...}

Kilitler (denetim Ö-3):
  --kozmolog-sha  ZORUNLU: kozmolog dosyasının ajan yanıtı görülmeden kayda geçen SHA256'sı; eşleşmezse betik durur (rc 2).
  --beklenen-gonderilen  varsayılan: ciktilar/kor/q26/manifest.json; kaydın gonderilen_sha256'sı eşleşmezse o tekrar `hata` olur
                  ve hiçbir kümeye girmez. Çıplak yanıt JSON'unda (kor_api kaydı değil) `gonderilen_sha256` yoktur → `hata`;
                  yalnız sınama için --kilitsiz-yanit ile kabul edilir.
Toplu kümeler (denetim Ö-4):
  --planlanan-r   ZORUNLU: çoğunluk eşiği planlanan R'den hesaplanır (n > R/2); kesişim = R tekrarın hepsi.
  Sınıf çoğunluğu eşitse sınıf "beraberlik" olur ve ayrı listede raporlanır (sınıf farkı sayılmaz).
  Ajan dizgeleri NFC'ye çevrilir; çevrilen dizge sayısı ve listesi kayda yazılır.

Çıktı: ortak (iki sınıfla) / ortak sınıf farklı / ortak beraberlik / yalnız ajan / yalnız kozmolog / sorunlar — her tekrar için
ayrı; birden çok tekrarda seçilme sayısı + çoğunluk / birleşim / kesişim diff'i. Birincil küme bu betikte seçilmez.

Kullanım (depo kökünden):
  PYTHONHASHSEED=0 python3 betikler/kor/q26_diff.py --kozmolog-sha <SHA> --planlanan-r <R> \
      --ajan ciktilar/kor/q26/yanit_t1.json [...] --cikti ciktilar/kor/q26/diff.json
Sınama: betikler/kor/q26_diff_sinama.py
"""
import argparse, hashlib, json, os, re, sys, unicodedata

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NFC = lambda s: unicodedata.normalize("NFC", s)
SINIFLAR = ("A1", "A2", "A3", "A4")
BERABERLIK = "beraberlik"


def sha_dosya(yol):
    with open(yol, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def kozmolog_md(yol):
    liste, satirlar = {}, []
    desen = re.compile(r"^- \*\*(A[1-4])\b[^*]*\*\*\s*(.+)$")
    for no, s in enumerate(open(yol, encoding="utf-8").read().splitlines(), 1):
        m = desen.match(s.strip())
        if not m:
            continue
        satirlar.append(no)
        govde = re.sub(r"\([^)]*\)", "", m.group(2))
        for parca in re.split(r"[\u060c,]", govde):
            l = NFC(parca.strip())
            if not l:
                continue
            if l in liste and liste[l] != m.group(1):
                sys.exit(f"kozmolog listesi: {l} iki sınıfta ({liste[l]}, {m.group(1)})")
            liste[l] = m.group(1)
    if sorted(set(liste.values())) != list(SINIFLAR):
        sys.exit(f"kozmolog listesi: A1–A4 satırları eksik (bulunan satırlar {satirlar})")
    return liste, satirlar


def kozmolog_json(yol):
    d = json.load(open(yol, encoding="utf-8"))
    return {NFC(l): s for s in SINIFLAR for l in d.get(s, [])}, None


def json_bloklari(metin):
    """Çitli bloklar açgözlü olmayan biçimde tek tek ayrıştırılır; çit yoksa ilk '{'den raw_decode."""
    # her çit çifti sırayla eşlenir (dil etiketi ne olursa olsun); yalnız etiketi boş ya da "json" olanlar ayrıştırılır
    bloklar = [g for etiket, g in re.findall(r"```([^\n`]*)\n(.*?)```", metin, re.S) if etiket.strip().lower() in ("", "json")]
    nesneler = []
    for b in bloklar:
        try:
            nesneler.append(json.loads(b))
        except json.JSONDecodeError:
            pass
    if not bloklar:
        i = metin.find("{")
        if i >= 0:
            try:
                nesneler.append(json.JSONDecoder().raw_decode(metin[i:])[0])
            except json.JSONDecodeError:
                pass
    return [n for n in nesneler if isinstance(n, dict) and "secilen" in n], len(bloklar)


def yanit_ayikla(yol, beklenen, kilitsiz):
    """kor_api kaydı ya da çıplak yanıt → (yanıt nesnesi | None, hata, kayıt üst bilgisi)."""
    d = json.load(open(yol, encoding="utf-8"))
    ust = {k: d.get(k) for k in ("tur", "zaman_utc", "model_istenen", "model_yanit", "gonderilen_sha256", "istek_no",
                                 "talimat_sha256", "paket", "durma") if k in d}
    if "secilen" in d:
        return (d, None, ust) if kilitsiz else (None, "çıplak yanıt: gonderilen_sha256 yok (kilitsiz kabul yalnız sınamada)", ust)
    if d.get("gonderilen_sha256") != beklenen:
        return None, f"gonderilen_sha256 beklenenden farklı ({d.get('gonderilen_sha256')} ≠ {beklenen})", ust
    metin = d.get("metin")
    if not isinstance(metin, str):
        return None, "kayıtta `metin` yok", ust
    nesneler, blok_sayisi = json_bloklari(metin)
    if len(nesneler) != 1:
        return None, f"JSON ayrıştırılamadı ya da tek değil (geçerli nesne {len(nesneler)}, çitli blok {blok_sayisi})", ust
    return nesneler[0], None, ust


def ajan_secimi(y, paket):
    secim, gecersiz, sinifsiz, yinelenen, nfc_cevrilen = {}, [], [], [], []
    for o in y.get("secilen", []):
        ham = str(o.get("lemma", ""))
        l = NFC(ham)
        if l != ham:
            nfc_cevrilen.append(l)
        s = str(o.get("sinif", "")).strip()
        if l not in paket:
            gecersiz.append(l); continue
        if s not in SINIFLAR:
            sinifsiz.append({"lemma": l, "sinif": s}); continue
        if l in secim:
            yinelenen.append(l); continue
        secim[l] = s
    return secim, {"paket_disi_dizge": gecersiz, "gecersiz_sinif": sinifsiz, "yinelenen": yinelenen,
                   "nfc_cevrilen_sayi": len(nfc_cevrilen), "nfc_cevrilen": nfc_cevrilen}


def kiyasla(ajan, koz):
    ortak = sorted(set(ajan) & set(koz))
    berabere = [l for l in ortak if ajan[l] == BERABERLIK]
    farkli = [l for l in ortak if ajan[l] != BERABERLIK and ajan[l] != koz[l]]
    return {
        "ortak": [{"lemma": l, "sinif_ajan": ajan[l], "sinif_kozmolog": koz[l]} for l in ortak],
        "ortak_sinif_farkli": farkli,
        "ortak_beraberlik": berabere,
        "yalniz_ajan": [{"lemma": l, "sinif_ajan": ajan[l]} for l in sorted(set(ajan) - set(koz))],
        "yalniz_kozmolog": [{"lemma": l, "sinif_kozmolog": koz[l]} for l in sorted(set(koz) - set(ajan))],
        "sayilar": {"ajan": len(ajan), "kozmolog": len(koz), "ortak": len(ortak), "ortak_sinif_farkli": len(farkli),
                    "ortak_beraberlik": len(berabere),
                    "yalniz_ajan": len(set(ajan) - set(koz)), "yalniz_kozmolog": len(set(koz) - set(ajan))},
    }


def main(argv=None):
    if os.environ.get("PYTHONHASHSEED") != "0":
        sys.exit("PYTHONHASHSEED=0 ile çalıştırın.")
    ap = argparse.ArgumentParser()
    ap.add_argument("--ajan", nargs="+", required=True)
    ap.add_argument("--kozmolog-md", default=os.path.join(KOK, "notlar", "ekip_masasi", "okuma2_tur2", "kozmolog.md"))
    ap.add_argument("--kozmolog-json")
    ap.add_argument("--kozmolog-sha", required=True)
    ap.add_argument("--paket", default=os.path.join(KOK, "ciktilar", "kor", "q26", "paket", "paket.json"))
    ap.add_argument("--manifest", default=os.path.join(KOK, "ciktilar", "kor", "q26", "manifest.json"))
    ap.add_argument("--beklenen-gonderilen")
    ap.add_argument("--planlanan-r", type=int, required=True)  # denetim 2 Ö-11: eşik dosya sayısından türetilmez
    ap.add_argument("--kilitsiz-yanit", action="store_true", help="yalnız sınama: çıplak yanıt JSON'unu kabul et")
    ap.add_argument("--cikti", required=True)
    a = ap.parse_args(argv)

    paket = set(json.load(open(a.paket, encoding="utf-8"))["lemmalar"])
    beklenen = a.beklenen_gonderilen or json.load(open(a.manifest, encoding="utf-8"))["beklenen_gonderilen_sha256"]["deger"]
    koz_yol = a.kozmolog_json or a.kozmolog_md
    if sha_dosya(koz_yol) != a.kozmolog_sha:
        print(f"DUR: kozmolog dosyası SHA'sı kilitle eşleşmiyor ({sha_dosya(koz_yol)} ≠ {a.kozmolog_sha})", file=sys.stderr)
        sys.exit(2)
    koz, satirlar = kozmolog_json(koz_yol) if a.kozmolog_json else kozmolog_md(koz_yol)
    koz_paket_disi = sorted(l for l in koz if l not in paket)
    R = a.planlanan_r

    tekrarlar, secimler = [], []
    for i, yol in enumerate(a.ajan, 1):
        y, hata, ust = yanit_ayikla(yol, beklenen, a.kilitsiz_yanit)
        k = {"tekrar_no": i, "dosya": os.path.basename(yol), "dosya_sha256": sha_dosya(yol), "kayit": ust}
        if hata:
            k["hata"] = hata
        else:
            secim, sorun = ajan_secimi(y, paket)
            secimler.append(secim)
            k.update({"sorunlar": sorun, "sinirda": y.get("sinirda", []), "baglam_beyani": y.get("baglam_beyani"),
                      **kiyasla(secim, koz)})
        tekrarlar.append(k)

    rapor = {
        "tur": "q26_diff", "durum": "TASLAK — yalnız kayıt, yorum yok",
        "kozmolog_tarafi": {"yol": os.path.relpath(koz_yol, KOK), "sha256": a.kozmolog_sha, "kilit": "eşleşti", "satirlar": satirlar,
                            "lemma_sayisi": len(koz), "liste": {s: sorted(l for l in koz if koz[l] == s) for s in SINIFLAR},
                            "paket_disi": koz_paket_disi},
        "beklenen_gonderilen_sha256": beklenen,
        "paket_sha256": sha_dosya(a.paket), "betik_sha256": sha_dosya(os.path.abspath(__file__)),
        "planlanan_r": R, "tekrarlar": tekrarlar,
    }
    if len(a.ajan) > 1 or R > 1:
        sayi = {}
        for s in secimler:
            for l in s:
                sayi[l] = sayi.get(l, 0) + 1

        def sinif_cogunluk(l):
            c = {}
            for s in secimler:
                if l in s:
                    c[s[l]] = c.get(s[l], 0) + 1
            en = max(c.values())
            adaylar = sorted(k for k, v in c.items() if v == en)
            return adaylar[0] if len(adaylar) == 1 else BERABERLIK

        rapor["toplu"] = {
            "planlanan_r": R, "gecerli_tekrar": len(secimler), "hatali_tekrar": len(a.ajan) - len(secimler),
            "esik": {"cogunluk": f"n > {R}/2", "kesisim": f"n == {R}"},
            "secilme_sayisi": {l: sayi[l] for l in sorted(sayi)},
            "cogunluk": kiyasla({l: sinif_cogunluk(l) for l, n in sayi.items() if n > R / 2}, koz),
            "birlesim": kiyasla({l: sinif_cogunluk(l) for l in sayi}, koz),
            "kesisim": kiyasla({l: sinif_cogunluk(l) for l, n in sayi.items() if n == R}, koz),
            "not": "birincil küme seçilmedi (açık soru); eşik planlanan R'den; hatalı tekrar seçilmemiş sayılır",
        }
    os.makedirs(os.path.dirname(os.path.abspath(a.cikti)), exist_ok=True)
    with open(a.cikti, "w", encoding="utf-8", newline="\n") as f:
        json.dump(rapor, f, ensure_ascii=False, indent=1)
        f.write("\n")
    for t in tekrarlar:
        print(t["tekrar_no"], t.get("hata") or t["sayilar"])
    if "toplu" in rapor:
        for k in ("cogunluk", "birlesim", "kesisim"):
            print(k, rapor["toplu"][k]["sayilar"])
    print("kozmolog:", len(koz), "lemma; paket dışı:", koz_paket_disi, "→", a.cikti)
    return rapor


if __name__ == "__main__":
    main()
