"""Aile 3 — Aşama 1: T3 kalibrasyon KAPISI, GÜÇ ölçümü ve sentetik öz-sınama — AYRI KAPI DOSYASI, SÜRÜM kapi-2, DONDURULMADI.
Ön-kayıt: notlar/ONKAYIT_aile3_asama1.md sürüm 4.3 (§3.1, §3.3, §6.2, §6.3, §8.1–§8.3, §9.2 K6, §12, §13, §17).
Kararlar: md. 106–113 (tasarım, V paketi), md. 118 (kesintide aynı tohumla kaldığı yerden sürme), md. 119 (kapı kodu ayrı dosyada; dosya ya da
import ettiği / okuduğu herhangi bir dosya kapı koşusundan sonra değişirse kapı koşusu GEÇERSİZ), md. 120 (doğrudan Windows: spawn, platformdan
bağımsız yol karşılaştırması, Windows'ta koşabilen öz-sınama; ortam sürümleri değişmez), md. 121 (U-4 / U-6 / S3-S4 yazıldığı gibi), md. 122 (Kur'an
kipi çekirdeği BU dosyadan içe aktarır), md. 123 (K6: üç harfli ilk ayet gözlenen hâliyle kalır).

KÖRLÜK: Bu dosya Kur'an verisini HİÇ okumaz. Bir denetim kancası (sys.addaudithook) depo içinde yalnız izinli dosyaların açılmasına izin verir
(bu dosya, aile3_t14_guc.py, aile3_donusum.json yapısal tablosu, M1'in sentetik d3.json / d3b.json'u, kendi çıktıları ve çıktı dizinleri); veri/,
öteki tablolar, depo kök dizini ve ciktilar/aile3'teki öteki dosyalar açılamaz (PermissionError). Yol karşılaştırması platformdan bağımsızdır
(realpath + os.path.normcase + os.sep; Windows'ta büyük / küçük harf ve ters bölü). Göreli yolda '..' reddedilir; göreli yol (dir_fd ile açılış
olasılığı) depo kökü, ataları ve izinli dizinler üzerinden de çözülür. Her kipte koşu başında ve her işçide kancanın canlı olduğu sınanır
(izinli olmayan, Kur'an verisi OLMAYAN notlar/YAPILACAKLAR.md open / os.open / io.open_code ile açılmaya çalışılır, PermissionError beklenir;
tutmazsa DURUR). metin_taban / aile3_taban hiç içe aktarılmaz; kapı / güç kipinde aile3_t3.py ve mt_sentetik.py de yüklenmez (assert). Öz-sınama,
taşınan kodun sadakatini sınamak için yalnız --ozsinama kipinde aile3_t3.py (sürüm 3.2) ve mt_sentetik.py'yi SHA denetimiyle yükler (ikisi de Kur'an
verisi okumaz). Kanca kazara okumayı önler, kötü niyetli koda karşı değildir (ctypes ile doğrudan libc, alt süreçte başka program, depo dışındaki
kopyalar ve depo dışı bir sembolik bağın altındaki dir_fd açılışı kapsam dışıdır; ön-kayıt §3.3).

İÇE AKTARMA (md. 122): `import aile3_t3_kapi` YAN ETKİSİZDİR — kanca kurulmaz, OMP değişkenleri ve bayt kodu ayarı değişmez, ortam denetimi
yapılmaz (öz-sınama 12c alt süreçte gösterir). Bunlar yalnız bu dosya doğrudan koşulduğunda (__main__: --ozsinama / --duman / --kapi / --guc) ve
onun spawn işçilerinde (__mp_main__) kurulur. İçe aktarmada yalnız aile3_t14_guc.py SHA denetimiyle yüklenir.

ÇEKİRDEK TAŞINDI (gerekçe): aile3_t3.py sürüm 3.2 ve mt_sentetik.py içe aktarılmaz; T3 çekirdeği (c_d, A_P, simetrik z, p, karar, Markov-2, vekil
üretimi, komşu sınıf karıştırma) aile3_t3.py sürüm 3.2'den, D3 / D3b / het üreteçleri mt_sentetik.py'den bu dosyaya BİREBİR kopyalandı; öz-sınama
kopyanın aynı girdide aynı çıktıyı verdiğini bayt düzeyinde gösterir. Kapının bağımlılıkları yalnız: bu dosya + betikler/aile3_t14_guc.py (Aşama 0,
D1 / D2 / t3_A / gom; SHA §3.1) + tablolar/aile3_donusum.json + d3.json + d3b.json. Liste ve SHA'lar kapı çıktısına yazılır ve koşu sonunda yeniden
denetlenir. md. 122: Kur'an kipi (aile3_t3.py sürüm 4) çekirdeği bu dosyadan içe aktarır; bu dosya Kur'an koşusunun da bağımlılığıdır ve değişmez.

KİPLER
  --ozsinama                 sentetik öz-sınama (kısa duman alt koşuları ve bir depo kopyasında gerçek yol sınaması dahil); rc 0 = hepsi geçti
  --duman [--guc] [--R r] [--B b] [--kosullar 1,..,9] [--diller 1,2,3] [--isci n] [--cikti-dizini d]
                             hızlı deneme; tohum kökü 96 (kapı / güç tohumlarıyla ÇAKIŞMAZ); kapı sonucu DEĞİLDİR
  --kapi [--isci n]          TAM kapı koşusu (8 koşul + K6 kol kapısı; R0 = 500, B = 99); AILE3_A1_KAPI_ONAYI=evet gerekir
  --guc [--isci n]           TAM güç ölçümü (§8.3; R = 200, B_güç = 99); kapı çıktısından sonra; AILE3_A1_GUC_ONAYI=evet gerekir
  (--yol-sinama              yalnız öz-sınamanın kurduğu depo KOPYASINDA koşar: işaret dosyası yoksa DURUR)
Paralel işçiler her platformda multiprocessing "spawn" bağlamıyla (md. 120; Linux'ta sınanan yol Windows'takiyle aynı).
Sürdürme (md. 118): aynı komut yeniden verilir; ara kayıttaki tamamlanmış tekrar birimleri atlanır, kalanlar aynı tohumlarla hesaplanır.
Yapılandırma SHA'sı (platform dahil) ya da bir birimin tohumları eşleşmezse DURUR. Son çıktı yalnız ara kayıtlardan kurulur → kesintili ve
kesintisiz koşu bayt eşit. İlerleme ve kalan süre kestirimi stderr'e. Süre SHA'ya giren çıktıya yazılmaz (ayrı .gunluk.json).
Windows (PowerShell): $env:PYTHONHASHSEED="0"; $env:PYTHONUTF8="1"; .venv-kapi\\Scripts\\python.exe betikler\\aile3_t3_kapi.py --ozsinama
Kriptolog, 2026-12-09 (kapı-1: Mercek Oturum 24; kapı-2: Mercek Oturum 25, denetim rapor_aile3_kapi_1.md Y-1…Y-11). Etiket: kapı / güç kodu; bulgu değil.
"""
import os, sys
_KIP_SURECI = __name__ in ("__main__", "__mp_main__")      # md. 122: yalnız doğrudan koşu ve onun spawn işçisi; içe aktarma yan etkisiz
if _KIP_SURECI:
    for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[_v] = "1"                   # tek iş parçacıklı sayısal kitaplık: paralel / seri bayt eşitliği için (numpy'den ÖNCE)
    sys.dont_write_bytecode = True
import hashlib, io, json, math, time, types, signal, subprocess, tempfile, platform
import numpy as np

K = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir))     # Y-2: realpath (bağ üzerinden açılsa da)
BU_DOSYA = os.path.realpath(os.path.abspath(__file__))
KAPI_SURUM = "kapi-2"
OZSINAMA_KIPI = _KIP_SURECI and "--ozsinama" in sys.argv

# ------------------------------------------------------------------ sabitler (ön-kayıt; kodda sabit, komut satırından alınmaz)
TOHUM_A1 = 20261208
KOK_KAPI, KOK_DUMAN = 94, 96                 # §6.2 / §8.2 kök 94; duman kökü 96 (kapı ve güç tohumlarıyla çakışmaz)
Q = 20                                       # α_T3 = 0,05 (md. 106b)
D_MIN = 1                                    # md. 106a
KARAR_KESISIM = "kat_P"                      # md. 108
KARAR_KARISTIRMA = "komsu_sinif"             # md. 109
KENAR_SABIT = True                           # V-6 (md. 113)
KAPI_R0, KAPI_B = 500, 99                    # §8.2 (V-1)
GUC_R, GUC_B = 200, 99                       # §8.3 (V-1)
ESIK_I = 37                                  # (i) kesişim sayımı ≤ 37 / 500
ESIK_II = (5, 234)                           # (ii) B1: 5 · Σ(r_∩ + 1) ≥ 234 · n
V7_EN_COK = 5                                # V-7: koşulamayan > 5 → koşul düşer
ESIK_III = 0.179                             # (iii) B2: yalnız betimleme; n < 500'de değişmez
GUC_ALT_ESIK = 0.80                          # V-1: tek yönlü %95 Clopper–Pearson alt sınırı
PARTI = 250                                  # B5 (3)
L_MIN = 101                                  # §4 / parça eşiği (sentetik)
SINIF_KOD_SENTETIK = {"elif": 0, "lam": 1, "onek": (2, 9, 8, 1)}        # mt_sentetik.py satır 48: ا ل و ف ب ل
ISKELET_SINIFLAR = "A B G D R S C T E F Q K L M N H W Y".split()         # aile3_donusum.json iskelet.kip (18) + boşluk = 19
SINIF_KOD_ISKELET = {"elif": 0, "lam": 12, "onek": (16, 9, 1, 12)}       # A, L; önekler W F B L (§6.3)
HARF_AR = ["ا", "ل", "و", "ي", "م", "ن", "ه", "ت", "ب", "ف", "ك",          # §8.2 D3c iskelet izdüşümü (2): indis 0–10
           "ث", "ج", "ح", "خ", "د", "ذ", "ر", "ز", "س", "ش", "ص", "ض", "ط", "ظ", "ع", "غ", "ق"]   # indis 11–27
KOSULLAR = {1: "D1", 2: "D2", 3: "D3", 4: "D3b", 5: "D3c", 6: "het_gamma_0.15", 7: "het_gamma_0.3", 8: "D3c_iskelet_izdusumu",
            9: "D3v_K6_kol_kapisi"}
ANA_KOSULLAR = (1, 2, 3, 4, 5, 6, 7, 8)
GUC_DILLER = {1: "D1", 2: "D2", 3: "D3"}
GUC_HUCRELER = ([("S1_VIG_blok", r_, 0) for r_ in (0.01, 0.05, 0.10, 0.25)] +
                [("S2_ELS_aralik", r_, 0) for r_ in (0.01, 0.05, 0.10, 0.25)] +
                [("S2_ELS_atlama", 0.01, 20), ("S2_ELS_atlama", 0.025, 20), ("S2_ELS_atlama", 0.005, 50), ("S2_ELS_atlama", 0.01, 50)] +
                [("S3_yerel_yogun", 0.10, 0), ("S4_sozcuk_ikame", 0.10, 0)])     # son ikisi doğrulama satırı (§8.3)
ORTAM = {"python": "3.13.18", "numpy": "2.5.3", "scipy": "1.18.1"}         # §12
M1 = "notlar/ekip_masasi/aile3_asama1/matematikci_1_sentetik"
BAGIMLILIK = {                                                            # kapı / güç koşusunun okuduğu dosyalar (bu dosyanın kendisi ayrıca)
    "betikler/aile3_t14_guc.py": "1e8b2cf0caa58e7e5ec548b32a6c65ad84cc1cd40e1275c9cad0059f75cd2a31",
    "tablolar/aile3_donusum.json": "2853580ddc97265037e76a5f43fa11ccad75429503810e118faaddb52c3ff683",
    f"{M1}/d3.json": "625e5d589aa91545ce13bc7e3522c6f99250a8930927acd5ece238be56458ebc",
    f"{M1}/d3b.json": "4a3b2ce925c7ffad5668a181c282c0d270130286fbd4117ddb6e74db81b16830"}
OZSINAMA_BAGIMLILIK = {                                                   # yalnız --ozsinama (sadakat karşılaştırması)
    "betikler/aile3_t3.py": "63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22",
    f"{M1}/mt_sentetik.py": "0d54603dbae5245fb54020c875f284632f4110f417860d2761fcada5bbfc992d"}
DZ_SHA = "2c7a3aee50c321b49a9ae69e29ae1dbbbae5788ecf920fee8309b89b7d92f8da"                                # V-8 (b) Δz_P vektörünün serileştirme SHA'sı (aşağıda sabitlenir)
CIKTI_ONEKLERI = ("ciktilar/aile3/t3_kapi_onkayit", "ciktilar/aile3/t3_guc_onkayit", "ciktilar/aile3/ara/t3_kapi/",
                  "ciktilar/aile3/ara/t3_guc/", "ciktilar/aile3/kapi_duman/")
IZINLI_DIZINLER = ("ciktilar", "ciktilar/aile3", "ciktilar/aile3/ara", "ciktilar/aile3/ara/t3_kapi", "ciktilar/aile3/ara/t3_guc",
                   "ciktilar/aile3/kapi_duman")                                # Y-1: atomik_yaz'ın fsync için açtığı dizinler (tam kip dahil)
YASAK_MODUL_DOSYA = ("betikler/metin_taban.py", "betikler/aile3_taban.py")
KAPIDA_YUKLENMEZ = ("betikler/aile3_t3.py", f"{M1}/mt_sentetik.py")
KANCA_DENEME_DOSYASI = "notlar/YAPILACAKLAR.md"                                 # canlılık sınaması: izinli değil, Kur'an verisi DEĞİL
YOL_SINAMA_ISARETI = ".kapi_yol_sinama_kopyasi"                                # --yol-sinama yalnız bu işaretli depo kopyasında


# ------------------------------------------------------------------ körlük kancası (platformdan bağımsız; Y-2, Y-9; md. 122)
def _n(s, pm=os.path):
    """Depo içi göreli yolun karşılaştırma biçimi: pm.normcase (Windows: küçük harf, ters bölü) + '/' bölü."""
    return pm.normcase(s).replace(pm.sep, "/")


def _rel_genel(p, pm, kn):
    """p'nin depo köküne göre normalize göreli yolu ('/' bölülü). kn = pm.normcase(pm.realpath(K)). Depo dışı → None; kök → ''.
    Çözülemeyen yol → '\\0' (izinli değil: kanca kapalı değil, açık yönde bozulmaz)."""
    try:
        pn = pm.normcase(pm.realpath(os.fsdecode(p)))
    except Exception:
        return "\0"
    if pn == kn:
        return ""
    on = kn.rstrip(pm.sep) + pm.sep
    if not pn.startswith(on):
        return None
    return pn[len(on):].replace(pm.sep, "/")


_KN = os.path.normcase(K)


def _rel(p):
    return _rel_genel(p, os.path, _KN)


def _izin_kumesi(pm, ozsinama):
    dosya = {_n(x, pm) for x in ("betikler/aile3_t3_kapi.py", *BAGIMLILIK)}
    if ozsinama:
        dosya |= {_n(x, pm) for x in OZSINAMA_BAGIMLILIK}
    return {"dosya": frozenset(dosya), "dizin": frozenset(_n(x, pm) for x in IZINLI_DIZINLER),
            "onek": tuple(_n(x, pm) for x in CIKTI_ONEKLERI)}


def _izinli(rel, iz):
    if rel is None:
        return True                                  # depo dışı
    if rel == "" or rel == "\0":
        return False                                 # depo kök dizini (dir_fd tabanı olamaz) ya da çözülemeyen yol
    return rel in iz["dosya"] or rel in iz["dizin"] or (rel + "/").startswith(iz["onek"])


KANCA = {"kurulu": False, "ozsinama": False, "izin": None, "tabanlar": ()}


def _goreli_tabanlar():
    """Göreli yolun dir_fd ile açılması olasılığına karşı denenen tabanlar: depo kökü, bütün ataları, izinli dizinler."""
    t, d = [K], K
    while True:
        u = os.path.dirname(d)
        if u == d:
            break
        t.append(u); d = u
    t += [os.path.join(K, *x.split("/")) for x in IZINLI_DIZINLER]
    return tuple(t)


def _ret(rel, neden=""):
    raise PermissionError(f"KÖRLÜK: kapı dosyası depo içinde {rel!r} dosyasını açamaz (izinli değil; Kur'an verisi okunmaz){neden}")


