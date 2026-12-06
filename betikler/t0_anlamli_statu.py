"""md. 56a — keşif çıktılarındaki `anlamli: true` alanlarının yanına `anlamli_statu` (denetim dilim 2, B-6 / B-7).

Eski alanlar değişmez; yalnız yeni alan eklenir. Müzzemmil O4 alanına `statu` eklenir.
Uygulama ve defter kaydı tek adımda: bir doğrulama düşerse hiçbir şey yazılmaz.
Kullanım (depo kökünden): python3 betikler/t0_anlamli_statu.py
"""
import json
import sys

KESIF = "keşif — test kararı değil; Bonferroni yok"
N_ESIK = 5
DOSYALAR = [
    "ciktilar/o4_kalan_konum_esli.json",
    "ciktilar/o1_esma_eksen.json",
    "bulgular/bulgu_allah_ekseni_dikey.json",
]
MUZZ = "bulgular/bulgu_muzzemmil_73.json"
DEFTER = "notlar/KARARLAR_okuma_sonu.md"


def isle(o, yol, kayit):
    if isinstance(o, dict):
        if o.get("anlamli") is True:
            assert "anlamli_statu" not in o, yol
            n = o.get("gecis")
            assert isinstance(n, int), yol
            o["anlamli_statu"] = (f"olcek_yetersiz (n={n}) — " + KESIF) if n < N_ESIK else KESIF
            kayit.append((yol, n))
        for k, v in list(o.items()):
            isle(v, yol + "/" + str(k), kayit)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            isle(v, f"{yol}[{i}]", kayit)


yazilacak = {}
toplam = []
for f in DOSYALAR:
    ham = open(f, encoding="utf-8").read()
    d = json.loads(ham)
    assert json.dumps(d, ensure_ascii=False, indent=1) == ham, f + ": biçim beklenen değil"
    kayit = []
    isle(d, "", kayit)
    yazilacak[f] = json.dumps(d, ensure_ascii=False, indent=1)
    toplam += [(f, y, n) for y, n in kayit]
    print(f, len(kayit))

assert len(toplam) == 14, len(toplam)
kucuk = [t for t in toplam if t[2] < N_ESIK]
assert len(kucuk) == 1 and kucuk[0][1].endswith("/268/لقح") and kucuk[0][2] == 1, kucuk

# Müzzemmil: el biçimli dosya; yalnız O4 satırına statu eklenir (metin düzeyinde).
ham = open(MUZZ, encoding="utf-8").read()
eski = '"O4_KONUM_ESLI_2026_12_06": {"not": "Poisson;'
yeni = ('"O4_KONUM_ESLI_2026_12_06": {"statu": "keşif / bulaşmalı — ön-kayıtlı değil", '
        '"yontem": "dilim yoğunluğu + Poisson (dikey_oku.anlamlilik_konum_esli DEĞİL)", "not": "Poisson;')
assert ham.count(eski) == 1
muzz_yeni = ham.replace(eski, yeni)
d0, d1 = json.loads(ham), json.loads(muzz_yeni)
o4 = d1["O4_KONUM_ESLI_2026_12_06"]
assert {k: v for k, v in o4.items() if k not in ("statu", "yontem")} == d0["O4_KONUM_ESLI_2026_12_06"]
del d1["O4_KONUM_ESLI_2026_12_06"], d0["O4_KONUM_ESLI_2026_12_06"]
assert d0 == d1

kalem = "\n".join(f"      - `{f}` {y} (n={n})" for f, y, n in toplam)
defter_ek = f"""
56. **T — ön-kayıtlı testler ve kapanış bekleyenleri (2026-12-06 akşam; sırayla).**
    - **(a) Denetim sonrası 6 — keşif çıktılarında `anlamli: true` ve Müzzemmil etiketi (denetim dilim 2, B-6 / B-7) — kullanıcı: "a".**
      `betikler/t0_anlamli_statu.py`: eski `anlamli` alanları DEĞİŞMEDİ; `anlamli: true` taşıyan 14 alanın yanına `anlamli_statu`
      eklendi ("{KESIF}"); geçiş sayısı < {N_ESIK} olan tek alan (aday 268 لقح, n=1) "olcek_yetersiz (n=1) — …" aldı. `anlamli: false`
      alanlara dokunulmadı. Alanlar:
{kalem}
      `{MUZZ}` O4 alanına `statu: keşif / bulaşmalı — ön-kayıtlı değil` ve `yontem` eklendi (öbür alanlar aynen; betik doğruladı).
      Defter düzeltmesi (md. 54a geriye dönük değiştirilmez): 54a'daki "dikey_oku.anlamlilik_konum_esli" ifadesi Müzzemmil için
      doğru değil — Müzzemmil 73:1-19 / 73:20 dilim yoğunluğu (her kelimenin dilimindeki lafız oranı) + Poisson ile ölçüldü
      (`betikler/o4_kalan_konum_esli.py` docstring'i doğru).
"""
defter = open(DEFTER, encoding="utf-8").read()
assert "\n56. **" not in defter

for f, s in yazilacak.items():
    open(f, "w", encoding="utf-8").write(s)
open(MUZZ, "w", encoding="utf-8").write(muzz_yeni)
open(DEFTER, "w", encoding="utf-8").write(defter.rstrip("\n") + "\n" + defter_ek)
print("yazıldı: 4 dosya + defter md. 56a")
