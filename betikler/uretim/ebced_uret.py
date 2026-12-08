"""`ebced` ve `mod19` alanlarının üretim kuralı (ayet düzeyi). Girdi: `ar` (besmeleli ham alan).

KURAL: ebced = `ar`'daki her kod noktasının aşağıdaki değerlerinin toplamı (tabloda olmayan kod noktası 0: harekeler, U+0670, U+0640,
  U+06D6–06ED işaretleri, boşluk, U+FEFF). mod19 = ebced % 19.
  Doğu (meşrikî) ebced: ا1 ب2 ج3 د4 ه5 و6 ز7 ح8 ط9 ي10 ك20 ل30 م40 ن50 س60 ع70 ف80 ص90 ق100 ر200 ش300 ت400 ث500 خ600 ذ700 ض800 ظ900 غ1000.
  Hemzeli / özel biçimler: ء (U+0621) = 0; أ (U+0623) = 1; إ (U+0625) = 1; ٱ (U+0671) = 1; ؤ (U+0624) = 6 (vâv); ئ (U+0626) = 10 (yâ);
  ة (U+0629) = 400 (tâ); ى (U+0649) = 10 (yâ).
AYRIŞMA: yok (6236 / 6236; std_arapca ayetleri dahil).
NASIL KEŞFEDİLDİ ("aranırken bulundu"): 1:1 = 786 (bilinen besmele değeri) başlangıç; belirsiz 6 biçim için (ء 0/1; ؤ 6/1/0; ئ 10/1/0; ة 400/5;
  ى 10/1; ٱ 1/0) 144 bileşim tüm ayetlerde eşitlik sayısıyla sınandı; yalnız yukarıdaki bileşim 6236 verdi (öteki bileşimlerin hiçbiri 6036'yı geçmedi).
Çıktı: `ebced.json` + `deger_ebced.json`. Konsol: yalnız eşitlik / adres.
"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak as O

EBCED = {
    0x0627: 1, 0x0628: 2, 0x062C: 3, 0x062F: 4, 0x0647: 5, 0x0648: 6, 0x0632: 7, 0x062D: 8, 0x0637: 9, 0x064A: 10,
    0x0643: 20, 0x0644: 30, 0x0645: 40, 0x0646: 50, 0x0633: 60, 0x0639: 70, 0x0641: 80, 0x0635: 90, 0x0642: 100,
    0x0631: 200, 0x0634: 300, 0x062A: 400, 0x062B: 500, 0x062E: 600, 0x0630: 700, 0x0636: 800, 0x0638: 900, 0x063A: 1000,
    0x0621: 0, 0x0623: 1, 0x0625: 1, 0x0671: 1, 0x0624: 6, 0x0626: 10, 0x0629: 400, 0x0649: 10,
}


def ebced(metin):
    return sum(EBCED.get(ord(c), 0) for c in metin)


def uret():
    AY = O.ayetler(); std = O.std_adresler()
    D = {}
    for s, n, a in AY:
        e = ebced(a["ar"])
        D[O.adres(s, n)] = {"ebced": e, "mod19": e % 19}
    r = {}
    for alan in ("ebced", "mod19"):
        u = [(O.adres(s, n), D[O.adres(s, n)][alan]) for s, n, a in AY]
        k = [(O.adres(s, n), a[alan]) for s, n, a in AY]
        r[alan] = O.karsilastir(alan, u, k, std)
    return r, D


if __name__ == "__main__":
    r, d = uret()
    O.yaz_json("ebced.json", r)
    O.yaz_json("deger_ebced.json", d)
    for v in r.values():
        print(O.kisa(v))
