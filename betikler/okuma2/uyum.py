#!/usr/bin/env python3
"""Okuma 2 — hizalama (H1–H3) + uyum betiği. SÜRÜM 0.2, DONMAMIŞ TASLAK (dondurma Seviye 3, kullanıcının).
Kaynak: `notlar/ONKAYIT_okuma2_sema_taslak.md` (TASLAK 1.1.5) §4 ve §8 "hizalama (H1–H3) + uyum" satırı; MA2 B–C
(`okuma2_tur2/matematikci.md`), MA3 §1, §3, §5 (`okuma2_tur3/matematikci.md`), MA4 §2; md. 97a (Q-31, MQ31), md. 101b (Q-22),
md. 102 (Q-11 pencere ±3), md. 103b (Q-33 eksik değerler), md. 128 (Q-45–Q-47), md. 133 (Q-49 birincil ölçü sırası),
md. 134 (Q-48: S3, S5, S7, S9 v0.1.1 gibi; S8 PABAK k'si).
v0.1.1 → v0.2 (değişiklik özeti `notlar/okuma2/SEMA_115_UYUM_v02_DEGISIKLIK.md`): (1) md. 133 seçim sırası; (2) md. 134 S8 k tanımı;
(3) tohum akışı belge satırı kodla birebir (denetim `rapor_q48_q49_kart.md` B-10); (4) alan sayısı ≥ 900 ise kullanım hatası (akış çakışması
koruması, B-10); (5) birincil özetine `yaninda` {α, eksik birim} alanı (md. 133 "her zaman yanında").
Uyum bir KESTİRİMDİR: p yok, aile paydasına girmez (taslak §4). Bu betik gerçek okuma verisine henüz koşulmadı; yalnız sentetik
sınaması vardır (`uyum_sinama.py`).

ÇALIŞTIRMA (depo kökünden; PYTHONHASHSEED=0 zorunlu):
  PYTHONHASHSEED=0 python3 betikler/okuma2/uyum.py --kayit A.jsonl B.jsonl [--uc ucA.jsonl ucB.jsonl] --eslem eslem.json \
      --alanlar alanlar.json --muhur muhur.json --evre pilot|tum --tohum 2026,12,8 [--B 10000] [--lemma-kok lk.json] --cikti out.json
Çıkış kodu: 0 = hesaplandı · 2 = önkoşul ihlali (uyum hesaplanmadı; çıktıda gerekçe) · 1 = kullanım / girdi hatası.

GİRDİ SÖZLEŞMESİ (şema JSON'u `okuma2/sema/okuma2.schema.json` henüz yok; betik şunları bekler):
 * --kayit: okuyucu kayıt JSONL'leri (taslak §1: birim başına bir satır, katmanlar alt nesne). Her satırda zorunlu:
     `okuyucu` (dizge), `birim_no` (opak), `kodkitabi_surum`, `sema_surum`, `girdi_sha` (taslak §2 soyağacı; §4 önkoşul);
     isteğe bağlı `tekrar_no` (md. 97a; yoksa 1). `hakem_karar` dolu bir satır varsa uyum HESAPLANMAZ (taslak §4: uyum hakemden önce).
   Alan değerleri `--alanlar` dosyasındaki noktalı yollarla okunur (ör. `anlati.konusan`). Değer düz dizge / sayı / liste olabilir
   ya da {"deger": X, "uretim": "kural"|"el"} nesnesi; `uretim: kural` + `uygulanmaz` = yapısal eksik (md. 103b kural 1).
 * --uc: uç kayıtları (`uc.jsonl`, taslak §3 Uç Kat 2): `okuyucu`, `tekrar_no`?, `birim_no` (uç ikinci kutbun ayetinde yazılır),
     `isaret_token` (`<birim_no>:k`), `isaret_turu`, `kutup_a` / `kutup_b` {`lemma`, `kok`?, `olumsuz`?}, `iliski`, `yon`, `bulus`
     {okuma, konkordans, hafiza}; aynı soyağacı alanları.
 * --eslem: OKUMA BİTTİKTEN SONRA gizli eşlemeden türetilen JSON {birim_no: {"kume": küme_kimliği, "sure": int, "sira": int}}
     (taslak §1 K-2: `birim_no → s:a:k` eşlemesi okuma sonrası). `kume` = pilotta 10 ayetlik blok (18 blok), tüm metinde sûre (MA2 B).
     `sure` + `sira` yalnız uç penceresi (±N ayet, sûre içinde) için kullanılır.
 * --alanlar: alan tanımları listesi (kod kitabı madde 12'den gelir; donmuş kod kitabı yoksa sentetik). Her öğe:
     {"ad", "yol" (dizge ya da dizge listesi → çok değerli küme), "tur": nominal|cok_etiketli|sirali|hizalama,
      "duzey": birim|oge (oge ise "liste" + "anahtar"), "deger_kumesi"?, "pozitif"? (ikili alanda), "kapi"? {"yol", "acik": [...]
      | "icerir": değer}, "olcu"? (birincil ölçüyü açıkça ezmek için: kappa|pabak|alfa)}. `hizalama` türü: "liste", "adres",
      "lemma", "kok"? alanlarıyla öğe hizalaması (MA2 C H1–H3).
 * --muhur: dondurma kaydı {"dosyalar": [{"ad", "sha256"}]}; her --kayit / --uc dosyasının SHA256'sı burada olmalı
     (taslak §4: "iki kod donup hash'lenmeden uyum yok"); ayrıca {"ad": "uyum.py", "sha256": <bu betiğin SHA'sı>} satırı zorunlu
     (taslak §4 sat. 136: "hizalama betiği SHA'sı"); mühürdeki SHA çalışan betikle uyuşmazsa uyum hesaplanmaz.
 * --lemma-kok: isteğe bağlı {lemma: kök}; H3 (kök) için. Kök anahtarları `tablolar/kok_envanteri.json`'dan NFC kopyalanmalıdır.

TANIMLAR (hepsi kaynaklı; kaynağı olmayan seçim "(v0.1 seçimi)" etiketli; md. 128 / 133 / 134 ile karara bağlananlar madde numarasıyla):
 * NFC: bütün dizgeler okunur okunmaz NFC'ye çevrilir; bütün karşılaştırmalar NFC'den sonradır (DN3 C-7; DNy C-7; taslak §4, §8).
 * Nominal: Cohen κ (iki okuyucu), Krippendorff α nominal (≥ 3 okuyucu); yaygınlık uçtaysa PABAK + pozitif / negatif özgül uyum
   (MA2 B; taslak §4 "nominal κ / α (seyrekte PABAK)"). Birincil ölçü seçim sırası, İKİ OKUYUCULU NOMİNAL alanda (md. 133, Q-49
   kullanıcı: "(c) Boş birim ölçüyü değiştirmez"): alan `olcu` > seyrekse PABAK (md. 128a) > κ. Asimetrik eksik birim ölçüyü
   DEĞİŞTİRMEZ; α ve eksik birim sayısı her zaman `birincil.yaninda`'da raporlanır. Üç ve daha fazla okuyucuda ve çok etiketli /
   sıralı alanlarda α birincil (alan `olcu` yoksa). İki okuyucuda α ile κ aynı birimlerden hesaplanır (yalnız iki okuyucunun da
   dolu olduğu birim; denetim B-2): n(α) = n(κ). "Asimetrik eksik birim" (`eksik_veri_birim`) = en az bir okuyucunun dolu, en az
   birinin boş olduğu birim (tek taraflı kural `uygulanmaz`, kapı farkı, `ikincil_bo_eksik` kolunda tek taraflı `belirsiz_okuyucu`,
   satırı olmayan okuyucu); iki okuyucunun da boş olduğu birim sayılmaz (denetim B-3).
   PABAK = (k·Po − 1)/(k − 1). k (md. 134 S8, kullanıcı: "(a′) Bugünkü gibi, S8 sabit") = kod kitabı `deger_kumesi`nin eksik kod
   OLMAYAN değerleri (kol eşlemesinden geçmiş) ∪ o çiftte gözlenen kategoriler; üç eksik kod (`uygulanmaz` / `belirsiz_metin` /
   `belirsiz_okuyucu`, birincil kolda birleşik `belirsiz`) yalnız gözlenirse sayılır; PABAK kod kitabı yazımına göre kaymaz.
   Seyrek (md. 128a): ikili alanda pozitif (ya da azınlık) payı < 0,10 ya da > 0,90; çok kategoride en büyük pay > 0,90.
   Seyrekte birincil ölçü PABAK, κ yanında.
 * Çok etiketli: Krippendorff α, uzaklık 1 − MASI; MASI = Jaccard · M, M = 1 (eşit), 2/3 (biri ötekinin alt kümesi), 1/3
   (kesişir), 0 (ayrık) (MA2 B; taslak §4; Passonneau 2006).
 * Sıralı: Krippendorff α sıralı metrik, sıra `deger_kumesi` sırası (taslak §4). Eksik kodları sıralı ölçekte yer almaz → eksik (md. 134 S6: bilgi, matematiksel zorunluluk).
 * Eksik değerler (md. 103b): kural `uygulanmaz` → yapısal eksik, ölçüye girmez; okuyucunun seçtiği `uygulanmaz` nominal kategori.
   Üç kol: `birincil` (belirsiz_metin + belirsiz_okuyucu → tek "belirsiz"), `ikincil_ayri` (ayrı kategoriler),
   `ikincil_bo_eksik` (`belirsiz_okuyucu` eksik veri). Üçü de raporlanır.
 * Kapı (MA2 A madde 6): kapısı kapalı okuyucunun değeri yapısal eksik; κ yalnız iki okuyucunun da kapıyı açtığı birimlerde.
 * GA: küme bootstrap (kümeler iadeli, B varsayılan 10.000; MA2 B); hem yüzdelik hem BCa (jackknife: bir küme dışarıda; z0 eşitlikleri
   yarım sayar). Birincil GA: pilot → BCa (taslak §4 "Pilotta küme 18 blok … BCa"; MQ31), tüm metin → yüzdelik (MA2 B); alan uyumu ile uç / öğe
   F1'de aynı (md. 134 S3; tüm metinde küme = sûre `--eslem` girdi sözleşmesidir).
   Tohum akışları (v0.2; kodla birebir, denetim B-10; hepsi `np.random.default_rng(liste)`; `sira` = `--alanlar`daki 0 tabanlı alan sırası):
     - alan uyumu, birincil kol: `[*tohum, sira]`; ikincil kollar: `[*tohum, sira, kol_no]` (kol_no 1 = `ikincil_ayri`, 2 = `ikincil_bo_eksik`);
     - kararlılık: `[*tohum, sira, 100 + o_i]` (o_i = okuyucunun sıralı okuyucu listesindeki 0 tabanlı yeri);
     - öğe hizalaması (`tur: hizalama`): `[*tohum, sira, j]` (j = okuyucu çiftinin `itertools.combinations` sırası);
     - uç: `[*tohum, 900 + j, k_no]` (j = okuyucu çifti sırası; k_no 0 = birincil (hafıza hariç), 1 = hafiza, 2 = tümü);
     - H1 koşullu κ (yalnız uç; öğe hizalamasında koşullu alan yok): uç akışından, o akışın F1 bootstrap'ından SONRA, koşullu alan
       sırasıyla (`iliski`, `yon`, `isaret_turu`) her alan için `rng.integers(0, 2**32, size=4)` çekilir (H1 eşleşmesi yoksa çekiliş yok);
       çocuk akış = `default_rng(o dört sayı)`.
     Her akış içinde tek bir küme yeniden örneklem matrisi (W) bütün istatistiklere uygulanır. Akış önekleri ayrışıktır (ikincil kol
     `[sira, kol_no]` ile öğe `[sira, j]` aynı `sira`da birlikte kullanılmaz: öğe alanında kol yoktur); `[*tohum, sira, …]`
     ile `[*tohum, 900 + j, …]` ancak alan sayısı ≥ 901 olursa (`sira` = 900) çakışır → v0.2 ≥ 900'ü kullanım hatası sayar (rc 1; bir alan temkinli). `[…, 3]` ile `[…, 3, 0]`
     numpy'de farklı akıştır.
 * Bant (MA2 B; taslak §4; md. 101b): n < 30 → "bant_yok"; nokta ≥ 0,80 ve birincil GA alt sınırı ≥ 0,67 → "guvenilir";
   nokta ≥ 0,67 → "sinirli" (nokta ≥ 0,80 ama alt < 0,67 durumu da buraya düşer; md. 128b); aksi "guvenilmez".
 * Kararlılık (md. 97a; MQ31): okuyucu başına R tekrar arası α (blok kümeli GA) = K; birim düzeyinde tam eşleşme oranı;
   birincil U = önceden belirlenmiş tekrarlar (`--birincil-tekrar`, varsayılan 1) arası; ikincil U = çoğunluk kodları arası,
   "yukari_yanli" etiketli; Δ = K − U (α ile α; okuyucu başına ayrı; md. 134 S7); K < 0,67 → "kararsiz". Çoğunluk: üç tekrardan en az ikisi
   aynı değeri vermiyorsa (bir ya da iki tekrar boşsa da) eksik (md. 134 S7).
   K'nin GA'sı her evrede blok kümeli BCa (taslak §4 sat. 141); `--birincil-tekrar` bir okuyucuda yoksa önkoşul ihlali (MQ31 "önceden belirlenmiş").
 * Önkoşullar (taslak §4 sat. 136; MA3 §1): aynı birimi okuyan okuyucu / tekrarlarda `kodkitabi_surum` + `girdi_sha` aynı; hizalama betiği
   SHA'sı (bu dosya) mühürde ve çalışan betikle aynı; kod dosyaları mühürde (MA2 D); `hakem_karar` boş (DN3 C-5). Taslaktan SIKI / ek
   şartlar (v0.1 seçimi): `sema_surum` da birim başına aynı; `kodkitabi_surum` bütün kayıtta tek; öğe düzeyinde yinelenen anahtar yok.
 * Uç hizalaması (MA3 §3; taslak §4): H1 aynı `isaret_token` + aynı sırasız lemma çifti; H2 aynı pencere (aynı sûre, |Δsıra| ≤ N,
   N = 3, md. 102 / MA4 §2) + aynı lemma çifti, farklı işaret; H3 aynı pencere + aynı sırasız kök çifti, farklı lemma çifti
   (H3 pencere koşulu md. 128c: sûre içi, pencereli). Öncelik H1 > H2 > H3 (MA2 C; md. 101b); her katta kalanlar arasında Macar eşlemesi
   (en çok eşleşme, sonra en küçük ayet uzaklığı). Uç-F1(H1) = 2·|H1| / (|A| + |B|) birincil; birikimli F1(H1+H2), F1(H1+H2+H3)
   ayrı. `bulus: hafiza` uçları birincil tablodan çıkar, ayrı tabloda (taslak §3 Uç; MA3 §1 kenar kuralının uca uygulanması; md. 134 S5).
   H1 eşleşmelerinde `iliski`, `yon`, `isaret_turu` koşullu κ (MA3 §3 (c)). Eşleşmenin kümesi A tarafının birimidir; bant n = |A| + |B| − |H1| (md. 134 S9 ilk yarı).
 * Öğe hizalaması (`tur: hizalama`; MA2 C): H1 aynı adres + aynı lemma; H2 aynı birim + aynı lemma, farklı token; H3 aynı birim +
   aynı kök, farklı lemma; Macar eşlemesi birim içinde.
UYGULANMAYANLAR (v0.1): `kip` MASI-α token izdüşümü ve söz sınırı F1 (±0, ±1); kenar Dice (kavram_bag); Kat 3 B-cubed F;
`el_ek` Dice; uzunluk tabakası; taban κ (kural ↔ okuyucu; Q-27'ye bağlı); ağırlıklı (tabakalı) uyum (Q-8 ağırlık kuralı yazılmadı).
"""
import sys
sys.dont_write_bytecode = True  # depoda __pycache__ bırakılmaz (denetim Ö2-5)
import argparse, hashlib, itertools, json, math, os, unicodedata
from statistics import NormalDist

