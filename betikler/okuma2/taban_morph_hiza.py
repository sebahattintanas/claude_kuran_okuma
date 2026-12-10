"""Okuma 2 — taban–morph kelime hizası denetimi (taslak §8 satırı "taban–morph kelime hizası (DB3 §4.10)"). SALT OKUR.

Altyapı denetimidir; metin örüntüsü ölçümü DEĞİLDİR. Sıklık, entropi, n-gram, test HESAPLANMAZ. Q-26 / Q-27'den bağımsız.
Ölçüt (taslak §8): ayet başına kelime bölümü eşitliği; sapma listesi 0 ya da kayıtlı.

TANIMLAR (DB3 §4.10 yalnız "ayet başına eşitlik" diyor; ayrıntı burada sabitlenir — metin_tarihci):
- Taban: `betikler/metin_taban.py` `tum_ayetler(kol)`; kol "ana" (birincil) ve "disli" (duyarlılık; md. 83a). Metin olduğu gibi alınır
  (md. 93c), yalnız sayım için tokenlara bölünür.
- Taban kelimesi: metnin U+0020 ile bölünmüş, boş olmayan ve en az bir HARF içeren tokenı. Harf = donmuş `aile3_taban.rasm2_token`
  sonucu boş olmayan token (md. 71d "harfsiz token" kuralının aynısı). Böylece vakıf işaretleri (U+06D6–06DC), sekte (U+06DC tek başına),
  ۞ (U+06DE), ۩ (U+06E9) ve BOM (U+FEFF, 1:1) ayrı kelime SAYILMAZ. Kelimeye bitişik işaretler (ör. 2:245 وَيَبْصُۜطُ) kelimenin parçasıdır.
- Morph kelimesi: `veri/morph.txt` satır adresi s:a:k:p'deki farklı k değerleri. Ayrıca k'nin 1..n kesintisiz olduğu denetlenir.
  Morph kelime yüzeyi = aynı k'nin segmentleri p sırasıyla birleşik.
- Sayı sapması: ayette taban kelime sayısı ≠ morph kelime sayısı; ya da ayet yalnız bir tarafta; ya da k kesintili.
- İçerik karşılaştırması (yalnız sayıları eşit ayetlerde, sıra sıra): iki taraf NFC'lenir (morph'ta NFC olmayan segment var), sonra
  (1) birebir eşit → `esit`; (2) eşit değil ama rasm-2 dizisi eşit → `dabt_farki` (hareke / imlâ işareti; sapma SAYILMAZ, ayrı sayaçta;
  normalleştirilmez, MT3 §2.3); (3) rasm-2 dizisi farklı → `rasm_farki` (sayı eşit ama içerik farklı; ayrı listede, sapma listesine
  "icerik" türüyle girer). Taban tokenındaki bitişik vakıf / sekte işaretleri rasm-2'de zaten atılır.
- Dabt farkı kod noktası sayacı: yalnız iki kaynak arasında farklı olan işaretlerin kod noktası türleri (kodlama farkını belgelemek için);
  metin istatistiği değildir.

Girdi SHA'ları, betik SHA'sı, sayılar ve sapma listesi `ciktilar/okuma2/taban_morph_hiza.json`'a yazılır. Zaman damgası yok; deterministik.
Çalıştırma: PYTHONHASHSEED=0 python3 -B betikler/okuma2/taban_morph_hiza.py   [--cikti YOL]
metin_tarihci, 2026-12-10 (Mercek Oturum 27). Etiket: Okuma 2 altyapısı; bulgu değil.
"""
import collections, hashlib, importlib.util, json, os, sys, unicodedata as u

sys.dont_write_bytecode = True
K = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + "/../..")
MORPH = f"{K}/veri/morph.txt"
VERI = f"{K}/veri/kuran_veri.json"
DUZ = f"{K}/tablolar/metin_duzeltme.json"
CIKTI = f"{K}/ciktilar/okuma2/taban_morph_hiza.json"
KOLLAR = ("ana", "disli")


def _yukle(ad, yol):
    sp = importlib.util.spec_from_file_location(ad, yol)
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m


