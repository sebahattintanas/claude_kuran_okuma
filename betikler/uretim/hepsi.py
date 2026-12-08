"""Okuma 2 Evre 0-B: bütün üretici betikleri sırayla koşar, karşılaştırma ve değer dosyalarını yazar, md. 83 etkisini ölçer.

Çalıştırma (depo kökünden):  URETIM_CIKTI=<depo dışı dizin> PYTHONHASHSEED=0 python3 -B betikler/uretim/hepsi.py
  URETIM_CIKTI yoksa: tempfile.gettempdir()/kuran_uretim_cikti. Depo içi dizin reddedilir. `veri/` ve `tablolar/` yazılmaz.
Çıktılar (hepsi deterministik; zaman damgası yok): ar_saf.json, harf.json, deger_harf.json, ses.json, deger_ses.json, ebced.json,
  deger_ebced.json, ritim.json, deger_ritim.json, fasila.json, deger_fasila.json, mukattaa.json, deger_mukattaa.json, sure.json,
  deger_sure.json, md83_etki.json, ozet.json.
Konsol: yalnız eşitlik sayısı, fark adresi, EVET / HAYIR ve dosya SHA'ları (körlük, md. 85). Son satırlar çıktı dosyalarının SHA256'sıdır.
"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak as O
import ar_saf_uret, harf_uret, ses_uret, ebced_uret, ritim_uret, fasila_uret, mukattaa_uret, sure_uret, md83_etki

EL_KODU = {
    "tema": "üretilemez, el kodu (denenmedi)",
    "cumle_tip": "üretilemez, el kodu (denenmedi)",
    "ozne": "üretilemez, el kodu (denenmedi)",
    "bsm_katman": "üretilemez, el kodu (denenmedi)",
    "deger_kaynagi": "işaret alanı (el); 13 ayette standart_arapca",
    "ad / ad_tr / ad_latin (sûre)": "dış kaynak künyesi; üretilmez",
    "meta.N / formul / kaynak / tarih / not / uthmani_notu": "sabit / künye; üretilmez",
}


def main():
    d = O.cikti_dizini()
    print("çıktı dizini: URETIM_CIKTI" if os.environ.get("URETIM_CIKTI") else "çıktı dizini: varsayılan geçici dizin")
    print("veri/kuran_veri.json SHA256", O.sha_dosya(O.VERI))
    ozet = {}
    r = ar_saf_uret.uret(); O.yaz_json("ar_saf.json", r); ozet.update(r)
    r, v = harf_uret.uret(); O.yaz_json("harf.json", r); O.yaz_json("deger_harf.json", v); ozet.update(r)
    tablo = harf_uret.tablo_denetimi()
    r, v = ses_uret.uret(); O.yaz_json("ses.json", r); O.yaz_json("deger_ses.json", v); ozet.update(r)
    r, v = ebced_uret.uret(); O.yaz_json("ebced.json", r); O.yaz_json("deger_ebced.json", v); ozet.update(r)
    r, v = ritim_uret.uret(); O.yaz_json("ritim.json", r); O.yaz_json("deger_ritim.json", v); ozet.update(r)
    r, v = fasila_uret.uret(); O.yaz_json("fasila.json", r); O.yaz_json("deger_fasila.json", v); ozet.update(r)
    r, v = mukattaa_uret.uret(); O.yaz_json("mukattaa.json", r); O.yaz_json("deger_mukattaa.json", v); ozet.update(r)
    r, v = sure_uret.uret(); O.yaz_json("sure.json", r); O.yaz_json("deger_sure.json", v)
    ozet.update({"sure." + k: x for k, x in r.items()})
    print("harf kümesi ∩ metin == tablolar/harf_sayilan_kodnoktalari.json:", "EVET" if tablo else "HAYIR")
    print("== alan karşılaştırması (eşit / toplam, fark adresleri)")
    for k in ozet.values():
        print(O.kisa(k))
    print("== el kodu / üretilmeyen alanlar")
    for k, x in EL_KODU.items():
        print(f"  {k}: {x}")
    m = md83_etki.uret(); O.yaz_json("md83_etki.json", m)
    print("== md. 83 etkisi (kural(md. 83 metni) ≠ kural(eski girdi)); metin: betikler/metin_taban.py")
    for kol in md83_etki.KOLLAR:
        K = m["kollar"][kol]
        print(f"  kol {kol} (birleşik metin SHA {K['birlesik_sha'][:8]}…)")
        for alan in md83_etki.ALANLAR:
            a = K["ayet_alanlari"][alan]
            s = f"    {alan:<14} {md83_etki._adr(a['kurala_gore_degisir'], 112)}"
            if "besmele_disi_degisim" in a:
                s += f" | besmele dışı: {md83_etki._adr(a['besmele_disi_degisim'], 112)}"
            print(s)
        print("    sûre alanları, kayıtlıdan farklı sûre sayısı: " +
              ", ".join(f"{k} {len(x)}" for k, x in K["sure_alanlari_degisen_sure"].items()))
    print("  ana ≠ dişli: " + ", ".join(f"{k} {'EVET' if x else 'HAYIR'}" for k, x in m["ana_disli_farki"].items()))
    O.yaz_json("ozet.json", {"alanlar": {k: {"esit": x["esit"], "toplam": x["toplam"], "fark_adres": x["fark_adres"],
                                             "fark_std_arapca": x["fark_std_arapca"], "sha_kayitli": x["sha_kayitli"],
                                             "sha_uretilen": x["sha_uretilen"]} for k, x in ozet.items()},
                             "harf_tablo_denetimi": tablo, "el_kodu": EL_KODU})
    print("== çıktı dosyaları SHA256")
    for f in sorted(os.listdir(d)):
        if f.endswith(".json"):
            print(f"  {O.sha_dosya(os.path.join(d, f))}  {f}")


if __name__ == "__main__":
    main()