import numpy as np

SURUM = "0.2"
EKSIK_KODLAR = ("uygulanmaz", "belirsiz_metin", "belirsiz_okuyucu")
KOLLAR = ("birincil", "ikincil_ayri", "ikincil_bo_eksik")
SOYAGACI_ZORUNLU = ("kodkitabi_surum", "sema_surum", "girdi_sha")
BANT_UST, BANT_ALT, BANT_N = 0.80, 0.67, 30
ND = NormalDist()


# ----------------------------------------------------------------------------- yardımcılar
def sha256_dosya(yol):
    h = hashlib.sha256()
    with open(yol, "rb") as f:
        for p in iter(lambda: f.read(1 << 20), b""):
            h.update(p)
    return h.hexdigest()


def nfc_agac(x, sayac):
    """Bütün dizgeleri (anahtarlar dahil) NFC'ye çevirir; değişen dizge sayısını sayar."""
    if isinstance(x, str):
        y = unicodedata.normalize("NFC", x)
        if y != x:
            sayac[0] += 1
        return y
    if isinstance(x, list):
        return [nfc_agac(e, sayac) for e in x]
    if isinstance(x, dict):
        return {nfc_agac(k, sayac): nfc_agac(v, sayac) for k, v in x.items()}
    return x


def jsonl_oku(yol, sayac):
    satirlar = []
    with open(yol, "r", encoding="utf-8") as f:
        for i, s in enumerate(f, 1):
            s = s.strip()
            if not s:
                continue
            try:
                satirlar.append(nfc_agac(json.loads(s), sayac))
            except json.JSONDecodeError as e:
                raise SystemExit(f"{os.path.basename(yol)}:{i}: JSON hatası: {e}")
    return satirlar


