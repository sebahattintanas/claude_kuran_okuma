"""Sûre düzeyi türetilmiş alanlar ve `meta` toplamları. Girdi: `ar` (harf_uret / ses_uret kuralları) + sûre kayıtları.

KURAL (sûre s, ayetleri a1..ak):
  - harf_top    = Σ harf_uret.harf(ar)              — KURAL harfi (kayıtlı `harf` değil; std_arapca ayetlerinde ikisi ayrışır).
  - satir_tam   = harf_top // N,  satir_artik = harf_top % N,  N = meta.N (43).
  - fHz_ort     = round(600 * 4.33 ** (Σ sıfır(bits) / Σ len(bits)))  — sûre içi HAVUZLANMIŞ sesli oranı; adı "ort" olsa da ayet fHz'lerinin
                  ortalaması DEĞİL (ayet fHz ortalaması adayları 114'ün en çok 6'sını,
                  ayet oranlarının ortalaması 11'ini verdi; bu aday 114 / 114).
  - besmele     = s ∈ {1, 9} ise None; değilse genel besmele dizgisi (kod noktaları tablolar/metin_duzeltme.json "besmele_bicimleri.genel.kod" ile
                  aynı; 95 ve 97'de de genel biçim, `ar`'daki بِّسْمِ değil).
  - meta.toplam_harf = Σ harf_top; meta.toplam_ayet = ayet sayısı; meta.sure_say = sûre sayısı.
  El / dış alanlar (üretilmez): ad, ad_tr, ad_latin (dış kaynak künyesi), meta.kaynak / tarih / formul / not / uthmani_notu, meta.N (sabit).
AYRIŞMA: yok (her alan 114 / 114; meta 3 / 3).
NASIL KEŞFEDİLDİ ("aranırken bulundu"): harf_top önce kayıtlı `harf` toplamıyla denendi (111 / 114; 1, 2, 55 std ayetleri yüzünden), kural harfiyle
  114. satir_* 1. ve 2. sûrede 139 = 3·43 + 10, 27521 = 640·43 + 1 görülerek. fHz_ort için 7 aday (ortalama / havuzlanmış oran, yuvarlama biçimleri)
  yalnız eşitlik sayısıyla sınandı; ortalama değerleri basılmadı (keşif betiği kesif21, rapor "keşif betikleri"). besmele: ilk 4 token adayı 112 / 114
  (95, 97 şeddeli), genel biçim 114 / 114.
Çıktı: `sure.json` + `deger_sure.json`. Konsol: yalnız eşitlik / adres.
"""
import json, sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak as O
from harf_uret import harf
from ses_uret import bits

DUZ = f"{O.K}/tablolar/metin_duzeltme.json"
BESMELESIZ = (1, 9)


def genel_besmele():
    d = json.load(open(DUZ, encoding="utf-8"))
    kod = d["kurallar"][0]["besmele_bicimleri"]["genel"]["kod"]
    return "".join(chr(int(x[2:], 16)) for x in kod.split())


def sure_degerleri(sure_kaydi, N, metin_al=lambda a: a["ar"]):
    ht = 0; sifir = 0; uzun = 0
    for a in sure_kaydi["ayetler"]:
        m = metin_al(a)
        ht += harf(m)
        b = bits(m)
        sifir += b.count("0"); uzun += len(b)
    return {"harf_top": ht, "satir_tam": ht // N, "satir_artik": ht % N,
            "fHz_ort": round(600 * 4.33 ** (sifir / uzun))}


def uret():
    V = O.veri(); S = V["sureler"]; N = V["meta"]["N"]
    G = genel_besmele()
    D = {}
    for s in S:
        d = sure_degerleri(s, N)
        d["besmele"] = None if s["no"] in BESMELESIZ else G
        D[str(s["no"])] = d
    r = {}
    for alan in ("harf_top", "satir_tam", "satir_artik", "fHz_ort", "besmele"):
        u = [(str(s["no"]), D[str(s["no"])][alan]) for s in S]
        k = [(str(s["no"]), s[alan]) for s in S]
        r[alan] = O.karsilastir(alan, u, k)
    m = V["meta"]
    um = [("toplam_harf", sum(D[str(s["no"])]["harf_top"] for s in S)),
          ("toplam_ayet", sum(len(s["ayetler"]) for s in S)), ("sure_say", len(S))]
    km = [(k, m[k]) for k, _ in um]
    r["meta"] = O.karsilastir("meta", um, km)
    return r, D


if __name__ == "__main__":
    r, d = uret()
    O.yaz_json("sure.json", r)
    O.yaz_json("deger_sure.json", d)
    for v in r.values():
        print(O.kisa(v))