def sha_dosya(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


MT = _yukle("metin_taban", f"{K}/betikler/metin_taban.py")
A3 = _yukle("aile3_taban", f"{K}/betikler/aile3_taban.py")
NFC = lambda s: u.normalize("NFC", s)


def taban_kelimeler(m):
    return [tk for tk in m.split(" ") if tk and A3.rasm2_token(tk)]


def morph_kelimeler():
    """{(s,a): [(k, yüzey), ...]} ve kesinti listesi."""
    seg = collections.defaultdict(lambda: collections.defaultdict(list))
    for satir in open(MORPH, encoding="utf-8"):
        satir = satir.rstrip("\n")
        if not satir:
            continue
        adr, yuz = satir.split("\t")[:2]
        s, a, k, p = map(int, adr.split(":"))
        seg[(s, a)][k].append((p, yuz))
    out, kesinti = {}, []
    for sa, kd in seg.items():
        ks = sorted(kd)
        if ks != list(range(1, len(ks) + 1)):
            kesinti.append(f"{sa[0]}:{sa[1]}")
        out[sa] = [(k, "".join(y for _, y in sorted(kd[k]))) for k in ks]
    return out, kesinti


def fark_noktalari(x, y):
    """Rasm-2 dışı kod noktalarının çok-küme farkı: (x'te fazla, y'de fazla)."""
    cx = collections.Counter(c for c in x if A3.T.get(c, {}).get("hedef") is None)
    cy = collections.Counter(c for c in y if A3.T.get(c, {}).get("hedef") is None)
    return cx - cy, cy - cx


def adr_sira(k):
    return tuple(map(int, k.split(":")))


def kol_denetim(kol, MW, kesinti):
    TB = {(s, a): m for s, a, m in MT.tum_ayetler(kol)}
    sapma, dabt_ornek = [], []
    say = collections.Counter()
    tf, mf = collections.Counter(), collections.Counter()
    for sa in sorted(set(TB) | set(MW)):
        adr = f"{sa[0]}:{sa[1]}"
        if sa not in MW or sa not in TB:
            sapma.append({"adres": adr, "tur": "ayet_tek_tarafta", "taban": len(taban_kelimeler(TB[sa])) if sa in TB else None,
                          "morph": len(MW[sa]) if sa in MW else None, "aciklama": "ayet yalnız " + ("tabanda" if sa in TB else "morph'ta")})
            continue
        tk = taban_kelimeler(TB[sa]); mk = MW[sa]
        say["ayet"] += 1
        if len(tk) != len(mk):
            # ilk ayrışan konum (rasm-2 ile) — açıklama için
            i = 0
            while i < min(len(tk), len(mk)) and A3.rasm2_token(NFC(tk[i])) == A3.rasm2_token(NFC(mk[i][1])):
                i += 1
            sapma.append({"adres": adr, "tur": "sayi", "taban": len(tk), "morph": len(mk), "ilk_ayrisan_kelime": i + 1,
                          "taban_kesit": " ".join(tk[i:i + 2]), "morph_kesit": " · ".join(y for _, y in mk[i:i + 1]),
                          "aciklama": ""})
            continue
        say["ayet_sayi_esit"] += 1
        for j, (x, (k, y)) in enumerate(zip(tk, mk), 1):
            say["kelime"] += 1
            xn, yn = NFC(x), NFC(y)
            if xn == yn:
                say["kelime_esit"] += 1
            elif A3.rasm2_token(xn) == A3.rasm2_token(yn):
                say["kelime_dabt_farki"] += 1
                a_, b_ = fark_noktalari(xn, yn); tf.update(a_); mf.update(b_)
                if len(dabt_ornek) < 10:
                    dabt_ornek.append({"adres": f"{adr}:{j}", "taban": xn, "morph": yn})
            else:
                say["kelime_rasm_farki"] += 1
                sapma.append({"adres": f"{adr}:{j}", "tur": "icerik", "taban": xn, "morph": yn,
                              "taban_rasm2": A3.rasm2_token(xn), "morph_rasm2": A3.rasm2_token(yn), "aciklama": ""})
    say["ayet_kesintili_k"] = sum(1 for a in kesinti)
    for a in kesinti:
        sapma.append({"adres": a, "tur": "k_kesintili", "aciklama": "morph kelime numaraları 1..n kesintisiz değil"})
    sapma.sort(key=lambda r: (adr_sira(r["adres"]), r["tur"]))
    ad = lambda c: {f"U+{ord(ch):04X}": n for ch, n in sorted(c.items())}
    return {"sayilar": dict(sorted(say.items())), "sapma_sayisi": len(sapma),
            "sapma_tur": dict(sorted(collections.Counter(r["tur"] for r in sapma).items())), "sapmalar": sapma,
            "dabt_farki_kod_noktasi": {"tabanda_fazla": ad(tf), "morphta_fazla": ad(mf)}, "dabt_ornek_ilk10": dabt_ornek,
            "taban_birlesik_sha": MT.birlesik_sha(kol)}


# Bilinen sapmaların sınıflaması (metin_tarihci; kaynaklı açıklama). Burada OLMAYAN her sapma "siniflanmadi" kalır.
SINIF = {
    "37:130": ("tanim", "إِلْ يَاسِينَ: mushaf rasmı iki token yazar (Hafs tek ad إِلْيَاسِينَ okur; Nâfi', İbn Âmir, Ya'kûb آلِ يَاسِينَ); "
               "morph 37:130:3 tek kelime (içinde boşluk). Önceden kayıtlı: notlar/AILE3_ASAMA0_rapor.md, aile3_taban.py sozcuk_birimi_notu."),
    "12:39": ("taban", "yalnız ana kol: md. 83a / 86 düzeltmesi (tablolar/metin_duzeltme.json K2) ana kola dişsiz يَٰصَٰحِبَىِ yazar; morph eski "
              "ar_saf'ın dişli يَٰصَىٰحِبَىِ biçimini taşır (= disli kolu). Sayı eşit; rasm-2'de bir diş (ي). Bilinen, karara bağlı fark."),
    "12:41": ("taban", "12:39 ile aynı (md. 83a / 86, K2)."),
}
DABT_NOTU = ("Dabt farkı kod noktaları yalnız tabanda fazla: U+06ED (küçük alt mim) ve U+06E2 (küçük üst mim) iklâb / tenvin tecvid işaretleri "
             "morph'ta yok; U+FEFF 1:1'in ilk tokenındaki BOM (kodlama artığı, md. 71d). Normalleştirilmez; manifestte 'bilinen dabt farkı' (MT3 §2.3).")


def main():
    cikti = sys.argv[sys.argv.index("--cikti") + 1] if "--cikti" in sys.argv else CIKTI
    MW, kesinti = morph_kelimeler()
    kollar = {}
    for kol in KOLLAR:
        r = kol_denetim(kol, MW, kesinti)
        for s in r["sapmalar"]:
            ayet = ":".join(s["adres"].split(":")[:2])
            sn = SINIF.get(ayet)
            s["sinif"] = sn[0] if sn else "siniflanmadi"
            if sn and not s["aciklama"]:
                s["aciklama"] = sn[1]
        kollar[kol] = r
    sonuc = {
        "ad": "taban–morph kelime hizası (Okuma 2 taslak §8; DB3 §4.10)",
        "etiket": "altyapı denetimi; bulgu değil; metin istatistiği yok",
        "betik": "betikler/okuma2/taban_morph_hiza.py",
        "komut": "PYTHONHASHSEED=0 python3 -B betikler/okuma2/taban_morph_hiza.py",
        "sha256": {"betik": sha_dosya(os.path.abspath(__file__)), "veri/morph.txt": sha_dosya(MORPH),
                   "veri/kuran_veri.json": sha_dosya(VERI), "tablolar/metin_duzeltme.json": sha_dosya(DUZ),
                   "betikler/metin_taban.py": sha_dosya(f"{K}/betikler/metin_taban.py"),
                   "betikler/aile3_taban.py": sha_dosya(f"{K}/betikler/aile3_taban.py")},
        "morph_ayet_sayisi": len(MW),
        "dabt_notu": DABT_NOTU,
        "olcut": "ayet başına kelime sayısı eşit; sapma listesi 0 ya da kayıtlı (sınıflı)",
        "kollar": kollar,
        "karar": {kol: ("GEÇER" if all(s["sinif"] != "siniflanmadi" for s in kollar[kol]["sapmalar"]) else "KALIR (sınıflanmamış sapma var)")
                  for kol in KOLLAR},
    }
    os.makedirs(os.path.dirname(cikti), exist_ok=True)
    with open(cikti, "w", encoding="utf-8") as f:
        json.dump(sonuc, f, ensure_ascii=False, indent=1, sort_keys=False)
        f.write("\n")
    for kol in KOLLAR:
        r = kollar[kol]
        print(f"[{kol}] ayet {r['sayilar'].get('ayet')} · sapma {r['sapma_sayisi']} {r['sapma_tur']} · "
              f"kelime eşit {r['sayilar'].get('kelime_esit')} dabt {r['sayilar'].get('kelime_dabt_farki')} rasm {r['sayilar'].get('kelime_rasm_farki')} · {sonuc['karar'][kol]}")
    print("çıktı:", os.path.relpath(cikti, K), hashlib.sha256(open(cikti, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
