"""`fasila_tipi` alanının üretim kuralı (ayet düzeyi). Girdi: `ar_saf` (eski ham alan) → `ritim_uret.ritim_kod()` + son birim.

KURAL (r = ritim_kod(ar_saf), son birim = ritim_uret.birimler(ar_saf)[-1]):
  1. r'nin son karakteri "A" ya da "C" ise: son birimin işaretinde U+064B (fethatân) varsa "ıvaz", yoksa "açık".
  2. Değilse, r[-3:-1] (sondan 3. ve 2. kod) içinde "B" ya da "C" varsa "ârız".
  3. Değilse "çarpık".
  Değer kümesi: {açık, ârız, çarpık, ıvaz} (yalnız tip; dağılım hesaplanmaz).
AYRIŞMA: yok (6236 / 6236).
NASIL KEŞFEDİLDİ ("aranırken bulundu"): değer TİPLERİ listelendi; r'nin son 1 / 2 / 3 kodu → gözlenen değer KÜMESİ (sayısız) tablosu çıkarıldı;
  belirsiz bağlamlar örnek adresle okundu. İlk aday ("B" sondan 2.–3.'te) 6229 verdi; 7 fark (55:39, 55:56, 55:74, 69:1, 69:2, 69:3, 80:33) "C"nin
  de aynı konumda ârız sayıldığını gösterdi; düzeltilmiş kural 6236.
Çıktı: `fasila.json` + `deger_fasila.json`. Konsol: yalnız eşitlik / adres.
"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak as O
import ritim_uret as R


def fasila_tipi(metin):
    r = R.ritim_kod(metin)
    B = R.birimler(metin)
    if r[-1] in "AC":
        return "ıvaz" if R.FETHATAN in B[-1][1] else "açık"
    if set(r[-3:-1]) & {"B", "C"}:
        return "ârız"
    return "çarpık"


def uret():
    AY = O.ayetler(); std = O.std_adresler()
    u = [(O.adres(s, n), fasila_tipi(a["ar_saf"])) for s, n, a in AY]
    k = [(O.adres(s, n), a["fasila_tipi"]) for s, n, a in AY]
    return {"fasila_tipi": O.karsilastir("fasila_tipi", u, k, std)}, dict(u)


if __name__ == "__main__":
    r, d = uret()
    O.yaz_json("fasila.json", r)
    O.yaz_json("deger_fasila.json", d)
    for v in r.values():
        print(O.kisa(v))
