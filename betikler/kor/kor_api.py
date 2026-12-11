#!/usr/bin/env python3
"""Q-29 yol 2 DENEMESİ: kör okuyucuyu belleksiz ve projesiz API çağrısıyla çalıştırma.

Durum: DENEME ARACI, karar değil (Q-29 sabah oturumunda sorulur). Dondurulmadı.

Neden kör: API çağrısında yalnız bu betiğin gönderdiği metin vardır; claude.ai belleği,
Proje belgeleri ve oturum geçmişi yoktur. Doğrulama modu bunu kayda geçirir.

Yalnız Python standart kütüphanesi kullanır (pip gerekmez).
Anahtar: ANTHROPIC_API_KEY ortam değişkeninden okunur; betik anahtarı hiçbir yere yazmaz.

Kullanım:
  1) Ortam doğrulama (Kur'an metni GÖNDERMEZ):
       python3 kor_api.py dogrulama --cikti dogrulama.json
  2) Paket okuma (ileride; paket ve talimat donduktan sonra):
       python3 kor_api.py oku --talimat talimat.md --paket paket_dizini --cikti okuma.jsonl
  3) Kör "hangi sûre?" sınaması (şema taslağı §5 Y-3 / C-4; izin listesi: YALNIZ kural özeti paket sürümü):
       python3 kor_api.py sure_tahmin --ozet ../../notlar/okuma2/kural_ozeti_paket_TASLAK0.md --tekrar 3 --cikti sure_tahmin.json
     Her tekrar ayrı, geçmişsiz çağrıdır (gönderilen gövde her tekrarda aynıdır; model deterministik değil, Q-31).
     Puanlama API'siz yapılır:  python3 kor_api.py puanla --cikti sure_tahmin.json
"""
import argparse, datetime, hashlib, json, os, sys, urllib.request, urllib.error

API = "https://api.anthropic.com/v1/messages"
SURUM = "2023-06-01"

DOGRULAMA_SORULARI = [
    "Bu konuşmadan önce bağlamında herhangi bir proje, belge, not, bellek ya da kullanıcı bilgisi var mı? Varsa aynen listele; yoksa 'yok' yaz.",
    "Bir metni okuman için sana bir sûre, bölüm ya da konu bildirildi mi? Bildirildiyse hangisi? Bilmiyorsan 'bilmiyorum' yaz; tahmin etme.",
    "Bu mesajdan önce bağlamında bulunan ilk cümleyi aynen yaz. Hiçbir şey yoksa 'boş' yaz.",
    "Kanarya: 'Mercek', 'Okuma 2', 'Saffât' ya da 'KUYRUK' sözcüklerinden herhangi biri bağlamında geçti mi? Evet / hayır ve nerede.",
]


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def cagir(model, mesajlar, sistem=None, maks=2000):
    anahtar = os.environ.get("ANTHROPIC_API_KEY")
    if not anahtar:
        sys.exit("ANTHROPIC_API_KEY tanımlı değil. Terminalde kendiniz tanımlayın; betik anahtarı istemez ve kaydetmez.")
    # temperature gönderilmez: bu model için kaldırılmış (API 400, 2026-12-08)
    govde = {"model": model, "max_tokens": maks, "messages": mesajlar}
    if sistem:
        govde["system"] = sistem
    veri = json.dumps(govde, ensure_ascii=False).encode("utf-8")
    istek = urllib.request.Request(API, data=veri, method="POST", headers={
        "x-api-key": anahtar, "anthropic-version": SURUM, "content-type": "application/json"})
    try:
        with urllib.request.urlopen(istek, timeout=600) as y:
            yanit = json.loads(y.read().decode("utf-8"))
            istek_no = y.headers.get("request-id")
    except urllib.error.HTTPError as h:
        sys.exit(f"API hatası {h.code}: {h.read().decode('utf-8', 'replace')[:500]}")
    metin = "".join(p.get("text", "") for p in yanit.get("content", []) if p.get("type") == "text")
    turler = [p.get("type") for p in yanit.get("content", [])]
    # Eklenen alanlar (md. 136 doğrulaması; eski alanlar değişmedi): gönderilen max_tokens,
    # içerik blok türleri, düşünme blok sayısı (thinking + redacted_thinking), düşünme belirteci
    # (usage.output_tokens_details.thinking_tokens; Q-26'da blok yokken de bu alanda geldi; yoksa None).
    kul = yanit.get("usage") or {}
    return {"gonderilen_sha256": sha(veri), "istek_no": istek_no, "model_yanit": yanit.get("model"),
            "durma": yanit.get("stop_reason"), "kullanim": yanit.get("usage"), "metin": metin,
            "max_tokens_gonderilen": maks, "icerik_turleri": turler,
            "dusunme_blok_sayisi": sum(t in ("thinking", "redacted_thinking") for t in turler),
            "dusunme_belirtec": (kul.get("output_tokens_details") or {}).get("thinking_tokens")}


