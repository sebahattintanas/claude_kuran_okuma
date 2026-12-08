"""md. 89b / 90 türetilmiş alan katmanı: md. 83 ana kol metni (dişli kol duyarlılık) üzerinde yeni `harf` tanımı ve öteki türetilmiş alanlar.

KARARLAR: md. 83, 83a, 86 (metin), md. 89b (K-U1 "(a) Yeni türetilmiş katman"), md. 89c + md. 90 (`harf` = yazılı / rasm harf; Kart A, B, C üçü de (a)).
GİRDİ: metin YALNIZ `betikler/metin_taban.py`'den (`tum_ayetler("ana")`, `tum_ayetler("disli")`); kural modülleri `betikler/uretim/*_uret.py`;
  donmuş `betikler/aile3_taban.rasm2_tokenlar` (yalnız okunur, eşitlik denetimi için). `veri/` yazılmaz.
ÇIKTI: `turetilmis_md83.json`. Varsayılan hedef: `URETIM_CIKTI` (ya da ortak.cikti_dizini()); `--tablolara-yaz` verilirse YALNIZ `tablolar/turetilmis_md83.json`.
  Yapı: `_meta`; `kollar.ana.ayetler["s:a"]` (her ayet, tüm alanlar), `kollar.ana.sureler["s"]`, `kollar.ana.toplam`;
  `kollar.disli`: yalnız ana koldan FARKLI olan ayet / sûre kayıtları + toplam (duyarlılık kolu).

ALANLAR (ayet):
  harf          YENİ (md. 90): yazılı harf sayısı = metindeki U+0622–063A ∪ U+0641–064A ∪ U+0671 kod noktalarının sayısı (açık liste; Unicode kategorisine
                dayanmaz). ء (U+0621), U+0640, U+0653, U+0654, U+0670, U+06D6–06ED, U+064B–0652, U+FEFF sayılmaz. ۟ / ۠ işaretli harf 1 (Kart A a),
                küçük harfler / hançerî elif / tenvin 0 (Kart B a), kürsülü hemze 1, ء ـٔ ٰٔ 0 (Kart C a).
                DENETİM (her koşuda, iki kolda, ayet ayet): harf == len("".join(aile3_taban.rasm2_tokenlar(metin))); tutmazsa betik hata verir.
  harf_ham      ESKİ tanım (harf_uret.harf; U+0621–064A, U+0671, U+06D6–06ED) md. 83 metnine uygulanmış. Okuma 1 / kardeş proje karşılaştırması için.
  bits          harf dizisi (yeni tanımın kod noktaları, metin sırasıyla) üzerinde eski kodlama: {أ ؤ إ ئ ا و ى ي ٱ} → "0", öteki → "1".
  p0110, sesli, fHz   eski formüller (ses_uret) yeni bits üzerinde: örtüşmeli "0110" sayısı; oran = sıfır / uzunluk; sesli = round(100·oran);
                fHz = round(600·4.33^oran).
  ebced, mod19  eski değer tablosu (ebced_uret) md. 83 metnine; mod19 = ebced % 19. Eski tablo yeni tanımın dışında kalan her kod noktasına zaten 0 veriyor
                (ء, tatvîl, işaretler); yeni tanımın içindekilere değer veriyor (ٱ 1, ؤ 6, ئ 10, ة 400, ى 10: yazılı harfin / kürsünün değeri).
                Bu yüzden ebced eski kuralla yeni tanım altında aynıdır (betik bunu ayet ayet denetler: EVET / HAYIR).
  ritim_kod, mora, med_yuku_waqf, fasila_tipi, mukattaa   tanımı değişmeyen alanlar; eski kurallar (ritim_uret, fasila_uret, mukattaa_uret) md. 83 metnine.
  metin_sha256  ayet metninin (md. 83 kol metni = eski `ar_saf`'ın karşılığı) UTF-8 SHA256'sı. Metin kopyalanmaz, kaynağı metin_taban'dır.
ALANLAR (sûre): harf_top = Σ harf; satir_tam, satir_artik = divmod(harf_top, N), N = veri meta.N (43, formül aynen); fHz_ort = round(600·4.33^(Σ sıfır / Σ uzunluk));
  harf_ham_top = Σ harf_ham. TOPLAM: toplam_harf, toplam_harf_ham, toplam_ayet.
TEK ANLAMLILIK GEREKÇESİ: yeni harf kümesi eski kümenin alt kümesi (U+0622 metinde yok); çıkan kod noktaları (ء, ـ, işaretler) için bits / ebced'de yeni bir değer
  seçmek gerekmiyor, çünkü artık harf dizisinde değiller. Kalan her harfin bits ve ebced değeri eski tablodan tek anlamlı geliyor. Kart A (a) taslağı (HARF_TANIMI_taslak §2)
  ۟'lu elifleri bits'te 0 taşıyacağını zaten yazıyor. Hiçbir alan ertelenmedi. satir_* için N = 43 sabiti aynen kullanıldı (anlamı rapor §10'da açık soru).
KÖRLÜK: konsola yalnız eşitlik sayısı, EVET / HAYIR, değişen adres SAYISI ve SHA basılır. Alan değerleri yalnız çıktı dosyasına yazılır.
Çalıştırma: URETIM_CIKTI=<depo dışı> PYTHONHASHSEED=0 python3 -B betikler/uretim/turetilmis_md83.py   [--tablolara-yaz]
korpus_dilbilimci, 2026-12-08. Etiket: tanım uygulaması (ön-kayıt değil); bulgu değil.
"""
import hashlib, importlib.util, json, os, sys
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import ortak as O
import harf_uret, ses_uret, ebced_uret, ritim_uret, fasila_uret, mukattaa_uret

