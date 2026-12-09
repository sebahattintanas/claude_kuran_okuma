"""Kapı / güç duman çıktısının platformlar arası parmak izi denetimi (salt okur; Kur'an verisi okumaz).

Kullanım:  python betikler/kapi_parmak.py
Varsayılan olarak ciktilar/aile3/kapi_duman/t3_kapi_duman.json ve t3_guc_duman.json okunur; bulunanların
kanonik SHA'sı Linux referansıyla karşılaştırılır (denetim rapor_aile3_kapi_1.md Y-8; Mercek Oturum 25).
Referans komutları:
  kapı: aile3_t3_kapi.py --duman --R 2 --B 9 --isci 1            → 'kosullar' alanı
  güç : aile3_t3_kapi.py --duman --guc --R 1 --B 9 --diller 3    → 'tablo' alanı
Çıkış kodu: 0 = bulunan her dosya referansla eşit; 1 = fark var; 2 = hiç dosya yok.

  python betikler/kapi_parmak.py --dosyalar
kapı-2 ve okuduğu / öz-sınamada yüklediği 7 dosyanın SHA256'sını beklenenle karşılaştırır (Windows satır sonu denetimi; kılavuz 1.4).
Çıkış kodu 0 = hepsi eşit.
"""
import hashlib, json, os, sys

K = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REFERANS = {
    "t3_kapi_duman.json": ("kosullar", "95d788206abb01803ff8253cdcb1df54da13f2e2d472238bf3359f16c2097f7b"),
    "t3_guc_duman.json": ("tablo", "c59e30a81cc073663ff822e68d47c79e0acef68beb4497775d7825a6eab28e66"),
}


M1 = "notlar/ekip_masasi/aile3_asama1/matematikci_1_sentetik"
DOSYALAR = {
    "betikler/aile3_t3_kapi.py": "46f666cf068a6fb6970548dc0c7676ff2b28484eb913a212033a2e925f7058f4",
    "betikler/aile3_t14_guc.py": "1e8b2cf0caa58e7e5ec548b32a6c65ad84cc1cd40e1275c9cad0059f75cd2a31",
    "tablolar/aile3_donusum.json": "2853580ddc97265037e76a5f43fa11ccad75429503810e118faaddb52c3ff683",
    f"{M1}/d3.json": "625e5d589aa91545ce13bc7e3522c6f99250a8930927acd5ece238be56458ebc",
    f"{M1}/d3b.json": "4a3b2ce925c7ffad5668a181c282c0d270130286fbd4117ddb6e74db81b16830",
    "betikler/aile3_t3.py": "63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22",
    f"{M1}/mt_sentetik.py": "0d54603dbae5245fb54020c875f284632f4110f417860d2761fcada5bbfc992d",
}


def dosya_denetimi():
    fark = 0
    for rel, ref in DOSYALAR.items():
        with open(os.path.join(K, *rel.split("/")), "rb") as f:
            sha = hashlib.sha256(f.read()).hexdigest()
        ok = sha == ref
        fark += not ok
        print(f"{'EŞİT ' if ok else 'FARKLI'} {rel}")
    print("SONUÇ:", "7 dosyanın hepsi eşit" if fark == 0 else f"{fark} dosya FARKLI — kılavuz 1.4'teki yeniden çıkarma adımını uygulayın")
    sys.exit(0 if fark == 0 else 1)


def kanonik_sha(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def main():
    if "--dosyalar" in sys.argv:
        dosya_denetimi()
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