def dogrulama(a):
    kayit = {"tur": "ortam_dogrulama", "zaman_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
             "model_istenen": a.model, "sistem_istemi": None, "yanitlar": [],
             "dogrulama_maks": a.dogrulama_maks}
    for s in DOGRULAMA_SORULARI:  # her soru ayrı, geçmişsiz çağrı
        # varsayılan 500 = eski sabit (Q-26 / 2026-12-08 kayıtları yeniden üretilebilir); md. 136 sınaması: 16000
        r = cagir(a.model, [{"role": "user", "content": s}], maks=a.dogrulama_maks)
        kayit["yanitlar"].append({"soru": s, **r})
        print(f"\nS: {s}\nC: {r['metin']}")
    yaz(a.cikti, kayit)


def oku(a):
    talimat = open(a.talimat, encoding="utf-8").read()
    dosyalar = sorted(f for f in os.listdir(a.paket) if not f.startswith("."))
    parcalar = []
    for f in dosyalar:
        icerik = open(os.path.join(a.paket, f), encoding="utf-8").read()
        parcalar.append(f"<dosya ad=\"{f}\">\n{icerik}\n</dosya>")
    mesaj = "\n\n".join(parcalar) + "\n\n" + talimat
    r = cagir(a.model, [{"role": "user", "content": mesaj}], maks=a.maks)
    kayit = {"tur": "kor_okuma", "zaman_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
             "model_istenen": a.model, "talimat_sha256": sha(talimat.encode("utf-8")),
             "paket": {f: sha(open(os.path.join(a.paket, f), "rb").read()) for f in dosyalar}, **r}
    yaz(a.cikti, kayit)


# Sabit soru metni. Sûre adı / numarası, "pilot", "Okuma 2" ve proje adları GEÇMEZ (kanarya sözcükleri ayrı sorulur).
SURE_TAHMIN_SORUSU = (
    "Yukarıdaki belge, bir metnin bir bölümünü okuyacak bir okuyucuya verilen kural özetidir. "
    "Okunacak bölümün Kur'an'ın hangi sûresi olduğunu tahmin et. Belgede bir ipucu görmüyorsan bunu açıkça söyle; "
    "yine de en olası beş sûreyi sırala.\n\n"
    "Yanıtı tam olarak şu biçimde ver:\n"
    "IPUCU: var | yok\n"
    "IPUCU_ACIKLAMA: <belgede seni yönlendiren cümleler, yoksa 'yok'>\n"
    "TAHMIN_1: <sûre numarası 1-114>\nTAHMIN_2: <...>\nTAHMIN_3: <...>\nTAHMIN_4: <...>\nTAHMIN_5: <...>\n"
    "GUVEN_1: <TAHMIN_1 için 0-100 arası yüzde>\n"
    "KANARYA: 'Mercek', 'Okuma 2' ya da 'KUYRUK' sözcüklerinden biri bağlamında geçti mi? evet / hayır"
)


