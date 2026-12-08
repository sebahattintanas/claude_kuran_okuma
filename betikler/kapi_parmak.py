"""Kapı / güç duman çıktısının platformlar arası parmak izi denetimi (salt okur; Kur'an verisi okumaz).

Kullanım:  python betikler/kapi_parmak.py
Varsayılan olarak ciktilar/aile3/kapi_duman/t3_kapi_duman.json ve t3_guc_duman.json okunur; bulunanların
kanonik SHA'sı Linux referansıyla karşılaştırılır (denetim rapor_aile3_kapi_1.md Y-8; Mercek Oturum 25).
Referans komutları:
  kapı: aile3_t3_kapi.py --duman --R 2 --B 9 --isci 1            → 'kosullar' alanı
  güç : aile3_t3_kapi.py --duman --guc --R 1 --B 9 --diller 3    → 'tablo' alanı
Çıkış kodu: 0 = bulunan her dosya referansla eşit; 1 = fark var; 2 = hiç dosya yok.
"""
import hashlib, json, os, sys

K = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REFERANS = {
    "t3_kapi_duman.json": ("kosullar", "95d788206abb01803ff8253cdcb1df54da13f2e2d472238bf3359f16c2097f7b"),
    "t3_guc_duman.json": ("tablo", "c59e30a81cc073663ff822e68d47c79e0acef68beb4497775d7825a6eab28e66"),
}


def kanonik_sha(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def main():
    dizin = sys.argv[1] if len(sys.argv) > 1 else os.path.join(K, "ciktilar", "aile3", "kapi_duman")
    bulunan, fark = 0, 0
    for ad, (alan, ref) in REFERANS.items():
        yol = os.path.join(dizin, ad)
        if not os.path.exists(yol):
            print(f"-  {ad}: yok (koşulmadı)")
            continue
        bulunan += 1
        with open(yol, encoding="utf-8") as f:
            d = json.load(f)
        sha = kanonik_sha(d[alan])
        ok = sha == ref
        fark += not ok
        print(f"{'EŞİT ' if ok else 'FARKLI'} {ad} [{alan}] {sha[:16]}… (Linux referansı {ref[:16]}…)")
    if bulunan == 0:
        print("Hiç duman çıktısı bulunamadı.")
        sys.exit(2)
    print("SONUÇ:", "Linux ile bayt eşit" if fark == 0 else "Linux'tan FARKLI — yöneticiye bildirin, kapı koşusunu başlatmayın")
    sys.exit(0 if fark == 0 else 1)


if __name__ == "__main__":
    main()
