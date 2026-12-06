#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kur'an okuyucu (v2) — site verisi üretici.

Kullanım:
    python uret.py                  # depodaki verilerden site/veri/ üretir (testler geçerse)
    python uret.py --diyanet        # Diyanet mealini alquran.cloud'dan indirir → yerel/diyanet.json
    python uret.py --diyanet-dosya YOL
                                    # önceden indirilmiş alquran.cloud yanıtını (JSON) içe alır
    python uret.py --katmanlar      # yalnız katmanlar/*.json → site/veri/katmanlar.json
                                    # ve notlar/kok_notlari.json → site/veri/kok_notlari.json

Kurallar:
- Yalnız okur; depodaki hiçbir girdi dosyasını değiştirmez.
- Testlerden biri düşerse site/veri/ YAZILMAZ ve hata söylenir (çıkış kodu 1).
- Diyanet metni yalnız kullanıcının makinesinde kalır (yerel/ ve site/veri/ .gitignore'dadır).
"""
import argparse
import datetime as _dt
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import unicodedata
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

SURUM = "okuyucu-v2.0"
BURASI = Path(__file__).resolve().parent
DEPO = BURASI.parent.parent
SITE = BURASI / "site"
VERI = SITE / "veri"
YEREL = BURASI / "yerel"
KATMAN_DIZIN = BURASI / "katmanlar"
KOK_NOTLARI = BURASI / "notlar" / "kok_notlari.json"

DIYANET_URL = "https://api.alquran.cloud/v1/quran/tr.diyanet"
DIYANET_BASKI = "tr.diyanet"

GIRDILER = {
    "kuran_veri": "veri/kuran_veri.json",
    "okuma_metni": "notlar/okuma_metni.json",
    "morph": "veri/morph.txt",
    "morph_duzeltme": "tablolar/morph_duzeltme.json",
    "kok_turkce": "tablolar/kok_turkce.json",
    "gloss2_v2": "tablolar/gloss2_v2.json",
    "rab_gonderge": "tablolar/rab_gonderge.json",
    "e2": "tablolar/e2_meal_kararlari.json",
    "e2c": "tablolar/e2c_meal_kararlari.json",
    "e4": "tablolar/e4_meal_kararlari.json",
    "e4b": "tablolar/e4b_meal_kararlari.json",
    "defter": "ciktilar/defter.json",
    "kok_envanteri": "tablolar/kok_envanteri.json",
}

# Ayet içindeki duraklama / küçük işaretler (ayrı belirteç olarak gelirse kelime sayılmaz)
DURAK = re.compile("^[\\u06D6-\\u06ED\\s]+$")
LAFIZ = unicodedata.normalize("NFC", "اللَّه")


class TestHatasi(Exception):
    pass


def nfc(s):
    return unicodedata.normalize("NFC", s) if s else s


def oku_json(yol):
    with open(yol, encoding="utf-8-sig") as f:
        return json.load(f)


def yaz_json(yol, veri):
    yol.parent.mkdir(parents=True, exist_ok=True)
    gecici = yol.with_suffix(yol.suffix + ".tmp")
    with open(gecici, "w", encoding="utf-8", newline="\n") as f:
        json.dump(veri, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(gecici, yol)


def sha256_dosya(yol):
    h = hashlib.sha256()
    with open(yol, "rb") as f:
        for parca in iter(lambda: f.read(1 << 20), b""):
            h.update(parca)
    return h.hexdigest()


def git_bilgisi():
    bilgi = {"head": None, "durum": "bilinmiyor", "kirli_dosya": None}
    try:
        head = subprocess.run(["git", "-C", str(DEPO), "rev-parse", "HEAD"],
                              capture_output=True, text=True, timeout=20)
        if head.returncode == 0:
            bilgi["head"] = head.stdout.strip()
        st = subprocess.run(["git", "-C", str(DEPO), "status", "--porcelain"],
                            capture_output=True, text=True, timeout=60, encoding="utf-8")
        if st.returncode == 0:
            satirlar = [s for s in st.stdout.splitlines() if s.strip()]
            bilgi["durum"] = "temiz" if not satirlar else "kirli"
            bilgi["kirli_dosya"] = len(satirlar)
    except Exception as e:  # git yoksa
        bilgi["hata"] = str(e)[:200]
    return bilgi


# ----------------------------------------------------------------------------- morfoloji
def morph_oku(yol, duzeltme):
    """morph.txt → {(s,a): {k: [segment, ...]}}; morph_duzeltme üst katmanı uygulanır."""
    duz = {}
    for d in duzeltme.get("duzeltmeler", []):
        duz[d["token"]] = d
    satir_say = 0
    kelimeler = defaultdict(lambda: defaultdict(list))
    uygulanan = {}
    with open(yol, encoding="utf-8") as f:
        for satir in f:
            satir = satir.rstrip("\n").rstrip("\r")
            if not satir:
                continue
            satir_say += 1
            p = satir.split("\t")
            if len(p) < 4:
                raise TestHatasi(f"morph.txt bozuk satır {satir_say}: {satir[:80]}")
            anahtar, yuzey, kaba, ozel = p[0], p[1], p[2], p[3]
            s, a, k, g = (int(x) for x in anahtar.split(":"))
            d = duz.get(anahtar)
            if d:
                if d["yaz"].startswith("(segment yok)"):
                    uygulanan[anahtar] = d
                    continue  # boş segment: üst katman siliyor
                kutu = "|" + ozel + "|"
                cikar = d["cikar"] if d["cikar"].startswith("|") else "|" + d["cikar"]
                yaz = d["yaz"] if d["yaz"].startswith("|") else "|" + d["yaz"]
                if not cikar.endswith("|"):
                    cikar += "|"
                if not yaz.endswith("|"):
                    yaz += "|"
                if cikar in kutu:
                    kutu = kutu.replace(cikar, yaz, 1)
                    ozel = kutu.strip("|")
                    uygulanan[anahtar] = d
            ozellik = ozel.split("|") if ozel else []
            kok = lem = None
            kalan = []
            for o in ozellik:
                if o.startswith("ROOT:"):
                    kok = nfc(o[5:])
                elif o.startswith("LEM:"):
                    lem = nfc(o[4:])
                elif o:
                    kalan.append(o)
            rol = "o" if "PREF" in ozellik else ("s" if "SUFF" in ozellik else "g")
            kelimeler[(s, a)][k].append({
                "y": nfc(yuzey), "kaba": kaba, "oz": kalan, "kok": kok, "lem": lem,
                "rol": rol, "id": anahtar,
            })
    return satir_say, kelimeler, uygulanan


def kelime_ozet(segler):
    kok = next((x["kok"] for x in segler if x["kok"]), None)
    govde = [x for x in segler if x["rol"] == "g"]
    lem = None
    for x in govde:
        if x["lem"]:
            lem = x["lem"]
            break
    return kok, lem


# ----------------------------------------------------------------------------- Diyanet
def diyanet_cozumle(ham_bayt):
    """alquran.cloud /v1/quran/tr.diyanet yanıtını {"s:a": metin} sözlüğüne çevirir."""
    d = json.loads(ham_bayt.decode("utf-8-sig"))
    if d.get("code") != 200 or "data" not in d:
        raise TestHatasi(f"Diyanet yanıtı beklenen biçimde değil (code={d.get('code')})")
    data = d["data"]
    baski = (data.get("edition") or {}).get("identifier")
    ayetler = {}
    for sure in data["surahs"]:
        for ay in sure["ayahs"]:
            ayetler[f"{sure['number']}:{ay['numberInSurah']}"] = ay["text"].strip()
    return baski, ayetler


def diyanet_kaydet(ham_bayt, kaynak_url, not_=None):
    baski, ayetler = diyanet_cozumle(ham_bayt)
    kayit = {
        "_meta": {
            "url": kaynak_url,
            "baski": baski or DIYANET_BASKI,
            "beklenen_baski": DIYANET_BASKI,
            "indirme_tarihi": _dt.datetime.now().astimezone().isoformat(timespec="seconds"),
            "sha256": hashlib.sha256(ham_bayt).hexdigest(),
            "ayet": len(ayetler),
            "telif": "Diyanet metni yalnız bu makinede kalır; depoya girmez.",
        },
        "ayetler": ayetler,
    }
    if not_:
        kayit["_meta"]["not"] = not_
    yaz_json(YEREL / "diyanet.json", kayit)
    return kayit


def diyanet_indir(zaman_asimi=60):
    print(f"Diyanet meali indiriliyor: {DIYANET_URL}")
    istek = urllib.request.Request(DIYANET_URL, headers={"User-Agent": "kuran-okuyucu-yerel/1"})
    with urllib.request.urlopen(istek, timeout=zaman_asimi) as yanit:
        ham = yanit.read()
    kayit = diyanet_kaydet(ham, DIYANET_URL)
    print(f"  {kayit['_meta']['ayet']} ayet → {YEREL / 'diyanet.json'}")
    return kayit


def diyanet_test(diyanet, sure_sayilari):
    """Diyanet varsa 6236 ayet ve sûre başına sayılar tutmalı."""
    ay = diyanet["ayetler"]
    if len(ay) != 6236:
        raise TestHatasi(f"Diyanet: {len(ay)} ayet (beklenen 6236)")
    say = Counter(int(k.split(":")[0]) for k in ay)
    for s, n in sure_sayilari.items():
        if say.get(s) != n:
            raise TestHatasi(f"Diyanet: sûre {s} {say.get(s)} ayet (beklenen {n})")
    bos = [k for k, v in ay.items() if not v]
    if bos:
        raise TestHatasi(f"Diyanet: boş ayet {bos[:10]}")


def diyanet_site(sure_sayilari, sessiz=False):
    """yerel/diyanet.json → site/veri/diyanet.json (test + meta). Yoksa site dosyasını kaldırır."""
    kaynak = YEREL / "diyanet.json"
    hedef = VERI / "diyanet.json"
    if not kaynak.exists():
        if hedef.exists():
            hedef.unlink()
        return None
    d = oku_json(kaynak)
    diyanet_test(d, sure_sayilari)
    yaz_json(hedef, d)
    if not sessiz:
        print(f"  Diyanet: {len(d['ayetler'])} ayet, test geçti → site/veri/diyanet.json")
    return d["_meta"]


# ----------------------------------------------------------------------------- katmanlar
KATMAN_DURUM = {"bekliyor", "aday", "reddedildi"}
KATMAN_ETIKET = {"okurken fark edildi", "aranırken bulundu"}


def katmanlari_topla():
    """katmanlar/*.json dosyalarını doğrular ve site/veri/katmanlar.json'a toplar."""
    liste, hatalar = [], []
    if KATMAN_DIZIN.exists():
        for yol in sorted(KATMAN_DIZIN.glob("*.json")):
            try:
                d = oku_json(yol)
                eksik = [a for a in ("kart", "uzman", "durum", "etiket", "ayetler") if a not in d]
                if eksik:
                    raise ValueError(f"eksik alan: {eksik}")
                if d["durum"] not in KATMAN_DURUM:
                    raise ValueError(f"durum '{d['durum']}' geçersiz ({sorted(KATMAN_DURUM)})")
                if d["etiket"] not in KATMAN_ETIKET:
                    raise ValueError(f"etiket '{d['etiket']}' geçersiz ({sorted(KATMAN_ETIKET)})")
                if not isinstance(d["ayetler"], dict):
                    raise ValueError("ayetler bir sözlük olmalı: {\"2:255\": \"not\"}")
                for k in d["ayetler"]:
                    if not re.fullmatch(r"\d{1,3}:\d{1,3}", k):
                        raise ValueError(f"ayet anahtarı geçersiz: {k}")
                d = dict(d)
                d["_dosya"] = yol.name
                liste.append(d)
            except Exception as e:
                hatalar.append({"dosya": yol.name, "hata": str(e)})
    yaz_json(VERI / "katmanlar.json", {"katmanlar": liste, "hatalar": hatalar})
    for h in hatalar:
        print(f"  UYARI katman {h['dosya']}: {h['hata']}")
    return liste, hatalar


# ----------------------------------------------------------------------------- kök notları (ekip notu)
NOT_ALANLARI = {"ozet", "uzmanlar", "etiket", "tarih", "kaynak"}


def site_kokleri():
    """Üretilmiş indeks.json'daki kök kümesi (yoksa None → kök denetimi atlanır)."""
    yol = VERI / "indeks.json"
    if not yol.exists():
        return None
    try:
        return set(oku_json(yol)["kok"])
    except Exception:
        return None


def kok_notlari_topla(gecerli_kokler=None):
    """notlar/kok_notlari.json → site/veri/kok_notlari.json.

    Dosya yoksa boş not kümesi yazılır (site "henüz ekip notu yok" der). Biçimi bozuk kayıtlar atlanır ve
    hatalar listesine yazılır; öbür notlar yine görünür. Not içeriği yorumdur, ölçüm değildir.
    """
    notlar, hatalar, meta = {}, [], {}
    if KOK_NOTLARI.exists():
        try:
            ham = oku_json(KOK_NOTLARI)
        except Exception as e:
            ham = {}
            hatalar.append({"kok": "(dosya)", "hata": f"JSON okunamadı: {e}"})
        if not isinstance(ham, dict):
            hatalar.append({"kok": "(dosya)", "hata": "kök düzeyinde sözlük bekleniyordu"})
            ham = {}
        meta = ham.get("_meta", {}) if isinstance(ham.get("_meta", {}), dict) else {}
        for kok, v in ham.items():
            if kok.startswith("_"):
                continue
            k = nfc(kok)
            try:
                if not isinstance(v, dict):
                    raise ValueError("kayıt bir sözlük olmalı")
                if not isinstance(v.get("ozet"), str) or not v["ozet"].strip():
                    raise ValueError("'ozet' (metin) zorunlu")
                uz = v.get("uzmanlar", {})
                if not isinstance(uz, dict) or not all(isinstance(x, str) for x in uz.values()):
                    raise ValueError("'uzmanlar' {uzman: metin} sözlüğü olmalı")
                kaynak = v.get("kaynak", [])
                if isinstance(kaynak, str):
                    kaynak = [kaynak]
                if gecerli_kokler is not None and k not in gecerli_kokler:
                    raise ValueError("kök, kök envanterinde / morph'ta yok (NFC ile kopyalanmalı)")
                notlar[k] = {
                    "ozet": v["ozet"].strip(),
                    "uzmanlar": {a: b.strip() for a, b in uz.items() if b.strip()},
                    "etiket": v.get("etiket") or "yorum · aday",
                    "tarih": v.get("tarih", ""),
                    "kaynak": [str(x) for x in kaynak],
                    "fazla_alan": sorted(set(v) - NOT_ALANLARI),
                }
            except Exception as e:
                hatalar.append({"kok": kok, "hata": str(e)})
    yaz_json(VERI / "kok_notlari.json", {"_meta": meta, "notlar": notlar, "hatalar": hatalar,
                                        "dosya_var": KOK_NOTLARI.exists()})
    for h in hatalar:
        print(f"  UYARI kök notu {h['kok']}: {h['hata']}")
    return notlar, hatalar


# ----------------------------------------------------------------------------- yardımcılar
def okuma_bolumle(mercek):
    """mercek metnini satır başı işaretlerine göre böler."""
    bolum = []  # [isaret, metin]
    for satir in (mercek or "").split("\n"):
        if not satir.strip():
            continue
        m = re.match(r"^(◇|◈[KBDA])\s*(?:—\s*)?", satir)
        if m:
            bolum.append([m.group(1), satir[m.end():].strip()])
        elif bolum:
            bolum[-1][1] += "\n" + satir.strip()
        else:
            bolum.append(["not", satir.strip()])
    return bolum


EK_ALANLAR_OLCUM = {"fail_olcumu", "sulta_olcumu", "olcum_notu", "ucluk_envanteri"}
EK_ALANLAR_ATLA = {"ar", "meal", "olcum", "mercek", "dikey", "cipa", "esma"}


def ek_alanlar(av):
    ek = []
    for k, v in av.items():
        if k in EK_ALANLAR_ATLA or k.startswith("_"):
            continue
        tur = "olcum" if k in EK_ALANLAR_OLCUM else "yorum"
        if not isinstance(v, str):
            v = json.dumps(v, ensure_ascii=False, indent=1)
        ek.append([k, tur, v])
    return ek


def kararlari_topla(girdi):
    harita = defaultdict(list)
    for ad in ("e2", "e4", "e4b"):
        d = girdi[ad]
        md = d.get("_meta", {}).get("karar", "")
        for oge, v in d.items():
            if oge.startswith("_") or not isinstance(v, dict):
                continue
            for deg in v.get("degisiklik", []) or []:
                if isinstance(deg, dict) and deg.get("ayet"):
                    harita[deg["ayet"]].append({
                        "dosya": ad, "md": md, "oge": oge, "karar": v.get("karar"),
                        "secim": v.get("secim", ""), "gerekce": v.get("gerekce", ""),
                        "eski": deg.get("eski", ""), "yeni": deg.get("yeni", ""),
                    })
    d = girdi["e2c"]
    md = d.get("_meta", {}).get("karar", "")
    for deg in d.get("degisiklik", []):
        harita[deg["ayet"]].append({
            "dosya": "e2c", "md": md, "oge": "", "karar": "değişiklik (e2c turu)",
            "secim": "", "gerekce": "", "eski": deg.get("eski", ""), "yeni": deg.get("yeni", ""),
        })
    return harita


def hitap_kelimeleri(kelimeler):
    """Hitap kalıpları: VOC segmentli kelime; أَيّ içeriyorsa sonraki kelime (münâdâ, ör. الناس / الذين);
    يَٰبَنِىٓ ءَادَمَ: VOC + بُنَىّ ise sonraki kelime آدَم ise o da."""
    ayy = nfc("أَيّ")
    buny = nfc("بُنَىّ")
    adem = nfc("آدَم")
    sonuc = []
    for (s, a), kd in kelimeler.items():
        ks = sorted(kd)
        for i, k in enumerate(ks):
            segler = kd[k]
            if not any("VOC" in x["oz"] for x in segler):
                continue
            sonuc.append(f"{s}:{a}:{k}")
            lemler = {x["lem"] for x in segler}
            if i + 1 < len(ks):
                sonraki = kd[ks[i + 1]]
                _, slem = kelime_ozet(sonraki)
                if ayy in lemler:
                    sonuc.append(f"{s}:{a}:{ks[i + 1]}")
                elif buny in lemler and slem == adem:
                    sonuc.append(f"{s}:{a}:{ks[i + 1]}")
    return sorted(set(sonuc), key=lambda x: tuple(int(t) for t in x.split(":")))


# ----------------------------------------------------------------------------- ana üretim
def uret(diyanet_kur=True):
    t0 = _dt.datetime.now().astimezone()
    print(f"Kur'an okuyucu veri üretici {SURUM}")
    print(f"  depo: {DEPO}")
    yollar = {ad: DEPO / yol for ad, yol in GIRDILER.items()}
    for ad, yol in yollar.items():
        if not yol.exists():
            raise TestHatasi(f"girdi bulunamadı: {GIRDILER[ad]}")

    girdi = {}
    for ad, yol in yollar.items():
        if ad == "morph":
            continue
        girdi[ad] = oku_json(yol)

    # --- morfoloji + düzeltme
    satir_say, kelimeler, uygulanan = morph_oku(yollar["morph"], girdi["morph_duzeltme"])
    testler = []

    def test(ad, kosul, ayrinti):
        testler.append({"test": ad, "gecti": bool(kosul), "ayrinti": ayrinti})
        print(f"  [{'GEÇTİ' if kosul else 'DÜŞTÜ'}] {ad}: {ayrinti}")

    test("morph.txt satır sayısı", satir_say == 130030, f"{satir_say} (beklenen 130030)")

    kv = girdi["kuran_veri"]
    sureler = kv["sureler"]
    sure_sayilari = {s["no"]: len(s["ayetler"]) for s in sureler}
    toplam = sum(sure_sayilari.values())
    test("sûre sayısı", len(sureler) == 114, f"{len(sureler)} (beklenen 114)")
    test("ayet sayısı (kuran_veri)", toplam == 6236, f"{toplam} (beklenen 6236)")
    morph_sure = Counter(s for (s, a) in kelimeler)
    morph_ayet = defaultdict(set)
    for (s, a) in kelimeler:
        morph_ayet[s].add(a)
    uyumsuz = [s for s, n in sure_sayilari.items() if len(morph_ayet.get(s, ())) != n]
    test("sûre başına ayet sayıları morph ile tutarlı", not uyumsuz,
         "tutarlı" if not uyumsuz else f"uyumsuz sûreler: {uyumsuz}")
    test("morph_duzeltme uygulandı", len(uygulanan) == len(girdi["morph_duzeltme"]["duzeltmeler"]),
         f"{len(uygulanan)}/{len(girdi['morph_duzeltme']['duzeltmeler'])} kayıt")

    # --- okuma metni: aralık anahtarlarını aç
    om = girdi["okuma_metni"]
    okuma = {}
    birlesik = {}
    aralik_listesi = []
    for s_ad, sv in om.items():
        if not s_ad.isdigit():
            continue
        for anahtar, av in sv.items():
            if anahtar.startswith("_") or not isinstance(av, dict):
                continue
            m = re.fullmatch(r"(\d+):(\d+)-(\d+)", anahtar)
            if m:
                s, a1, a2 = int(m.group(1)), int(m.group(2)), int(m.group(3))
                aralik_listesi.append(anahtar)
                for a in range(a1, a2 + 1):
                    okuma[f"{s}:{a}"] = av
                    birlesik[f"{s}:{a}"] = anahtar
            else:
                okuma[anahtar] = av
    tum_ayetler = [f"{s['no']}:{a['no']}" for s in sureler for a in s["ayetler"]]
    meal_eksik = [k for k in tum_ayetler if not (okuma.get(k) or {}).get("meal")]
    fazla = sorted(set(okuma) - set(tum_ayetler))
    test("okuma_metni aralık açıldı", len(aralik_listesi) == 2,
         f"aralık anahtarları: {aralik_listesi}")
    # Eksik meal sayfayı durdurmaz (sayfada "meal yok" görünür); sayı rapora yazılır.
    print(f"  [BİLGİ] öneri meal eksik ayet: {len(meal_eksik)}"
          + (f" → {meal_eksik[:30]}" if meal_eksik else ""))
    test("okuma_metni fazlalık anahtar yok", not fazla, f"fazla: {fazla[:10]}" if fazla else "yok")

    # --- Diyanet (varsa)
    diyanet_meta = None
    if diyanet_kur:
        try:
            diyanet_meta = diyanet_site(sure_sayilari)
            if diyanet_meta:
                test("Diyanet 6236 ayet ve sûre sayıları", True, "tutarlı")
            else:
                print("  [BİLGİ] Diyanet meali yok (yerel/diyanet.json) — site 'indirilmedi' gösterecek")
        except TestHatasi as e:
            test("Diyanet 6236 ayet ve sûre sayıları", False, str(e))

    # --- kök envanteri morph ile
    kok_env = girdi["kok_envanteri"]
    morph_kokler = set()
    for kd in kelimeler.values():
        for segler in kd.values():
            for x in segler:
                if x["kok"]:
                    morph_kokler.add(x["kok"])
    env_kokler = {nfc(k) for k in kok_env}
    env_disi = sorted(env_kokler - morph_kokler)
    test("kök envanteri morph kökleriyle örtüşüyor", not env_disi,
         f"{len(env_kokler)} kök" + (f"; morph'ta olmayan: {env_disi[:10]}" if env_disi else ""))

    dusen = [t for t in testler if not t["gecti"]]
    if dusen:
        raise TestHatasi("testler düştü: " + "; ".join(f"{t['test']} ({t['ayrinti']})" for t in dusen))

    # --- yardımcı tablolar
    kok_tr = {nfc(k): v for k, v in girdi["kok_turkce"].items()}
    gloss = girdi["gloss2_v2"]
    rab = {k: v for k, v in girdi["rab_gonderge"].items() if not k.startswith("_")}
    kararlar = kararlari_topla(girdi)
    defter = {f"{d['k'][0]}:{d['k'][1]}": d for d in girdi["defter"]}

    # --- dizinler
    kok_dizin = defaultdict(list)
    lem_dizin = defaultdict(list)
    lem_kok = {}

    VERI.mkdir(parents=True, exist_ok=True)
    for eski in VERI.glob("s[0-9][0-9][0-9].json"):
        eski.unlink()

    ayet_kokleri = {}                    # "s:a" -> set(kök)
    kok_gloss = defaultdict(Counter)     # kök -> gloss2_v2 token glossu sayımı
    lem_gloss = defaultdict(Counter)
    arama = []  # [anahtar, arapça, öneri meal]
    hizalama_dusen = []
    for su in sureler:
        s = su["no"]
        ayet_cikti = []
        for ay in su["ayetler"]:
            a = ay["no"]
            anahtar = f"{s}:{a}"
            kd = kelimeler[(s, a)]
            ks = sorted(kd)
            # görüntü belirteçleri (kuran_veri) — kelimelerle hizala
            metin = ay["ar"].replace("\ufeff", "").strip()
            parcalar = metin.split()
            kelime_parca = [p for p in parcalar if not DURAK.match(p)]
            if a == 1 and s != 1 and len(kelime_parca) == len(ks) + 4:
                # besmele ayete yapışık gelmiş: ayırıyoruz (sûre başında ayrıca gösterilir)
                say = 0
                kes = 0
                for i, p in enumerate(parcalar):
                    if not DURAK.match(p):
                        say += 1
                    if say == 4:
                        kes = i + 1
                        break
                parcalar = parcalar[kes:]
                kelime_parca = [p for p in parcalar if not DURAK.match(p)]
            hizali = len(kelime_parca) == len(ks)
            if not hizali:
                hizalama_dusen.append(anahtar)
            w = []
            t = []
            if hizali:
                i = 0
                for p in parcalar:
                    if DURAK.match(p):
                        t.append(p)
                    else:
                        t.append(i)
                        i += 1
            else:
                t = list(range(len(ks)))
            gl = {g[0]: g for g in gloss.get(anahtar, [])}
            for i, k in enumerate(ks):
                segler = kd[k]
                kok, lem = kelime_ozet(segler)
                wid = f"{s}:{a}:{k}"
                yuzey = nfc(kelime_parca[i]) if hizali else "".join(x["y"] for x in segler)
                duz = [uygulanan[x["id"]] for x in segler if x["id"] in uygulanan]
                # silinmiş segment de işaretlensin
                for kk, dd in uygulanan.items():
                    if kk.startswith(wid + ":") and dd["yaz"].startswith("(segment yok)") and dd not in duz:
                        duz.append(dd)
                g = gl.get(k)
                w.append([
                    yuzey,
                    [[x["y"], x["kaba"], "|".join(x["oz"]), x["rol"], x["lem"] or "", x["kok"] or ""] for x in segler],
                    kok or "",
                    lem or "",
                    g[3] if g else "",
                    [{"neden": d["neden"], "kaynak": d.get("kaynak", ""), "cikar": d["cikar"], "yaz": d["yaz"]}
                     for d in duz],
                ])
                if kok:
                    kok_dizin[kok].append(wid)
                    ayet_kokleri.setdefault(anahtar, set()).add(kok)
                    if g and g[3]:
                        kok_gloss[kok][g[3].strip()] += 1
                if lem:
                    lem_dizin[lem].append(wid)
                    if g and g[3]:
                        lem_gloss[lem][g[3].strip()] += 1
                    if kok and lem not in lem_kok:
                        lem_kok[lem] = kok
            av = okuma.get(anahtar) or {}
            df = defter.get(anahtar, {})
            kayit = {
                "a": a,
                "t": t,
                "w": w,
                "meal": av.get("meal") or "",
                "olcum": av.get("olcum") or "",
                "mercek": okuma_bolumle(av.get("mercek")),
                "dikey": av.get("dikey") or "",
                "cipa": av.get("cipa"),
                "esma": av.get("esma"),
                "ek": ek_alanlar(av),
                "karar": kararlar.get(anahtar, []),
                "d": {"n": df.get("n", len(ks)), "bask": df.get("bask"), "sah": df.get("sah", {}),
                      "ilt": df.get("ilt", 0)},
            }
            if anahtar in birlesik:
                kayit["birlesik"] = birlesik[anahtar]
            if not hizali:
                kayit["hizalama"] = "kuran_veri ile morph kelime sayısı tutmadı; morph yüzeyleri gösteriliyor"
            ayet_cikti.append(kayit)
            arama.append([anahtar, nfc(" ".join(w_[0] for w_ in w)), av.get("meal") or ""])
        besmele = su.get("besmele") if s not in (1, 9) else None
        yaz_json(VERI / f"s{s:03d}.json", {
            "no": s, "ad": su["ad"], "ad_tr": su.get("ad_tr"), "ad_latin": su.get("ad_latin"),
            "ayet_sayisi": len(su["ayetler"]), "besmele": besmele, "ayetler": ayet_cikti,
        })

    # --- dizin dosyası
    lafiz_n = len(lem_dizin.get(LAFIZ, []))
    alt, ust = lafiz_n / 4, lafiz_n * 4
    havuz = sorted([l for l, v in lem_dizin.items() if l != LAFIZ and alt <= len(v) <= ust],
                   key=lambda l: (-len(lem_dizin[l]), l))
    rnd = random.Random(0)
    sirali = havuz[:]
    rnd.shuffle(sirali)
    hitap = hitap_kelimeleri(kelimeler)

    indeks = {
        "kok": {k: {"tr": kok_tr.get(k, ""), "w": v} for k, v in kok_dizin.items()},
        "lem": {k: {"kok": lem_kok.get(k, ""), "w": v} for k, v in lem_dizin.items()},
        "kok_liste": sorted(env_kokler),
        "merkez": {
            "lafiz": LAFIZ,
            "rab": {k: v.get("gonderge", "") for k, v in rab.items()},
            "rab_meta": girdi["rab_gonderge"].get("_meta", {}),
            "hitap": hitap,
            "hitap_kural": "morph VOC segmentli kelime; kelimede أَيّ varsa sonraki kelime (münâdâ: الناس / الذين vb.); "
                           "VOC + بُنَىّ ve sonraki kelime آدَم ise o da (يَٰبَنِىٓ ءَادَمَ).",
            "rastgele": {
                "havuz": sirali, "tohum": 0, "lafiz_kelime": lafiz_n,
                "aralik": [round(alt), round(ust)],
                "kural": "lafızdan başka, korpustaki kelime sayısı lafzın ¼'ü ile 4 katı arasındaki tüm lemmalar; "
                         "Python random.Random(0).shuffle ile sabit sıra",
            },
        },
        "sureler": [{"no": s["no"], "ad": s["ad"], "ad_tr": s.get("ad_tr"), "n": len(s["ayetler"])}
                    for s in sureler],
    }
    yaz_json(VERI / "indeks.json", indeks)
    yaz_json(VERI / "arama.json", {"ayetler": arama})

    # --- kök / lemma profili ("Genel bakış"; betimleme, Kur'an içi)
    profil, profil_test = profil_uret(kok_dizin, lem_dizin, lem_kok, ayet_kokleri, kok_gloss, lem_gloss)
    yaz_json(VERI / "profil.json", profil)
    for ad, kosul, ayrinti in profil_test:
        test(ad, kosul, ayrinti)
    dusen = [t for t in testler if not t["gecti"]]
    if dusen:
        raise TestHatasi("testler düştü: " + "; ".join(f"{t['test']} ({t['ayrinti']})" for t in dusen))

    # --- katmanlar ve kök notları
    katman_liste, katman_hata = katmanlari_topla()
    kok_not, kok_not_hata = kok_notlari_topla(env_kokler | set(kok_dizin))

    # --- köken
    kaynak = {
        "surum": SURUM,
        "uretim": t0.isoformat(timespec="seconds"),
        "git": git_bilgisi(),
        "girdiler": {GIRDILER[ad]: sha256_dosya(yol) for ad, yol in yollar.items()},
        "testler": testler,
        "meal_eksik": meal_eksik,
        "meal_eksik_sayi": len(meal_eksik),
        "birlesik_meal": aralik_listesi,
        "hizalama_kuran_veri_morph": hizalama_dusen,
        "morph_duzeltme": {"uygulanan": len(uygulanan), "meta": girdi["morph_duzeltme"].get("_meta", {})},
        "okuma_metni": {"sema": om.get("sema"), "uyari": om.get("uyari"), "durum": om.get("durum")},
        "kararlar_md": {ad: girdi[ad].get("_meta", {}).get("karar", "") for ad in ("e2", "e2c", "e4", "e4b")},
        "gloss_meta": gloss.get("_meta", {}),
        "nuzul_kullanildi": False,
        "katman_sayisi": len(katman_liste),
        "katman_hatalari": katman_hata,
        "kok_notu_sayisi": len(kok_not),
        "kok_notu_hatalari": kok_not_hata,
        "kok_notlari_dosya": str(KOK_NOTLARI.relative_to(DEPO)).replace("\\", "/"),
        "profil_kurali": PROFIL_KURALI,
    }
    yaz_json(VERI / "kaynak.json", kaynak)

    boyut = sum(p.stat().st_size for p in VERI.glob("*.json"))
    print(f"  hizalama (kuran_veri↔morph) düşen ayet: {hizalama_dusen}")
    print(f"  rastgele eşleşik havuz: {len(havuz)} lemma (lafız {lafiz_n} kelime)")
    print(f"  hitap kelimesi: {len(hitap)}")
    print(f"  site/veri: {boyut / 1e6:.1f} MB, {len(list(VERI.glob('*.json')))} dosya")
    print("Bitti.")
    return kaynak


PROFIL_KURALI = {
    "dagilim": "sûre başına: kökü/lemmayı içeren ayet sayısı ve kelime sayısı (morph.txt + morph_duzeltme); "
               "grafikte ayet ÷ sûrenin ayet sayısı",
    "gloss": "gloss2_v2.json token glossları (o kök/lemmanın kelimelerinde) sıklık sırası, ilk 8; "
             "gloss2_v2 6214 ayeti kapsar",
    "birlikte": "aynı ayette en az bir kez birlikte geçtiği kökler; değer = ortak ayet sayısı; ilk 8; "
                "birlikte geçiş ilişki demek değildir",
    "lemmalar": "kökün altındaki lemmalar ve kelime sayıları",
}
GLOSS_ILK = 8
BIRLIKTE_ILK = 8


def _sure_dagilim(wlist):
    ayet = defaultdict(set)
    kel = Counter()
    for wid in wlist:
        s, a, _ = wid.split(":")
        ayet[int(s)].add(int(a))
        kel[int(s)] += 1
    return [[s, len(ayet[s]), kel[s]] for s in sorted(ayet)]


def _birlikte(ayetler, ayet_kokleri, haric):
    say = Counter()
    for k in ayetler:
        for x in ayet_kokleri.get(k, ()):
            if x not in haric:
                say[x] += 1
    return [[x, n] for x, n in sorted(say.items(), key=lambda t: (-t[1], t[0]))[:BIRLIKTE_ILK]]


def profil_uret(kok_dizin, lem_dizin, lem_kok, ayet_kokleri, kok_gloss, lem_gloss):
    """Kök ve lemma başına betimleyici profil. Yorum içermez; yalnız sayım."""
    kok_lem = defaultdict(Counter)
    # lemma → kök eşlemesi kelime düzeyinde (aynı lemma farklı kökle etiketlenmiş olabilir)
    wid_kok = {}
    for kok, wl in kok_dizin.items():
        for wid in wl:
            wid_kok[wid] = kok
    for lem, wl in lem_dizin.items():
        for wid in wl:
            k = wid_kok.get(wid)
            if k:
                kok_lem[k][lem] += 1

    def ayetleri(wl):
        return sorted({":".join(w.split(":")[:2]) for w in wl})

    kok_p, lem_p = {}, {}
    for kok, wl in kok_dizin.items():
        ay = ayetleri(wl)
        kok_p[kok] = {
            "n": len(wl), "ay": len(ay), "d": _sure_dagilim(wl),
            "lem": [[l, n] for l, n in sorted(kok_lem[kok].items(), key=lambda t: (-t[1], t[0]))],
            "gl": kok_gloss[kok].most_common(GLOSS_ILK),
            "gl_kapsam": sum(kok_gloss[kok].values()),
            "bk": _birlikte(ay, ayet_kokleri, {kok}),
        }
    for lem, wl in lem_dizin.items():
        ay = ayetleri(wl)
        kok = lem_kok.get(lem, "")
        lem_p[lem] = {
            "n": len(wl), "ay": len(ay), "d": _sure_dagilim(wl), "kok": kok,
            "gl": lem_gloss[lem].most_common(GLOSS_ILK),
            "gl_kapsam": sum(lem_gloss[lem].values()),
            "bk": _birlikte(ay, ayet_kokleri, {kok} if kok else set()),
        }
    # tutarlılık testleri
    test = []
    bozuk = [k for k, p in kok_p.items() if sum(x[2] for x in p["d"]) != p["n"] or sum(x[1] for x in p["d"]) != p["ay"]]
    test.append(("profil: kök dağılımı toplamları tutarlı", not bozuk,
                 f"{len(kok_p)} kök" + (f"; tutmayan: {bozuk[:5]}" if bozuk else "")))
    bozuk = [k for k, p in kok_p.items() if sum(n for _, n in p["lem"]) > p["n"]]
    test.append(("profil: lemma sayıları kök sayısını aşmıyor", not bozuk,
                 "tutarlı" if not bozuk else f"aşan: {bozuk[:5]}"))
    bozuk = [k for k, p in lem_p.items() if sum(x[2] for x in p["d"]) != p["n"]]
    test.append(("profil: lemma dağılımı toplamları tutarlı", not bozuk,
                 f"{len(lem_p)} lemma" + (f"; tutmayan: {bozuk[:5]}" if bozuk else "")))
    return {"kok": kok_p, "lem": lem_p, "kural": PROFIL_KURALI}, test


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Kur'an okuyucu site verisi üretici")
    ap.add_argument("--diyanet", action="store_true", help="Diyanet mealini indir (internet gerekir)")
    ap.add_argument("--diyanet-dosya", help="önceden indirilmiş alquran.cloud JSON yanıtını içe al")
    ap.add_argument("--katmanlar", action="store_true", help="yalnız katmanları yeniden topla")
    ap.add_argument("--yalniz-diyanet", action="store_true", help="indir/içe al, site verisini yeniden üretme")
    arg = ap.parse_args(argv)
    try:
        if arg.katmanlar:
            katmanlari_topla()
            kok_notlari_topla(site_kokleri())
            return 0
        if arg.diyanet:
            diyanet_indir()
        elif arg.diyanet_dosya:
            yol = Path(arg.diyanet_dosya)
            diyanet_kaydet(yol.read_bytes(), f"dosya:{yol.name}", not_="elle içe alındı")
            print(f"  içe alındı → {YEREL / 'diyanet.json'}")
        if arg.yalniz_diyanet:
            return 0
        uret()
        return 0
    except TestHatasi as e:
        print(f"\nHATA: {e}\nSite verisi ÜRETİLMEDİ.", file=sys.stderr)
        return 1
    except urllib.error.URLError as e:
        print(f"\nHATA: Diyanet indirilemedi: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