def _kanca(olay, arg):
    if olay != "open" or not arg or isinstance(arg[0], int):
        return
    iz = KANCA["izin"]
    try:
        s = os.fsdecode(arg[0])
    except Exception:
        _ret(repr(arg[0]), " — yol çözülemedi")
    if not _izinli(_rel(s), iz):
        _ret(_rel(s))
    if not os.path.isabs(s):                         # Y-9: göreli yol; dir_fd audit olayında görünmez
        if ".." in s.replace("\\", "/").split("/"):
            _ret(s, " — göreli yolda '..' (dir_fd atlatma koruması)")
        for t in KANCA["tabanlar"]:
            a = os.path.join(t, s)
            if os.path.lexists(a) and not _izinli(_rel(a), iz):
                _ret(_rel(a), " — göreli yol bir depo dosyasına çözülüyor (dir_fd koruması)")


def kanca_kur(ozsinama):
    """Körlük kancasını kurar (süreçten kaldırılamaz). Yalnız doğrudan koşu (__main__) ve spawn işçisi (__mp_main__) çağırır — md. 122."""
    if KANCA["kurulu"]:
        return
    KANCA.update(ozsinama=bool(ozsinama), izin=_izin_kumesi(os.path, ozsinama), tabanlar=_goreli_tabanlar())
    sys.addaudithook(_kanca)
    KANCA["kurulu"] = True


def kanca_canlilik():
    """Fail-closed (Y-2): kanca bu platformda depo yollarını çözüyor ve gerçekten açılışı engelliyor mu. Kur'an dosyası AÇILMAZ:
    veri/ yolu yalnız kanca fonksiyonuna verilir; gerçek açılış denemesi izinli olmayan bir NOT dosyasıyla yapılır. Dönüş: hata listesi (boş = canlı)."""
    h = []
    if not KANCA["kurulu"]:
        return ["kanca kurulu değil"]
    y = os.path.join(K, "veri", "kuran_veri.json")
    if _rel(y) != _n("veri/kuran_veri.json"):
        h.append(f"yol çözülemiyor: {_rel(y)!r}")
    try:
        _kanca("open", (y, "r", 0)); h.append("veri/ yolu kancadan geçti")
    except PermissionError:
        pass
    d = os.path.join(K, *KANCA_DENEME_DOSYASI.split("/"))
    acicilar = [("open", lambda: open(d, "rb")), ("io.open_code", lambda: io.open_code(d)),
                ("os.open", lambda: os.open(d, os.O_RDONLY)), ("depo_koku_os.open", lambda: os.open(K, os.O_RDONLY))]
    if os.open in os.supports_dir_fd:                # POSIX: depo üst dizini üzerinden dir_fd ile göreli açılış
        acicilar.append(("dir_fd", lambda: _dir_fd_ac(os.path.dirname(K), os.path.join(os.path.basename(K), *KANCA_DENEME_DOSYASI.split("/")))))
        acicilar.append(("dir_fd_dotdot", lambda: _dir_fd_ac(os.path.dirname(K), os.path.join(os.path.basename(K), "..", os.path.basename(K),
                                                                                         *KANCA_DENEME_DOSYASI.split("/")))))
    for ad, ac in acicilar:
        try:
            f = ac()
        except PermissionError as e:
            if "KÖRLÜK" not in str(e):
                h.append(f"{ad}: kancadan değil, işletim sisteminden PermissionError: {e}")
            continue
        except Exception as e:
            h.append(f"{ad}: PermissionError yerine {type(e).__name__}: {e}")
            continue
        h.append(f"{ad}: AÇILDI (kanca canlı değil)")
        try:
            os.close(f) if isinstance(f, int) else f.close()
        except Exception:
            pass
    return h


def _dir_fd_ac(taban, goreli):
    fd = os.open(taban, os.O_RDONLY)                 # taban depo dışında (üst dizin) ya da izinli bir çıktı dizini
    try:
        return os.open(goreli, os.O_RDONLY, dir_fd=fd)
    finally:
        os.close(fd)


if _KIP_SURECI:
    kanca_kur(OZSINAMA_KIPI)
_YASAK_N = frozenset(_n(x) for x in YASAK_MODUL_DOSYA)
_KAPIDA_YUKLENMEZ_N = frozenset(_n(x) for x in KAPIDA_YUKLENMEZ)


def modul_denetimi(kapi_kipi=True):
    """Yüklü modüllerde yasak dosya var mı (metin_taban, aile3_taban; kapı / güç kipinde aile3_t3, mt_sentetik de). Dönüş: bulunanlar."""
    bul = []
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None)
        r = _rel(f) if f else None
        if r in _YASAK_N or (kapi_kipi and r in _KAPIDA_YUKLENMEZ_N):
            bul.append(r)
    return sorted(set(bul))


# ------------------------------------------------------------------ dosya, SHA, ortam
def sha_bayt(b):
    return hashlib.sha256(b).hexdigest()


def oku_sha(rel, beklenen):
    with open(f"{K}/{rel}", "rb") as f:
        b = f.read()
    s = sha_bayt(b)
    if s != beklenen:
        raise SystemExit(f"DURDU: {rel} SHA256 {s} ≠ beklenen {beklenen}")
    return b


def kendi_sha():
    with open(BU_DOSYA, "rb") as f:
        return sha_bayt(f.read())


def modul_yukle(rel, beklenen, ad):
    b = oku_sha(rel, beklenen)
    m = types.ModuleType(ad)
    m.__file__ = f"{K}/{rel}"
    sys.modules[ad] = m
    exec(compile(b, f"{K}/{rel}", "exec"), m.__dict__)
    return m


def ortam_denetimi(kati=True):
    import scipy
    o = {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
         "platform": platform.system(), "makine": platform.machine()}            # Y-8: platform yapılandırmaya (ve SHA'sına) girer
    if os.environ.get("PYTHONHASHSEED") != "0":
        raise SystemExit("DURDU: PYTHONHASHSEED=0 gerekli")
    if kati and {k: o[k] for k in ORTAM} != ORTAM:
        raise SystemExit(f"DURDU: ortam {o} ≠ ön-kayıt §12 {ORTAM}")
    return o


