"""`harf` alanının üretim kuralı (ayet düzeyi). Girdi: `ar` (besmeleli ham alan; `ar_saf` DEĞİL).

KURAL: harf = `ar` içinde şu kod noktalarından her birinin geçiş sayısı (her geçiş 1):
  - U+0621–U+064A aralığı: hemze, bütün harfler VE U+0640 tatvîl (ـ; aralığın içinde kalır). Tatvîl, kürsüsüz hemzenin (ـٔ) taşıyıcısı olarak
    sayıya girer.
  - U+0671 ٱ (vasl elifi).
  - U+06D6–U+06ED aralığı: vakıf işaretleri, ۞ (U+06DE), ۩ (U+06E9), sıla ۥ ۦ, iklâb ۢ ۭ vb. Bu işaretler HARF GİBİ sayılır (bilinen araç açığı;
    README_ONARIM "harf → harf2 / harf3 / isaret"). Bu aralık, metinde geçen kod noktalarıyla kesişince `tablolar/harf_sayilan_kodnoktalari.json`'daki
    21 kod noktasının (U+0671 + 20 işaret) tam karşılığıdır; betik bu eşitliği denetler (EVET / HAYIR).
  - Sayılmayanlar: U+064B–U+0652 harekeler, U+0653 medd, U+0654 hemze işareti, U+0670 hançerî elif ("hareke olarak işlendi", meta.uthmani_notu),
    U+0020, U+FEFF.
  Girdi `ar` olduğundan sûre ilk ayetlerinde (1:1 hariç; 9:1 besmelesiz) besmelenin 19 harfi sayıya girer ("besmele kirliliği", aday 879).

AYRIŞMA: `deger_kaynagi = standart_arapca` işaretli 13 ayetin 9'unda kayıtlı değer bu kuralla çıkmıyor (kayıtlı değer başka bir metinden;
  o metin depoda yok). Öteki 6223 ayet + 4 std ayet eşit.
NASIL KEŞFEDİLDİ ("aranırken bulundu"): aday kod noktası kümeleri (U+0621–064A; + U+0671; + harf_sayilan_kodnoktalari.json; ± U+0640, U+06E5/E6)
  `ar` ve `ar_saf` üzerinde denendi, yalnız eşitlik sayısı ve fark adresi basıldı. `ar` + tablo kümesi tek başına en yüksek eşitliği verdi;
  bütün farklar std_arapca ayetlerinde. (Eski `onarim/11_harf_onarim.py` "tanım geri çıkarılamadı" diyordu: o betik tabloyu kullanmıyordu.)
Çıktı: `harf.json` (karşılaştırma) + `deger_harf.json` (adres → üretilmiş değer). Konsol: yalnız eşitlik / adres.
"""
import json, sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak as O

HARF_KUMESI = frozenset(chr(c) for c in list(range(0x0621, 0x064B)) + [0x0671] + list(range(0x06D6, 0x06EE)))
TABLO = f"{O.K}/tablolar/harf_sayilan_kodnoktalari.json"


def harf(metin):
    return sum(1 for c in metin if c in HARF_KUMESI)


def tablo_denetimi():
    """Kümenin 0600 üstü kısmı ∩ metinde geçen kod noktaları == tablo mu? (EVET / HAYIR)"""
    tablo = {chr(int(x[2:], 16)) for x in json.load(open(TABLO, encoding="utf-8"))}
    gecen = set()
    for s, n, a in O.ayetler():
        gecen |= set(a["ar"])
    ust = {c for c in HARF_KUMESI if ord(c) >= 0x0671} & gecen
    return ust == tablo


def uret():
    AY = O.ayetler()
    u = [(O.adres(s, n), harf(a["ar"])) for s, n, a in AY]
    k = [(O.adres(s, n), a["harf"]) for s, n, a in AY]
    return {"harf": O.karsilastir("harf", u, k, O.std_adresler())}, dict(u)


if __name__ == "__main__":
    r, d = uret()
    O.yaz_json("harf.json", r)
    O.yaz_json("deger_harf.json", d)
    print("harf kümesi ∩ metin == harf_sayilan_kodnoktalari.json:", "EVET" if tablo_denetimi() else "HAYIR")
    for v in r.values():
        print(O.kisa(v))
