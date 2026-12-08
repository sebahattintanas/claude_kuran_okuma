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
    return {"gonderilen_sha256": sha(veri), "istek_no": istek_no, "model_yanit": yanit.get("model"),
            "durma": yanit.get("stop_reason"), "kullanim": yanit.get("usage"), "metin": metin}


def dogrulama(a):
    kayit = {"tur": "ortam_dogrulama", "zaman_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
             "model_istenen": a.model, "sistem_istemi": None, "yanitlar": []}
    for s in DOGRULAMA_SORULARI:  # her soru ayrı, geçmişsiz çağrı
        r = cagir(a.model, [{"role": "user", "content": s}], maks=500)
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


def yaz(yol, kayit):
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(kayit, f, ensure_ascii=False, indent=2)
    print(f"\nKayıt: {yol}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mod", choices=["dogrulama", "oku"])
    p.add_argument("--model", default="claude-opus-5-5")
    p.add_argument("--cikti", required=True)
    p.add_argument("--talimat")
    p.add_argument("--paket")
    p.add_argument("--maks", type=int, default=16000)
    a = p.parse_args()
    dogrulama(a) if a.mod == "dogrulama" else oku(a)