def json_oku(yol, sayac):
    with open(yol, "r", encoding="utf-8") as f:
        return nfc_agac(json.load(f), sayac)


def yol_al(nesne, yol):
    cur = nesne
    for parca in yol.split("."):
        if not isinstance(cur, dict) or parca not in cur:
            return None
        cur = cur[parca]
    return cur


def r6(x):
    if x is None:
        return None
    x = float(x)
    if not math.isfinite(x):
        return None
    return round(x, 6)


def kanonik(v):
    """Değerin sıralanabilir dizge temsili (çok değerli küme için sıralı JSON)."""
    if isinstance(v, frozenset):
        return json.dumps(sorted(v), ensure_ascii=False)
    return v


def deger_metni(e):
    return e if isinstance(e, str) else json.dumps(e, ensure_ascii=False, sort_keys=True)


# ----------------------------------------------------------------------------- eksik değer kolları (md. 103b)
def tek_esle(e, kol, tur):
    e = deger_metni(e)
    if tur == "sirali" and e in EKSIK_KODLAR:
        return None
    if kol == "birincil" and e in ("belirsiz_metin", "belirsiz_okuyucu"):
        return "belirsiz"
    if kol == "ikincil_bo_eksik" and e == "belirsiz_okuyucu":
        return None
    return e


def kol_esle(ham, kol, tur):
    """ham = (deger, kural_mi) ya da None → kol değerinde kanonik değer (None = eksik)."""
    if ham is None:
        return None
    deger, kural = ham
    if deger is None:
        return None
    if tur == "cok_etiketli":
        ogeler = deger if isinstance(deger, list) else [deger]
        ogeler = [o for o in ogeler if o is not None]
        if kural and set(map(deger_metni, ogeler)) == {"uygulanmaz"}:
            return None
        m = [tek_esle(o, kol, tur) for o in ogeler]
        m = frozenset(x for x in m if x is not None)
        return m if m else None
    if isinstance(deger, list):
        raise SystemExit(f"tek değerli alanda liste değer: {deger!r}")
    if kural and deger_metni(deger) == "uygulanmaz":
        return None
    return tek_esle(deger, kol, tur)


def ham_ayir(v):
    if isinstance(v, dict) and "deger" in v:
        return v["deger"], v.get("uretim") == "kural"
    return v, False


# ----------------------------------------------------------------------------- uyum ölçüleri
def masi(a, b):
    if a == b:
        return 1.0
    kes = len(a & b)
    if kes == 0:
        return 0.0
    j = kes / len(a | b)
    m = 2.0 / 3.0 if (a <= b or b <= a) else 1.0 / 3.0
    return j * m


def cakisma_matrisi(birim_degerleri, dizin, V):
    """Tek birimin coincidence katkısı: (cnt cnt^T − diag(cnt)) / (m − 1)."""
    cnt = np.zeros(V)
    for v in birim_degerleri:
        cnt[dizin[v]] += 1
    m = cnt.sum()
    return (np.outer(cnt, cnt) - np.diag(cnt)) / (m - 1)


def alfa_hazirla(birimler, metrik, sira=None):
    """birimler: [(kume_idx, [değerler (None olmayan)])]. Döner: değer listesi, küme başı coincidence (nc × V²), δ (ya da 'sirali')."""
    degerler = sorted({v for _, vs in birimler for v in vs}, key=kanonik)
    if metrik == "sirali":
        bilinmeyen = [v for v in degerler if v not in sira]
        if bilinmeyen:
            raise SystemExit(f"sıralı alanda deger_kumesi dışı değer: {bilinmeyen}")
        degerler = sorted(degerler, key=lambda v: sira.index(v))
    dizin = {v: i for i, v in enumerate(degerler)}
    V = len(degerler)
    if metrik == "nominal":
        delta = 1.0 - np.eye(V)
    elif metrik == "masi":
        delta = np.array([[1.0 - masi(a, b) for b in degerler] for a in degerler]) if V else np.zeros((0, 0))
    else:
        delta = "sirali"
    return degerler, dizin, V, delta


def alfa_fn(V, delta):
    def fn(T):
        T = np.asarray(T, dtype=float).reshape(-1, V, V)
        nv = T.sum(axis=2)
        n = nv.sum(axis=1)
        if isinstance(delta, str):  # sıralı metrik: δ replikanın marjinallerinden
            cum = np.cumsum(nv, axis=1)
            A = cum[:, None, :] - cum[:, :, None] + nv[:, :, None]  # c ≤ k için Σ_{g=c..k} n_g
            ust = np.triu(np.ones((V, V), dtype=bool))
            S = np.where(ust[None], A, np.transpose(A, (0, 2, 1)))
            d = (S - (nv[:, :, None] + nv[:, None, :]) / 2.0) ** 2
        else:
            d = np.broadcast_to(delta, (T.shape[0], V, V))
        Do = (T * d).sum(axis=(1, 2))
        De = np.einsum("bi,bij,bj->b", nv, d, nv) / np.where(n > 1, n - 1, np.nan)
        with np.errstate(divide="ignore", invalid="ignore"):
            return 1.0 - Do / De
    return fn