TARIH = "2026-12-08"
HARF_YAZILI = frozenset(chr(c) for c in list(range(0x0622, 0x063B)) + list(range(0x0641, 0x064B)) + [0x0671])
KOLLAR = ("ana", "disli")
GIRDILER = ["veri/kuran_veri.json", "tablolar/metin_duzeltme.json", "betikler/metin_taban.py", "betikler/aile3_taban.py"]
MODULLER = ["ortak.py", "harf_uret.py", "ses_uret.py", "ebced_uret.py", "ritim_uret.py", "fasila_uret.py", "mukattaa_uret.py"]
AYET_ALANLARI = ("harf", "harf_ham", "bits", "p0110", "sesli", "fHz", "ebced", "mod19",
                 "ritim_kod", "mora", "med_yuku_waqf", "fasila_tipi", "mukattaa", "metin_sha256")


def _aile3():
    sp = importlib.util.spec_from_file_location("aile3_taban", f"{O.K}/betikler/aile3_taban.py")
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m


def harf(m):
    return sum(1 for c in m if c in HARF_YAZILI)


def bits(m):
    return "".join("0" if c in ses_uret.SESLI_HARF else "1" for c in m if c in HARF_YAZILI)


def ayet(m):
    b = bits(m)
    e = ebced_uret.ebced(m)
    r = ritim_uret.degerler(m)
    return {"harf": harf(m), "harf_ham": harf_uret.harf(m), "bits": b, "p0110": ses_uret.p0110(b), "sesli": ses_uret.sesli(b),
            "fHz": ses_uret.fhz(b), "ebced": e, "mod19": e % 19, "ritim_kod": r["ritim_kod"], "mora": r["mora"],
            "med_yuku_waqf": r["med_yuku_waqf"], "fasila_tipi": fasila_uret.fasila_tipi(m), "mukattaa": mukattaa_uret.mukattaa(m),
            "metin_sha256": O.sha_b(m.encode("utf-8"))}


def kol_uret(kol, a3):
    mt = O.metin_taban()
    T = mt.tum_ayetler(kol)
    N = O.veri()["meta"]["N"]
    ay, rasm_fark, ebced_fark = {}, [], []
    for s, n, m in T:
        k = O.adres(s, n)
        d = ayet(m)
        if d["harf"] != len("".join(a3.rasm2_tokenlar(m))):
            rasm_fark.append(k)
        if d["ebced"] != sum(ebced_uret.EBCED.get(ord(c), 0) for c in m if c in HARF_YAZILI):
            ebced_fark.append(k)
        ay[k] = d
    if rasm_fark:
        raise RuntimeError(f"kol {kol}: harf ≠ rasm-2 uzunluğu: {' '.join(rasm_fark)}")
    su = {}
    for s in O.veri()["sureler"]:
        ks = [O.adres(s["no"], a["no"]) for a in s["ayetler"]]
        ht = sum(ay[k]["harf"] for k in ks)
        sif = sum(ay[k]["bits"].count("0") for k in ks)
        uz = sum(len(ay[k]["bits"]) for k in ks)
        su[str(s["no"])] = {"harf_top": ht, "satir_tam": ht // N, "satir_artik": ht % N,
                            "fHz_ort": round(600 * 4.33 ** (sif / uz)), "harf_ham_top": sum(ay[k]["harf_ham"] for k in ks)}
    top = {"toplam_harf": sum(x["harf_top"] for x in su.values()),
           "toplam_harf_ham": sum(x["harf_ham_top"] for x in su.values()), "toplam_ayet": len(ay)}
    return {"ayetler": ay, "sureler": su, "toplam": top, "rasm2_esit": len(ay) - len(rasm_fark), "ebced_yazili_esit": len(ay) - len(ebced_fark),
            "birlesik_sha": mt.birlesik_sha(kol)}


