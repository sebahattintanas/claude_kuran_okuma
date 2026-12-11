#!/usr/bin/env python3
"""İş panosu (sunum/yapilacaklar.html) için sayıları depodan türetir.

Elle sayı yazılmaz: bu betik notlar/ ve veri/ dosyalarını okur, sonucu
sayfadaki `/*SAY:BAS ... SAY:SON*/` bloğuna (JSON) ve `data-say="anahtar"`
işaretli <span> öğelerinin içine yazar. Yalnız sunum/yapilacaklar.html değişir.

Kullanım (depo kökünden):  python3 sunum/pano_uret.py [--tarih 2026-12-11]
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
NOT = KOK / "notlar"
SAYFA = KOK / "sunum" / "yapilacaklar.html"


def oku(p):
    return unicodedata.normalize("NFC", p.read_text(encoding="utf-8"))


def aralik(nums, onek=""):
    """[37, 51, 52, 53] -> 'Q-37, Q-51…Q-53' (ardışık ≥3 ise …, 2 ise virgül)."""
    nums = sorted(nums)
    parca, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        if j - i >= 2:
            parca.append(f"{onek}{nums[i]}…{onek}{nums[j]}")
        else:
            parca.extend(f"{onek}{n}" for n in nums[i:j + 1])
        i = j + 1
    return ", ".join(parca)


def say(tarih):
    S = {"tarih": tarih}

    # Oturum numarası
    S["oturum_no"] = int(oku(NOT / "OTURUM_NO.txt").strip())

    # Son karar maddesi: satır başında "NNN. **" biçimli en büyük numara
    kar = oku(NOT / "KARARLAR_okuma_sonu.md")
    mds = [int(m) for m in re.findall(r"(?m)^(\d{1,4})\. \*\*", kar)]
    S["son_md"] = max(mds)

    # Pilot çağrı ve blok sayısı (md. 136 / md. 137 metninden)
    m = re.search(r"Çağrı ≈ (\d+)", kar)
    S["cagri"] = int(m.group(1)) if m else None
    m = re.search(r"MA2 §B \((\d+) blok", kar)
    S["blok"] = int(m.group(1)) if m else None

    # Kuyruk: "## Q-" başlıkları; "KARAR: md" içermeyenler açık
    kuy = oku(NOT / "KUYRUK_okuma2.md")
    bas = re.findall(r"(?m)^## Q-(\d+)\b.*$", kuy)
    satirlar = re.findall(r"(?m)^## Q-\d+\b.*$", kuy)
    acik = [int(re.match(r"## Q-(\d+)", s).group(1)) for s in satirlar if "KARAR: md" not in s]
    S["q_toplam"] = len(bas)
    S["q_acik_n"] = len(acik)
    S["q_acik"] = aralik(acik, "Q-")

    # Pilot kritik yol: K-A tablosu; "karara bağlandı" geçen satır kapalı
    pk = oku(NOT / "okuma2" / "PILOT_KRITIK_YOL.md")
    ka = re.findall(r"(?m)^\| (K-A\d+) \| (.*?) \| [^|]* \|$", pk)
    kapali = [int(k[3:]) for k, metin in ka if "karara bağlandı" in metin]
    acik_ka = [int(k[3:]) for k, metin in ka if "karara bağlandı" not in metin]
    S["ka_toplam"] = len(ka)
    S["ka_kapali"] = len(kapali)
    S["ka_acik"] = aralik(acik_ka, "K-A")

    # Şema taslağı: sürüm günlüğündeki son giriş + başlıktaki durum
    sema = oku(NOT / "ONKAYIT_okuma2_sema_taslak.md")
    surumler = re.findall(r"(?m)^- \*\*(\d+\.\d+\.\d+[a-z]?) \(", sema)
    S["sema_surum"] = surumler[-1]
    ust = sema.split("\n", 3)[2]
    S["sema_durum"] = "DONDURULMADI" if "DONDURULMADI" in ust else ("DONDURULDU" if "DONDURULDU" in ust else "?")
    m = re.search(r"Kullanıcı kararları \(md\. ([^)]+)\) metne işlendi", sema)
    S["sema_islenen"] = m.group(1) if m else "?"

    # Temsilci onayları: "### T<oturum>-<n>" başlıkları
    tem = oku(NOT / "temsilci_onaylari.md")
    tids = re.findall(r"(?m)^### (T\d+-\d+)\b", tem)
    S["temsilci_n"] = len(tids)
    S["temsilci_son"] = tids[-2:]

    # Ayet sayısı (veri/kuran_veri.json)
    veri = json.loads((KOK / "veri" / "kuran_veri.json").read_text(encoding="utf-8"))
    S["ayet"] = sum(len(s["ayetler"]) for s in veri["sureler"])
    return S


def yaz(S):
    html = SAYFA.read_text(encoding="utf-8")
    blok = "const SAY=" + json.dumps(S, ensure_ascii=False, separators=(",", ":")) + ";"
    html, n = re.subn(r"(/\*SAY:BAS[^*]*\*/\n).*?(\n/\*SAY:SON\*/)",
                      lambda m: m.group(1) + blok + m.group(2), html, flags=re.S)
    if n != 1:
        sys.exit("SAY bloğu bulunamadı")
    eksik = set()

    def degis(m):
        k = m.group(2)
        if k not in S:
            eksik.add(k)
            return m.group(0)
        return m.group(1) + str(S[k]) + m.group(3)

    html = re.sub(r'(<span data-say="(\w+)">)[^<]*(</span>)', degis, html)
    if eksik:
        sys.exit(f"bilinmeyen anahtar: {sorted(eksik)}")
    SAYFA.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tarih", required=True, help="son güncelleme tarihi (YYYY-AA-GG)")
    a = ap.parse_args()
    S = say(a.tarih)
    yaz(S)
    print(json.dumps(S, ensure_ascii=False, indent=1))
