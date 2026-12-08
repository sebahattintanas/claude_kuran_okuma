"""`ar_saf` alanının ESKİ (md. 83 öncesi) üretim kuralı: `ar` → `ar_saf`. Yeniden üretim hedefi ham alandır (veri/kuran_veri.json).

KURAL (kod noktası düzeyi, Unicode normalleştirmesi yok):
  1. Sûre ilk ayeti değilse ya da sûre 1 veya 9 ise: ar_saf = ar (aynen).
  2. Sûre s ∈ {2..114} \\ {9}, ayet 1 için:
     a. t = ar'ın U+0020 ile bölünmüş tokenlarından ilk 4'ü (besmele) atılır, kalanlar U+0020 ile birleştirilir.
     b. Her "herhangi bir karakter + U+06DF (۟ yuvarlak sıfır)" ve "herhangi bir karakter + U+06E0 (۠ dik dikdörtgen sıfır)" çifti silinir
        (ا۟ elif-i fârika, و۟ ve ا۠ gibi okunmayan harfler işaretleriyle birlikte gider).
     c. Her U+0640 U+0654 (ـٔ kürsüsüz hemze) çifti silinir.
     d. Kalan bütün U+06D6–U+06ED karakterleri silinir (vakıf işaretleri, sıla ۥ ۦ, iklâb ۢ ۭ, ۜ …).
     e. Boş kalan tokenlar atılır (yalnız vakıf işaretinden oluşan tokenlar), kalanlar U+0020 ile birleştirilir.
  Kural, md. 83'ün tarif ettiği hatayı (KMT2: ilk ayetlerde işaretlerin, ۟ / ۠ işaretli harflerin ve ـٔ'nin silinmesi) mekanik olarak verir;
  ilk ayetler dışında bu silme UYGULANMAZ (o ayetlerde ar = ar_saf).

NASIL KEŞFEDİLDİ ("aranırken bulundu"): 112 ilk ayette `ar` eksi 4 token ile `ar_saf` arasındaki silinen parçaların TİP kümesi
  (difflib işlemleri; kod noktası + komşu kod noktası, sayı yok) çıkarıldı: yalnız U+06D6–06ED, harf+06DF / 06E0 ve 0640 0654 silmeleri görüldü.
  Kural bu tiplerden yazıldı ve tüm ayetlerde eşitlik sayısıyla sınandı. md. 83 sonrası metin bu betikte üretilmez: o, `betikler/metin_taban.py`'nin işidir.
Çıktı: `ar_saf.json` (eşitlik + adres + SHA; metin dosyaya yazılmaz). Konsol: yalnız eşitlik sayısı / adres.
"""
import re, sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak as O

KURAL_DISI = (1, 9)
SIFIRLI = re.compile(".[" + O.kp(0x06DF) + O.kp(0x06E0) + "]", re.S)
KURSUSUZ_HEMZE = O.kp(0x0640, 0x0654)
ISARET = re.compile("[" + O.kp(0x06D6) + "-" + O.kp(0x06ED) + "]")


def ar_saf_eski(sure, ayet, ar):
    if ayet != 1 or sure in KURAL_DISI:
        return ar
    t = " ".join(ar.split(" ")[4:])
    t = SIFIRLI.sub("", t)
    t = t.replace(KURSUSUZ_HEMZE, "")
    t = ISARET.sub("", t)
    return " ".join(x for x in t.split(" ") if x)


def uret():
    AY = O.ayetler()
    u = [(O.adres(s, n), ar_saf_eski(s, n, a["ar"])) for s, n, a in AY]
    k = [(O.adres(s, n), a["ar_saf"]) for s, n, a in AY]
    return {"ar_saf": O.karsilastir("ar_saf", u, k, O.std_adresler())}


if __name__ == "__main__":
    r = uret()
    O.yaz_json("ar_saf.json", r)
    for v in r.values():
        print(O.kisa(v))