def uret():
    a3 = _aile3()
    K = {kol: kol_uret(kol, a3) for kol in KOLLAR}
    ana, dis = K["ana"], K["disli"]
    dis_ay = {k: v for k, v in dis["ayetler"].items() if O.jkod(v) != O.jkod(ana["ayetler"][k])}
    dis_su = {k: v for k, v in dis["sureler"].items() if O.jkod(v) != O.jkod(ana["sureler"][k])}
    meta = {
        "ad": "Türetilmiş alan katmanı, md. 83 metni (md. 89b) + yazılı harf tanımı (md. 90)",
        "tarih": TARIH, "hazirlayan": "korpus_dilbilimci",
        "kararlar": ["md. 83", "md. 83a", "md. 86", "md. 89b", "md. 89c", "md. 90", "md. 92c"],
        "betik": {"dosya": "betikler/uretim/turetilmis_md83.py", "sha256": O.sha_dosya(os.path.abspath(__file__))},
        "moduller": {f"betikler/uretim/{f}": O.sha_dosya(os.path.join(D, f)) for f in MODULLER},
        "girdiler": {g: O.sha_dosya(os.path.join(O.K, g)) for g in GIRDILER},
        "kollar": {"ana": "md. 83 kural 1 + md. 86 (12:39 / 12:41 tatvîlsiz يَٰصَٰحِبَىِ); metin_taban.tum_ayetler('ana'); birleşik SHA " + ana["birlesik_sha"],
                   "disli": "md. 83 kural 1 + eski dişli 12:39 / 12:41; duyarlılık kolu; yalnız ana koldan farklı kayıtlar; birleşik SHA " + dis["birlesik_sha"]},
        "harf_tanimi": "U+0622–063A ∪ U+0641–064A ∪ U+0671 kod noktası sayısı (md. 90); her koşuda iki kolda aile3_taban.rasm2_tokenlar uzunluğuyla ayet ayet eşit",
        "denetimler": {"harf_rasm2_esit_ana": ana["rasm2_esit"], "harf_rasm2_esit_disli": dis["rasm2_esit"],
                       "ebced_yalniz_yazili_harf_esit_ana": ana["ebced_yazili_esit"], "ebced_yalniz_yazili_harf_esit_disli": dis["ebced_yazili_esit"]},
        "alanlar_ayet": list(AYET_ALANLARI), "alanlar_sure": ["harf_top", "satir_tam", "satir_artik", "fHz_ort", "harf_ham_top"],
        "ertelenen": [],
        "eski_alanlar": "veri/kuran_veri.json'daki eski alanlar ham kol olarak kalır (değişmez); bu dosya onların yerine geçen katmandır.",
        "not": "satir_* için N = veri meta.N (43) aynen; metin kopyalanmaz (metin_sha256).",
        "karar_md92c": "standart_arapca işaretli 13 ayette (" + " ".join(sorted(O.std_adresler(), key=lambda x: tuple(map(int, x.split(":"))))) +
                       ") değerler kuralla üretilir; veri/'deki std değerler ham kol, deger_kaynagi tarihî not (md. 92c).",
        "bayrak_satir": "satir_*: N = 43'ün kaynağı depoda bilinmiyor; satir_* ölçü olarak kullanılmaz, kullanılacaksa kaynak araştırması + kullanıcı kararı.",
        "not_sesli_fHz": "sesli / fHz adları fonetik ölçü değil, yazıdaki illet harfi (ا و ى ي, kürsülü hemze, ٱ) payıdır; Evre 1 şemasında alan tanımı yazılmalı."
    }
    return {"_meta": meta,
            "kollar": {"ana": {"ayetler": ana["ayetler"], "sureler": ana["sureler"], "toplam": ana["toplam"]},
                       "disli": {"ayetler_fark": dis_ay, "sureler_fark": dis_su, "toplam": dis["toplam"]}}}