def kanonik(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def atomik_yaz(yol, metin):
    """Geçici dosya + fsync + os.replace (+ POSIX'te dizin fsync'i). Satır sonu her platformda "\\n", kodlama UTF-8 (Y-3).
    Windows'ta os.replace antivirüs / dizinleyici kilidine karşı 5 kez, 0,5 sn arayla yeniden denenir (WinError 5 / 32)."""
    d = os.path.dirname(yol)
    os.makedirs(d, exist_ok=True)
    tmp = f"{yol}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(metin); f.flush(); os.fsync(f.fileno())
    for deneme in range(6):
        try:
            os.replace(tmp, yol)
            break
        except OSError as e:
            if os.name == "nt" and getattr(e, "winerror", None) in (5, 32) and deneme < 5:
                time.sleep(0.5)
                continue
            raise
    if os.name == "posix":                           # Windows'ta dizin os.open ile açılamaz (Y-3); NTFS replace'i günlükler
        fd = os.open(d, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def log(*a):
    print(*a, file=sys.stderr, flush=True)


T14 = modul_yukle("betikler/aile3_t14_guc.py", BAGIMLILIK["betikler/aile3_t14_guc.py"], "aile3_t14_guc_kapi")
DMAX, PMAX, A, SP = T14.DMAX, T14.PMAX, T14.A, T14.SP


# ------------------------------------------------------------------ tohum (B5)
class TohumKaydi:
    """Tohum demeti [20261208, *bileşenler]; her bileşen Python int ve 1 ≤ b < 2³²; tekillik TAM demet üzerinden (B5)."""
    def __init__(s):
        s.gorulen, s.liste = set(), []

    def rng(s, *b):
        for x in b:
            if type(x) is not int or not 1 <= x < 2 ** 32:
                raise AssertionError(f"tohum bileşeni geçersiz: {x!r} ({type(x).__name__}); Python int ve 1 ≤ b < 2³² olmalı (B5)")
        d = (TOHUM_A1, *b)
        if d in s.gorulen:
            raise AssertionError(f"tohum çakışması: {list(d)} (B5 tekillik)")
        s.gorulen.add(d); s.liste.append(list(d))
        return np.random.default_rng(list(d))


def oran_bileseni(rho):
    return int(round(rho * 1000)) + 1          # B5: ρ·1000 + 1, round ile


# ------------------------------------------------------------------ T3 ÇEKİRDEĞİ (aile3_t3.py sürüm 3.2'den birebir; öz-sınama 1 denetler)
class Parcalar:
    def __init__(s, boylar):
        s.boylar = np.asarray(boylar, np.int64)
        s.kimlik = np.repeat(np.arange(len(s.boylar)), s.boylar)
        s.ayni = [s.kimlik[:-d] == s.kimlik[d:] for d in range(1, DMAX + 1)]
        s.payda = np.array([np.count_nonzero(m) for m in s.ayni], float)


def t3_A_dmin(c, dmin):
    out = []
    for P in range(2, PMAX + 1):
        ex = []
        for d in range(P, DMAX + 1, P):
            if d < dmin:
                continue
            nb = [e for e in range(d - 3, d + 4) if max(1, dmin) <= e <= DMAX and e != d and e % P != 0]
            if nb:
                ex.append(c[d - 1] - np.mean([c[e - 1] for e in nb]))
        if not ex:
            raise ValueError(f"P={P}: d >= {dmin} katı yok")
        out.append(np.mean(ex))
    return np.array(out)


def c_havuzlu(L, yapi):
    return np.array([np.count_nonzero((L[:-d] == L[d:]) & yapi.ayni[d - 1]) for d in range(1, DMAX + 1)]) / yapi.payda


def S_simetrik(Am):
    z = np.abs((Am - Am.mean(0)) / Am.std(0, ddof=1))
    return z.max(1)


def p_sira(S):
    tol = 1e-9 * max(1.0, abs(S[0]))
    r = int(np.count_nonzero(S[1:] >= S[0] - tol))
    return (r + 1) / len(S), r


def karar(r, B, q=Q):
    return q * (r + 1) <= B + 1


def markov_sayim(akislar, S):
    c = np.zeros(S ** 3)
    uni = np.zeros(S)
    for x in akislar:
        x = x.astype(np.int64)
        c += np.bincount((x[:-2] * S + x[1:-1]) * S + x[2:], minlength=S ** 3)
        uni += np.bincount(x, minlength=S)
    return c.reshape(S * S, S) + 1e-9 * (uni / uni.sum())


def markov2(akislar, S):
    c = markov_sayim(akislar, S)
    cu = np.cumsum(c / c.sum(1, keepdims=True), axis=1); cu[:, -1] = 1.0
    return cu


def vekil_parca(cu, x0, x1, n_harf, B, r, S, BOS, parti=PARTI):
    out = np.empty((B, n_harf), np.int8)
    for b0 in range(0, B, parti):
        M = min(parti, B - b0)
        n = int(n_harf * 1.5) + 50
        X = np.empty((M, n), np.int8); X[:, 0] = x0; X[:, 1] = x1
        a = np.full(M, x0, np.int64); b = np.full(M, x1, np.int64)
        t = 2
        while True:
            for t in range(t, n):
                c = (r.random(M)[:, None] > cu[a * S + b]).sum(1)
                X[:, t] = c; a, b = b, c
            say = (X != BOS).sum(1)
            if say.min() >= n_harf:
                break
            ek = int(n_harf * 0.5) + 50
            X = np.concatenate([X, np.empty((M, ek), np.int8)], axis=1); t, n = n, n + ek
        for i in range(M):
            out[b0 + i] = X[i][X[i] != BOS][:n_harf]
    return out


def token_sinifi(tok, kod):
    if len(tok) == 0:
        return -1
    e, l = kod["elif"], kod["lam"]
    al = (len(tok) >= 2 and tok[0] == e and tok[1] == l) or \
         (len(tok) >= 3 and tok[0] in kod["onek"] and tok[1] == e and tok[2] == l)
    return int(al) * 64 + int(tok[-1])


def komsu_sinif_sirasi(cs, r):
    m = len(cs)
    if m <= 2:
        return list(cs)
    cik = {}
    for a, b in zip(cs[:-1], cs[1:]):
        cik.setdefault(a, []).append(b)
    son = cs[-1]
    agac, sec = {son}, {}
    for v in sorted(cik):
        u = v
        while u not in agac:
            sec[u] = int(r.integers(len(cik[u]))); u = cik[u][sec[u]]
        u = v
        while u not in agac:
            agac.add(u); u = cik[u][sec[u]]
    sira = {}
    for v in sorted(cik):
        kn = cik[v]
        if v == son:
            sira[v] = [kn[i] for i in r.permutation(len(kn))]
        else:
            k = sec[v]; obur = kn[:k] + kn[k + 1:]
            sira[v] = [obur[i] for i in r.permutation(len(obur))] + [kn[k]]
    ptr = {v: 0 for v in sira}
    yeni, u = [cs[0]], cs[0]
    while u in sira and ptr[u] < len(sira[u]):
        w = sira[u][ptr[u]]; ptr[u] += 1; yeni.append(w); u = w
    if len(yeni) != m:
        raise RuntimeError("Euler yolu tamamlanamadı")
    return yeni


def token_permutasyonu(tok, r, karistirma="serbest", kenar_sabit=False, sinif_kod=None):
    m = len(tok)
    if kenar_sabit:
        if m <= 3:
            return np.arange(m)
        ic = token_permutasyonu(tok[1:-1], r, karistirma, False, sinif_kod)
        return np.concatenate([[0], ic + 1, [m - 1]]).astype(np.int64)
    if karistirma == "serbest":
        return r.permutation(m)
    if karistirma != "komsu_sinif":
        raise ValueError(f"karıştırma kipi {karistirma!r} tanımsız")
    cs = [token_sinifi(t, sinif_kod) for t in tok]
    yeni = komsu_sinif_sirasi(cs, r)
    havuz = {}
    for i, c in enumerate(cs):
        havuz.setdefault(c, []).append(i)
    for c in sorted(havuz):
        h = havuz[c]; havuz[c] = [h[i] for i in r.permutation(len(h))]
    ptr = {c: 0 for c in havuz}
    pm = np.empty(m, np.int64)
    for j, c in enumerate(yeni):
        pm[j] = havuz[c][ptr[c]]; ptr[c] += 1
    return pm


def _tokenlar(x, BOS):
    x = np.asarray(x)
    harf = x != BOS
    L = x[harf].astype(np.int8)
    tid = np.cumsum(~harf)[harf]
    m = int(np.count_nonzero(~harf)) + 1
    ln = np.bincount(tid, minlength=m).astype(np.int64)
    st = np.cumsum(ln) - ln
    return L, ln, st, m


def sozcuk_vekil(x, B, r, BOS, karistirma="serbest", kenar_sabit=False, sinif_kod=None):
    x = np.asarray(x)
    if karistirma != "serbest" or kenar_sabit:
        L, ln, st, m = _tokenlar(x, BOS)
        tok = [L[st[k]:st[k] + ln[k]].tolist() for k in range(m)]
        n = len(L); ar = np.arange(n)
        out = np.empty((B, n), np.int8)
        for b in range(B):
            pm = token_permutasyonu(tok, r, karistirma, kenar_sabit, sinif_kod)
            l2 = ln[pm]; s2 = np.cumsum(l2) - l2
            out[b] = L[np.repeat(st[pm] - s2, l2) + ar]
        return out
    L, ln, st, m = _tokenlar(x, BOS)
    n = len(L); ar = np.arange(n)
    out = np.empty((B, n), np.int8)
    for b in range(B):
        pm = r.permutation(m)
        l2 = ln[pm]; s2 = np.cumsum(l2) - l2
        out[b] = L[np.repeat(st[pm] - s2, l2) + ar]
    return out


def _ozet(Am, B, dmin, boylar, L0):
    """aile3_t3 3.2 `_ozet` + "z": gözlenenin simetrik z_P'si (işaretli; m_P için, B2)."""
    sd = Am.std(0, ddof=1)
    if not (np.all(np.isfinite(Am)) and np.all(np.isfinite(sd)) and np.all(sd > 0) and not np.any(np.ptp(Am, 0) == 0)):
        return {"kosulamadi": True, "S0": None, "p": None, "r": None, "B": B, "dmin": dmin, "P_argmax": None,
                "parca": len(boylar), "harf": int(len(L0))}
    Sv = S_simetrik(Am)
    p, r = p_sira(Sv)
    z0 = (Am[0] - Am.mean(0)) / Am.std(0, ddof=1)
    P_yildiz = int(np.argmax(np.abs(z0))) + 2
    return {"S0": float(Sv[0]), "p": p, "r": r, "B": B, "dmin": dmin, "P_argmax": P_yildiz, "parca": len(boylar),
            "harf": int(len(L0)), "z": z0.tolist()}


def kosulamadi(o):
    return bool(o.get("kosulamadi", False))


def karar_kesisim(oM, oS, q, kural):
    if kural not in ("iki_p", "ayni_P", "kat_P"):
        raise ValueError(kural)
    if kosulamadi(oM) or kosulamadi(oS):
        return None
    ok = karar(oM["r"], oM["B"], q) and karar(oS["r"], oS["B"], q)
    a, b = oM["P_argmax"], oS["P_argmax"]
    if kural == "ayni_P":
        ok = ok and a == b
    elif kural == "kat_P":
        ok = ok and (a % b == 0 or b % a == 0)
    return bool(ok)


def t3_iki(parcalar, B, S, mv, sv):
    """İki null'lu T3 (aile3_t3 3.2 t3_test'in iki null yoluyla aynı hesap; vekil üreteçleri dışarıdan).
    mv(j, x, n) / sv(j, x, n) → (B, n) vekil harfleri. Markov önce, sözcük sonra (t3_test sırası)."""
    BOS = S - 1
    yapi_harf = [x[x != BOS] for x in parcalar]
    boylar = [len(h) for h in yapi_harf]
    yapi = Parcalar(boylar)
    L0 = np.concatenate(yapi_harf)
    A0 = t3_A_dmin(c_havuzlu(L0, yapi), D_MIN)
    sonuc = {}
    for ad, uret in (("markov", mv), ("sozcuk", sv)):
        V = np.empty((B, len(L0)), np.int8)
        ofs = 0
        for j, x in enumerate(parcalar):
            n = boylar[j]
            V[:, ofs:ofs + n] = uret(j, x, n)
            ofs += n
        Am = np.empty((B + 1, PMAX - 1)); Am[0] = A0
        for i in range(B):
            Am[i + 1] = t3_A_dmin(c_havuzlu(V[i], yapi), D_MIN)
        sonuc[ad] = _ozet(Am, B, D_MIN, boylar, L0)
        del V
    if kosulamadi(sonuc["markov"]) or kosulamadi(sonuc["sozcuk"]):
        sonuc["p_kesisim"] = None
    else:
        sonuc["p_kesisim"] = max(sonuc["markov"]["p"], sonuc["sozcuk"]["p"])
    return sonuc


# ------------------------------------------------------------------ sentetik parça yardımcıları (aile3_t3 3.2'den; boy çekilişi iki adıma bölündü)
def boy_w(r, k=114):
    return np.exp(r.uniform(np.log(40), np.log(26000), k))


def boylar_w(w, N):
    """aile3_t3 sentetik_boylar(N, k, ·, r) ile aynı (w = boy_w(r)); w bir kez çekilir, N'e göre yeniden ölçeklenebilir."""
    b = np.maximum(1, np.floor(w / w.sum() * N)).astype(np.int64)
    b[np.argmax(b)] += N - b.sum()
    return b


def boylar_m1(r):
    """mt_sentetik boylar_(r): sentetik_boylar(N_HARF, 114, 101, r), ≥ 101 olanlar."""
    b = boylar_w(boy_w(r), T14.N_HARF)
    return b[b >= 101]


def kes(L, wl, boylar):
    x = T14.akisa(L, wl)
    pos = np.flatnonzero(x != SP)
    uc = np.concatenate([[0], np.cumsum(boylar)])
    return [x[pos[uc[i]]:pos[uc[i + 1] - 1] + 1] for i in range(len(boylar))]


def gom_atlama(L, wl, rho, atlama, r):
    if rho == 0:
        return L, wl
    N = len(L); k = max(1, round(rho * N)); w = (k - 1) * atlama + 1
    if w > N:
        raise ValueError(f"ρ·atlama > 1: pencere {w} > N {N}")
    st = r.integers(0, N - w + 1)
    y = L.copy(); p = st + np.arange(k) * atlama; y[p] = r.integers(0, T14.A, k)
    return y, wl


# ------------------------------------------------------------------ kapı dilleri (mt_sentetik.py'den birebir; D3c parametreli eşi)
AL, LL, WW, YY, MM, NN, HH, TT, BB, FF, KK = range(11)
KALIP = [("123", .25), ("1A23", .12), ("12Y3", .08), ("M12W3", .06), ("M123", .06), ("T12Y3", .04), ("A123", .06),
         ("Y123", .10), ("T123", .06), ("N123", .03), ("1A2Y3", .03), ("12A3", .06), ("A12A3", .05)]
ONEK_D3 = [("", .50), ("AL", .25), ("W", .10), ("WAL", .05), ("F", .03), ("B", .03), ("L", .02), ("BAL", .02)]
SONEK_D3 = [("", .55), ("WN", .07), ("YN", .07), ("H", .10), ("A", .05), ("HM", .05), ("K", .03), ("NA", .03), ("T", .03), ("WA", .02)]
ONEK_D3C = [("", .40), ("AL", .30), ("W", .12), ("WAL", .08), ("F", .04), ("B", .03), ("L", .03)]              # §8.2 D3c
SONEK_D3C = [("", .45), ("WN", .10), ("YN", .10), ("H", .08), ("A", .07), ("HM", .06), ("T", .06), ("NA", .04), ("K", .02), ("WA", .02)]
HM = {"A": AL, "L": LL, "W": WW, "Y": YY, "M": MM, "N": NN, "H": HH, "T": TT, "B": BB, "F": FF, "K": KK}
PARAM_D3 = {"n_kok": 3000, "fw_oran": 0.30, "kalip_w": [w for _, w in KALIP], "onek": ONEK_D3, "sonek": SONEK_D3, "uyum": None}
PARAM_D3B = dict(PARAM_D3, uyum=0.35)
PARAM_D3C = {"n_kok": 2000, "fw_oran": 0.25, "kalip_w": [w for _, w in KALIP][::-1], "onek": ONEK_D3C, "sonek": SONEK_D3C, "uyum": 0.5}
DIL_NO = {3: PARAM_D3, 4: PARAM_D3B, 5: PARAM_D3C}


class D3p:
    """mt_sentetik D3 (uyum None) / D3b (uyum 0,35) kodu, parametreli; D3c = n_kok 2000, fw 0,25, ters KALIP ağırlıkları, §8.2 tabloları, uyum 0,5."""
    def __init__(s, r, prm):
        s.n_kok, s.fw_oran, s.uyum = prm["n_kok"], prm["fw_oran"], prm["uyum"]
        s.onek, s.sonek = prm["onek"], prm["sonek"]
        kw = prm["kalip_w"]; s.kal_p = np.array(kw) / sum(kw)
        kp = r.dirichlet(np.full(A, 1.0)); kp[[AL, WW, YY]] *= 0.3; kp /= kp.sum()
        s.kok = np.array([r.choice(A, 3, replace=False, p=kp) for _ in range(s.n_kok)])
        s.kokp = (np.arange(1, s.n_kok + 1) + 2.7) ** -1.0; s.kokp /= s.kokp.sum()
        s.fw = [r.choice(A, int(r.integers(1, 4)) + 1, p=kp) for _ in range(40)]
        s.fw[0] = np.array([AL, LL, LL, HH])
        s.fwp = (np.arange(1, 41) + 1.0) ** -1.1; s.fwp /= s.fwp.sum()
        s.bek = None

    def kelime(s, r):
        if s.uyum is not None and s.bek is not None:
            on, so = s.bek; s.bek = None
            k = s.kok[r.choice(s.n_kok, p=s.kokp)]
            kal = KALIP[r.choice(len(KALIP), p=s.kal_p)][0]
            return np.array([HM[c] for c in on] + [k[int(c) - 1] if c.isdigit() else HM[c] for c in kal] + [HM[c] for c in so], np.int8)
        if r.random() < s.fw_oran:
            return s.fw[r.choice(40, p=s.fwp)]
        k = s.kok[r.choice(s.n_kok, p=s.kokp)]
        kal = KALIP[r.choice(len(KALIP), p=s.kal_p)][0]
        on = s.onek[r.choice(len(s.onek), p=[w for _, w in s.onek])][0]
        so = s.sonek[r.choice(len(s.sonek), p=[w for _, w in s.sonek])][0]
        if s.uyum is not None and r.random() < s.uyum:
            s.bek = ("AL" if "AL" in on else "", so)
        return np.array([HM[c] for c in on] + [k[int(c) - 1] if c.isdigit() else HM[c] for c in kal] + [HM[c] for c in so], np.int8)


def d3_parcalar(dil, bl, r):
    """mt_sentetik d3_metinler'in tek metin gövdesi (parça başına sözcük sözcük, n'inci harfte kesilir)."""
    parca = []
    for n in bl:
        ks, top = [], 0
        while top < n:
            w = dil.kelime(r); ks.append(w); ks.append(np.array([SP], np.int8)); top += len(w)
        x = np.concatenate(ks[:-1]); pos = np.flatnonzero(x != SP)
        parca.append(x[:pos[n - 1] + 1])
    return parca


def zincir_uret(Pm, x0, x1, n_harf, R, r):
    S = A + 1
    cu = np.cumsum(Pm, 1); cu[:, -1] = 1
    n = int(n_harf * 1.5) + 60
    X = np.empty((R, n), np.int8); X[:, 0] = x0; X[:, 1] = x1
    a = np.full(R, x0, np.int64); b = np.full(R, x1, np.int64)
    for t in range(2, n):
        c = (r.random(R)[:, None] > cu[a * S + b]).sum(1); X[:, t] = c; a, b = b, c
    out = []
    for i in range(R):
        x = X[i]; pos = np.flatnonzero(x != SP)
        assert len(pos) >= n_harf
        out.append(x[:pos[n_harf - 1] + 1])
    return out


_ONBELLEK = {}


def _d2():
    if "D2" not in _ONBELLEK:
        _ONBELLEK["D2"] = T14.D2()
    return _ONBELLEK["D2"]


def _d1():
    if "D1" not in _ONBELLEK:
        _ONBELLEK["D1"] = T14.D1()
    return _ONBELLEK["D1"]


def het_parcalar(gamma, r_metin, r_boy):
    """mt_sentetik het_metinler(1, γ, r): parça boyları r_boy'dan, gerisi r_metin'den (ikisi aynı üreteçse M1 ile bayt aynı)."""
    P = _d2().P
    bl = boylar_m1(r_boy)
    parca = []
    for s, n in enumerate(bl):
        g = r_metin.normal(0, 1, A)
        L = P[:, :A] * np.exp(gamma * g)[None, :]
        L = L / L.sum(1, keepdims=True) * P[:, :A].sum(1, keepdims=True)
        Pm = np.concatenate([L, P[:, A:]], 1)
        xs = zincir_uret(Pm, SP, int(r_metin.integers(0, A)), int(n), 1, r_metin)
        parca.append(xs[0])
    return parca


def dil_ornegi(kok, dil_no):
    """Dil örneği [20261208, kök, dil_no, 1000] (§8.2 D3c kural 1); süreç başına bir kez kurulur."""
    key = ("dil", kok, dil_no)
    if key not in _ONBELLEK:
        _ONBELLEK[key] = D3p(np.random.default_rng([TOHUM_A1, kok, dil_no, 1000]), DIL_NO[dil_no])
    d = _ONBELLEK[key]
    d.bek = None                                # her tekrar uyum durumu boş başlar (tekrarlar birbirinden bağımsız; sürdürme bayt eşitliği)
    return d


def dil_ornegi_tohumlari(kok):
    return [[TOHUM_A1, kok, n, 1000] for n in (3, 4, 5)]


# ------------------------------------------------------------------ D3c iskelet izdüşümü (k = 8)
def iskelet_tablosu():
    d = json.loads(oku_sha("tablolar/aile3_donusum.json", BAGIMLILIK["tablolar/aile3_donusum.json"]))
    alf = d["rasm2_alfabe"]
    kalan = [h for h in alf if h not in HARF_AR[:11]]
    if kalan != HARF_AR[11:] or len(set(HARF_AR)) != 28 or sorted(HARF_AR) != sorted(alf):
        raise SystemExit("DURDU: iskelet izdüşümü harf tablosu aile3_donusum.json ile tutmuyor")
    isk = d["iskelet"]
    ic = np.full(A + 1, 18, np.int8); son = np.full(A + 1, 18, np.int8)
    for i, h in enumerate(HARF_AR):
        if h in isk["sabit"]:
            ic[i] = son[i] = ISKELET_SINIFLAR.index(isk["sabit"][h])
        else:
            ic[i] = ISKELET_SINIFLAR.index(isk["konuma_bagli"][h]["sozcuk_ici"])
            son[i] = ISKELET_SINIFLAR.index(isk["konuma_bagli"][h]["sozcuk_sonu"])
    return ic, son


def iskelet_izdusumu(x, tablo):
    """29 sembollü akış → 19 sembollü (18 iskelet sınıfı + boşluk 18). Token = iki boşluk arası; token'ın son harfi 'sözcük sonu'."""
    ic, son = tablo
    x = np.asarray(x)
    harf = x != SP
    sonda = harf & np.concatenate([x[1:] == SP, [True]])
    return np.where(sonda, son[x], ic[x]).astype(np.int8)


# ------------------------------------------------------------------ D3v (K6 kol kapısı) ve K6 null'ları
def ayet_sinirlari(ln, ciz):
    """§8.2 D3v (2)(b) tek tanım. ln: token harf sayıları (sonek öncesi). ciz(): sıradaki L. Dönüş: ([(t0, t1)], boy çekilişi sayısı)."""
    ntok = len(ln)
    cum, s_ = [], 0
    for v in ln:
        s_ += int(v); cum.append(s_)
    toplam = s_
    ayet, t0, bas, R, n = [], 0, 0, toplam, 0
    while R > 0:
        L = ciz(); n += 1
        if L >= R:
            ayet.append((t0, ntok)); R = 0
            break
        hedef = bas + L
        t = t0
        while cum[t] < hedef:
            t += 1
        t1 = t + 1; R = toplam - cum[t]
        if 1 <= R <= 7:
            t1 = ntok; R = 0
        ayet.append((t0, t1)); t0 = t1; bas = cum[t1 - 1]
    return ayet, n


def token_listesi(x, BOS=SP):
    tok, cur = [], []
    for v in np.asarray(x).tolist():
        if v == BOS:
            tok.append(cur); cur = []
        else:
            cur.append(v)
    tok.append(cur)
    return tok


def d3v_parca(x, r):
    """§8.2 D3v (2): (a) rejim → (b) ayet boyları (skaler lognormal, tek tek) → (c) kafiye soneki → (d) ayet başına ekleme. Hepsi r'den, bu sırayla."""
    tok = token_listesi(x)
    if any(len(t) == 0 for t in tok):
        raise AssertionError("D3c parçasında boş token")
    ln = [len(t) for t in tok]
    uzun = r.random() < 0.5
    med, lss = (60.0, 0.6) if uzun else (25.0, 0.5)
    ayetler, ncek = ayet_sinirlari(ln, lambda: max(8, int(round(r.lognormal(math.log(med), lss)))))
    if ncek != len(ayetler):
        raise AssertionError("boy çekilişi sayısı ≠ ayet sayısı (S7-1)")
    sonek = "WN" if r.random() < 0.5 else "YN"
    sk = [HM[c] for c in sonek]
    eklendi = 0
    for (t0, t1) in ayetler:
        if r.random() < 0.8:
            tok[t1 - 1] = tok[t1 - 1] + sk; eklendi += 1
    akis = []
    for i, t in enumerate(tok):
        if i:
            akis.append(SP)
        akis.extend(t)
    return np.array(akis, np.int8), ayetler, {"uzun": bool(uzun), "sonek": sonek, "cekilis": ncek, "eklendi": eklendi}


def kopru_beta(P3, kmax, f1, f2, S):
    """Markov-2 köprüsü (§9.2 K6 Markov tarafı (iii); geri özyineleme, S² durum). β_k(a, b) = (a, b) durumundan tam k harf daha üretip
    hemen ardından f1, f2 üretme olasılığı (boşluklar harf saymaz). Her k ölçeklenir: β_k = s_k · beta[k]; oran[k] = s_k / s_{k−1}."""
    BS = S - 1
    beta = np.empty((kmax + 1, S, S)); oran = np.ones(kmax + 1)
    b0 = P3[:, :, f1] * P3[:, f1, f2][None, :]
    s = b0.max(); beta[0] = b0 / s
    for k in range(1, kmax + 1):
        prev = beta[k - 1]
        T = np.einsum("abc,bc->ab", P3[:, :, :BS], prev[:, :BS])
        cur = np.empty((S, S))
        spsp = T[BS, BS] / (1.0 - P3[BS, BS, BS])
        cur[:, BS] = T[:, BS] + P3[:, BS, BS] * spsp
        cur[:, :BS] = T[:, :BS] + P3[:, :BS, BS] * cur[:BS, BS][None, :]
        s = cur.max(); beta[k] = cur / s; oran[k] = s
    return beta, oran


def k6_markov_vekil(x, ayetler, P3, B, r, S, parti=PARTI):
    """K6 Markov tarafı (§9.2 (i)–(v), sürüm 4.2 çekiliş düzeni): her ayetin son 2 harfi sabit; gövde son 2 harfe koşullu köprüyle.
    Ayet 1 gözlenen ilk iki sembolden, sonraki ayet (önceki sabit son harf, boşluk) durumundan başlar → ayetler koşullu bağımsızdır.
    Çekiliş: 250'lik partiler; parti içinde bütün (vekil, ayet) satırları birlikte adım adım; her adımda etkin satırlar için tek r.random(·),
    satır sırası vekil-büyük (vekil 1'in ayetleri mushaf sırasıyla, sonra vekil 2, …)."""
    BS = S - 1
    tok = token_listesi(x, BS)
    harfler = []
    for (t0, t1) in ayetler:
        h = [c for t in tok[t0:t1] for c in t]
        harfler.append(h)
    n = sum(len(h) for h in harfler)
    ofs = np.concatenate([[0], np.cumsum([len(h) for h in harfler])]).astype(np.int64)
    satir = []                                   # (v, a0, b0, k0, onek_harfleri, f1, f2)
    sabit = set()                                # gözlenen hâliyle kalan ayetler
    x0, x1 = int(x[0]), int(x[1])
    for v, h in enumerate(harfler):
        nv = len(h)
        if nv <= 2:
            sabit.add(v)
            continue                             # bütünüyle sabit
        f1, f2 = h[-2], h[-1]; m = nv - 2
        if v == 0:
            on = [c for c in (x0, x1) if c != BS]
            if len(on) > m:                      # yalnız nv = 3 ve ilk iki sembol harf: ilk iki + son iki sabit → üç harf de sabit
                sabit.add(v)                     # md. 123 (kullanıcı: "(a) Gözlenen hâliyle kalsın"); çekiliş yok, akış değişmez
                continue
            satir.append((v, x0, x1, m - len(on), on, f1, f2))
        else:
            satir.append((v, harfler[v - 1][-1], BS, m, [], f1, f2))
    anahtar = {}
    for (v, a0, b0, k0, on, f1, f2) in satir:
        anahtar[(f1, f2)] = max(anahtar.get((f1, f2), 0), k0)
    ofs_b, Bl, Ol = {}, [], []
    o = 0
    for key in sorted(anahtar):
        be, orn = kopru_beta(P3, anahtar[key], key[0], key[1], S)
        ofs_b[key] = o; Bl.append(be); Ol.append(orn); o += len(orn)
    Ball = np.concatenate(Bl) if Bl else np.empty((0, S, S))
    Oall = np.concatenate(Ol) if Ol else np.empty(0)
    nA = len(satir)
    a0v = np.array([s_[1] for s_ in satir], np.int64); b0v = np.array([s_[2] for s_ in satir], np.int64)
    k0v = np.array([s_[3] for s_ in satir], np.int64); g0v = np.array([ofs_b[(s_[5], s_[6])] for s_ in satir], np.int64)
    kmx = int(k0v.max()) if nA else 0
    out = np.empty((B, n), np.int8)
    for v, h in enumerate(harfler):
        if v in sabit:
            out[:, ofs[v]:ofs[v + 1]] = np.array(h, np.int8)
    for b0_ in range(0, B, parti):
        M = min(parti, B - b0_)
        a = np.tile(a0v, M); bb = np.tile(b0v, M); k = np.tile(k0v, M); g = np.tile(g0v, M)
        H = np.zeros((M * nA, max(kmx, 1)), np.int8); pos = np.zeros(M * nA, np.int64)
        while True:
            act = np.flatnonzero(k > 0)
            if len(act) == 0:
                break
            aa, bq, kk, gg = a[act], bb[act], k[act], g[act]
            W = P3[aa, bq].copy()
            W[:, :BS] *= Ball[gg + kk - 1, bq, :BS]
            W[:, BS] *= Ball[gg + kk, bq, BS] * Oall[gg + kk]
            cu = np.cumsum(W, 1)
            if not np.all(cu[:, -1] > 0):
                raise FloatingPointError("köprü ağırlığı 0")
            cu = cu / cu[:, -1:]; cu[:, -1] = 1.0
            c = (r.random(len(act))[:, None] > cu).sum(1)
            lh = c < BS
            ia = act[lh]
            H[ia, pos[ia]] = c[lh]; pos[ia] += 1; k[ia] -= 1
            a[act] = bq; bb[act] = c
        for si, (v, a0, b0, k0, on, f1, f2) in enumerate(satir):
            o0 = ofs[v]
            if on:
                out[b0_:b0_ + M, o0:o0 + len(on)] = np.array(on, np.int8)
            rows = np.arange(M) * nA + si
            out[b0_:b0_ + M, o0 + len(on):o0 + len(on) + k0] = H[rows, :k0]
            out[b0_:b0_ + M, ofs[v + 1] - 2] = f1; out[b0_:b0_ + M, ofs[v + 1] - 1] = f2
    return out


def k6_token_permutasyonu(tok, ayetler, r, kod):
    """K6 sözcük tarafı, tek vekil: her ayetin son tokenı yerinde; parçanın ilk tokenı yerinde (V-6 ilk token hâli); öteki tokenlar kendi
    ayeti içinde komşu sınıf korunarak (§6.3 algoritması). Ayetler mushaf sırasıyla."""
    parts = []
    for v, (t0, t1) in enumerate(ayetler):
        q = t1 - t0
        if v == 0:
            p = token_permutasyonu(tok[t0:t1], r, "komsu_sinif", True, kod)
        else:
            p_ = token_permutasyonu(tok[t0:t1 - 1], r, "komsu_sinif", False, kod)
            p = np.concatenate([np.asarray(p_, np.int64), [q - 1]])
        parts.append(np.asarray(p, np.int64) + t0)
    return np.concatenate(parts) if parts else np.empty(0, np.int64)


def k6_sozcuk_vekil(x, ayetler, B, r, kod, BOS):
    L, ln, st, m = _tokenlar(x, BOS)
    tok = [L[st[k]:st[k] + ln[k]].tolist() for k in range(m)]
    n = len(L); ar = np.arange(n)
    out = np.empty((B, n), np.int8)
    for b in range(B):
        pm = k6_token_permutasyonu(tok, ayetler, r, kod)
        l2 = ln[pm]; s2 = np.cumsum(l2) - l2
        out[b] = L[np.repeat(st[pm] - s2, l2) + ar]
    return out


# ------------------------------------------------------------------ kapı birimi (koşul k, tekrar i)
def _isk():
    if "isk" not in _ONBELLEK:
        _ONBELLEK["isk"] = iskelet_tablosu()
    return _ONBELLEK["isk"]


def kapi_metni(k, i, kok, tk):
    """Koşul k, tekrar i (0'dan) → (parça akışları, S, sınıf kodu, D3v ayetleri | None, D3v bilgisi | None). Tohumlar §8.2 alt 1, 2, 5."""
    ii = i + 1
    if k in (1, 2):
        dil = _d1() if k == 1 else _d2()
        L, wl = dil.uret(1, tk.rng(kok, k, 1, ii))[0]
        boy = boylar_w(boy_w(tk.rng(kok, k, 2, ii)), len(L))
        ak = [a for a in kes(L, wl, boy) if (a != SP).sum() >= L_MIN]
        return ak, A + 1, SINIF_KOD_SENTETIK, None, None
    if k in (3, 4, 5):
        dil = dil_ornegi(kok, k)
        bl = boylar_m1(tk.rng(kok, k, 2, ii))
        return d3_parcalar(dil, bl, tk.rng(kok, k, 1, ii)), A + 1, SINIF_KOD_SENTETIK, None, None
    if k in (6, 7):
        gamma = 0.15 if k == 6 else 0.3
        return het_parcalar(gamma, tk.rng(kok, k, 1, ii), tk.rng(kok, k, 2, ii)), A + 1, SINIF_KOD_SENTETIK, None, None
    if k == 8:
        dil = dil_ornegi(kok, 5)
        bl = boylar_m1(tk.rng(kok, 8, 2, ii))
        ps = d3_parcalar(dil, bl, tk.rng(kok, 8, 1, ii))
        return [iskelet_izdusumu(x, _isk()) for x in ps], 19, SINIF_KOD_ISKELET, None, None
    if k == 9:
        dil = dil_ornegi(kok, 5)
        bl = boylar_m1(tk.rng(kok, 9, 2, ii))
        ps = d3_parcalar(dil, bl, tk.rng(kok, 9, 1, ii))
        ak, ay, bilgi = [], [], []
        for j, x in enumerate(ps):
            a_, y_, b_ = d3v_parca(x, tk.rng(kok, 9, 5, ii, j + 1))
            ak.append(a_); ay.append(y_); bilgi.append(b_)
        return ak, A + 1, SINIF_KOD_SENTETIK, ay, bilgi
    raise ValueError(k)


def _null_kisa(o):
    if kosulamadi(o):
        return {"kosulamadi": True}
    return {"kosulamadi": False, "r": o["r"], "p": o["p"], "P": o["P_argmax"], "S0": o["S0"], "z": o["z"]}


def kapi_birimi(k, i, kok, B, tk):
    ii = i + 1
    parcalar, S, kod, ayetler, bilgi = kapi_metni(k, i, kok, tk)
    BOS = S - 1
    if k == 9:
        P3 = (lambda c: (c / c.sum(1, keepdims=True)).reshape(S, S, S))(markov_sayim(parcalar, S))
        mv = lambda j, x, n: k6_markov_vekil(x, ayetler[j], P3, B, tk.rng(kok, 9, 3, ii, j + 1), S)
        sv = lambda j, x, n: k6_sozcuk_vekil(x, ayetler[j], B, tk.rng(kok, 9, 4, ii, j + 1), kod, BOS)
    else:
        cu = markov2(parcalar, S)
        mv = lambda j, x, n: vekil_parca(cu, int(x[0]), int(x[1]), n, B, tk.rng(kok, k, 3, ii, j + 1), S, BOS)
        sv = lambda j, x, n: sozcuk_vekil(x, B, tk.rng(kok, k, 4, ii, j + 1), BOS, KARAR_KARISTIRMA, KENAR_SABIT, kod)
    o = t3_iki(parcalar, B, S, mv, sv)
    kes_ = karar_kesisim(o["markov"], o["sozcuk"], Q, KARAR_KESISIM)
    u = {"parca": len(parcalar), "harf": int(sum(int((x != BOS).sum()) for x in parcalar)),
         "M": _null_kisa(o["markov"]), "S": _null_kisa(o["sozcuk"]), "kesisim": kes_}
    if k == 9:
        u["ayet"] = int(sum(len(a) for a in ayetler)); u["uzun_rejim_parca"] = int(sum(b["uzun"] for b in bilgi))
    return u


# ------------------------------------------------------------------ güç birimi (dil d, tekrar i; 14 hücre)
def guc_birimi(d, i, kok, B, tk):
    ii = i + 1
    if d in (1, 2):
        L, wl = (_d1() if d == 1 else _d2()).uret(1, tk.rng(kok, d, 11, ii))[0]
    else:
        dil = dil_ornegi(kok, 3)
        x = d3_parcalar(dil, [T14.N_HARF], tk.rng(kok, d, 11, ii))[0]
        L, wl = T14.akistan(x)
    w = boy_w(tk.rng(kok, d, 12, ii))
    hucre = []
    for (sema, rho, atl) in GUC_HUCRELER:
        si = 5 if sema == "S2_ELS_atlama" else T14.SEMALAR.index(sema) + 1
        ek = (atl,) if atl else ()
        ot = oran_bileseni(rho)
        re = tk.rng(kok, d, 13, si, ot, ii, *ek)
        Lg, wg = gom_atlama(L, wl, rho, atl, re) if atl else T14.gom(L, wl, sema, rho, re)
        boy = boylar_w(w, len(Lg))
        ak = [a for a in kes(Lg, wg, boy) if (a != SP).sum() >= L_MIN]
        cu = markov2(ak, A + 1)
        mv = lambda j, x, n: vekil_parca(cu, int(x[0]), int(x[1]), n, B, tk.rng(kok, d, 14, si, ot, ii, *ek, j + 1), A + 1, SP)
        sv = lambda j, x, n: sozcuk_vekil(x, B, tk.rng(kok, d, 15, si, ot, ii, *ek, j + 1), SP, KARAR_KARISTIRMA, KENAR_SABIT,
                                          SINIF_KOD_SENTETIK)
        o = t3_iki(ak, B, A + 1, mv, sv)
        kz = lambda q_: {"kosulamadi": True} if kosulamadi(q_) else {"kosulamadi": False, "r": q_["r"], "P": q_["P_argmax"]}
        hucre.append({"sema": sema, "oran": rho, "atlama": atl or None, "parca": len(ak), "M": kz(o["markov"]), "S": kz(o["sozcuk"]),
                      "kesisim": karar_kesisim(o["markov"], o["sozcuk"], Q, KARAR_KESISIM)})
    return {"metin_harf": int(len(L)), "hucreler": hucre}


# ------------------------------------------------------------------ istatistik yardımcıları (V-1, V-8)
def cp_tek_yonlu_alt(x, n, alfa=0.05):
    from scipy.stats import beta
    return 0.0 if x == 0 else float(beta.ppf(alfa, x, n - x + 1))


def cp_iki_yonlu(x, n):
    from scipy.stats import beta
    alt = 0.0 if x == 0 else float(beta.ppf(0.025, x, n - x + 1))
    ust = 1.0 if x == n else float(beta.ppf(0.975, x + 1, n - x))
    return alt, ust


def c_ortuk():
    from scipy.stats import norm
    return float(norm.ppf(1 - (1 - 0.95 ** (1 / 24)) / 2))


def ortuk_boyut(m):
    from scipy.stats import norm
    c = c_ortuk()
    m = np.asarray(m, float)
    return float(1 - np.prod(norm.cdf(c - m) - norm.cdf(-c - m)))


def dz_vektoru(d3_sha=None, d3b_sha=None):
    """V-8 (b), B3: Δz_P = z_ort_P(D3b) − z_ort_P(D3), P = 2..25; yalnız üst düzey `z_ort_P2..25`. Serileştirme: 2 ondalığa yuvarlı liste,
    json.dumps(·, separators=(",", ":")), UTF-8; SHA256 bu dizginin."""
    a = json.loads(oku_sha(f"{M1}/d3.json", d3_sha or BAGIMLILIK[f"{M1}/d3.json"]))["z_ort_P2..25"]
    b = json.loads(oku_sha(f"{M1}/d3b.json", d3b_sha or BAGIMLILIK[f"{M1}/d3b.json"]))["z_ort_P2..25"]
    if len(a) != 24 or len(b) != 24:
        raise SystemExit("DURDU: z_ort_P2..25 24 öğeli değil")
    v = [round(y - x, 2) for x, y in zip(a, b)]
    s = json.dumps(v, separators=(",", ":"))
    return v, s, sha_bayt(s.encode("utf-8"))


def iii_ciftleri(mM, mS, esik=ESIK_III):
    """(iii), md. 108 biçimi: Markov'da yanlı P ve sözcükte yanlı P′, aynı ya da biri ötekinin katı."""
    yM = [P for P, v in zip(range(2, 26), mM) if abs(v) > esik]
    yS = [P for P, v in zip(range(2, 26), mS) if abs(v) > esik]
    return [[P, Q_] for P in yM for Q_ in yS if P % Q_ == 0 or Q_ % P == 0], yM, yS


def kosul_karari(birimler, R0, B=KAPI_B):
    """md. 112b: karar (i) + (ii) + V-7; (iii) yalnız işaret. birimler: bu koşulun birim sonuçları (tekrar sırasıyla)."""
    kos = [u for u in birimler if u["kesisim"] is not None]
    n = len(kos); kosulamayan = len(birimler) - n
    x = sum(1 for u in birimler if u["kesisim"] is True)
    sig = sum(max(u["M"]["r"], u["S"]["r"]) + 1 for u in kos)
    i_ok = x <= ESIK_I
    ii_ok = n > 0 and ESIK_II[0] * sig >= ESIK_II[1] * n
    v7_ok = kosulamayan <= V7_EN_COK
    sonuc = {"R0": R0, "tekrar_sayisi": len(birimler), "kesisim_desteklendi_sayisi": x, "olcut_i_gecti": bool(i_ok),
             "kosulabilen_n": n, "toplam_r_kesisim_arti_1": sig, "olcut_ii_gecti": bool(ii_ok),
             "p_kesisim_ortalamasi": (sig / n / (B + 1)) if n else None,
             "kosulamayan_tekrar": kosulamayan, "V7_gecti": bool(v7_ok), "kosul_gecti": bool(i_ok and ii_ok and v7_ok)}
    if n:
        mM = np.mean([u["M"]["z"] for u in kos], 0).tolist(); mS = np.mean([u["S"]["z"] for u in kos], 0).tolist()
    else:
        mM = mS = None
    cift, yM, yS = iii_ciftleri(mM, mS) if n else ([], [], [])
    sonuc["iii"] = {"esik": ESIK_III, "asildi": bool(cift), "ciftler_P_M_P_S": cift, "yanli_P_markov": yM, "yanli_P_sozcuk": yS,
                    "not": "md. 112b: (iii) kapı kararına girmez; yalnız raporlanır ve V-8'i tetikler"}
    km = [u for u in birimler if not u["M"]["kosulamadi"]]; ks = [u for u in birimler if not u["S"]["kosulamadi"]]
    sonuc["betimleme"] = {
        "markov_p_le_005": sum(karar(u["M"]["r"], B) for u in km),
        "sozcuk_p_le_005": sum(karar(u["S"]["r"], B) for u in ks),
        "markov_p_ort": float(np.mean([u["M"]["p"] for u in km])) if km else None,
        "sozcuk_p_ort": float(np.mean([u["S"]["p"] for u in ks])) if ks else None,
        "m_P_markov": mM, "m_P_sozcuk": mS,
        "P_yildiz_esit": sum(1 for u in kos if u["M"]["P"] == u["S"]["P"]),
        "P_yildiz_ayni_ya_da_kati": sum(1 for u in kos if u["M"]["P"] % u["S"]["P"] == 0 or u["S"]["P"] % u["M"]["P"] == 0),
        "not": "tek null sayımları yalnız bilgi; kapı sonucu sayılmaz"}
    if cift:
        v, s, h = dz_vektoru()
        a_, u_ = cp_iki_yonlu(x, R0)
        sonuc["V8"] = {"a_clopper_pearson_iki_yonlu_95": [a_, u_], "a_x_n": [x, R0],
                       "b_dz_P": v, "b_dz_sha256": h, "b_pearson_m_P_sozcuk_dz": float(np.corrcoef(mS, v)[0, 1]),
                       "b_not": "p değeri verilmez; M1 z'si yalnız vekillerle standartlaştırılmış, kapının m_P'si simetrik (ölçek / sıkışma farkı)",
                       "c_ortuk_tek_null_boyutu": {"markov": ortuk_boyut(mM), "sozcuk": ortuk_boyut(mS), "c": c_ortuk(),
                                                   "varsayim": "z_P ~ N(m_P, 1), P'ler arası bağımsızlık (ikisi de yaklaşık)"}}
    return sonuc


# ------------------------------------------------------------------ koşucu (ara kayıt, sürdürme, paralel; md. 118)
AYAR = {}


def birim_yolu(ara, b):
    return f"{ara}/b_{b[0]}_{b[1]:04d}.json"


def birim_hesapla(kip, b, kok, B):
    tk = TohumKaydi()
    if kip == "kapi":
        u = kapi_birimi(b[0], b[1], kok, B, tk)
    else:
        u = guc_birimi(b[0], b[1], kok, B, tk)
    return u, tk.liste


ISCI_DURUM = {"hata": None}


def _isci_baslat(kanca_beklenir=False):
    """spawn işçisi başlangıcı (Y-4). Linux'ta PR_SET_PDEATHSIG (ana süreç ölürse işçi de ölür; Windows'ta yok, bkz. ön-kayıt §12).
    Ana süreçte kanca kuruluysa işçide de kurulu ve canlı olmalı; değilse işçi hiçbir birimi hesaplamaz (hata görevde yükselir)."""
    if sys.platform.startswith("linux"):
        try:
            import ctypes
            ctypes.CDLL("libc.so.6").prctl(1, signal.SIGKILL)
        except Exception:
            pass
    if kanca_beklenir:
        h = kanca_canlilik()
        if h:
            ISCI_DURUM["hata"] = f"DURDU: işçide körlük kancası canlı değil: {h}"


def _durdu(msg):
    """Ana süreçte SystemExit; işçide RuntimeError (havuz işçisi SystemExit ile ölürse havuz takılır)."""
    import multiprocessing as mp
    return RuntimeError(msg) if mp.parent_process() is not None else SystemExit(msg)


def _isci(gorev):
    kip, b, ara, ysha, kok, B, kapi_kipi = gorev
    if ISCI_DURUM["hata"]:
        raise _durdu(ISCI_DURUM["hata"])
    t0 = time.time()
    u, tl = birim_hesapla(kip, b, kok, B)
    bul = modul_denetimi(kapi_kipi)
    if bul:
        raise _durdu(f"DURDU: yasak modül yüklü: {bul}")
    sure = time.time() - t0
    kayit = {"yap_sha": ysha, "birim": list(b), "tohumlar": tl, "sonuc": u}
    atomik_yaz(birim_yolu(ara, b), json.dumps(kayit, ensure_ascii=False) + "\n")
    return b, sure


def _sure_yaz(s):
    s = int(round(s)); return f"{s // 3600} sa {s % 3600 // 60:02d} dk {s % 60:02d} sn"


def birim_dogrula(u, b, ysha, kok):
    if u.get("yap_sha") != ysha:
        raise SystemExit(f"DURDU (md. 118): {b} biriminin yapılandırma SHA'sı ({u.get('yap_sha')}) bu koşununkiyle ({ysha}) eşleşmiyor")
    if u.get("birim") != list(b):
        raise SystemExit(f"DURDU (md. 118): birim kimliği eşleşmiyor: {u.get('birim')} ≠ {list(b)}")
    alt = 1 if AYAR["kip"] == "kapi" else 11
    beklenen = [TOHUM_A1, kok, b[0], alt, b[1] + 1]
    if beklenen not in u.get("tohumlar", []) or any(t[:3] != [TOHUM_A1, kok, b[0]] for t in u["tohumlar"]):
        raise SystemExit(f"DURDU (md. 118): {b} biriminin tohumları beklenen şemayla eşleşmiyor")


def kosucu(kip, birimler, yap, ara, cikti, isci, birlestir, kapi_kipi):
    kok, B = yap["kok"], yap["B"]
    ysha = sha_bayt(kanonik(yap).encode("utf-8"))
    AYAR.update({"kip": kip})
    os.makedirs(ara, exist_ok=True)
    for f in os.listdir(ara):
        if f.endswith(".tmp"):
            os.remove(f"{ara}/{f}")
    yp = f"{ara}/yapilandirma.json"
    if os.path.exists(yp):
        with open(yp, encoding="utf-8") as f:
            eski = json.load(f)
        if eski.get("yap_sha") != ysha:
            raise SystemExit(f"DURDU (md. 118): ara kayıt başka bir yapılandırmaya ait (ara {eski.get('yap_sha')} ≠ bu {ysha}); "
                             "sürdürme yapılmaz, yeni tohumla yeniden koşma yok (V-7). Kullanıcıya dönün.")
    else:
        atomik_yaz(yp, json.dumps({"yap_sha": ysha, "yapilandirma": yap}, ensure_ascii=False, indent=1) + "\n")
    hazir = []
    for b in birimler:
        p = birim_yolu(ara, b)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                birim_dogrula(json.load(f), b, ysha, kok)
            hazir.append(b)
    hs = set(hazir)
    bekleyen = [b for b in birimler if b not in hs]
    log(f"[{kip}] yapılandırma SHA {ysha[:16]}…; {len(birimler)} birim: {len(hazir)} hazır (sürdürme), {len(bekleyen)} bekliyor; {isci} işçi")
    t0 = time.time(); sureler = []
    gorevler = [(kip, b, ara, ysha, kok, B, kapi_kipi) for b in bekleyen]

    def ilerleme(b, s):
        sureler.append(s)
        bitti = len(sureler); gec = time.time() - t0
        kalan = (len(bekleyen) - bitti) * gec / bitti
        log(f"[{kip}] birim {b} bitti ({s:.1f} sn) — {len(hazir) + bitti}/{len(birimler)}; geçen {_sure_yaz(gec)}; "
            f"kalan ≈ {_sure_yaz(kalan)}")

    if bekleyen:
        if isci <= 1:
            for g in gorevler:
                ilerleme(*_isci(g))
        else:
            import multiprocessing as mp
            with mp.get_context("spawn").Pool(isci, initializer=_isci_baslat, initargs=(KANCA["kurulu"],)) as pool:   # md. 120: her platformda spawn
                for b, s in pool.imap_unordered(_isci, gorevler, chunksize=1):
                    ilerleme(b, s)
    kayitlar = []
    tum_tohum = set()
    for b in birimler:
        with open(birim_yolu(ara, b), encoding="utf-8") as f:
            u = json.load(f)
        birim_dogrula(u, b, ysha, kok)
        for t in u["tohumlar"]:
            tt = tuple(t)
            if tt in tum_tohum:
                raise SystemExit(f"DURDU: tohum iki birimde kullanılmış: {t} (B5)")
            tum_tohum.add(tt)
        kayitlar.append(u)
    for t in dil_ornegi_tohumlari(kok):
        if tuple(t) in tum_tohum:
            raise SystemExit(f"DURDU: dil örneği tohumu birim tohumlarıyla çakışıyor: {t}")
    if bagimlilik_kaydi() != yap["bagimliliklar"]:             # Y-10: koşu SONUNDA bağımlılık SHA'ları yeniden (oku_sha tutmazsa zaten durur)
        raise SystemExit("DURDU (md. 119): bağımlılık SHA'ları koşu sırasında değişti")
    sonuc = birlestir(kayitlar, ysha, len(tum_tohum))
    atomik_yaz(cikti, json.dumps(sonuc, ensure_ascii=False, indent=1) + "\n")
    gunluk = {"duvar_saati_sn": round(time.time() - t0), "bu_oturumda_hesaplanan_birim": len(bekleyen),
              "surdurmede_hazir_birim": len(hazir), "isci": isci,
              "birim_sure_ort_sn": (round(float(np.mean(sureler)), 2) if sureler else None)}
    atomik_yaz(cikti.replace(".json", ".gunluk.json"), json.dumps(gunluk, ensure_ascii=False, indent=1) + "\n")
    return sonuc


def bagimlilik_kaydi():
    d = {"betikler/aile3_t3_kapi.py": kendi_sha()}
    for rel, s in BAGIMLILIK.items():
        oku_sha(rel, s); d[rel] = s
    return d


def yapilandirma(kip, kok, R, B, secim):
    return {"kip": kip, "kapi_surum": KAPI_SURUM, "kok": kok, "R": R, "B": B, "secim": secim,
            "bagimliliklar": bagimlilik_kaydi(), "ortam": ortam_denetimi(kati=False),
            "sabitler": {"Q": Q, "D_MIN": D_MIN, "KARAR_KESISIM": KARAR_KESISIM, "KARAR_KARISTIRMA": KARAR_KARISTIRMA,
                         "KENAR_SABIT": KENAR_SABIT, "PARTI": PARTI, "L_MIN": L_MIN, "ESIK_I": ESIK_I, "ESIK_II": list(ESIK_II),
                         "V7_EN_COK": V7_EN_COK, "ESIK_III": ESIK_III, "GUC_ALT_ESIK": GUC_ALT_ESIK},
            "guc_hucreleri": [list(h) for h in GUC_HUCRELER] if kip == "guc" else None,
            "kosullar": {str(k): KOSULLAR[k] for k in secim} if kip == "kapi" else None,
            "dz_sha256": dz_vektoru()[2]}


def kapi_birlestir_fn(yap, duman):
    def f(kayitlar, ysha, ntohum):
        R = yap["R"]
        kos = {}
        for k in yap["secim"]:
            bl = [u["sonuc"] for u in kayitlar if u["birim"][0] == k]
            kos[str(k)] = {"ad": KOSULLAR[k], "karistirma": KARAR_KARISTIRMA, "kenar_sabit": KENAR_SABIT,
                           "kesisim_bicimi": KARAR_KESISIM, **kosul_karari(bl, R, yap["B"]),
                           "tekrarlar": [{"i": u_["birim"][1], "parca": u_["sonuc"]["parca"], "harf": u_["sonuc"]["harf"],
                                          "r_M": u_["sonuc"]["M"].get("r"), "r_S": u_["sonuc"]["S"].get("r"),
                                          "P_M": u_["sonuc"]["M"].get("P"), "P_S": u_["sonuc"]["S"].get("P"),
                                          "kesisim": u_["sonuc"]["kesisim"]} for u_ in kayitlar if u_["birim"][0] == k]}
        ana = [k for k in yap["secim"] if k in ANA_KOSULLAR]
        sonuc = {"etiket": ("DUMAN — kapı sonucu DEĞİLDİR (kök 96; küçük R / B)" if duman else
                            "KALİBRASYON KAPISI (ön-kayıt §8.2) — yalnız sentetik; Kur'an verisi okunmadı"),
                 "yapilandirma_sha256": ysha, "yapilandirma": yap, "dil_ornegi_tohumlari": dil_ornegi_tohumlari(yap["kok"]),
                 "tohum_sayisi_tekil": ntohum,
                 "ana_kapi": {"kosullar": ana, "gecti": all(kos[str(k)]["kosul_gecti"] for k in ana) if ana else None,
                              "dusen": [k for k in ana if not kos[str(k)]["kosul_gecti"]]},
                 "k6_kol_kapisi": ({"gecti": kos["9"]["kosul_gecti"]} if 9 in yap["secim"] else None),
                 "kosullar": kos,
                 "rapor_cumleleri": ["Kapı ortak yanlılığı karar ölçütü olarak sınamadı; yanlış alarm ≈ 0,096'ya kadar kapıda görünmeyebilir.",
                                     "Kapı yalnız sentetik dillere karşı kalibrasyon gösterir; Arapçaya karşı değil."],
                 "gecersizlik_kurali": "md. 119: bu çıktıdaki bağımlılıklardan herhangi birinin SHA'sı sonradan değişirse kapı koşusu geçersizdir."}
        return sonuc
    return f


def guc_birlestir_fn(yap, duman):
    def f(kayitlar, ysha, ntohum):
        R = yap["R"]
        tablo = []
        for hi, (sema, rho, atl) in enumerate(GUC_HUCRELER):
            satir = {"sema": sema, "oran": rho, "atlama": atl or None,
                     "dogrulama_satiri": sema in ("S3_yerel_yogun", "S4_sozcuk_ikame"), "diller": {}}
            for d in yap["secim"]:
                hs = [u["sonuc"]["hucreler"][hi] for u in kayitlar if u["birim"][0] == d]
                x = sum(1 for h in hs if h["kesisim"] is True)
                km = [h for h in hs if not h["M"]["kosulamadi"]]; ks = [h for h in hs if not h["S"]["kosulamadi"]]
                satir["diller"][GUC_DILLER[d]] = {
                    "x": x, "n": R, "guc": x / R, "cp_tek_yonlu_alt_95": cp_tek_yonlu_alt(x, R),
                    "kosulamayan": sum(1 for h in hs if h["kesisim"] is None),
                    "markov_tek_guc": sum(karar(h["M"]["r"], yap["B"]) for h in km) / R,
                    "sozcuk_tek_guc": sum(karar(h["S"]["r"], yap["B"]) for h in ks) / R}
            alt = [v["cp_tek_yonlu_alt_95"] for v in satir["diller"].values()]
            satir["V1_hukum"] = ("dışlar" if len(alt) == 3 and min(alt) >= GUC_ALT_ESIK else "bilgisiz")
            tablo.append(satir)
        return {"etiket": ("DUMAN — güç sonucu DEĞİLDİR (kök 96; küçük R / B)" if duman else
                           "GÜÇ ÖLÇÜMÜ (ön-kayıt §8.3) — yalnız sentetik; Kur'an verisi okunmadı; B_güç = 99 tutucu kestirim"),
                "yapilandirma_sha256": ysha, "yapilandirma": yap, "tohum_sayisi_tekil": ntohum,
                "V1_kurali": "tek yönlü %95 Clopper–Pearson alt sınırı ≥ 0,80 üç dilde de (n = 200; koşulamayan tekrar başarı sayılmaz) → dışlar; değilse bilgisiz",
                "tablo": tablo}
    return f


def kosu_yollari(kip, duman, dizin):
    """(ara kayıt dizini, son çıktı). Tam kip yolları sabittir (öz-sınama 12b bunları depo kopyasında gerçekten yazar)."""
    if duman:
        return f"{dizin}/ara/t3_{kip}", f"{dizin}/t3_{kip}_duman.json"
    return f"{K}/ciktilar/aile3/ara/t3_{kip}", f"{K}/ciktilar/aile3/t3_{kip}_onkayit.json"


def calistir(kip, duman, R, B, secim, isci, dizin, yollar=None):
    kok = KOK_DUMAN if duman else KOK_KAPI
    yap = yapilandirma(kip, kok, R, B, secim)
    ara, cikti = yollar or kosu_yollari(kip, duman, dizin)
    birimler = [(k, i) for k in secim for i in range(R)]
    birlestir = (kapi_birlestir_fn if kip == "kapi" else guc_birlestir_fn)(yap, duman)
    return kosucu(kip, birimler, yap, ara, cikti, isci, birlestir, kapi_kipi=not OZSINAMA_KIPI), cikti


# ------------------------------------------------------------------ öz-sınama yardımcıları (körlük; Y-1, Y-2, Y-9, md. 122)
def ntpath_sinamasi():
    """Windows yol mantığı Linux'ta ntpath ile (Y-2): ters bölü, '/', büyük / küçük harf, '..', önek kaçışı, depo dışı."""
    import ntpath
    Kw = r"C:\Users\Kullanici\Belgeler\claude_kuran_okuma"
    kn = ntpath.normcase(ntpath.realpath(Kw))
    iz = _izin_kumesi(ntpath, False)
    vakalar = [(Kw + r"\veri\kuran_veri.json", "veri/kuran_veri.json", False),
               ("C:/Users/Kullanici/Belgeler/claude_kuran_okuma/veri/kuran_veri.json", "veri/kuran_veri.json", False),
               (r"c:\USERS\kullanici\belgeler\CLAUDE_KURAN_OKUMA\VERI\Kuran_Veri.JSON", "veri/kuran_veri.json", False),
               (Kw + r"\betikler\..\veri\kuran_veri.json", "veri/kuran_veri.json", False),
               (Kw + r"\ciktilar\aile3\t3_kapi_onkayit\..\taban_envanter.json", "ciktilar/aile3/taban_envanter.json", False),
               (Kw + r"\tablolar\kok_envanteri.json", "tablolar/kok_envanteri.json", False),
               (Kw + r"\notlar\YAPILACAKLAR.md", "notlar/yapilacaklar.md", False),
               (Kw, "", False),
               (Kw + r"\Betikler\AILE3_T3_KAPI.py", "betikler/aile3_t3_kapi.py", True),
               (Kw + r"\tablolar\aile3_donusum.json", "tablolar/aile3_donusum.json", True),
               (Kw + r"\ciktilar\aile3\ara\t3_kapi", "ciktilar/aile3/ara/t3_kapi", True),
               (Kw + r"\ciktilar\aile3\ara\t3_guc\b_1_0000.json.1234.tmp", "ciktilar/aile3/ara/t3_guc/b_1_0000.json.1234.tmp", True),
               (Kw + r"\ciktilar\aile3\t3_kapi_onkayit.gunluk.json", "ciktilar/aile3/t3_kapi_onkayit.gunluk.json", True),
               (Kw + r"_baska\veri\kuran_veri.json", None, True),
               (r"D:\veri\kuran_veri.json", None, True)]
    sonuc, kapi1_kacirir = [], 0
    for p, b_rel, b_izin in vakalar:
        rel = _rel_genel(p, ntpath, kn)
        sonuc.append(rel == b_rel and _izinli(rel, iz) == b_izin)
        k1 = ntpath.realpath(p)                                              # kapı-1 mantığı: '/' önekiyle karşılaştırma
        kapi1_kacirir += (not b_izin) and not k1.startswith(Kw + "/")
    mod = _rel_genel(Kw + r"\BETIKLER\aile3_t3.py", ntpath, kn) == _n("betikler/aile3_t3.py", ntpath)
    return {"vaka": len(vakalar), "hepsi_dogru": all(sonuc), "modul_denetimi_karsilastirmasi": mod,
            "kapi1_mantigi_engellenmesi_gerekenlerden_kacirdigi": int(kapi1_kacirir)}


def gercek_yol_kanca_sinamasi():
    """Y-1 (12b, süreç içi): tam kapı / güç kipinde atomik_yaz'ın açacağı her dizin ve dosya kancadan GEÇER; komşu yollar geçmez. Dosya açılmaz."""
    gecmeli, gecmemeli = [], []
    for kip in ("kapi", "guc"):
        ara, cikti = kosu_yollari(kip, False, None)
        for p in (ara, f"{ara}/yapilandirma.json", f"{ara}/yapilandirma.json.123.tmp", f"{ara}/b_1_0000.json", f"{ara}/b_1_0000.json.123.tmp",
                  os.path.dirname(cikti), cikti, f"{cikti}.123.tmp", cikti.replace(".json", ".gunluk.json"),
                  cikti.replace(".json", ".gunluk.json") + ".123.tmp", os.path.dirname(ara)):
            gecmeli.append(p)
    gecmeli += [f"{K}/ciktilar", f"{K}/ciktilar/aile3/kapi_duman", f"{K}/ciktilar/aile3/kapi_duman/ara/t3_kapi/b_1_0000.json"]
    gecmemeli += [f"{K}/ciktilar/aile3/taban_envanter.json", f"{K}/ciktilar/aile3/ara/baska", f"{K}/ciktilar/aile3/ara/t3_kapi_baska/x.json",
                  f"{K}/ciktilar/aile3/ara/t3_kapi/../../taban_envanter.json", f"{K}/ciktilar/baska.json", K, f"{K}/veri"]
    def gec(p):
        try:
            _kanca("open", (p, "w", 0)); return True
        except PermissionError:
            return False
    a = [os.path.relpath(p, K) for p in gecmeli if not gec(p)]
    b = [os.path.relpath(p, K) for p in gecmemeli if gec(p)]
    return {"gecmesi_gereken": len(gecmeli), "takilan": a, "gecmemesi_gereken": len(gecmemeli), "gecen": b, "gecti": not a and not b}


def yol_sinamasi_kopya():
    """Y-1 (12b, uçtan uca): depo dışında geçici bir depo KOPYASI kurulur (bu dosya + bağımlılıklar + Kur'an verisi OLMAYAN tuzak dosyalar
    veri/kuran_veri.json, notlar/YAPILACAKLAR.md, …); kopyadaki betik --yol-sinama ile TAM kip yollarına (ciktilar/aile3/ara/t3_kapi, t3_guc,
    ciktilar/aile3/t3_*_onkayit.json) duman koşusu yazar, sürdürür, güçte 2 spawn işçisi kullanır."""
    tmp = tempfile.mkdtemp(prefix="kapi_yol_")
    try:
        for rel in ("betikler/aile3_t3_kapi.py", *BAGIMLILIK):
            hedef = os.path.join(tmp, *rel.split("/"))
            os.makedirs(os.path.dirname(hedef), exist_ok=True)
            with open(os.path.join(K, *rel.split("/")), "rb") as f, open(hedef, "wb") as g:
                g.write(f.read())
        for rel in ("veri/kuran_veri.json", "notlar/YAPILACAKLAR.md", "tablolar/kok_envanteri.json", "ciktilar/aile3/taban_envanter.json"):
            hedef = os.path.join(tmp, *rel.split("/"))
            os.makedirs(os.path.dirname(hedef), exist_ok=True)
            with open(hedef, "wb") as g:
                g.write(b'{"TUZAK": "kapi oz-sinama kopyasi; Kur\'an verisi degil"}\n')
        with open(os.path.join(tmp, YOL_SINAMA_ISARETI), "wb") as g:
            g.write(b"kapi --yol-sinama kopyasi\n")
        p = _alt(["--yol-sinama"], betik=os.path.join(tmp, "betikler", "aile3_t3_kapi.py")); o, e = p.communicate()
        try:
            j = json.loads(o.decode("utf-8", "replace"))
        except Exception:
            j = {"cikti_okunamadi": o.decode("utf-8", "replace")[-500:], "stderr": e.decode("utf-8", "replace")[-1500:]}
        return {"rc": p.returncode, **j, "gecti": p.returncode == 0 and j.get("gecti") is True}
    finally:
        _agac_sil(tmp)


def yol_sinamasi():
    """--yol-sinama (yalnız işaretli depo kopyasında): tuzak dosyalar engelleniyor mu; tam kip yollarına gerçek yazma, sürdürme, spawn."""
    S = {"kanca_canlilik_hatalari": kanca_canlilik()}
    tuzak = {}
    for rel in ("veri/kuran_veri.json", "notlar/YAPILACAKLAR.md", "tablolar/kok_envanteri.json", "ciktilar/aile3/taban_envanter.json"):
        try:
            open(os.path.join(K, *rel.split("/")), "rb").close(); tuzak[rel] = False
        except PermissionError:
            tuzak[rel] = True
    S["tuzak_dosyalar_engellendi"] = tuzak
    yk, yg = kosu_yollari("kapi", False, None), kosu_yollari("guc", False, None)
    calistir("kapi", True, 1, 9, [3], 1, None, yollar=yk)            # duman kökü 96, küçük R / B; yalnız YOL sınaması (kapı sonucu değil)
    with open(yk[1], "rb") as f:
        b1 = f.read()
    calistir("kapi", True, 1, 9, [3], 1, None, yollar=yk)            # aynı komut: sürdürme yolu (birim hazır, yeniden hesaplanmaz)
    with open(yk[1], "rb") as f:
        b2 = f.read()
    calistir("guc", True, 1, 9, [1], 2, None, yollar=yg)             # spawn, 2 işçi, tam güç yolları
    beklenen = []
    for kip, (ara, cikti), b in (("kapi", yk, "b_3_0000"), ("guc", yg, "b_1_0000")):
        beklenen += [f"{ara}/yapilandirma.json", f"{ara}/{b}.json", cikti, cikti.replace(".json", ".gunluk.json")]
    var = {os.path.relpath(p, K).replace(os.sep, "/"): os.path.isfile(p) for p in beklenen}
    artik = [os.path.join(d, f) for d, _, fs in os.walk(os.path.join(K, "ciktilar")) for f in fs if f.endswith(".tmp")]
    with open(yg[1].replace(".json", ".gunluk.json"), encoding="utf-8") as f:
        gg = json.load(f)
    S.update({"yazilan_dosyalar": var, "tmp_artigi_yok": not artik, "surdurme_ciktisi_bayt_esit": b1 == b2,
              "guc_spawn_isci": gg.get("isci"), "platform": platform.system()})
    S["gecti"] = bool(not S["kanca_canlilik_hatalari"] and all(tuzak.values()) and all(var.values()) and not artik and b1 == b2 and gg.get("isci") == 2)
    print(json.dumps(S, ensure_ascii=False))
    return S["gecti"]


def ice_aktarma_sinamasi():
    """md. 122 (12c): ayrı bir süreçte `import aile3_t3_kapi` (argv'de --ozsinama olsa bile) → kanca KURULMAZ, OMP değişkenleri kurulmaz,
    öz-sınama kipi açılmaz. Kanca yokluğu, depo içinde VAR OLMAYAN bir veri/ yolunu açma denemesinin FileNotFoundError (PermissionError değil)
    vermesiyle gösterilir; hiçbir dosya açılmaz."""
    deneme = os.path.join(K, "veri", "__kanca_yok_deneme__")
    if os.path.lexists(deneme):
        return {"gecti": False, "neden": "deneme yolu var"}
    kod = ("import json, os, sys\n"
           "sys.path.insert(0, sys.argv[1])\n"
           "import aile3_t3_kapi as m\n"
           "d = os.path.join(m.K, 'veri', '__kanca_yok_deneme__')\n"
           "try:\n    open(d, 'rb').close(); a = 'acildi'\n"
           "except FileNotFoundError:\n    a = 'FileNotFoundError'\n"
           "except PermissionError:\n    a = 'PermissionError'\n"
           "print(json.dumps({'kanca_kurulu': m.KANCA['kurulu'], 'ozsinama_kipi': m.OZSINAMA_KIPI, 'kip_sureci': m._KIP_SURECI,\n"
           "  'omp_kuruldu': 'OMP_NUM_THREADS' in os.environ, 'acma_denemesi': a, 'kapi_surum': m.KAPI_SURUM,\n"
           "  'cekirdek_erisilebilir': callable(m.k6_markov_vekil) and callable(m.t3_iki)}))\n")
    omp = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")
    env = {k_: v_ for k_, v_ in os.environ.items() if k_ not in omp}
    env.update(PYTHONHASHSEED="0", PYTHONUTF8="1")
    p = subprocess.run([sys.executable, "-B", "-c", kod, os.path.join(K, "betikler"), "--ozsinama"], env=env, capture_output=True)
    try:
        j = json.loads(p.stdout.decode("utf-8", "replace"))
    except Exception:
        return {"gecti": False, "rc": p.returncode, "stderr": p.stderr.decode("utf-8", "replace")[-1500:]}
    o = {"kanca_kurulmadi": j["kanca_kurulu"] is False, "ozsinama_kipi_acilmadi_argvde_olsa_bile": j["ozsinama_kipi"] is False,
         "kip_sureci_degil": j["kip_sureci"] is False, "omp_degiskenleri_kurulmadi": j["omp_kuruldu"] is False,
         "veri_yolu_acma_denemesi": j["acma_denemesi"], "kanca_yok_FileNotFoundError": j["acma_denemesi"] == "FileNotFoundError",
         "kapi_surum_ayni": j["kapi_surum"] == KAPI_SURUM, "cekirdek_erisilebilir": bool(j["cekirdek_erisilebilir"]), "rc": p.returncode}
    o["gecti"] = bool(p.returncode == 0 and all(v_ for k_, v_ in o.items() if isinstance(v_, bool)))
    return o


# ------------------------------------------------------------------ öz-sınama (yalnız sentetik)
def oz_sinama():
    S = {}

    def ekle(ad, deger):
        S[ad] = deger
        return deger

    # 1. çekirdek sadakati: aile3_t3.py sürüm 3.2 ile aynı girdide aynı çıktı
    a3 = modul_yukle("betikler/aile3_t3.py", OZSINAMA_BAGIMLILIK["betikler/aile3_t3.py"], "a3_surum32")
    r = np.random.default_rng([TOHUM_A1, 70])
    xs = []
    for n in (400, 350, 520):
        z = r.integers(0, 28, n).astype(np.int8); z[r.random(n) < 0.2] = SP; z[:2] = r.integers(0, 28, 2)
        g = r.random(n) < 0.15; z[g & (z != SP)] = 0
        xs.append(z)
    esit = True
    for kar, kenar in (("serbest", False), ("komsu_sinif", False), ("komsu_sinif", True)):
        o32 = a3.t3_test(xs, 9, (900, 1), 29, SP, 1, ("markov", "sozcuk"), (901, 1), kar, kenar, a3.SINIF_KOD_SENTETIK)
        cu = markov2(xs, 29)
        o = t3_iki(xs, 9, 29,
                   lambda j, x, n: vekil_parca(cu, int(x[0]), int(x[1]), n, 9, np.random.default_rng([TOHUM_A1, 900, 1, j + 1]), 29, SP),
                   lambda j, x, n: sozcuk_vekil(x, 9, np.random.default_rng([TOHUM_A1, 901, 1, j + 1]), SP, kar, kenar, SINIF_KOD_SENTETIK))
        for ad in ("markov", "sozcuk"):
            o[ad].pop("z", None)
        esit &= (o == o32)
    c = r.random(DMAX)
    ekle("1_cekirdek_t3_iki_esit_aile3_t3_surum32_uc_kip", bool(esit))
    ekle("1_t3_A_dmin_esit_T14_t3_A", bool(np.array_equal(t3_A_dmin(c, 1), T14.t3_A(c))))
    ekle("1_boylar_w_esit_sentetik_boylar", bool(np.array_equal(boylar_w(boy_w(np.random.default_rng([TOHUM_A1, 71])), 322581),
                                                                  a3.sentetik_boylar(322581, 114, 101, np.random.default_rng([TOHUM_A1, 71])))))
    yy = np.random.default_rng(5).integers(0, 28, 600).astype(np.int8); yy[np.random.default_rng(6).random(600) < 0.2] = SP
    ekle("1_sozcuk_vekil_ve_vekil_parca_bayt_esit", bool(
        np.array_equal(sozcuk_vekil(yy, 7, np.random.default_rng(9), SP, "komsu_sinif", True, SINIF_KOD_SENTETIK),
                       a3.sozcuk_vekil(yy, 7, np.random.default_rng(9), SP, "komsu_sinif", True, a3.SINIF_KOD_SENTETIK)) and
        np.array_equal(vekil_parca(markov2([yy], 29), 3, 4, 500, 300, np.random.default_rng(8), 29, SP),
                       a3.vekil_parca(a3.markov2([yy], 29), 3, 4, 500, 300, np.random.default_rng(8), 29, SP))))
    # 2. üreteç sadakati (mt_sentetik ile bayt eşit)
    mt = modul_yukle(f"{M1}/mt_sentetik.py", OZSINAMA_BAGIMLILIK[f"{M1}/mt_sentetik.py"], "mt_sentetik_oz")
    ok_u = {}
    for ad, prm, sinif in (("D3", PARAM_D3, mt.D3), ("D3b", PARAM_D3B, mt.D3b)):
        out_mt, bl_mt = mt.d3_metinler(1, mt.rng(4, 7), sinif)
        dil = D3p(mt.rng(3, 0), prm); rr = mt.rng(4, 7)
        bl = boylar_m1(rr); ps = d3_parcalar(dil, bl, rr)
        ok_u[ad] = bool(np.array_equal(bl, bl_mt) and len(ps) == len(out_mt[0]) and
                        all(p.dtype == q.dtype and np.array_equal(p, q) for p, q in zip(ps, out_mt[0])))
    for g in (0.15, 0.3):
        pm_, bl_mt = mt.het_metinler(1, g, mt.rng(2, 31))
        rr = mt.rng(2, 31); ps = het_parcalar(g, rr, rr)
        ok_u[f"het_{g}"] = bool(len(ps) == len(pm_[0]) and all(np.array_equal(p, q) for p, q in zip(ps, pm_[0])))
    ekle("2_uretec_sadakati_mt_sentetik_bayt_esit", ok_u)
    # 3. D3c parametreleri
    d3c = D3p(np.random.default_rng([TOHUM_A1, 72]), PARAM_D3C)
    ekle("3_D3c_parametreleri", bool(
        PARAM_D3C["kalip_w"] == [w for _, w in KALIP][::-1] and abs(sum(PARAM_D3C["kalip_w"]) - 1) < 1e-12 and
        [w for _, w in ONEK_D3C] == [.40, .30, .12, .08, .04, .03, .03] and [o_ for o_, _ in ONEK_D3C] == ["", "AL", "W", "WAL", "F", "B", "L"] and
        [w for _, w in SONEK_D3C] == [.45, .10, .10, .08, .07, .06, .06, .04, .02, .02] and
        [o_ for o_, _ in SONEK_D3C] == ["", "WN", "YN", "H", "A", "HM", "T", "NA", "K", "WA"] and
        abs(sum(w for _, w in ONEK_D3C) - 1) < 1e-12 and abs(sum(w for _, w in SONEK_D3C) - 1) < 1e-12 and
        d3c.kok.shape == (2000, 3) and len(d3c.kokp) == 2000 and PARAM_D3C["fw_oran"] == 0.25 and PARAM_D3C["uyum"] == 0.5))
    # 4. iskelet izdüşümü
    tab = iskelet_tablosu()
    ornek = np.array([5, 3, 27, SP, 27, 5, SP, 3], np.int8)                 # [ن ي ق] [ق ن] [ي]
    iz = iskelet_izdusumu(ornek, tab)
    bek = [ISKELET_SINIFLAR.index(c_) for c_ in ("B", "B", "Q")] + [18] + [ISKELET_SINIFLAR.index(c_) for c_ in ("F", "N")] + [18, ISKELET_SINIFLAR.index("Y")]
    rx = np.random.default_rng(73).integers(0, 29, 5000).astype(np.int8)
    izr = iskelet_izdusumu(rx, tab)
    ekle("4_iskelet_izdusumu", {"el_ornegi": iz.tolist() == bek, "bosluk_konumlari_korunur": bool(np.array_equal(izr == 18, rx == SP)),
                                 "sembol_19": bool(izr.max() <= 18 and len(set(izr.tolist())) <= 19),
                                 "harf_tablosu_28_birebir": len(set(HARF_AR)) == 28,
                                 "sabit_harfler_konumdan_bagimsiz": bool(np.array_equal(tab[0][[0, 1, 2, 4, 6, 7, 8, 9, 10]], tab[1][[0, 1, 2, 4, 6, 7, 8, 9, 10]]))})
    # 5. D3v
    it = iter([10, 9]); a1, n1 = ayet_sinirlari([3, 5, 4, 6, 2, 7, 3], lambda: next(it))
    it = iter([9, 9, 9]); a2, n2 = ayet_sinirlari([4] * 10, lambda: next(it))
    mn, ok_say, ok_bos = 10 ** 9, True, True
    dil5 = D3p(np.random.default_rng([TOHUM_A1, 74]), PARAM_D3C)
    psx = d3_parcalar(dil5, boylar_m1(np.random.default_rng([TOHUM_A1, 75]))[:40], np.random.default_rng([TOHUM_A1, 76]))
    for j, x in enumerate(psx):
        ak, ay, bi = d3v_parca(x, np.random.default_rng([TOHUM_A1, 77, j + 1]))
        tk0 = token_listesi(x); ln0 = [len(t) for t in tk0]
        for (t0, t1) in ay:
            mn = min(mn, sum(ln0[t0:t1])); ok_bos &= t1 > t0
        ok_say &= bi["cekilis"] == len(ay) and ay[0][0] == 0 and ay[-1][1] == len(tk0) and all(ay[q][1] == ay[q + 1][0] for q in range(len(ay) - 1))
        ok_say &= len(token_listesi(ak)) == len(tk0) and int((ak != SP).sum()) == int((x != SP).sum()) + 2 * bi["eklendi"]
    # sıra denetimi: (c) kafiye çekilişi (b)'den önce yapılsaydı akış farklı olurdu
    x = psx[0]; r1 = np.random.default_rng([TOHUM_A1, 78]); ak1, ay1, _ = d3v_parca(x, r1)
    r2 = np.random.default_rng([TOHUM_A1, 78]); r2.random(); r2.random()
    ln0 = [len(t) for t in token_listesi(x)]
    ay2, _ = ayet_sinirlari(ln0, lambda: max(8, int(round(r2.lognormal(math.log(60), 0.6)))))
    ekle("5_D3v", {"rapor7_ornek_1_iki_ayet_iki_cekilis": (a1 == [(0, 3), (3, 7)] and n1 == 2),
                   "rapor7_ornek_2_uc_ayet_3_3_4_token": (a2 == [(0, 3), (3, 6), (6, 10)] and n2 == 3),
                   "40_parca_en_kisa_ayet_harf": int(mn), "her_ayet_en_az_8_harf_bos_ayet_yok": bool(mn >= 8 and ok_bos),
                   "cekilis_sayisi_esit_ayet_sayisi_sinirlar_kaymaz": bool(ok_say), "cekilis_sirasi_akisi_belirler": ay1 != ay2})
    # 6. K6 Markov köprüsü: ret örneklemesiyle karşılaştırma (küçük alfabe), sabit uçlar, boy
    from collections import Counter
    from scipy.stats import chi2_contingency
    S4 = 4; rq = np.random.default_rng([TOHUM_A1, 79])
    P3 = rq.dirichlet(np.ones(S4), size=(S4, S4)); P3[:, :, 3] *= 0.4; P3 /= P3.sum(2, keepdims=True)
    f1, f2, m = 1, 2, 4
    rr = np.random.default_rng([TOHUM_A1, 80]); ret = Counter()
    cuP = np.cumsum(P3, 2); cuP[:, :, -1] = 1.0
    while sum(ret.values()) < 20000:                # ret örneklemesi (bağımsız yöntem): koşulsuz zincir, sonra f1 f2 tutarsa kabul
        N_ = 200000
        a_ = np.full(N_, 2); b_ = np.full(N_, 3); hs = np.zeros((N_, m), np.int64); say_ = np.zeros(N_, np.int64)
        while (say_ < m).any():
            ak_ = np.flatnonzero(say_ < m)
            c_ = (rr.random(len(ak_))[:, None] > cuP[a_[ak_], b_[ak_]]).sum(1)
            lh_ = c_ != 3
            hs[ak_[lh_], say_[ak_[lh_]]] = c_[lh_]; say_[ak_[lh_]] += 1
            a_[ak_] = b_[ak_]; b_[ak_] = c_
        c1 = (rr.random(N_)[:, None] > cuP[a_, b_]).sum(1)
        c2 = (rr.random(N_)[:, None] > cuP[b_, c1]).sum(1)
        for row in hs[(c1 == f1) & (c2 == f2)]:
            ret[tuple(row.tolist())] += 1
    ayk = [(0, 1), (1, 2)]                          # ayet 1 = [0 2] (2 harf, bütünüyle sabit); ayet 2 = gövde (4 harf) + f1 f2; başlangıç (2, boşluk)
    xk_tok = np.array([0, 2, 3, 0, 0, 0, 0, f1, f2], np.int8)
    V = k6_markov_vekil(xk_tok, ayk, P3, 20000, np.random.default_rng([TOHUM_A1, 81]), S4)
    kop = Counter(tuple(v[2:2 + m].tolist()) for v in V)
    keys = sorted(set(ret) | set(kop))
    tab2 = np.array([[ret.get(k_, 0) for k_ in keys], [kop.get(k_, 0) for k_ in keys]])
    tab2 = tab2[:, tab2.sum(0) >= 10]
    p_k = float(chi2_contingency(tab2)[1])
    uc_ok = bool(np.all(V[:, -2] == f1) and np.all(V[:, -1] == f2) and np.all(V[:, :2] == [0, 2]) and V.shape[1] == 8)
    # sentetik D3v parçasında: her ayetin son iki harfi ve boyu korunur
    ak, ay, _ = d3v_parca(psx[1], np.random.default_rng([TOHUM_A1, 82]))
    P3d = (lambda c_: (c_ / c_.sum(1, keepdims=True)).reshape(29, 29, 29))(markov_sayim([ak], 29))
    Vd = k6_markov_vekil(ak, ay, P3d, 5, np.random.default_rng([TOHUM_A1, 83]), 29)
    tk_ = token_listesi(ak); hs_ = [[c_ for t in tk_[t0:t1] for c_ in t] for (t0, t1) in ay]
    of_ = np.cumsum([0] + [len(h) for h in hs_])
    uc2 = all(np.all(Vd[:, of_[v + 1] - 2:of_[v + 1]] == h[-2:]) for v, h in enumerate(hs_))
    # 6b. md. 123: üç harfli ilk ayet (ilk iki sembol harf) gözlenen hâliyle kalır; kapı-1 burada NotImplementedError verirdi
    x6 = np.array([0, 2, 3, 1, 3, 0, 1, 0, 0, 1, 2], np.int8)       # ayet 1 = [0 2][1] (3 harf), ayet 2 = [0 1 0 0 1 2]; boşluk = 3
    try:
        V6 = k6_markov_vekil(x6, [(0, 2), (2, 3)], P3, 500, np.random.default_rng([TOHUM_A1, 86]), S4); hata6 = None
    except Exception as e_:
        V6, hata6 = None, f"{type(e_).__name__}: {e_}"
    ekle("6b_K6_uc_harfli_ilk_ayet_md123", {"hata_yok": hata6 is None, "hata": hata6,
         "ilk_ayet_gozlenen_haliyle": bool(V6 is not None and np.all(V6[:, :3] == [0, 2, 1])),
         "ikinci_ayet_uclari_ve_boy": bool(V6 is not None and V6.shape[1] == 9 and np.all(V6[:, -2:] == [1, 2])),
         "ikinci_ayet_govdesi_degisiyor": bool(V6 is not None and len({tuple(v_[3:7].tolist()) for v_ in V6}) > 1)})
    ekle("6_K6_kopru", {"ret_orneklemesiyle_ki_kare_p": round(p_k, 4), "ret_ile_uyumlu_p_ust_0_001": p_k > 0.001,
                        "sabit_uclar_ve_boy": uc_ok and bool(uc2) and Vd.shape[1] == int((ak != SP).sum()),
                        "farkli_govde_sayisi": len(kop)})
    # 7. K6 sözcük tarafı
    kod = SINIF_KOD_SENTETIK
    L_, ln_, st_, m_ = _tokenlar(ak, SP); tok_ = [L_[st_[q]:st_[q] + ln_[q]].tolist() for q in range(m_)]
    rr = np.random.default_rng([TOHUM_A1, 84]); ok7 = True
    cs_ = [token_sinifi(t, kod) for t in tok_]; c0_ = Counter(zip(cs_[:-1], cs_[1:]))
    for _ in range(30):
        pm = k6_token_permutasyonu(tok_, ay, rr, kod)
        ok7 &= int(pm[0]) == 0 and sorted(pm.tolist()) == list(range(m_))
        for (t0, t1) in ay:
            ok7 &= int(pm[t1 - 1]) == t1 - 1 and sorted(pm[t0:t1].tolist()) == list(range(t0, t1))
        c2 = [cs_[q] for q in pm]; ok7 &= Counter(zip(c2[:-1], c2[1:])) == c0_
    Vs = k6_sozcuk_vekil(ak, ay, 4, np.random.default_rng([TOHUM_A1, 85]), kod, SP)
    rr = np.random.default_rng([TOHUM_A1, 85]); okh = True
    for v in Vs:
        pm = k6_token_permutasyonu(tok_, ay, rr, kod); okh &= v.tolist() == [h for q in pm for h in tok_[q]]
    ekle("7_K6_sozcuk", {"ayet_son_token_ve_parca_ilk_token_yerinde_ayetler_arasi_gecis_yok_komsu_cift_korunur": bool(ok7),
                         "harf_akisi_permutasyonla_ayni": bool(okh)})
    # 8. kapı karar kuralı sınırları (yapay birimler)
    def yapay(n, x, rsum, kosulamayan=0, zM=None, zS=None):
        bl = []
        rlist = [rsum // n] * n
        for q in range(rsum - sum(rlist)):
            rlist[q] += 1
        for q in range(n):
            r_ = rlist[q] - 1
            bl.append({"M": {"kosulamadi": False, "r": r_, "p": (r_ + 1) / 100, "P": 7, "z": zM or [0.0] * 24},
                       "S": {"kosulamadi": False, "r": 0, "p": 0.01, "P": 14, "z": zS or [0.0] * 24}, "kesisim": q < x})
        for q in range(kosulamayan):
            bl.append({"M": {"kosulamadi": True}, "S": {"kosulamadi": False, "r": 0, "p": 0.01, "P": 3, "z": [0.0] * 24}, "kesisim": None})
        return bl
    k8 = {"i_37_gecer": kosul_karari(yapay(500, 37, 30000), 500)["olcut_i_gecti"],
          "i_38_duser": not kosul_karari(yapay(500, 38, 30000), 500)["olcut_i_gecti"],
          "ii_23399_duser": not kosul_karari(yapay(500, 0, 23399), 500)["olcut_ii_gecti"],
          "ii_23400_gecer": kosul_karari(yapay(500, 0, 23400), 500)["olcut_ii_gecti"],
          "ii_23384_kayan_nokta_formulu_0_46769_ile_ayni_karar": (not kosul_karari(yapay(500, 0, 23384), 500)["olcut_ii_gecti"]) and (23384 / 500 / 100 < 0.46769),
          "ii_23385_pencerede_ayrisir": (not kosul_karari(yapay(500, 0, 23385), 500)["olcut_ii_gecti"]) and (23385 / 500 / 100 >= 0.46769),
          "ii_n_495_esik_ayni_5x_ge_234n": (kosul_karari(yapay(495, 0, 23166, 5), 500)["olcut_ii_gecti"] and
                                             not kosul_karari(yapay(495, 0, 23165, 5), 500)["olcut_ii_gecti"]),
          "V7_5_gecer": kosul_karari(yapay(495, 0, 30000, 5), 500)["V7_gecti"],
          "V7_6_duser": not kosul_karari(yapay(494, 0, 30000, 6), 500)["V7_gecti"]}
    zM = [0.0] * 24; zS = [0.0] * 24; zM[7 - 2] = 0.2; zS[14 - 2] = -0.2
    o_iii = kosul_karari(yapay(500, 0, 30000, 0, zM, zS), 500)
    zS2 = [0.0] * 24; zS2[21 - 2] = 0.2; zM2 = [0.0] * 24; zM2[14 - 2] = 0.2
    o_iii2 = kosul_karari(yapay(500, 0, 30000, 0, zM2, zS2), 500)
    k8["iii_7_14_asildi_karar_degismez"] = o_iii["iii"]["asildi"] and o_iii["kosul_gecti"] and "V8" in o_iii
    k8["iii_14_21_asilmadi"] = not o_iii2["iii"]["asildi"] and "V8" not in o_iii2
    k8["iii_esik_tam_0_179_asilmaz"] = not iii_ciftleri([0.179] + [0] * 23, [0.179] + [0] * 23)[0]
    ekle("8_karar_kurali_sinirlari", {k_: bool(v) for k_, v in k8.items()})
    # 9. tohumlar
    tk = TohumKaydi(); tk.rng(94, 1, 1, 1)
    hata = {}
    for ad, b_ in (("cakisma", (94, 1, 1, 1)), ("float", (94, 1.0)), ("sifir", (94, 0)), ("iki_uzeri_32", (94, 2 ** 32)),
                   ("numpy_int", (94, np.int64(3))), ("bool", (94, True))):
        try:
            tk.rng(*b_); hata[ad] = False
        except AssertionError:
            hata[ad] = True
    alt_kapi = {1, 2, 3, 4, 5}; alt_guc = {11, 12, 13, 14, 15}
    ekle("9_tohum", {"reddedilenler": hata, "hepsi_reddedildi": all(hata.values()),
                     "kapi_guc_alt_bilesen_ayrik": not (alt_kapi & alt_guc) and 1000 not in alt_kapi | alt_guc,
                     "kapi_duman_kokleri_farkli": KOK_KAPI != KOK_DUMAN, "oran_bileseni_0_025_26_0_005_6": (oran_bileseni(0.025), oran_bileseni(0.005)) == (26, 6)})
    # 10. Clopper–Pearson ve c
    ekle("10_cp_ve_c", {"170_200_alt": round(cp_tek_yonlu_alt(170, 200), 4), "169_200_alt": round(cp_tek_yonlu_alt(169, 200), 4),
                        "dogru": round(cp_tek_yonlu_alt(170, 200), 4) == 0.8021 and round(cp_tek_yonlu_alt(169, 200), 4) == 0.7966 and
                        cp_tek_yonlu_alt(0, 200) == 0.0 and cp_iki_yonlu(0, 500)[0] == 0.0 and cp_iki_yonlu(500, 500)[1] == 1.0 and
                        round(c_ortuk(), 4) == 3.0708 and abs(ortuk_boyut([0.0] * 24) - 0.05) < 1e-12,
                        "c": c_ortuk()})
    # 11. Δz_P
    v, s, h = dz_vektoru()
    try:
        dz_vektoru(d3_sha="0" * 64); dur = False
    except SystemExit:
        dur = True
    ekle("11_dz", {"oge_24": len(v) == 24, "sha256": h, "serilestirme": s, "sha_tutmazsa_durur": dur,
                   "DZ_SHA_sabiti_ile_ayni": h == DZ_SHA})
    # 12. körlük
    kor = {}
    for rel in ("veri/kuran_veri.json", "tablolar/kok_envanteri.json", "ciktilar/aile3/taban_envanter.json", "notlar/okuma_metni.json"):
        try:
            open(f"{K}/{rel}", "rb").close(); kor[rel] = False
        except PermissionError:
            kor[rel] = True
    can = kanca_canlilik()
    ekle("12_korluk", {"engellendi": kor, "hepsi_engellendi": all(kor.values()), "yasak_modul_yok": modul_denetimi(False) == [],
                       "ozsinamada_yuklu_karsilastirma_modulleri": modul_denetimi(True),
                       "kanca_canli_open_io_open_code_os_open_dir_fd_depo_koku": can == [], "kanca_canlilik_hatalari": can,
                       "ntpath_birim_sinamasi": ntpath_sinamasi()})
    ekle("12b_gercek_yollar", {"kanca_cagrisi": gercek_yol_kanca_sinamasi(), "depo_kopyasinda_uctan_uca": yol_sinamasi_kopya()})
    ekle("12c_ice_aktarma_yan_etkisiz_md122", ice_aktarma_sinamasi())
    # 13. sürdürme (md. 118) ve paralel = seri: alt süreçlerle küçük duman
    S["13_surdurme"] = surdurme_sinamasi()
    # özet
    def hepsi(x):
        if isinstance(x, bool):
            return x
        if isinstance(x, dict):
            return all(hepsi(v_) for k_, v_ in x.items() if isinstance(v_, (bool, dict)))
        return True
    S["HEPSI_GECTI"] = all(hepsi(v_) for k_, v_ in S.items() if isinstance(v_, (bool, dict)))
    print(json.dumps(S, ensure_ascii=False, indent=1))
    return S["HEPSI_GECTI"]


def _alt(args, env_ek=None, betik=None):
    """Alt süreç: UTF-8 kipte (PYTHONUTF8=1; Y-7), kendi süreç grubunda (POSIX: yeni oturum; Windows: CREATE_NEW_PROCESS_GROUP)."""
    env = dict(os.environ, PYTHONHASHSEED="0", PYTHONUTF8="1", **(env_ek or {}))
    ek = ({"start_new_session": True} if os.name == "posix" else
          {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)})
    return subprocess.Popen([sys.executable, betik or BU_DOSYA, *args], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **ek)


def _agaci_oldur(p):
    """Süreci ve işçilerini sert biçimde sonlandırır (SIGKILL karşılığı). POSIX: süreç grubuna SIGKILL. Windows: taskkill /F /T (süreç ağacı,
    TerminateProcess); taskkill başarısızsa yalnız ana süreç Popen.kill()."""
    if os.name == "posix":
        os.killpg(p.pid, signal.SIGKILL)
    else:
        q = subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)
        if q.returncode != 0:
            p.kill()


def _agac_sil(kok):
    """shutil.rmtree yerine: rmtree POSIX'te dir_fd + göreli adlar kullanır, kanca bunları güvenli yönde reddeder ve ignore_errors ile artık
    kalırdı (kapı-1). Burada mutlak yollarla, aşağıdan yukarı."""
    for d, altlar, dosyalar in os.walk(kok, topdown=False):
        for f in dosyalar + [a for a in altlar if os.path.islink(os.path.join(d, a))]:
            try:
                os.remove(os.path.join(d, f))
            except OSError:
                pass
        for a in altlar:
            try:
                os.rmdir(os.path.join(d, a))
            except OSError:
                pass
    try:
        os.rmdir(kok)
    except OSError:
        pass


def surdurme_sinamasi():
    tmp = tempfile.mkdtemp(prefix="kapi_oz_")
    sonuc = {}
    try:
        ort = ["--duman", "--R", "3", "--B", "9", "--kosullar", "3,9"]
        p = _alt(ort + ["--isci", "1", "--cikti-dizini", f"{tmp}/A"]); o, e = p.communicate()
        sonuc["kesintisiz_rc"] = p.returncode
        # kesintili: iki birim dosyası belirince süreç ağacı sert sonlandırılır (POSIX SIGKILL / Windows taskkill /F /T), sonra aynı komutla sürdür
        p = _alt(ort + ["--isci", "2", "--cikti-dizini", f"{tmp}/B"])
        ara = f"{tmp}/B/ara/t3_kapi"; t0 = time.time(); olduruldu = False
        while time.time() - t0 < 600:
            if os.path.isdir(ara) and len([f for f in os.listdir(ara) if f.startswith("b_") and f.endswith(".json")]) >= 2:
                _agaci_oldur(p); olduruldu = True
                break
            if p.poll() is not None:
                break
            time.sleep(0.2)
        p.wait()
        time.sleep(1.0)
        n_hazir = len([f for f in os.listdir(ara) if f.startswith("b_") and f.endswith(".json")])
        sonuc["olduruldu"] = olduruldu; sonuc["olduruldugunde_hazir_birim"] = n_hazir
        sonuc["olduruldugunde_cikti_yok"] = not os.path.exists(f"{tmp}/B/t3_kapi_duman.json")
        p = _alt(ort + ["--isci", "1", "--cikti-dizini", f"{tmp}/B"]); o, e = p.communicate()
        sonuc["surdurme_rc"] = p.returncode
        sonuc["surdurme_hazir_birimi_atladi"] = f"{n_hazir} hazır" in e.decode("utf-8", "replace")
        with open(f"{tmp}/A/t3_kapi_duman.json", "rb") as f:
            ba = f.read()
        with open(f"{tmp}/B/t3_kapi_duman.json", "rb") as f:
            bb = f.read()
        sonuc["kesintili_surdurulen_kesintisizle_bayt_esit"] = ba == bb
        sonuc["cikti_sha256"] = sha_bayt(ba)
        # paralel (2 işçi) = seri (1 işçi), sıfırdan
        p = _alt(ort + ["--isci", "2", "--cikti-dizini", f"{tmp}/C"]); p.communicate()
        with open(f"{tmp}/C/t3_kapi_duman.json", "rb") as f:
            sonuc["paralel_seri_bayt_esit"] = f.read() == ba
        sonuc["paralel_baglam"] = "spawn"
        # yapılandırma eşleşmezse durur (B değişti, aynı ara kayıt)
        p = _alt(["--duman", "--R", "3", "--B", "19", "--kosullar", "3,9", "--isci", "1", "--cikti-dizini", f"{tmp}/B"]); o, e = p.communicate()
        sonuc["yapilandirma_farkli_durur"] = p.returncode != 0 and "DURDU" in e.decode("utf-8", "replace")
        # bir birimin tohumu bozulursa durur
        bf = f"{ara}/b_3_0001.json"
        with open(bf, encoding="utf-8") as f:
            u = json.load(f)
        u["tohumlar"][0][1] = 95
        with open(bf, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(u, ensure_ascii=False) + "\n")
        p = _alt(ort + ["--isci", "1", "--cikti-dizini", f"{tmp}/B"]); o, e = p.communicate()
        sonuc["birim_tohumu_bozuksa_durur"] = p.returncode != 0 and "tohumları" in e.decode("utf-8", "replace")
        # güç duman işlerliği (D1, R = 1, B = 9)
        p = _alt(["--duman", "--guc", "--R", "1", "--B", "9", "--diller", "1", "--isci", "1", "--cikti-dizini", f"{tmp}/G"]); o, e = p.communicate()
        sonuc["guc_duman_rc"] = p.returncode
        sonuc["gecti"] = bool(sonuc["kesintisiz_rc"] == 0 and olduruldu and 2 <= n_hazir < 6 and sonuc["olduruldugunde_cikti_yok"] and
                              sonuc["surdurme_rc"] == 0 and sonuc["surdurme_hazir_birimi_atladi"] and
                              sonuc["kesintili_surdurulen_kesintisizle_bayt_esit"] and sonuc["paralel_seri_bayt_esit"] and
                              sonuc["yapilandirma_farkli_durur"] and sonuc["birim_tohumu_bozuksa_durur"] and sonuc["guc_duman_rc"] == 0)
    finally:
        _agac_sil(tmp)
    sonuc["gecici_dizin_silindi"] = not os.path.exists(tmp)
    return sonuc


# ------------------------------------------------------------------ ana
def arg(ad, vars_=None):
    return sys.argv[sys.argv.index(ad) + 1] if ad in sys.argv else vars_


if __name__ == "__main__":
    for _akis in (sys.stdout, sys.stderr):                  # Y-11: Windows konsolunda (cp1254) Türkçe / Arapça / ≈ ≠ basımı çökmesin
        try:
            _akis.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ortam_denetimi(kati=True)
    _h = kanca_canlilik()                                    # Y-2: fail-closed, her kipte koşu başında
    if _h:
        sys.exit(f"DURDU: körlük kancası bu platformda canlı değil: {_h}")
    if modul_denetimi(True):
        sys.exit(f"DURDU: yasak modül yüklü: {modul_denetimi(True)}")
    if "--yol-sinama" in sys.argv:
        if not os.path.exists(os.path.join(K, YOL_SINAMA_ISARETI)):
            sys.exit("DURDU: --yol-sinama yalnız öz-sınamanın kurduğu depo kopyasında koşar (işaret dosyası yok)")
        sys.exit(0 if yol_sinamasi() else 1)
    if OZSINAMA_KIPI:
        sys.exit(0 if oz_sinama() else 1)
    isci = int(arg("--isci", "1"))
    guc = "--guc" in sys.argv
    kip = "guc" if guc else "kapi"
    if "--duman" in sys.argv:
        R = int(arg("--R", "1")); B = int(arg("--B", "9"))
        if guc:
            secim = [int(v) for v in arg("--diller", "1,2,3").split(",")]
            assert set(secim) <= set(GUC_DILLER)
        else:
            secim = [int(v) for v in arg("--kosullar", ",".join(map(str, KOSULLAR))).split(",")]
            assert set(secim) <= set(KOSULLAR)
        dizin = os.path.abspath(arg("--cikti-dizini", f"{K}/ciktilar/aile3/kapi_duman"))
        _, cikti = calistir(kip, True, R, B, secim, isci, dizin)
        print(json.dumps({"duman_cikti": cikti}, ensure_ascii=False))
        sys.exit(0)
    if "--kapi" in sys.argv:
        if os.environ.get("AILE3_A1_KAPI_ONAYI") != "evet":
            sys.exit("DURDU: tam kapı koşusu için AILE3_A1_KAPI_ONAYI=evet gerekir (yönetici, denetimden sonra; md. 119)")
        if any(a in sys.argv for a in ("--R", "--B", "--kosullar")):
            sys.exit("DURDU: tam kapı R0, B ve koşul kümesini komut satırından almaz")
        sonuc, cikti = calistir("kapi", False, KAPI_R0, KAPI_B, list(KOSULLAR), isci, None)
        print(json.dumps({"cikti": cikti, "ana_kapi": sonuc["ana_kapi"], "k6_kol_kapisi": sonuc["k6_kol_kapisi"]}, ensure_ascii=False))
        sys.exit(0)
    if guc:
        if os.environ.get("AILE3_A1_GUC_ONAYI") != "evet":
            sys.exit("DURDU: tam güç ölçümü için AILE3_A1_GUC_ONAYI=evet gerekir (kapıdan sonra; §8.3)")
        if any(a in sys.argv for a in ("--R", "--B", "--diller")):
            sys.exit("DURDU: tam güç R, B ve dil kümesini komut satırından almaz")
        kp = f"{K}/ciktilar/aile3/t3_kapi_onkayit.json"
        if not os.path.exists(kp):
            sys.exit("DURDU: güç ölçümü kapıdan SONRA (§8.3); kapı çıktısı yok")
        with open(kp, encoding="utf-8") as f:
            kj = json.load(f)
        if kj["yapilandirma"]["bagimliliklar"] != bagimlilik_kaydi():
            sys.exit("DURDU: kapı koşusunun bağımlılık SHA'ları bugünkü dosyalarla eşleşmiyor (md. 119: kapı geçersiz)")
        sonuc, cikti = calistir("guc", False, GUC_R, GUC_B, list(GUC_DILLER), isci, None)
        print(json.dumps({"cikti": cikti}, ensure_ascii=False))
        sys.exit(0)
    sys.exit(__doc__)