def kappa_fn(K, tur="kappa", pozitif_idx=None):
    def fn(T):
        T = np.asarray(T, dtype=float).reshape(-1, K, K)
        N = T.sum(axis=(1, 2))
        with np.errstate(divide="ignore", invalid="ignore"):
            po = np.trace(T, axis1=1, axis2=2) / N
            if tur == "po":
                return po
            if tur == "pabak":
                return (K * po - 1.0) / (K - 1.0) if K > 1 else np.full_like(po, np.nan)
            if tur in ("ppos", "pneg"):
                i = pozitif_idx if tur == "ppos" else 1 - pozitif_idx
                a = T[:, i, i]
                bc = T[:, i, :].sum(axis=1) + T[:, :, i].sum(axis=1) - 2 * a
                return 2 * a / (2 * a + bc)
            r = T.sum(axis=2) / N[:, None]
            c = T.sum(axis=1) / N[:, None]
            pe = (r * c).sum(axis=1)
            return (po - pe) / (1.0 - pe)
    return fn


def ga_hesapla(nokta, reps, jack):
    out = {"nokta": r6(nokta), "ga_yuzdelik": None, "ga_bca": None, "gecersiz_replika": None}
    if nokta is None or not math.isfinite(nokta) or reps is None:
        return out
    g = reps[np.isfinite(reps)]
    out["gecersiz_replika"] = int(reps.size - g.size)
    if g.size < 2:
        return out
    out["ga_yuzdelik"] = [r6(np.quantile(g, 0.025)), r6(np.quantile(g, 0.975))]
    p = (np.sum(g < nokta) + 0.5 * np.sum(g == nokta)) / g.size
    p = min(max(p, 1.0 / (2 * g.size)), 1 - 1.0 / (2 * g.size))
    z0 = ND.inv_cdf(p)
    j = jack[np.isfinite(jack)]
    a = 0.0
    if j.size >= 2:
        d = j.mean() - j
        den = 6.0 * (np.sum(d ** 2) ** 1.5)
        a = float(np.sum(d ** 3) / den) if den > 0 else 0.0
    sinir = []
    for q in (0.025, 0.975):
        zq = ND.inv_cdf(q)
        t = z0 + (z0 + zq) / (1.0 - a * (z0 + zq))
        sinir.append(r6(np.quantile(g, ND.cdf(t))))
    out["ga_bca"] = sinir
    out["bca_z0"], out["bca_a"] = r6(z0), r6(a)
    return out


def bootstrap(istatistikler, nc, B, rng, parca=500):
    """istatistikler: {ad: (S [nc × d], fn)}; aynı küme yeniden örneklemi (W) bütün istatistiklere uygulanır."""
    sonuc = {}
    W = rng.multinomial(nc, np.full(nc, 1.0 / nc), size=B).astype(float) if nc >= 2 else None
    for ad, (S, fn) in istatistikler.items():
        tam = S.sum(axis=0)
        nokta = float(fn(tam[None, :])[0])
        if W is None:
            sonuc[ad] = ga_hesapla(nokta, None, None)
            sonuc[ad]["not"] = "küme sayısı < 2: GA yok"
            continue
        reps = np.concatenate([fn(W[i:i + parca] @ S) for i in range(0, B, parca)])
        jack = fn(tam[None, :] - S)
        sonuc[ad] = ga_hesapla(nokta, reps, jack)
    return sonuc


def bant(nokta, alt, n):
    if n < BANT_N:
        return "bant_yok"
    if nokta is None:
        return "kestirilemedi"
    if nokta >= BANT_UST and alt is not None and alt >= BANT_ALT:
        return "guvenilir"
    if nokta >= BANT_ALT:
        return "sinirli"
    return "guvenilmez"