def yaz(nesne, yol):
    """Deterministik, satır başına bir ayet / sûre kaydı."""
    j = lambda x: json.dumps(x, ensure_ascii=False, sort_keys=True)
    L = ["{", ' "_meta": ' + json.dumps(nesne["_meta"], ensure_ascii=False, indent=1).replace("\n", "\n ") + ",", ' "kollar": {']
    kollar = list(nesne["kollar"].items())
    for ki, (kol, v) in enumerate(kollar):
        L.append(f'  {j(kol)}: {{')
        bloklar = list(v.items())
        for bi, (ad, blok) in enumerate(bloklar):
            son_b = bi == len(bloklar) - 1
            if ad == "toplam":
                L.append(f'   {j(ad)}: {j(blok)}' + ("" if son_b else ","))
                continue
            L.append(f'   {j(ad)}: {{')
            ks = list(blok)
            for i, k in enumerate(ks):
                L.append(f'    {j(k)}: {j(blok[k])}' + ("," if i < len(ks) - 1 else ""))
            L.append('   }' + ("" if son_b else ","))
        L.append('  }' + ("," if ki < len(kollar) - 1 else ""))
    L += [" }", "}"]
    with open(yol, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")
    json.load(open(yol, encoding="utf-8"))   # geçerli JSON mu
    return yol


def eski_yeni_farki(nesne):
    """veri/kuran_veri.json'daki eski alanla bu katmandaki (ana kol) alan: değişen ADRES SAYISI (değer basılmaz)."""
    ay = nesne["kollar"]["ana"]["ayetler"]
    out = {}
    for alan in ("harf", "bits", "p0110", "sesli", "fHz", "ebced", "mod19", "ritim_kod", "mora", "med_yuku_waqf", "fasila_tipi", "mukattaa"):
        out[alan] = sum(1 for s, n, a in O.ayetler() if O.jkod(ay[O.adres(s, n)][alan]) != O.jkod(a[alan]))
    out["harf_ham (eski alan harf ile)"] = sum(1 for s, n, a in O.ayetler() if ay[O.adres(s, n)]["harf_ham"] != a["harf"])
    su = nesne["kollar"]["ana"]["sureler"]
    for alan in ("harf_top", "satir_tam", "satir_artik", "fHz_ort"):
        out["sûre " + alan] = sum(1 for s in O.veri()["sureler"] if su[str(s["no"])][alan] != s[alan])
    return out


if __name__ == "__main__":
    r = uret()
    if "--tablolara-yaz" in sys.argv:
        yol = yaz(r, os.path.join(O.K, "tablolar", "turetilmis_md83.json"))
        print("yazıldı: tablolar/turetilmis_md83.json")
    else:
        yol = yaz(r, os.path.join(O.cikti_dizini(), "turetilmis_md83.json"))
        print("yazıldı: <çıktı dizini>/turetilmis_md83.json")
    m = r["_meta"]
    print("harf == rasm-2 uzunluğu: ana", m["denetimler"]["harf_rasm2_esit_ana"], "/ 6236, dişli", m["denetimler"]["harf_rasm2_esit_disli"], "/ 6236")
    print("ebced == yalnız yazılı harflerin ebcedi: ana", m["denetimler"]["ebced_yalniz_yazili_harf_esit_ana"],
          "/ 6236, dişli", m["denetimler"]["ebced_yalniz_yazili_harf_esit_disli"], "/ 6236")
    print("dişli kolda ana koldan farklı ayet:", " ".join(r["kollar"]["disli"]["ayetler_fark"]) or "-",
          "| sûre:", " ".join(r["kollar"]["disli"]["sureler_fark"]) or "-")
    print("eski alan (veri) ↔ yeni katman (ana): değişen adres sayısı")
    for k, v in eski_yeni_farki(r).items():
        print(f"  {k:<32} {v}")
    print("ertelenen alan:", ", ".join(m["ertelenen"]) or "yok")
    print("betik SHA256", m["betik"]["sha256"])
    print("çıktı SHA256", O.sha_dosya(yol))
