"""md. 86: aile3_parmak_2.json ve taban_kunyesi.json SHA'larını metin_taban.py ile yeniden üretir. Beklentiler tutmazsa yazmaz."""
import hashlib, importlib.util, json
K = "/home/claude/claude_kuran_okuma"
sp = importlib.util.spec_from_file_location("metin_taban", f"{K}/betikler/metin_taban.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
yaz = lambda d: json.dumps(d, ensure_ascii=False, indent=1)
P2, KU = f"{K}/tablolar/aile3_parmak_2.json", f"{K}/tablolar/taban_kunyesi.json"
p_ham = open(P2, encoding="utf-8").read(); p = json.loads(p_ham); assert yaz(p) == p_ham
k_ham = open(KU, encoding="utf-8").read(); ku = json.loads(k_ham); assert yaz(ku) == k_ham

yeni = {kol: {"birlesik": m.birlesik_sha(kol), "rasm2": m.akis_sha(kol, "rasm2"), "iskelet_konumlu": m.akis_sha(kol, "iskelet")} for kol in m.KOLLAR}
# beklentiler: akışlar ve dişli kol değişmez; yalnız ana birleşik değişir
for kol in m.KOLLAR:
    for ad in ("rasm2", "iskelet_konumlu"):
        assert yeni[kol][ad] == p["akis_sha"][kol][ad] == ku["aile3_akis_sha256"]["duzeltilmis"][kol][ad], (kol, ad)
assert yeni["disli"]["birlesik"] == p["birlesik_metin_sha"]["disli"] == ku["birlesik_metin_sha256"]["duzeltilmis_disli"]
assert yeni["ana"]["birlesik"] != p["birlesik_metin_sha"]["ana"]
# ham kol (md. 79) değişmez: donmuş aile3_taban.kuran_akis() ile yeniden üret
t = m._aile3()
print("ham kol kuran_akis imzası:", t.kuran_akis.__doc__.splitlines()[0] if t.kuran_akis.__doc__ else "-")
eski_ana = p["birlesik_metin_sha"]["ana"]
p["kararlar"] = p["kararlar"] + ["md. 86"]
p["kol_tanimi"]["ana"] = p["kol_tanimi"]["ana"].replace("dişsiz (Tanzil 1.1 biçimi)", "dişsiz (Tanzil 1.1 dişsiz biçimi, md. 86 proje kodlaması: U+0640 tatvîlsiz)")
assert "md. 86" in p["kol_tanimi"]["ana"]
p["birlesik_metin_sha"]["ana"] = yeni["ana"]["birlesik"]
for y in p["dosyalar"]:
    p["dosyalar"][y] = m.sha_dosya(f"{K}/{y}")
p["tarih"] = "2026-12-08"
open(P2, "w", encoding="utf-8").write(yaz(p))

ku["surum"] = 2; ku["tarih"] = "2026-12-08"
ku["kararlar"] = ku["kararlar"] + ["md. 86", "md. 87a"]
ku["birlesik_metin_sha256"]["duzeltilmis_ana"] = yeni["ana"]["birlesik"]
dk = ku["duzeltme_katmani"]
dk["sha256"] = m.sha_dosya(f"{K}/tablolar/metin_duzeltme.json")
dk["yukleyici_sha256"] = m.sha_dosya(f"{K}/betikler/metin_taban.py")
dk["ozet"] = dk["ozet"].replace("K2 (md. 83a): 12:39, 12:41 dişsiz ana", "K2 (md. 83a, md. 86): 12:39, 12:41 dişsiz ana (proje kodlaması, tatvîlsiz)")
assert "md. 86" in dk["ozet"]
dk["denetim"] = ("PYTHONHASHSEED=0 python3 -B betikler/metin_taban.py --denetim → SONUÇ: GEÇER (surum 1, Tanzil dosyalı makine). "
                 "md. 86 sonrası (2026-12-08): GEÇER; (ii) Tanzil bölümü bu makinede ATLANDI (dosya yok) — Tanzil dosyalı makinede yeniden koşulmalı.")
bs = ku["bilinen_sinirlar"]
i = [j for j, x in enumerate(bs) if x.startswith("12:39 / 12:41")]; assert len(i) == 1
bs[i[0]] = ("12:39 / 12:41 يَٰصَٰحِبَىِ: ana kol dişsiz (Tanzil 1.1 biçimi), dişli eski biçim duyarlılık kolu (md. 83a); tek dış tanık + iç tutarlılık, KFGQPC görülmedi. "
            "Tatvîl kodlaması KAPANDI (md. 86): ana kol tokenı proje kodlamasında (U+0640'sız, ar_saf'ın öteki صَٰحِ yerleriyle aynı); Tanzil biçimi metin_duzeltme.json tanik_token alanında.")
open(KU, "w", encoding="utf-8").write(yaz(ku))
print("eski ana birleşik", eski_ana); print("yeni ana birleşik", yeni["ana"]["birlesik"]); print(json.dumps(yeni, indent=1))