# ----------------------------------------------------------------------------- Macar eşlemesi
def macar(C):
    """En küçük maliyetli atama (n ≤ m); C: tamsayı maliyet listesi. Döner: satır → sütun."""
    n, m = len(C), len(C[0])
    INF = float("inf")
    u, v, p, way = [0] * (n + 1), [0] * (m + 1), [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv, used = [INF] * (m + 1), [False] * (m + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = p[j0], INF, 0
            for j in range(1, m + 1):
                if not used[j]:
                    cur = C[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            for j in range(m + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    ans = [-1] * n
    for j in range(1, m + 1):
        if p[j]:
            ans[p[j] - 1] = j - 1
    return ans


BUYUK = 10 ** 6


def grup_esle(ai, bi, maliyet):
    """ai, bi: dizin listeleri; maliyet(a, b) → int ya da None (uygun değil). En çok eşleşme, sonra en küçük toplam maliyet."""
    if not ai or not bi:
        return []
    ters = len(ai) > len(bi)
    sat, sut = (bi, ai) if ters else (ai, bi)
    C = []
    for x in sat:
        satir = []
        for y in sut:
            c = maliyet(y, x) if ters else maliyet(x, y)
            satir.append(BUYUK if c is None else c)
        C.append(satir)
    atama = macar(C)
    ciftler = []
    for i, j in enumerate(atama):
        if j >= 0 and C[i][j] < BUYUK:
            ciftler.append((sut[j], sat[i]) if ters else (sat[i], sut[j]))
    return ciftler


def katmanli_hizala(A, B, katlar):
    """katlar: [(ad, grup_anahtari(o) → hashable|None, maliyet(a, b) → int|None)]. Öncelik sırayla (H1 > H2 > H3)."""
    kalanA, kalanB = list(range(len(A))), list(range(len(B)))
    eslesme = []
    for ad, anahtar, maliyet in katlar:
        gA, gB = {}, {}
        for i in kalanA:
            k = anahtar(A[i])
            if k is not None:
                gA.setdefault(k, []).append(i)
        for j in kalanB:
            k = anahtar(B[j])
            if k is not None:
                gB.setdefault(k, []).append(j)
        kullanA, kullanB = set(), set()
        for k in sorted(set(gA) & set(gB), key=lambda x: json.dumps(x, ensure_ascii=False)):
            for i, j in grup_esle(gA[k], gB[k], lambda i, j: maliyet(A[i], B[j])):
                eslesme.append((ad, i, j))
                kullanA.add(i)
                kullanB.add(j)
        kalanA = [i for i in kalanA if i not in kullanA]
        kalanB = [j for j in kalanB if j not in kullanB]
    return eslesme, kalanA, kalanB


# ----------------------------------------------------------------------------- alan uyumu
def birim_degerleri(kayitlar, alan, eslem, sayac_hizasiz):
    """Bir okuyucu-tekrarın kayıtlarından {birim_anahtari: (kume, ham, kapi_acik)}."""
    sonuc = {}
    for k in kayitlar:
        bn = k.get("birim_no")
        if bn not in eslem:
            sayac_hizasiz.add(bn)
            continue
        kume = eslem[bn]["kume"]
        if alan.get("duzey", "birim") == "oge":
            ogeler = yol_al(k, alan["liste"]) or []
            kaynaklar = [(f"{o.get(alan['anahtar'])}", o) for o in ogeler]
        else:
            kaynaklar = [(bn, k)]
        for anahtar, nesne in kaynaklar:
            yol = alan["yol"]
            if isinstance(yol, list):
                ham_l = [ham_ayir(yol_al(nesne, y)) for y in yol]
                vals = [d for d, _ in ham_l if d is not None]
                ham = (vals if vals else None, all(kr for _, kr in ham_l) if ham_l else False)
            else:
                ham = ham_ayir(yol_al(nesne, yol))
            kapi_acik = True
            if "kapi" in alan:
                kv, _ = ham_ayir(yol_al(nesne, alan["kapi"]["yol"]))
                if "acik" in alan["kapi"]:
                    kapi_acik = kv in alan["kapi"]["acik"]
                else:
                    kapi_acik = isinstance(kv, list) and alan["kapi"]["icerir"] in kv
            sonuc[anahtar] = (kume, ham, kapi_acik)
    return sonuc


def alan_kol_uyumu(veri, okuyucular, alan, kol, kume_dizin, B, rng, evre):
    """veri: {okuyucu: {birim: (kume, ham, kapi)}} → bir kolun uyum özeti."""
    tur = alan["tur"]
    birimler = sorted(set().union(*[set(veri[o]) for o in okuyucular]))
    deger = {}
    for o in okuyucular:
        for b, (kume, ham, kapi) in veri[o].items():
            deger[(o, b)] = (kume, kol_esle(ham, kol, tur) if kapi else None)
    sonuc = {"okuyucular": okuyucular}
    eksik_birim = 0
    for b in birimler:
        dolu = sum(1 for o in okuyucular if (o, b) in deger and deger[(o, b)][1] is not None)
        if 0 < dolu < len(okuyucular):
            eksik_birim += 1
    sonuc["eksik_veri_birim"] = eksik_birim
    # Krippendorff α (bütün okuyucular)
    metrik = {"nominal": "nominal", "cok_etiketli": "masi", "sirali": "sirali"}[tur]
    a_birim = []
    for b in birimler:
        vs = [deger[(o, b)][1] for o in okuyucular if (o, b) in deger and deger[(o, b)][1] is not None]
        kume = next(deger[(o, b)][0] for o in okuyucular if (o, b) in deger)
        if len(vs) >= 2:
            a_birim.append((kume_dizin[kume], vs))
    nc = len(kume_dizin)
    ist = {}
    n_alfa = len(a_birim)
    if n_alfa:
        degerler, dizin, V, delta = alfa_hazirla(a_birim, metrik, alan.get("deger_kumesi"))
        S = np.zeros((nc, V * V))
        for ki, vs in a_birim:
            S[ki] += cakisma_matrisi(vs, dizin, V).ravel()
        ist["alfa"] = (S, alfa_fn(V, delta))
    # Cohen κ, PABAK (tek değerli alanlarda, okuyucu çiftleri)
    kappa_ciftleri = {}
    if tur == "nominal":
        for o1, o2 in itertools.combinations(okuyucular, 2):
            ortak = [b for b in birimler if (o1, b) in deger and (o2, b) in deger
                     and deger[(o1, b)][1] is not None and deger[(o2, b)][1] is not None]
            if not ortak:
                continue
            kats = sorted({deger[(o, b)][1] for b in ortak for o in (o1, o2)})
            # md. 134 S8: değer kümesinin eksik kod OLMAYAN değerleri ∪ gözlenen; eksik kod yalnız gözlenirse sayılır
            kk = sorted(set(kats) | {tek_esle(d, kol, tur) for d in alan.get("deger_kumesi", [])
                                     if deger_metni(d) not in EKSIK_KODLAR} - {None})
            K = len(kk)
            di = {c: i for i, c in enumerate(kk)}
            S = np.zeros((nc, K * K))
            for b in ortak:
                S[kume_dizin[deger[(o1, b)][0]], di[deger[(o1, b)][1]] * K + di[deger[(o2, b)][1]]] += 1
            tam = S.sum(axis=0).reshape(K, K)
            pay = (tam.sum(axis=0) + tam.sum(axis=1)) / (2 * tam.sum())
            poz = alan.get("pozitif")
            if K == 2:
                yay = float(pay[di[poz]]) if poz in di else float(pay.min())
                seyrek = yay < 0.10 or yay > 0.90
            else:
                yay = float(pay.max())
                seyrek = yay > 0.90
            cad = f"{o1}~{o2}"
            ist[f"kappa:{cad}"] = (S, kappa_fn(K))
            ist[f"pabak:{cad}"] = (S, kappa_fn(K, "pabak"))
            ist[f"po:{cad}"] = (S, kappa_fn(K, "po"))
            if K == 2:
                pi = di[poz] if poz in di else int(np.argmin(pay))
                ist[f"ppos:{cad}"] = (S, kappa_fn(K, "ppos", pi))
                ist[f"pneg:{cad}"] = (S, kappa_fn(K, "pneg", pi))
            kappa_ciftleri[cad] = {"n_birim": len(ortak), "kategori_sayisi": K, "yayginlik": r6(yay), "seyrek": seyrek,
                                   "karisiklik": {"kategoriler": kk, "tablo": tam.astype(int).tolist()}}
    bs = bootstrap(ist, nc, B, rng)
    birincil_ga = "ga_bca" if evre == "pilot" else "ga_yuzdelik"
    sonuc["alfa"] = dict(bs.get("alfa", {}), n_birim=n_alfa, metrik=metrik)
    sonuc["cift"] = {}
    for cad, ozet in kappa_ciftleri.items():
        d = dict(ozet)
        for olcu in ("kappa", "pabak", "po", "ppos", "pneg"):
            if f"{olcu}:{cad}" in bs:
                d[olcu] = bs[f"{olcu}:{cad}"]
        sonuc["cift"][cad] = d
    # birincil ölçü seçimi (md. 133: iki okuyuculu nominal alanda alan tanımı > seyrekse PABAK (md. 128a) > κ;
    # asimetrik eksik birim ölçüyü değiştirmez; α ve eksik birim sayısı `yaninda`)
    if tur == "nominal" and len(okuyucular) == 2 and sonuc["cift"]:
        cad = next(iter(sonuc["cift"]))
        c = sonuc["cift"][cad]
        if alan.get("olcu"):
            olcu, gerekce = alan["olcu"], "alan tanımı"
        elif c["seyrek"]:
            olcu, gerekce = "pabak", "seyrek (md. 128a; md. 133)"
        else:
            olcu, gerekce = "kappa", "iki okuyucu, seyrek değil (md. 133)"
        bo = c[olcu] if olcu in c else sonuc["alfa"]
        n = c["n_birim"] if olcu in c else n_alfa
    else:
        olcu = alan.get("olcu") or {"nominal": "alfa", "cok_etiketli": "masi_alfa", "sirali": "sirali_alfa"}[tur]
        gerekce = "alan tanımı" if alan.get("olcu") else "tür / okuyucu sayısı (MA2 B)"
        bo, n = sonuc["alfa"], n_alfa
    ga = bo.get(birincil_ga) if bo else None
    sonuc["birincil"] = {"olcu": olcu, "secim_gerekcesi": gerekce, "nokta": bo.get("nokta") if bo else None, "ga": ga, "ga_turu": birincil_ga,
                         "n_birim": n, "bant": bant(bo.get("nokta") if bo else None, ga[0] if ga else None, n),
                         "yaninda": {"alfa": sonuc["alfa"].get("nokta"), "alfa_n_birim": n_alfa, "eksik_veri_birim": eksik_birim}}
    return sonuc


def alfa_nokta(birimler_vs, tur, sira=None):
    """Tek nokta α (GA'sız), kararlılık ikincil U için."""
    metrik = {"nominal": "nominal", "cok_etiketli": "masi", "sirali": "sirali"}[tur]
    ab = [(0, vs) for vs in birimler_vs if len(vs) >= 2]
    if not ab:
        return None, 0
    degerler, dizin, V, delta = alfa_hazirla(ab, metrik, sira)
    T = sum(cakisma_matrisi(vs, dizin, V) for _, vs in ab)
    return r6(alfa_fn(V, delta)(T.ravel()[None, :])[0]), len(ab)


def cogunluk(vs):
    vs = [v for v in vs if v is not None]
    if not vs:
        return None
    say = {}
    for v in vs:
        say[v] = say.get(v, 0) + 1
    enc = max(say.values())
    adaylar = sorted([v for v, s in say.items() if s == enc], key=kanonik)
    return adaylar[0] if enc >= 2 and len(adaylar) == 1 else None


# ----------------------------------------------------------------------------- uç hizalaması
def uc_ogesi(u, eslem, lemma_kok):
    def kok(k):
        if not isinstance(k, dict):
            return None
        return k.get("kok") or lemma_kok.get(k.get("lemma"))
    ka, kb = u.get("kutup_a") or {}, u.get("kutup_b") or {}
    la, lb = ka.get("lemma"), kb.get("lemma")
    ra, rb = kok(ka), kok(kb)
    e = eslem[u["birim_no"]]
    return {"birim_no": u["birim_no"], "kume": e["kume"], "sure": e.get("sure"), "sira": e.get("sira"),
            "isaret_token": u.get("isaret_token"), "cift": tuple(sorted([la, lb])) if la and lb else None,
            "kok_cift": tuple(sorted([ra, rb])) if ra and rb else None, "bulus": u.get("bulus"),
            "iliski": u.get("iliski"), "yon": u.get("yon"), "isaret_turu": u.get("isaret_turu")}


def uc_hizala(A, B, N):
    def pencere(a, b):
        if a["sure"] is None or a["sure"] != b["sure"] or a["sira"] is None or b["sira"] is None:
            return None
        d = abs(a["sira"] - b["sira"])
        return d if d <= N else None
    katlar = [
        ("H1", lambda o: (o["isaret_token"], o["cift"]) if o["cift"] and o["isaret_token"] else None, lambda a, b: 0),
        ("H2", lambda o: (o["sure"], o["cift"]) if o["cift"] else None, pencere),
        ("H3", lambda o: (o["sure"], o["kok_cift"]) if o["kok_cift"] else None,
         lambda a, b: pencere(a, b) if a["cift"] != b["cift"] else None),
    ]
    return katmanli_hizala(A, B, katlar)


def esleme_ozeti(A, B, eslesme, kume_dizin, B_bs, rng, evre, ad_pref, kosullu_alanlar):
    nc = len(kume_dizin)
    S = np.zeros((nc, 4))  # h1, nA + nB, h2, h3
    for o in A:
        S[kume_dizin[o["kume"]], 1] += 1
    for o in B:
        S[kume_dizin[o["kume"]], 1] += 1
    say = {"H1": 0, "H2": 0, "H3": 0}
    for kat, i, j in eslesme:
        say[kat] += 1
        S[kume_dizin[A[i]["kume"]], {"H1": 0, "H2": 2, "H3": 3}[kat]] += 1
    with np.errstate(divide="ignore", invalid="ignore"):
        ist = {
            "F1_H1": (S, lambda T: 2 * T[:, 0] / T[:, 1]),
            "F1_H1_H2": (S, lambda T: 2 * (T[:, 0] + T[:, 2]) / T[:, 1]),
            "F1_H1_H2_H3": (S, lambda T: 2 * (T[:, 0] + T[:, 2] + T[:, 3]) / T[:, 1]),
        }
        bs = bootstrap(ist, nc, B_bs, rng)
    birincil_ga = "ga_bca" if evre == "pilot" else "ga_yuzdelik"
    n = len(A) + len(B) - say["H1"]
    f1 = bs["F1_H1"]
    out = {"A": len(A), "B": len(B), "H1": say["H1"], "H2": say["H2"], "H3": say["H3"],
           "eslesmeyen_A": len(A) - sum(say.values()), "eslesmeyen_B": len(B) - sum(say.values()),
           "F1": bs, "birincil": {"olcu": "Uc-F1(H1)", "nokta": f1["nokta"], "ga": f1.get(birincil_ga),
                                  "ga_turu": birincil_ga, "n_birim": n,
                                  "bant": bant(f1["nokta"], (f1.get(birincil_ga) or [None])[0], n)}}
    # H1 eşleşmelerinde koşullu κ (MA3 §3 (c))
    h1 = [(i, j) for kat, i, j in eslesme if kat == "H1"]
    kos = {}
    for k_i, ka in enumerate(kosullu_alanlar):
        veri = {"A": {}, "B": {}}
        for t, (i, j) in enumerate(h1):
            veri["A"][str(t)] = (A[i]["kume"], ham_ayir(A[i][ka]), True)
            veri["B"][str(t)] = (A[i]["kume"], ham_ayir(B[j][ka]), True)
        if not h1:
            kos[ka] = None
            continue
        alan = {"ad": ka, "tur": "nominal"}
        kos[ka] = alan_kol_uyumu(veri, ["A", "B"], alan, "birincil", kume_dizin, B_bs,
                                 np.random.default_rng(rng.integers(0, 2 ** 32, size=4)), evre)
    out["kosullu_H1"] = kos
    return out


# ----------------------------------------------------------------------------- öğe hizalaması (MA2 C)
def token_no(adres):
    try:
        return int(str(adres).split(":")[1])
    except (IndexError, ValueError):
        return 0


def oge_hizalama(veri_ogeler, alan, lemma_kok):
    """veri_ogeler: {okuyucu: [öğe dict (birim_no, kume, adres, lemma, kok)]}."""
    def kok(o):
        return o.get("kok") or lemma_kok.get(o.get("lemma"))
    katlar = [
        ("H1", lambda o: (o["adres"], o["lemma"]) if o["lemma"] else None, lambda a, b: 0),
        ("H2", lambda o: (o["birim_no"], o["lemma"]) if o["lemma"] else None,
         lambda a, b: abs(token_no(a["adres"]) - token_no(b["adres"]))),
        ("H3", lambda o: (o["birim_no"], kok(o)) if kok(o) else None,
         lambda a, b: abs(token_no(a["adres"]) - token_no(b["adres"])) if a["lemma"] != b["lemma"] else None),
    ]
    return katlar


# ----------------------------------------------------------------------------- ana akış
def main(argv=None):
    ap = argparse.ArgumentParser(description="Okuma 2 hizalama (H1–H3) + uyum (taslak §4, §8).")
    ap.add_argument("--kayit", nargs="+", required=True)
    ap.add_argument("--uc", nargs="*", default=[])
    ap.add_argument("--eslem", required=True)
    ap.add_argument("--alanlar", required=True)
    ap.add_argument("--muhur", required=True)
    ap.add_argument("--lemma-kok", default=None)
    ap.add_argument("--evre", choices=("pilot", "tum"), required=True)
    ap.add_argument("--tohum", required=True, help="virgülle tamsayılar, ör. 2026,12,8")
    ap.add_argument("--B", type=int, default=10000)
    ap.add_argument("--pencere", type=int, default=3, help="uç penceresi ±N ayet (md. 102: N = 3)")
    ap.add_argument("--birincil-tekrar", type=int, default=1)
    ap.add_argument("--cikti", required=True)
    a = ap.parse_args(argv)
    if os.environ.get("PYTHONHASHSEED") != "0":
        print("PYTHONHASHSEED=0 ile çalıştırın.", file=sys.stderr)
        return 1
    tohum = [int(x) for x in a.tohum.split(",") if x.strip()]

    nfc_say = [0]
    girdiler = []
    kayitlar, uclar = [], []
    for rol, yollar in (("kayit", a.kayit), ("uc", a.uc)):
        for y in yollar:
            satirlar = jsonl_oku(y, nfc_say)
            girdiler.append({"rol": rol, "ad": os.path.basename(y), "sha256": sha256_dosya(y), "satir": len(satirlar)})
            (kayitlar if rol == "kayit" else uclar).extend(satirlar)
    eslem = json_oku(a.eslem, nfc_say)
    alanlar = json_oku(a.alanlar, nfc_say)
    if len(alanlar) >= 900:  # tohum akışı çakışma koruması (belge "Tohum akışları"; denetim B-10)
        print("alan sayısı ≥ 900: alan akışı [*tohum, sira, …] uç akışı [*tohum, 900 + j, …] ile çakışır.", file=sys.stderr)
        return 1
    muhur = json_oku(a.muhur, nfc_say)
    lemma_kok = json_oku(a.lemma_kok, nfc_say) if a.lemma_kok else {}
    for rol, y in (("eslem", a.eslem), ("alanlar", a.alanlar), ("muhur", a.muhur), ("lemma_kok", a.lemma_kok)):
        if y:
            girdiler.append({"rol": rol, "ad": os.path.basename(y), "sha256": sha256_dosya(y)})

    betik_sha = sha256_dosya(os.path.abspath(__file__))
    cikti = {"betik": {"ad": "uyum.py", "surum": SURUM, "sha256": betik_sha},
             "ortam": {"python": sys.version.split()[0], "numpy": np.__version__},
             "parametreler": {"evre": a.evre, "tohum": tohum, "B": a.B, "pencere": a.pencere,
                              "birincil_tekrar": a.birincil_tekrar, "bant": [BANT_UST, BANT_ALT, BANT_N]},
             "girdiler": girdiler, "nfc_degisen_dizge": nfc_say[0],
             "etiket": "uyum kestirimdir: p yok, aile paydasına girmez (taslak §4)"}

    # önkoşullar (taslak §4)
    ihlal = []
    muhur_sha = {d.get("sha256") for d in muhur.get("dosyalar", [])}
    for g in girdiler:
        if g["rol"] in ("kayit", "uc") and g["sha256"] not in muhur_sha:
            ihlal.append(f"mühürsüz kod dosyası: {g['ad']}")
    # MA3 §1: kod kitabı sürümü, şema sürümü ve girdi SHA'sı aynı birimi okuyan bütün okuyucu / tekrarlarda aynı olmalı.
    # (Tüm metinde paketler farklı girdi SHA'sı taşır; denetim birim başınadır.)
    birim_soy = {}
    for k in kayitlar + uclar:
        soy = tuple(k.get(x) for x in SOYAGACI_ZORUNLU)
        if None in soy:
            ihlal.append(f"soyağacı alanı eksik satır: birim {k.get('birim_no')} okuyucu {k.get('okuyucu')}")
        birim_soy.setdefault(k.get("birim_no"), set()).add(json.dumps(soy, ensure_ascii=False))
    farkli = sorted((b for b, v in birim_soy.items() if len(v) > 1), key=str)
    if farkli:
        ihlal.append(f"{'/'.join(SOYAGACI_ZORUNLU)} okuyucular arasında farklı: {len(farkli)} birim (ör. {farkli[:3]})")
    if len({json.loads(v)[0] for vs in birim_soy.values() for v in vs}) > 1:
        ihlal.append("kodkitabi_surum bütün kayıtta tek olmalı")
    if not any(d.get("sha256") == betik_sha for d in muhur.get("dosyalar", [])):
        ihlal.append("hizalama betiği (uyum.py) SHA'sı mühürde yok ya da çalışan betikle uyuşmuyor")
    for alan in alanlar:  # öğe düzeyinde yinelenen anahtar (sessiz ezmeyi önler)
        if alan.get("duzey") == "oge" and alan.get("tur") != "hizalama":
            sayim = {}
            for k in kayitlar:
                for o in yol_al(k, alan["liste"]) or []:
                    an = (k.get("okuyucu"), k.get("tekrar_no", 1), str(o.get(alan["anahtar"])))
                    sayim[an] = sayim.get(an, 0) + 1
            yin = sorted(str(x) for x, v in sayim.items() if v > 1)
            if yin:
                ihlal.append(f"{alan['ad']}: yinelenen öğe anahtarı {len(yin)} (ör. {yin[:3]})")
    for rol, satirlar in (("kayit", kayitlar), ("uc", uclar)):
        ok_t = {}
        for k in satirlar:
            ok_t.setdefault(k.get("okuyucu"), set()).add(int(k.get("tekrar_no", 1)))
        for o, ts in sorted(ok_t.items(), key=lambda x: str(x[0])):
            if a.birincil_tekrar not in ts:
                ihlal.append(f"{rol}: okuyucu {o} için önceden belirlenmiş birincil tekrar {a.birincil_tekrar} yok (MQ31)")
    if any(k.get("hakem_karar") not in (None, "", []) for k in kayitlar + uclar):
        ihlal.append("hakem_karar dolu satır var: uyum hakemden önce hesaplanır")
    gorulen = set()
    for k in kayitlar:
        anah = (k.get("okuyucu"), k.get("tekrar_no", 1), k.get("birim_no"))
        if None in anah:
            ihlal.append(f"okuyucu / birim_no eksik satır: {anah}")
        elif anah in gorulen:
            ihlal.append(f"yinelenen satır: {anah}")
        gorulen.add(anah)
    cikti["onkosul"] = {"gecti": not ihlal, "ihlaller": ihlal}
    if ihlal:
        yaz(a.cikti, cikti)
        print("ÖNKOŞUL İHLALİ — uyum hesaplanmadı:\n  " + "\n  ".join(ihlal), file=sys.stderr)
        return 2

    # okuyucu × tekrar
    grup = {}
    for k in kayitlar:
        grup.setdefault((k["okuyucu"], int(k.get("tekrar_no", 1))), []).append(k)
    okuyucular = sorted({o for o, _ in grup})
    tekrarlar = {o: sorted(t for oo, t in grup if oo == o) for o in okuyucular}
    bt = {o: a.birincil_tekrar for o in okuyucular}  # varlığı önkoşulda denetlendi
    kume_dizin = {k: i for i, k in enumerate(sorted({e["kume"] for e in eslem.values()}, key=str))}
    hizasiz = set()
    birim_kumesi = {o: {k["birim_no"] for k in grup[(o, bt[o])] if k["birim_no"] in eslem} for o in okuyucular}
    tek_tarafli = sorted(set().union(*birim_kumesi.values()) - set.intersection(*birim_kumesi.values()), key=str)
    cikti["okuyucular"] = {o: {"tekrarlar": tekrarlar[o], "birincil_tekrar": bt[o], "satir": len(grup[(o, bt[o])])}
                           for o in okuyucular}

    sonuc_alanlar = []
    for sira_no, alan in enumerate(alanlar):
        tur = alan["tur"]
        if tur == "hizalama":
            sonuc_alanlar.append(oge_alan_sonucu(alan, sira_no, grup, okuyucular, bt, eslem, kume_dizin, lemma_kok,
                                                 a, tohum, hizasiz))
            continue
        veri = {o: birim_degerleri(grup[(o, bt[o])], alan, eslem, hizasiz) for o in okuyucular}
        ao = {"ad": alan["ad"], "sira": sira_no, "tur": tur, "duzey": alan.get("duzey", "birim"), "kollar": {}}
        for kol_no, kol in enumerate(KOLLAR):
            rng = np.random.default_rng(tohum + [sira_no] if kol_no == 0 else tohum + [sira_no, kol_no])
            ao["kollar"][kol] = alan_kol_uyumu(veri, okuyucular, alan, kol, kume_dizin, a.B, rng, a.evre)
        # doldurma ve belirsiz oranı (taslak §6 eşik 1–2)
        ao["doldurma"] = {}
        for o in okuyucular:
            tum_b = set().union(*[set(veri[x]) for x in okuyucular])
            dolu = [b for b in tum_b if b in veri[o] and veri[o][b][2] and veri[o][b][1] is not None
                    and veri[o][b][1][0] not in (None, [])]
            acik = [b for b in tum_b if not (b in veri[o] and not veri[o][b][2])]
            bel = [b for b in dolu if any(str(x).startswith("belirsiz_") for x in
                                          (veri[o][b][1][0] if isinstance(veri[o][b][1][0], list) else [veri[o][b][1][0]]))]
            ao["doldurma"][o] = {"kapi_acik_birim": len(acik), "dolu": len(dolu),
                                 "doldurma_orani": r6(len(dolu) / len(acik)) if acik else None,
                                 "belirsiz_orani": r6(len(bel) / len(dolu)) if dolu else None}
        # kararlılık (md. 97a)
        ao["kararlilik"] = kararlilik(alan, sira_no, grup, okuyucular, tekrarlar, bt, eslem, kume_dizin, a, tohum,
                                      ao["kollar"]["birincil"], hizasiz)
        sonuc_alanlar.append(ao)
    cikti["alanlar"] = sonuc_alanlar

    # uç (MA3 §3)
    if uclar:
        ug = {}
        for u in uclar:
            if u.get("birim_no") not in eslem:
                hizasiz.add(u.get("birim_no"))
                continue
            ug.setdefault((u["okuyucu"], int(u.get("tekrar_no", 1))), []).append(uc_ogesi(u, eslem, lemma_kok))
        uc_ok = sorted({o for o, _ in ug})
        ucs = {}
        for j, (o1, o2) in enumerate(itertools.combinations(uc_ok, 2)):
            t1 = t2 = a.birincil_tekrar  # varlığı önkoşulda denetlendi
            A_, B_ = ug[(o1, t1)], ug[(o2, t2)]
            tablo = {}
            for k_no, (ad, suz) in enumerate((("birincil", lambda o: o["bulus"] != "hafiza"),
                                               ("hafiza", lambda o: o["bulus"] == "hafiza"),
                                               ("tumu", lambda o: True))):
                Af, Bf = [o for o in A_ if suz(o)], [o for o in B_ if suz(o)]
                es, _, _ = uc_hizala(Af, Bf, a.pencere)
                rng = np.random.default_rng(tohum + [900 + j, k_no])
                tablo[ad] = esleme_ozeti(Af, Bf, es, kume_dizin, a.B, rng, a.evre, ad,
                                         ("iliski", "yon", "isaret_turu"))
            ucs[f"{o1}~{o2}"] = tablo
        cikti["uc"] = ucs

    cikti["hizalanamayan"] = {"eslemde_olmayan_birim": len(hizasiz), "eslemde_olmayan_ornek": sorted(map(str, hizasiz))[:10],
                              "tek_okuyucuda_birim": len(tek_tarafli), "tek_okuyucuda_ornek": tek_tarafli[:10]}
    yaz(a.cikti, cikti)
    return 0


def oge_alan_sonucu(alan, sira_no, grup, okuyucular, bt, eslem, kume_dizin, lemma_kok, a, tohum, hizasiz):
    og = {}
    for o in okuyucular:
        lst = []
        for k in grup[(o, bt[o])]:
            bn = k.get("birim_no")
            if bn not in eslem:
                hizasiz.add(bn)
                continue
            for oge in yol_al(k, alan["liste"]) or []:
                lst.append({"birim_no": bn, "kume": eslem[bn]["kume"], "adres": oge.get(alan.get("adres", "adres")),
                            "lemma": oge.get(alan.get("lemma", "lemma")), "kok": oge.get(alan.get("kok", "kok"))})
        og[o] = lst
    katlar = oge_hizalama(og, alan, lemma_kok)
    ciftler = {}
    for j, (o1, o2) in enumerate(itertools.combinations(okuyucular, 2)):
        es, _, _ = katmanli_hizala(og[o1], og[o2], katlar)
        rng = np.random.default_rng(tohum + [sira_no, j])
        ciftler[f"{o1}~{o2}"] = esleme_ozeti(og[o1], og[o2], es, kume_dizin, a.B, rng, a.evre, alan["ad"], ())
    return {"ad": alan["ad"], "sira": sira_no, "tur": "hizalama", "ciftler": ciftler}


def kararlilik(alan, sira_no, grup, okuyucular, tekrarlar, bt, eslem, kume_dizin, a, tohum, U_birincil, hizasiz):
    tur = alan["tur"]
    if all(len(tekrarlar[o]) < 2 for o in okuyucular):
        return None
    out = {"okuyucu": {}, "etiket_ikincil_U": "yukari_yanli"}
    U_alfa = U_birincil["alfa"].get("nokta")
    cog = {}
    for o_i, o in enumerate(okuyucular):
        if len(tekrarlar[o]) < 2:
            continue
        sanal = {f"t{t}": birim_degerleri(grup[(o, t)], alan, eslem, hizasiz) for t in tekrarlar[o]}
        adlar = sorted(sanal)
        rng = np.random.default_rng(tohum + [sira_no, 100 + o_i])
        k = alan_kol_uyumu(sanal, adlar, dict(alan, olcu="alfa"), "birincil", kume_dizin, a.B, rng, a.evre)
        birimler = sorted(set().union(*[set(sanal[x]) for x in adlar]))
        tam, tum_dolu = 0, 0
        cog[o] = {}
        for b in birimler:
            vs = [kol_esle(sanal[x][b][1], "birincil", tur) if b in sanal[x] and sanal[x][b][2] else None for x in adlar]
            if all(v is not None for v in vs):
                tum_dolu += 1
                tam += int(len(set(vs)) == 1)
            kume = next(sanal[x][b][0] for x in adlar if b in sanal[x])
            cog[o][b] = cogunluk(vs)
        K = k["alfa"].get("nokta")
        ga = k["alfa"].get("ga_bca")  # taslak §4 sat. 141: "3 tekrar arası α, blok kümeli BCa" (her evrede)
        out["okuyucu"][o] = {"K_alfa": k["alfa"], "K_ga_turu": "ga_bca", "K_bant": bant(K, ga[0] if ga else None, k["alfa"]["n_birim"]),
                             "kararsiz": (K is not None and K < BANT_ALT),
                             "tam_eslesme_orani": r6(tam / tum_dolu) if tum_dolu else None, "tum_tekrar_dolu_birim": tum_dolu,
                             "U_alfa_birincil": U_alfa, "delta_K_eksi_U": r6(K - U_alfa) if (K is not None and U_alfa is not None) else None}
    if len(cog) >= 2:
        bl = sorted(set().union(*[set(c) for c in cog.values()]))
        vs = [[cog[o][b] for o in sorted(cog) if b in cog[o] and cog[o][b] is not None] for b in bl]
        out["ikincil_U_cogunluk_alfa"], out["ikincil_U_n"] = alfa_nokta(vs, tur, alan.get("deger_kumesi"))
    return out


def yaz(yol, nesne):
    os.makedirs(os.path.dirname(os.path.abspath(yol)), exist_ok=True)
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(nesne, f, ensure_ascii=False, sort_keys=True, indent=1)
        f.write("\n")


if __name__ == "__main__":
    sys.exit(main())
