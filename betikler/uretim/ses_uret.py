"""`bits`, `p0110`, `sesli`, `fHz` alanlarının üretim kuralı (ayet düzeyi). Girdi: `ar` (besmeleli ham alan).

KURAL:
  - Harf dizisi: `ar` içinde `harf_uret.HARF_KUMESI`'ne giren kod noktaları, metin sırasıyla (U+0640 tatvîl ve U+06D6–06ED işaretleri dahil).
  - SESLI_HARF = {U+0623 أ, U+0624 ؤ, U+0625 إ, U+0626 ئ, U+0627 ا, U+0648 و, U+0649 ى, U+064A ي, U+0671 ٱ}. (U+0621 ء sesli değil.)
  - bits  = harf dizisinde her kod noktası için SESLI_HARF'teyse "0", değilse "1" (dizgi; uzunluğu kural-harf sayısına eşit).
  - p0110 = bits içinde "0110" alt dizgisinin ÖRTÜŞMELİ geçiş sayısı (her başlangıç konumu ayrı sayılır).
  - oran  = bits'teki "0" sayısı / len(bits)            (meta.formul'deki "sesliOran").
  - sesli = round(100 * oran)                          (Python round: yarıda çifte yuvarlama).
  - fHz   = round(600 * 4.33 ** oran)                  (meta.formul "fHz=600*4.33^(sesliOran)").
  Not: bits ve p0110 öteki alanlardan bağımsız olarak metinden üretilir; sesli / fHz bits'ten türer.

AYRIŞMA: bits ve p0110 6236 / 6236. sesli 4, fHz 10 ayette farklı; hepsi `deger_kaynagi = standart_arapca` ayetleri (kayıtlı değer başka metinden).
  Bu ayetlerde kayıtlı `bits` Uthmani metinle eşitken `harf` / `sesli` / `fHz` değil: aynı kayıtta iki kaynak karışık (aranırken bulundu).
NASIL KEŞFEDİLDİ ("aranırken bulundu"): 8 ayette kayıt başına ln(fHz/600)/ln(4.33) değeri ile sesli / 100'ün aynı sayı olduğu görüldü (112:2'de
  2/9 = iki ٱ / 9 harf). Ardından 4 aday sesli kümesi ve iki yuvarlama biçimi tüm ayetlerde eşitlik sayısıyla sınandı. p0110 için örtüşmeli /
  örtüşmesiz sayım sınandı; yalnız örtüşmeli 6236 verdi.
Çıktı: `ses.json` + `deger_ses.json`. Konsol: yalnız eşitlik / adres.
"""
import re, sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak as O
from harf_uret import HARF_KUMESI

SESLI_HARF = frozenset(O.kp(c) for c in (0x0623, 0x0624, 0x0625, 0x0626, 0x0627, 0x0648, 0x0649, 0x064A, 0x0671))
_P = re.compile("(?=0110)")


def bits(metin):
    return "".join("0" if c in SESLI_HARF else "1" for c in metin if c in HARF_KUMESI)


def p0110(b):
    return len(_P.findall(b))


def oran(b):
    return b.count("0") / len(b)


def sesli(b):
    return round(100 * oran(b))


def fhz(b):
    return round(600 * 4.33 ** oran(b))


def degerler(metin):
    b = bits(metin)
    return {"bits": b, "p0110": p0110(b), "sesli": sesli(b), "fHz": fhz(b)}


def uret():
    AY = O.ayetler(); std = O.std_adresler()
    D = {O.adres(s, n): degerler(a["ar"]) for s, n, a in AY}
    r = {}
    for alan in ("bits", "p0110", "sesli", "fHz"):
        u = [(O.adres(s, n), D[O.adres(s, n)][alan]) for s, n, a in AY]
        k = [(O.adres(s, n), a[alan]) for s, n, a in AY]
        r[alan] = O.karsilastir(alan, u, k, std)
    return r, D


if __name__ == "__main__":
    r, d = uret()
    O.yaz_json("ses.json", r)
    O.yaz_json("deger_ses.json", d)
    for v in r.values():
        print(O.kisa(v))
