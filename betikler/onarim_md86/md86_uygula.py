"""md. 86: K2 (12:39, 12:41) ana kol tokenını Tanzil tatvîlli kodlamasından proje kodlamasına çevirir. Tek adım; her assert tutmazsa hiçbir dosya yazılmaz."""
import hashlib, json, sys, unicodedata
K = "/home/claude/claude_kuran_okuma"
DUZ = f"{K}/tablolar/metin_duzeltme.json"
sha = lambda t: hashlib.sha256(t.encode("utf-8")).hexdigest()
kod = lambda t: " ".join(f"{ord(c):04X}" for c in t)
yaz = lambda d: json.dumps(d, ensure_ascii=False, indent=1)

ham = open(DUZ, encoding="utf-8").read(); d = json.loads(ham)
assert yaz(d) == ham, "biçim gidiş-dönüş tutmuyor"
v = json.load(open(f"{K}/veri/kuran_veri.json", encoding="utf-8"))
ar_saf = {f"{s['no']}:{a['no']}": a["ar_saf"] for s in v["sureler"] for a in s["ayetler"]}
tum = "".join(ar_saf.values())
assert "ـٰ" not in tum                    # ar_saf'ta U+0640 U+0670 dizisi yok
assert "صَٰح" in tum            # proje kodlaması صَٰح (tatvîlsiz) ar_saf'ta var
BEKLENEN = "064A 064E 0670 0635 064E 0670 062D 0650 0628 064E 0649 0650"

k2 = [r for r in d["kayitlar"] if r["kural"] == "K2"]
assert sorted(r["ayet"] for r in k2) == ["12:39", "12:41"]
for r in k2:
    eski = r["yeni_metin"]; assert sha(eski) == r["yeni_sha256"]
    et = eski.split(" "); i = r["token_sira"] - 1; assert i == 0
    t_eski = et[i]; assert t_eski == r["yeni_token"] and kod(t_eski) == r["yeni_token_kod"]
    assert t_eski.count("ـ") == 2 and t_eski.count("ـٰ") == 2
    t_yeni = t_eski.replace("ـ", "")
    assert kod(t_yeni) == BEKLENEN, kod(t_yeni)
    assert unicodedata.normalize("NFC", t_yeni) == t_yeni and unicodedata.normalize("NFC", t_eski) == t_eski
    yeni = " ".join([t_yeni] + et[1:])
    assert yeni == eski.replace("ـٰ", "ٰ", 2) and len(yeni) == len(eski) - 2
    yt = yeni.split(" "); assert yt[1:] == et[1:] and yt[1:] == ar_saf[r["ayet"]].split(" ")[1:]
    assert "ـٰ" not in yeni
    # alanlar
    r["md"] = "md. 83a; md. 86"
    r["yeni_metin"] = yeni; r["yeni_sha256"] = sha(yeni)
    r["yeni_token"] = t_yeni; r["yeni_token_kod"] = kod(t_yeni)
    r["kaynak"] = ("Tanzil Uthmani 1.1 (tanık) 1. tokenın dişsiz biçimi alındı; md. 86 ile proje kodlamasına çevrildi (iki U+0640 tatvîl düşürüldü, "
                   "U+0670 doğrudan harfe bağlı; ar_saf'ın öteki صَٰحِب yerleriyle aynı kodlama). Ayetin öteki tokenları ar_saf'tan aynen.")
    # tanık biçimi kayıtta kalsın (köken izi); yeni_metin'den sonra, aynı sırayla
    yeniden = {}
    for a, b in r.items():
        yeniden[a] = b
        if a == "yeni_token_kod":
            yeniden["tanik_token"] = t_eski; yeniden["tanik_token_kod"] = kod(t_eski)
    r.clear(); r.update(yeniden)

d["surum"] = 2; d["tarih"] = "2026-12-08"
d["kararlar"] = d["kararlar"] + ["md. 86", "md. 87a"]
for kr in d["kurallar"]:
    if kr["id"] == "K2":
        kr["md"] = "md. 83a; md. 86"
        kr["ad"] = "12:39 / 12:41 يَٰصَٰحِبَىِ dişsiz ana (proje kodlaması, md. 86), dişli kol"
        kr["tanim"] = ("Ana kol: ayetin 1. U+0020 tokenı Tanzil Uthmani 1.1'deki dişsiz biçimin proje kodlamasıdır (md. 86): Tanzil tokenından "
                       "U+0640 tatvîller düşülür, başka kod noktası değişmez. Öteki tokenlar ar_saf'tan aynen. Dişli kol: ar_saf (eski biçim) aynen.")
        kr["kodlama_notu"] = ("KAPANDI (md. 86; md. 87a teyit; denetim rapor_evre0.md C-A1): surum 1'deki Tanzil kodlaması (U+0640 U+0670, iki tatvîl) "
                              "ar_saf'ın öteki صَٰحِ yerleriyle (U+0635 U+064E U+0670) tutarsızdı. surum 2'de tatvîlsiz. Ana kolda U+0640 U+0670 dizisi 0. "
                              "Rasm-2, iskelet ve ritim değişmez; kod noktası sayan ölçüler (harf, bits) 12:39 / 12:41'de surum 1'e göre değişir. "
                              "Tanzil biçimi kayıtlarda tanik_token alanında durur.")
open(DUZ, "w", encoding="utf-8").write(yaz(d))
print("yazıldı", DUZ)