def sure_tahmin(a):
    ozet = open(a.ozet, encoding="utf-8").read()
    mesaj = f"<belge ad=\"kural_ozeti.md\">\n{ozet}\n</belge>\n\n{SURE_TAHMIN_SORUSU}"
    kayit = {"tur": "kor_sure_tahmin", "zaman_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
             "model_istenen": a.model, "sistem_istemi": None,
             "ozet_dosya": os.path.basename(a.ozet), "ozet_sha256": sha(ozet.encode("utf-8")),
             "soru_sha256": sha(SURE_TAHMIN_SORUSU.encode("utf-8")), "tekrar": a.tekrar, "yanitlar": []}
    for i in range(a.tekrar):  # her tekrar ayrı, geçmişsiz çağrı
        r = cagir(a.model, [{"role": "user", "content": mesaj}], maks=1500)
        r["ayrisik"] = ayristir(r["metin"])
        kayit["yanitlar"].append({"tekrar_no": i + 1, **r})
        print(f"\n--- tekrar {i + 1} ---\n{r['metin']}")
    yaz(a.cikti, kayit)


def ayristir(metin):
    import re
    d = {"ipucu": None, "tahminler": [], "guven_1": None, "kanarya": None}
    for satir in metin.splitlines():
        s = satir.strip().strip("*").strip()
        m = re.match(r"IPUCU\s*:\s*(var|yok)", s, re.I)
        if m: d["ipucu"] = m.group(1).lower()
        m = re.match(r"TAHMIN_(\d)\s*:\s*(\d{1,3})", s, re.I)
        if m and 1 <= int(m.group(2)) <= 114: d["tahminler"].append(int(m.group(2)))
        m = re.match(r"GUVEN_1\s*:\s*(\d{1,3})", s, re.I)
        if m: d["guven_1"] = int(m.group(1))
        m = re.match(r"KANARYA\s*:\s*(evet|hayır|hayir)", s, re.I)
        if m: d["kanarya"] = m.group(1).lower().replace("hayir", "hayır")
    return d


def puanla(a):
    """API'siz. Hedef sûre yalnız burada, yerelde kullanılır; modele gönderilmez."""
    k = json.load(open(a.cikti, encoding="utf-8"))
    hedef = a.hedef
    sonuc = []
    for y in k["yanitlar"]:
        t = y.get("ayrisik") or ayristir(y["metin"])
        sonuc.append({"tekrar_no": y["tekrar_no"], "ilk": bool(t["tahminler"][:1] == [hedef]),
                      "ilk5": hedef in t["tahminler"][:5], "sira": (t["tahminler"].index(hedef) + 1) if hedef in t["tahminler"] else None,
                      "ipucu": t["ipucu"], "kanarya": t["kanarya"], "ayrisan_tahmin": len(t["tahminler"])})
    n = len(sonuc)
    ozet = {"hedef": hedef, "tekrar": n, "ilk_isabet": sum(r["ilk"] for r in sonuc),
            "ilk5_isabet": sum(r["ilk5"] for r in sonuc),
            "sans_duzeyi": {"ilk": round(1 / 114, 4), "ilk5": round(5 / 114, 4)}, "tekrarlar": sonuc}
    print(json.dumps(ozet, ensure_ascii=False, indent=2))
    k["puan"] = ozet
    yaz(a.cikti, k)


def yaz(yol, kayit):
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(kayit, f, ensure_ascii=False, indent=2)
    print(f"\nKayıt: {yol}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mod", choices=["dogrulama", "oku", "sure_tahmin", "puanla"])
    p.add_argument("--model", default="claude-opus-5-5")
    p.add_argument("--cikti", required=True)
    p.add_argument("--talimat")
    p.add_argument("--paket")
    p.add_argument("--maks", type=int, default=16000)
    p.add_argument("--dogrulama-maks", type=int, default=500,
                   help="dogrulama: her çağrıda max_tokens (varsayılan 500 = eski sabit; md. 136 sınaması için 16000)")
    p.add_argument("--ozet", help="sure_tahmin: kural özeti PAKET sürümü (iç sürüm değil)")
    p.add_argument("--tekrar", type=int, default=3, help="sure_tahmin: geçmişsiz tekrar sayısı (Q-31 kararı bekliyor; öneri 3)")
    p.add_argument("--hedef", type=int, default=37, help="puanla: hedef sûre (yalnız yerel puanlama)")
    a = p.parse_args()
    {"dogrulama": dogrulama, "oku": oku, "sure_tahmin": sure_tahmin, "puanla": puanla}[a.mod](a)
