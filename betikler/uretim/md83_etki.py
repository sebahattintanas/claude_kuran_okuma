"""md. 83 düzeltmesinin (ana ve dişli kol) türetilmiş alanlara etkisi: hangi alan hangi ayette değişir — EVET / HAYIR + adres.

METİN: düzeltilmiş metin YALNIZ `betikler/metin_taban.py`'den okunur (`tum_ayetler("ana")`, `tum_ayetler("disli")`); kanonik kayıt
  `tablolar/metin_duzeltme.json`. Bu betik hiçbir ayet metnini, tokenı ya da diş biçimini elle yazmaz (denetim rapor_evre0 K-B1).
  Kollar: ana = md. 83 kural 1 (ilk ayetler: ar eksi besmele, işaretler geri) + md. 83a (12:39 / 12:41 dişsiz, Tanzil 1.1 biçimi يَـٰصَـٰحِبَىِ:
  U+064A U+064E U+0640 U+0670 U+0635 U+064E U+0640 U+0670 …); dişli = kural 1 + eski dişli 12:39 / 12:41 (= eski ar_saf).
KARŞILAŞTIRMA (alan başına, kol başına):
  - "kurala göre değişim": kural(md. 83 metni) ≠ kural(eski girdi). Eski girdi, alanın üretildiği ham alandır: harf / bits / p0110 / sesli / fHz /
    ebced / mod19 için `ar` (besmeleli), ar_saf / ritim_kod / mora / med_yuku_waqf / fasila_tipi / mukattaa için `ar_saf`. Bu, standart_arapca
    gürültüsünden bağımsız saf md. 83 etkisidir.
  - "kayıtlıdan fark": kural(md. 83 metni) ≠ veri/kuran_veri.json'daki kayıtlı değer (std_arapca ayrışmaları da buraya girer).
  - "besmele dışı değişim" (yalnız `ar` alanları): kural(md. 83 metni) ≠ kural(eski ar_saf). Besmelenin düşmesini ayırır; geri gelen harf /
    işaret ve diş etkisini tek başına gösterir.
  - Adresler sınıflanır: K1 (sûre 2–114 ilk ayetleri, 9 hariç; 112 ayet), K2 (12:39, 12:41), öteki (beklenen: boş).
  - Sûre alanları (harf_top, satir_tam, satir_artik, fHz_ort, elm) md. 83 metniyle yeniden hesaplanır; değişen sûre numaraları verilir.
  - Kollar arası: ana ≠ dişli olan alan / adres.
KÖRLÜK: yalnız EVET / HAYIR, sayı (adres sayısı) ve adres. Değerin kendisi, fark büyüklüğü ya da dağılım basılmaz / yazılmaz.
Çıktı: `md83_etki.json`. Çalıştırma: PYTHONHASHSEED=0 python3 -B betikler/uretim/md83_etki.py
korpus_dilbilimci, 2026-12-08. Etiket: ölçüm altyapısı; bulgu değil.
"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak as O
import harf_uret, ses_uret, ebced_uret, ritim_uret, fasila_uret, mukattaa_uret, sure_uret

KOLLAR = ("ana", "disli")
K2 = ("12:39", "12:41")


def _ar_alanlari(m):
    s = ses_uret.degerler(m)
    e = ebced_uret.ebced(m)
    return {"harf": harf_uret.harf(m), "bits": s["bits"], "p0110": s["p0110"], "sesli": s["sesli"], "fHz": s["fHz"],
            "ebced": e, "mod19": e % 19}


def _ar_saf_alanlari(m):
    r = ritim_uret.degerler(m)
    return {"ar_saf": m, "ritim_kod": r["ritim_kod"], "mora": r["mora"], "med_yuku_waqf": r["med_yuku_waqf"],
            "fasila_tipi": fasila_uret.fasila_tipi(m), "mukattaa": mukattaa_uret.mukattaa(m)}


AR_ALANLARI = ("harf", "bits", "p0110", "sesli", "fHz", "ebced", "mod19")
AR_SAF_ALANLARI = ("ar_saf", "ritim_kod", "mora", "med_yuku_waqf", "fasila_tipi", "mukattaa")
ALANLAR = AR_SAF_ALANLARI + AR_ALANLARI


def _hepsi(m_ar, m_ar_saf):
    d = _ar_alanlari(m_ar); d.update(_ar_saf_alanlari(m_ar_saf)); return d


def _sinifla(adresler, k1):
    return {"sayi": len(adresler),
            "K1": [a for a in adresler if a in k1],
            "K2": [a for a in adresler if a in K2],
            "oteki": [a for a in adresler if a not in k1 and a not in K2]}


def uret():
    mt = O.metin_taban()
    AY = O.ayetler()
    k1 = {O.adres(s, 1) for s in range(2, 115) if s != 9}
    eski = {O.adres(s, n): _hepsi(a["ar"], a["ar_saf"]) for s, n, a in AY}
    eski_saf = {O.adres(s, n): _ar_alanlari(a["ar_saf"]) for s, n, a in AY}
    kayitli = {O.adres(s, n): a for s, n, a in AY}
    yeni = {}
    sonuc = {"metin_kaynagi": "betikler/metin_taban.py tum_ayetler(kol)", "kollar": {}}
    for kol in KOLLAR:
        T = mt.tum_ayetler(kol)
        if [(s, n) for s, n, _ in T] != [(s, n) for s, n, _ in AY]:
            raise RuntimeError("metin_taban adres dizisi veriyle uyuşmuyor")
        Y = {O.adres(s, n): _hepsi(m, m) for s, n, m in T}
        yeni[kol] = Y
        alan_sonuc = {}
        for alan in ALANLAR:
            deg = [k for k in Y if O.jkod(Y[k][alan]) != O.jkod(eski[k][alan])]
            kay = [k for k in Y if O.jkod(Y[k][alan]) != O.jkod(kayitli[k][alan])]
            alan_sonuc[alan] = {"girdi_eski": "ar" if alan in AR_ALANLARI else "ar_saf",
                                "kurala_gore_degisir": _sinifla(deg, k1),
                                "kayitlidan_fark": _sinifla(kay, k1)}
            if alan in AR_ALANLARI:
                ds = [k for k in Y if O.jkod(Y[k][alan]) != O.jkod(eski_saf[k][alan])]
                alan_sonuc[alan]["besmele_disi_degisim"] = _sinifla(ds, k1)
        # sûre alanları
        V = O.veri(); N = V["meta"]["N"]
        metin_ad = {O.adres(s, n): m for s, n, m in T}
        sure_deg = {}
        for alan in ("harf_top", "satir_tam", "satir_artik", "fHz_ort", "elm"):
            sure_deg[alan] = []
        for s in V["sureler"]:
            d = sure_uret.sure_degerleri(s, N, metin_al=lambda a, s=s: metin_ad[O.adres(s["no"], a["no"])])
            sk = {"ayetler": [{"ar_saf": metin_ad[O.adres(s["no"], a["no"])]} for a in s["ayetler"]]}
            d["elm"] = mukattaa_uret.elm(sk)
            for alan in sure_deg:
                if O.jkod(d[alan]) != O.jkod(s[alan]):
                    sure_deg[alan].append(s["no"])
        sonuc["kollar"][kol] = {"birlesik_sha": mt.birlesik_sha(kol), "ayet_alanlari": alan_sonuc,
                                "sure_alanlari_degisen_sure": sure_deg}
    sonuc["ana_disli_farki"] = {alan: [k for k in yeni["ana"] if O.jkod(yeni["ana"][k][alan]) != O.jkod(yeni["disli"][k][alan])]
                                for alan in ALANLAR}
    return sonuc


def _adr(x, k1n):
    if len(x["K1"]) == k1n:
        k1 = f"K1 tümü ({k1n})"
    else:
        k1 = f"K1 {len(x['K1'])}"
    k2 = ("K2 " + ",".join(x["K2"])) if x["K2"] else "K2 -"
    ot = ("öteki " + ",".join(x["oteki"])) if x["oteki"] else "öteki -"
    return f"{'EVET' if x['sayi'] else 'HAYIR'} {x['sayi']:>3} [{k1}; {k2}; {ot}]"


if __name__ == "__main__":
    r = uret()
    O.yaz_json("md83_etki.json", r)
    for kol in KOLLAR:
        K = r["kollar"][kol]
        print(f"== kol {kol}  birleşik metin SHA {K['birlesik_sha'][:8]}…")
        for alan in ALANLAR:
            a = K["ayet_alanlari"][alan]
            print(f"  {alan:<14} girdi {a['girdi_eski']:<6} değişir: {_adr(a['kurala_gore_degisir'], 112)}")
            if "besmele_disi_degisim" in a:
                print(f"  {'':<14} besmele dışı (eski ar_saf'a göre): {_adr(a['besmele_disi_degisim'], 112)}")
        for alan, ss in K["sure_alanlari_degisen_sure"].items():
            print(f"  sûre {alan:<11} kayıtlıdan farklı sûre: {len(ss)}" + (" (değişmeyen: " + ",".join(str(x) for x in range(1, 115) if x not in ss) + ")" if 0 < len(ss) < 114 and len(ss) > 57 else (" " + ",".join(map(str, ss)) if ss else "")))
    print("== ana ≠ dişli")
    for alan, x in r["ana_disli_farki"].items():
        print(f"  {alan:<14} {'EVET' if x else 'HAYIR'} {','.join(x)}")
