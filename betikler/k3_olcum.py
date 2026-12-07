# -*- coding: utf-8 -*-
"""k3_olcum.py — K-3 / H1-k2 birleşik ön-kaydı ölçüm betiği. sürüm 5 (notlar/ONKAYIT_K3_H1k2.md sürüm 5). DONDURULMADI.

Üç ölçü (ön-kayıt §4) dizi düzeyinde tanımlıdır; aynı işlevler yapay ve gerçek kipte kullanılır:
  ölçü 1  sûre düzeyi fazla-yayılım: H1 istatistiği V = Σ n_s (p_s − p̄)² / Σ n_s; null tabaka içi ayet permütasyonu
          (esma_h14 tabakali_perm / uygula mantığı aynen); ana T1 = c² = (V − μ₀) / p̄²  (seyreltme-değişmez);
          betimleme: ρ̂ = (V − μ₀) / (p̄(1 − p̄)) (H1 kontrolünün ölçüsü), z = (V − μ₀) / sd₀.
  ölçü 2  derece-düzeltilmiş birlikte-geçiş merkezliliği: D = merkezin ayetlerinde (merkez kelimeleri çıkarılarak) geçen
          farklı içerik lemması sayısı; null merkezin ayet kümesinin (sûre × uzunluk üçlüğü) hücreleri içinde permütasyonu;
          ana T2 = log(D / ort D_null); betimleme z2.
  ölçü 3  aralık kümelenmesi: sûre içi ardışık geçişler arası aralıkların log ortalaması Ḡ; null sûre içi permütasyon
          (sûre sayıları sabit); ana T3 = ort Ḡ_null − Ḡ (büyük = daha kümeli); betimleme z3.
Sıra p'si: p = (#{X ∈ havuz : T_X ≥ T_m − tol} + 1) / (K + 1); tol = 1e-9·max(1, |T_m|) (eşitlik merkez aleyhine);
karar kesirli aritmetikle: p ≤ 0,05/3 ⇔ 60·(r + 1) ≤ K + 1.

KİPLER
  --yapay   Yalnız sentetik derlem (Kur'an verisi OKUNMAZ). Kalibrasyon: null altında sıra p'sinin dağılımı ve gömülü etkide güç.
            Çıktı ciktilar/k3/yapay_kalibrasyon.json.
  --kos     GERÇEK KOŞU. Denetimler sys.exit ile (python -O altında da): K3_KOSU_ONAYI=evet; k3_sonuc.json ve k3_ara.json yok;
            tablolar/k3_parmak.json var, ZORUNLU_PARMAK listesinin hepsini taşıyor, bütün SHA'lar tutuyor; PYTHONHASHSEED=0;
            numpy / python / scipy sürümleri tutuyor; sonra gercek_kos(): donmuş tablolar/k3_havuz.json, veri_kur(), NaN ön-denetimi
            (§7.1), akis() bütün kollar (P = 2000), degerlendir(); k3_ara.json ölçüm sırasında, k3_sonuc.json sonda.
            Yapay kip parmak denetimini sahte dosyalarla sınar (parmak_sinama; kapı geçilirse gercek_kos ÇAĞRILMAZ).
  --yapay --iskelet   Karıştırılmış gerçek iskelet denemesi (§13.3): gerçek veri yüklenir, ÖLÇÜMDEN ÖNCE karistir() ile her gösterge
            ve içerik sütunu bağımsız ayet permütasyonuyla karıştırılır; aynı akis() / degerlendir() koşar (P = 200).
            Çıktı ciktilar/k3/iskelet_denemesi.json (lemma adı / lemma başına değer yok).
Çalıştırma: depo kökünden  PYTHONHASHSEED=0 python3 betikler/k3_olcum.py --yapay
"""
import sys, os, json, time, math, hashlib, platform
from fractions import Fraction
from pathlib import Path
import numpy as np
import scipy
from scipy import sparse
from scipy.stats import kstest

DEPO = Path(__file__).resolve().parents[1]
YAPAY, KOS = '--yapay' in sys.argv, '--kos' in sys.argv
if YAPAY == KOS:
    sys.exit('HATA: tam olarak biri: --yapay | --kos')
TOHUM = [20261207, 71]
ESIK = Fraction(1, 20) / 3                     # 0,05 / 3 (md. 71m)
BETIK_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
SURUM = dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)

# ============================================================ ortak araçlar (esma_h14 §2 mantığı aynen)
def tabakali_perm(tabaka, B, rng):
    taban = np.argsort(tabaka, kind='stable'); ts = tabaka[taban].astype(float)
    Pm = np.argsort(ts[None, :] + rng.random((B, len(tabaka))), axis=1)
    return taban, Pm
def uygula(etiket, taban, Pm):
    out = np.empty((Pm.shape[0], len(etiket)), dtype=etiket.dtype)
    out[:, taban] = etiket[taban][Pm]
    return out
def parti(P, B):
    while P > 0:
        b = min(B, P); yield b; P -= b
def bas_ns(sure):
    if not (np.diff(sure) >= 0).all():
        raise ValueError('bas_ns: sûre dizisi sıralı değil (mushaf sırası bekleniyor)')
    bas = np.r_[0, np.where(np.diff(sure) != 0)[0] + 1]
    return bas, np.diff(np.r_[bas, len(sure)]).astype(float)
def h1_stat(Y, bas, n_s, pbar):
    k = np.add.reduceat(Y, bas, axis=-1); p = k / n_s
    return (n_s * (p - pbar) ** 2).sum(axis=-1) / n_s.sum()

# ============================================================ ölçüler
def olcu1(y, sure, tab, P, rng):
    y = y.astype(float)
    if not 0 < y.sum() < len(y):
        raise ValueError('olcu1: gösterge boş ya da dolu')
    bas, n_s = bas_ns(sure); pbar = y.sum() / len(y)
    V = float(h1_stat(y, bas, n_s, pbar)); nul = []
    for b in parti(P, 250):
        taban, Pm = tabakali_perm(tab, b, rng); nul.append(h1_stat(uygula(y, taban, Pm), bas, n_s, pbar))
    nul = np.concatenate(nul); mu, sd = float(nul.mean()), float(nul.std(ddof=0))
    return dict(T=(V - mu) / pbar ** 2, rho=(V - mu) / (pbar * (1 - pbar)), z=(V - mu) / sd if sd > 0 else float('nan'),
                V=V, mu0=mu, sd0=sd, pbar=pbar)

def olcu2(sec, Cp, hucre, P, rng, haric=()):
    """sec: bool[N] merkezin ayetleri; Cp: csr (N × L) içerik lemması varlığı (0/1), merkez kelimeleri çıkarılmış ya da
    haric = merkezin kendi sütunları (lemma merkezde o sütun komşu sayılmaz); hucre: int[N] (sûre × uzunluk üçlüğü;
    uzunluk = merkez kelimeleri çıkarılmış içerik token sayısı)."""
    haric = list(haric)
    def say(M):
        n = np.diff(M.indptr).astype(float)
        if haric: n -= (M[:, haric] > 0).sum(axis=1).A.ravel()
        return n
    D = float(say(sparse.csr_matrix(sec.astype(np.float32)[None, :]) @ Cp)[0]); nul = []
    for b in parti(P, 250):
        taban, Pm = tabakali_perm(hucre, b, rng); Yp = uygula(sec, taban, Pm)
        nul.append(say(sparse.csr_matrix(Yp.astype(np.float32)) @ Cp))
    nul = np.concatenate(nul); mu, sd = nul.mean(), nul.std(ddof=0)
    return dict(T=math.log(D / mu) if D > 0 else float('-inf'), z=(D - mu) / sd if sd > 0 else float('nan'), D=D, mu0=float(mu), sd0=float(sd))

def _gbar(pos, sure):
    d = np.diff(pos); ayni = sure[pos[1:]] == sure[pos[:-1]]
    g = d[ayni]
    return (float(np.log(g).mean()), int(len(g))) if len(g) else (float('nan'), 0)
def olcu3(y, sure, P, rng, en_az_aralik=None):
    if en_az_aralik is None: en_az_aralik = EN_AZ_ARALIK                 # ortak sabit (k3_havuz_kural)
    pos = np.flatnonzero(y); G, m = _gbar(pos, sure)
    if m < en_az_aralik: return dict(T=float('nan'), z=float('nan'), aralik=m)
    nul = []
    for b in parti(P, 250):
        taban, Pm = tabakali_perm(sure, b, rng); Yp = uygula(y.astype(bool), taban, Pm)
        for r in Yp: nul.append(_gbar(np.flatnonzero(r), sure)[0])
    nul = np.array(nul); mu, sd = np.nanmean(nul), np.nanstd(nul)
    return dict(T=float(mu - G), z=float((mu - G) / sd) if sd > 0 else float('nan'), Gbar=G, aralik=m, mu0=float(mu), sd0=float(sd))

def sira_p(T_m, T_havuz):
    """merkezin T'si sonlu değilse (NaN, ±inf) sıra tanımsızdır: r = p = None, eşik geçilmez, 'tanimsiz' = True (denetim K1; §5.3 "koşulamadı")."""
    T_h = np.asarray([t for t in T_havuz if np.isfinite(t)], float)
    if T_m is None or not np.isfinite(T_m):
        return dict(r=None, K=len(T_h), p=None, esik_gecer=False, tanimsiz=True)
    tol = 1e-9 * max(1.0, abs(T_m)); r = int((T_h >= T_m - tol).sum()); K = len(T_h)
    return dict(r=r, K=K, p=(r + 1) / (K + 1), esik_gecer=Fraction(r + 1, K + 1) <= ESIK)

sys.path.insert(0, str(DEPO / 'betikler'))
from k3_havuz_kural import adim_havuz, EN_AZ_ARALIK      # tek kural tanımı (k3_havuz.py ile ortak; md. 71l)

def havuz_R4(v_m, dp_m, v, dp, aday, hedef, dp_tavan=0.10, v_alt=20, kmax=80):
    """yalnız yapay kip: ortak kuralın dizi sarmalayıcısı. Gerçek kip havuzu YALNIZ donmuş tablolar/k3_havuz.json'dan okur."""
    r = adim_havuz(v_m, dp_m, aday, v, dp, hedef, dp_tavan=dp_tavan, v_alt=v_alt, kmax=kmax)
    return (r[2], r[0]) if r else (None, None)

# ============================================================ gerçek kip koruması (sys.exit; `python -O` altında da çalışır)
PARMAK = DEPO / 'tablolar/k3_parmak.json'
CIKTI, ARA = DEPO / 'ciktilar/k3/k3_sonuc.json', DEPO / 'ciktilar/k3/k3_ara.json'
ZORUNLU_PARMAK = {                                         # ön-kayıt §13.4; parmak dosyası bunların HEPSİNİ taşımalı
    'notlar/ONKAYIT_K3_H1k2.md', 'betikler/k3_havuz.py', 'betikler/k3_havuz_kural.py', 'tablolar/k3_havuz.json',
    'betikler/k3_hitap.py', 'tablolar/k3_hitap_kelimeleri.json',
    'betikler/k3_olcum.py', 'veri/morph.txt', 'tablolar/rab_gonderge.json', 'tablolar/esma_listesi.json',
    'tablolar/aktor_tablosu.json', 'tablolar/nakarat_katmani.json', 'ciktilar/defter.json', 'tablolar/morph_duzeltme.json',
    'bulgular/aday_bulgular.json'}                          # denetim C5 (U08 emsali; aday 1043 kaydı dondurmada, parmaktan önce)

def sha(yol):
    return hashlib.sha256(open(yol, 'rb').read()).hexdigest()

def ortam_kontrol(parmak, ortam=None):
    ortam = os.environ if ortam is None else ortam
    if ortam.get('PYTHONHASHSEED') != '0':
        sys.exit('HATA: PYTHONHASHSEED=0 ile çalıştırın.')
    for ad, deger in (('numpy', np.__version__), ('python', platform.python_version()), ('scipy', scipy.__version__)):
        if parmak.get(ad) != deger:
            sys.exit('HATA: %s sürümü parmak dosyasındakiyle uyuşmuyor (%s ≠ %s).' % (ad, deger, parmak.get(ad)))

def parmak_denetle(yol, kok, zorunlu):
    """parmak dosyasını okur; zorunlu listeyi, her SHA'yı denetler; tutmazsa sys.exit. Dönen: parmak sözlüğü."""
    if not os.path.exists(yol):
        sys.exit('HATA: parmak dosyası yok (%s) — ön-kayıt dondurulmadı; gerçek koşu yapılamaz.' % yol)
    parmak = json.load(open(yol, encoding='utf-8'))
    dosyalar = parmak.get('dosyalar') or {}
    eksik = sorted(set(zorunlu) - set(dosyalar))
    if eksik:
        sys.exit('HATA: parmak dosyasında zorunlu girdi eksik: %s' % ', '.join(eksik))
    for ad, h in sorted(dosyalar.items()):
        tam = os.path.join(kok, ad)
        if not os.path.exists(tam):
            sys.exit('HATA: parmak dosyasındaki dosya yok: %s' % ad)
        if sha(tam) != h:
            sys.exit('HATA: SHA uyuşmuyor: %s' % ad)
    return parmak

def kos_kip(kok=DEPO, parmak_yol=PARMAK, cikti=CIKTI, ara=ARA, zorunlu=ZORUNLU_PARMAK, ortam=None, devam=None):
    """gerçek koşu kapısı. Parametreler yalnız parmak_sinama içindir (sahte dizin; devam = sınama işlevi); gerçek çağrı varsayılanlarla."""
    ortam = os.environ if ortam is None else ortam
    if ortam.get('K3_KOSU_ONAYI') != 'evet':
        sys.exit('HATA: gerçek koşu Seviye 3 onayı ister; K3_KOSU_ONAYI=evet olmadan --kos çalışmaz.')
    for f in (Path(cikti), Path(ara)):
        if f.exists():
            sys.exit('HATA: çıktı ya da ara dosya zaten var (tek koşu; yarım kalmış koşu olabilir): %s' % f.name)
    parmak = parmak_denetle(str(parmak_yol), str(kok), zorunlu)
    ortam_kontrol(parmak, ortam)
    (devam or gercek_kos)()

class _KapiGecildi(Exception):
    """yalnız parmak_sinama: kapının bütün denetimlerinin geçtiğini gösterir (gerçek veri okunmaz)."""

def _sinama_devam():
    raise _KapiGecildi()

def parmak_sinama():
    """yalnız yapay kip: sahte dizin + sahte parmak dosyalarıyla kos_kip'in BÜTÜN dallarını sınar (gerçek dosyalara dokunmaz).
    'geçti' = bütün denetimler geçti ve devam işlevine ulaşıldı (_KapiGecildi; gercek_kos çağrılmaz, gerçek veri okunmaz)."""
    import tempfile
    sonuc = {}
    with tempfile.TemporaryDirectory() as d:
        for ad, icerik in (('a.txt', 'bir'), ('alt/b.json', '{"x": 1}')):
            os.makedirs(os.path.dirname(os.path.join(d, ad)), exist_ok=True)
            open(os.path.join(d, ad), 'w', encoding='utf-8').write(icerik)
        zor = {'a.txt', 'alt/b.json'}
        dogru = {'numpy': np.__version__, 'python': platform.python_version(), 'scipy': scipy.__version__,
                 'dosyalar': {'a.txt': sha(os.path.join(d, 'a.txt')), 'alt/b.json': sha(os.path.join(d, 'alt/b.json'))}}
        ort_ok = {'K3_KOSU_ONAYI': 'evet', 'PYTHONHASHSEED': '0'}
        cikti, ara = os.path.join(d, 'k3_sonuc.json'), os.path.join(d, 'k3_ara.json')
        vakalar = {   # ad: (parmak içeriği ya da None = dosya yok, ortam, önceden var olacak dosya)
            'dogru': (dogru, ort_ok, None),
            'onay_yok': (dogru, {'PYTHONHASHSEED': '0'}, None),
            'onay_yanlis': (dogru, {**ort_ok, 'K3_KOSU_ONAYI': 'hayir'}, None),
            'sonuc_var': (dogru, ort_ok, cikti),
            'ara_var': (dogru, ort_ok, ara),
            'parmak_dosyasi_yok': (None, ort_ok, None),
            'sha_bozuk': ({**dogru, 'dosyalar': {**dogru['dosyalar'], 'a.txt': '0' * 64}}, ort_ok, None),
            'zorunlu_eksik': ({**dogru, 'dosyalar': {'a.txt': dogru['dosyalar']['a.txt']}}, ort_ok, None),
            'bos_liste': ({**dogru, 'dosyalar': {}}, ort_ok, None),
            'dosya_yok': ({**dogru, 'dosyalar': {**dogru['dosyalar'], 'yok.json': '0' * 64}}, ort_ok, None),
            'hashseed_yok': (dogru, {'K3_KOSU_ONAYI': 'evet'}, None),
            'hashseed_farkli': (dogru, {**ort_ok, 'PYTHONHASHSEED': '1'}, None),
            'numpy_farkli': ({**dogru, 'numpy': '0.0.0'}, ort_ok, None),
            'python_farkli': ({**dogru, 'python': '0.0.0'}, ort_ok, None),
            'scipy_farkli': ({**dogru, 'scipy': '0.0.0'}, ort_ok, None)}
        for ad, (P, ort, var) in vakalar.items():
            yol = os.path.join(d, 'parmak_%s.json' % ad)
            if P is not None: json.dump(P, open(yol, 'w', encoding='utf-8'))
            if var: open(var, 'w').write('{}')
            try:
                kos_kip(kok=d, parmak_yol=yol, cikti=cikti, ara=ara, zorunlu=zor, ortam=ort, devam=_sinama_devam)
                sonuc[ad] = 'BEKLENMEDİK: kapı sonrası dönüş'
            except _KapiGecildi:
                sonuc[ad] = 'geçti (kapı geçildi; gerçek veri okunmadı)'
            except SystemExit as e:
                sonuc[ad] = 'durdu: ' + str(e)
            for f in (cikti, ara):
                if os.path.exists(f): os.remove(f)
    tamam = all(v.startswith('geçti') == (k == 'dogru') for k, v in sonuc.items())
    return dict(vakalar=sonuc, beklenenle_uyumlu=tamam)

# ============================================================ gerçek veri yükleyici ve ölçüm akışı (§13.3; sürüm 4)
# Aynı akış iki yerden çağrılır: (i) --kos (kapıdan sonra, gerçek veri) · (ii) --yapay --iskelet (gerçek veri yüklenir, ÖLÇÜMDEN ÖNCE
# karistir() ile bütün göstergeler ve kelime sayım sütunları bağımsız olarak ayetler arasında karıştırılır; ölçü işlevleri karıştırılmamış
# hiçbir gösterge görmez — betikte denetlenir).
ISLEV_ETK = {'PRON', 'DEM', 'REL', 'T', 'LOC', 'COND', 'INTG', 'NV', 'ADDR'}       # h1_kontrol DISLA_ETIKET; k3_havuz ile aynı
KOLLAR = {0: 'ana (ham evren, ham morph)', 1: 'tekil 6133 evren', 2: 'lafız dışlaması (evren ¬A)', 3: 'Rab R-k1', 4: 'Rab R-k2',
          5: 'morfoloji düzeltme katmanı', 7: 'hitap + M2 (md. 72b tanımı)'}
MERKEZ_J = {'lafiz': 0, 'rab': 1, 'hitap': 2}
P_KOS = 2000
HAVUZ_DONMUS = DEPO / 'tablolar/k3_havuz.json'

def _nfc(x):
    import unicodedata
    return unicodedata.normalize('NFC', x)

class TohumKaydi:
    """default_rng(demet); sondaki sıfırlar atılınca demetlerin tekil olduğunu denetler (U08 66u C10 emsali)."""
    def __init__(self): self.goruldu = {}
    def rng(self, demet):
        d = [int(x) for x in demet]
        k = list(d)
        while k and k[-1] == 0: k.pop()
        k = tuple(k)
        if k in self.goruldu:
            raise ValueError('tohum tekilliği bozuldu: %s ~ %s' % (demet, self.goruldu[k]))
        self.goruldu[k] = tuple(d)
        return np.random.default_rng(d)

def morph_kur(duzeltme=False):
    """veri/morph.txt → {(s,a): {w: [(etiket, özellikler)]}}; duzeltme=True ise morph_duzeltme.json üst katmanı (cikar → yaz)."""
    duz = {}
    if duzeltme:
        for d in json.load(open(DEPO / 'tablolar/morph_duzeltme.json', encoding='utf-8'))['duzeltmeler']:
            duz[d['token']] = d
    W, uygulanan = {}, 0
    for l in open(DEPO / 'veri/morph.txt', encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) < 4 or p[0].count(':') != 3: continue
        oz = p[3]
        if p[0] in duz:
            d = duz[p[0]]
            if d['cikar'] not in oz: sys.exit('HATA: morph_duzeltme kaydı uymuyor: %s' % p[0])
            oz = oz.replace(d['cikar'], d['yaz'], 1); uygulanan += 1
        s, a, w, _ = map(int, p[0].split(':'))
        W.setdefault((s, a), {}).setdefault(w, []).append((p[2], oz.split('|')))
    if duzeltme and uygulanan != len(duz): sys.exit('HATA: morph_duzeltme %d / %d uygulandı' % (uygulanan, len(duz)))
    return W

def veri_kur(duzeltme=False):
    """Gerçek veriden bütün göstergeleri kurar (ÖLÇMEZ). Dönen sözlük ölçüm akışının tek girdisidir."""
    W = morph_kur(duzeltme)
    AYET = sorted(W); N = len(AYET)
    if N != 6236: sys.exit('HATA: ayet sayısı 6236 değil')
    AIDX = {k: i for i, k in enumerate(AYET)}
    sure = np.array([s for s, a in AYET])
    ns = {}
    for s, a in AYET: ns[s] = ns.get(s, 0) + 1
    df = json.load(open(DEPO / 'ciktilar/defter.json', encoding='utf-8'))
    mora = {tuple(r['k']): r['mora'] for r in df}
    mb = np.digitize(np.array([mora[k] for k in AYET]), [28, 48, 68, 100])
    if np.bincount(mb, minlength=5).tolist() != [1248, 1321, 1196, 1240, 1231]:
        sys.exit('HATA: mora bantları esma_h14 TABAKA15 ile uyuşmuyor')
    konum = np.array([-(-3 * a // ns[s]) for s, a in AYET]) - 1
    tab15 = mb * 3 + konum
    lem = lambda f: next((_nfc(x[4:]) for x in f if x.startswith('LEM:')), None)
    def sinif(t, f):
        if 'PN' in f: return 'PN'
        if t == 'P' or set(f) & ISLEV_ETK: return 'islev'
        if t == 'V': return 'fiil'
        return 'isim'
    say = {}; kel = {}
    for (s, a), ay in W.items():
        for w, segs in ay.items():
            for t, f in segs:
                L = lem(f)
                if not L: continue
                kel.setdefault(L, set()).add((s, a, w))
                c = say.setdefault(L, {}); k = sinif(t, f); c[k] = c.get(k, 0) + 1
    cls = {L: max(sorted(c), key=lambda k: c[k]) for L, c in say.items()}
    capa = lambda s, a, w: next(lem(f) for t, f in W[(s, a)][w] if t == 'N' and lem(f))
    ALLAH, RAB = capa(1, 1, 2), capa(1, 2, 3)
    ICERIK = sorted(L for L in kel if cls[L] in ('isim', 'fiil', 'PN'))
    LIX = {L: j for j, L in enumerate(ICERIK)}
    satir, sutun = [], []
    for L in ICERIK:
        for (s, a, w) in kel[L]:
            satir.append(AIDX[(s, a)]); sutun.append(LIX[L])
    C = sparse.csr_matrix((np.ones(len(satir), np.float32), (satir, sutun)), shape=(N, len(ICERIK)))
    C.sum_duplicates()
    def say_vek(kelimeler):
        v = np.zeros(N, np.int32)
        for (s, a, w) in kelimeler: v[AIDX[(s, a)]] += 1
        return v
    def cc_mat(kelimeler):
        ciftler = {(AIDX[(s, a)], LIX[lem(f)]) + (w,) for (s, a, w) in kelimeler for t, f in W[(s, a)][w] if lem(f) in LIX}
        r = [x[0] for x in ciftler]; c = [x[1] for x in ciftler]   # (ayet, lemma, kelime) tekil → kelime başına lemma bir kez (C ile aynı birim)
        m = sparse.csr_matrix((np.ones(len(r), np.float32), (r, c)), shape=(N, len(ICERIK))); m.sum_duplicates()
        return m
    HJ = json.load(open(DEPO / 'tablolar/k3_hitap_kelimeleri.json', encoding='utf-8'))
    H_ANA = {tuple(map(int, x.split(':'))) for x in HJ['kelimeler']}
    H_K7 = {tuple(map(int, x.split(':'))) for x in HJ['kol7_kelimeler']}
    RG = json.load(open(DEPO / 'tablolar/rab_gonderge.json', encoding='utf-8')); RG.pop('_meta')
    RAB_ANA = {tuple(map(int, k.split(':'))) for k in RG}
    if RAB_ANA != kel[RAB]: sys.exit('HATA: rab_gonderge anahtarları LEM رَبّ kelimeleriyle uyuşmuyor')
    g2 = lambda e: e.get('gonderge2', e['gonderge'])
    RK1 = {tuple(map(int, k.split(':'))) for k, e in RG.items() if g2(e) in ('allah', 'tartismali')}
    RK2 = {tuple(map(int, k.split(':'))) for k, e in RG.items() if g2(e) == 'allah'}
    merkez = {}                                         # ad → (kelime sayım vektörü, merkez kelimelerinin içerik lemması matrisi)
    for ad, K in (('lafiz', kel[ALLAH]), ('rab', RAB_ANA), ('rab_k1', RK1), ('rab_k2', RK2), ('hitap', H_ANA), ('hitap_k7', H_K7)):
        merkez[ad] = (say_vek(K), cc_mat(K))
        fark = merkez[ad][1] - merkez[ad][1].minimum(C); fark.eliminate_zeros()
        if fark.nnz: sys.exit('HATA: merkez kelime matrisi içerik matrisini aşıyor (Cc ≤ C değil): %s' % ad)   # denetim C3
    HV = json.load(open(HAVUZ_DONMUS if HAVUZ_DONMUS.exists() else DEPO / 'tablolar/k3_havuz_taslak.json', encoding='utf-8'))
    E = HV['ham6236']
    havuz = {m: E['merkez'][m]['havuz'] for m in MERKEZ_J}
    if any(h is None for h in havuz.values()): sys.exit('HATA: havuz json\'unda kurulamamış havuz var')
    evren = list(E['evren_betimleme']); aktor = list(E['aktorler_betimleme'])
    v_ham = {L: len({(s, a) for s, a, w in kel[L]}) for L in kel}
    islev = sorted(L for L in kel if cls[L] == 'islev' and v_ham[L] >= 20)
    dusulmus = {}                                       # md. 72g: hitap havuzunda hitap kelime konumları düşülür
    for L in havuz['hitap']:
        if kel[L] & H_ANA: dusulmus[L] = say_vek(kel[L] - H_ANA)
    lemma_say = {L: say_vek(kel[L]) for L in set(evren) | set(aktor) | set(islev)}
    NK = json.load(open(DEPO / 'tablolar/nakarat_katmani.json', encoding='utf-8'))
    tekrar = {tuple(map(int, k.split(':'))) for k, e in NK['nakarat3']['ayet'].items() if e['rol_ilk'] == 'tekrar'}
    tekil_ix = np.array([i for i, k in enumerate(AYET) if k not in tekrar])
    if len(tekil_ix) != 6133: sys.exit('HATA: tekil evren 6133 değil')
    return dict(N=N, sure=sure, tab15=tab15, C=C, LIX=LIX, cls=cls, merkez=merkez, havuz=havuz, evren=evren, aktor=aktor,
                islev=islev, dusulmus=dusulmus, lemma_say=lemma_say, tekil_ix=tekil_ix, ALLAH=ALLAH, RAB=RAB,
                n_kelime={L: len(kel[L]) for L in lemma_say}, v_ham={L: v_ham[L] for L in lemma_say},
                havuz_meta=dict(kaynak=str((HAVUZ_DONMUS if HAVUZ_DONMUS.exists() else DEPO / 'tablolar/k3_havuz_taslak.json').relative_to(DEPO))))

def karistir(D, rng):
    """İSKELET denemesi: her içerik lemması sütunu, her merkez (sayım vektörü + kelime matrisi birlikte), her düşülmüş ve işlev göstergesi
    AYRI bir rastgele ayet permütasyonuyla karıştırılır. Ayet yapısı (sûre, tabaka, evren) gerçek kalır; lemma–sûre, lemma–lemma,
    merkez–bağlam ve yerel sıra ilişkileri kırılır. Lemma X'in düşülmüş göstergesi X'in sütun permütasyonunu paylaşır (tutarlılık)."""
    N = D['N']; Cc = D['C'].tocsc(); permler = {}
    yeni_ind = []
    for j in range(Cc.shape[1]):
        p = rng.permutation(N); permler[j] = p
        yeni_ind.append(p[Cc.indices[Cc.indptr[j]:Cc.indptr[j + 1]]])
    ind = np.concatenate(yeni_ind) if yeni_ind else np.array([], int)
    C2 = sparse.csc_matrix((Cc.data.copy(), ind, Cc.indptr.copy()), shape=Cc.shape).tocsr(); C2.sort_indices()
    ters = lambda p: np.argsort(p)
    def satir_perm(m, p):                               # satır i → p[i]
        m = m.tocoo(); return sparse.csr_matrix((m.data, (p[m.row], m.col)), shape=m.shape)
    def vek_perm(v, p):
        o = np.zeros_like(v); o[p] = v; return o
    yeni_merkez = {}
    for grup in (('lafiz',), ('rab', 'rab_k1', 'rab_k2'), ('hitap', 'hitap_k7')):
        p = rng.permutation(N)
        for ad in grup:
            v, m = D['merkez'][ad]; yeni_merkez[ad] = (vek_perm(v, p), satir_perm(m, p))
    # lafız merkezi kendi sütunuyla tutarlı olsun: lafız sütununun permütasyonu kullanılır
    jA = D['LIX'][D['ALLAH']]; v, m = D['merkez']['lafiz']; yeni_merkez['lafiz'] = (vek_perm(v, permler[jA]), satir_perm(m, permler[jA]))
    yeni_lemma = {}
    for L, v in D['lemma_say'].items():
        yeni_lemma[L] = vek_perm(v, permler[D['LIX'][L]]) if L in D['LIX'] else vek_perm(v, rng.permutation(N))
    yeni_dus = {L: vek_perm(v, permler[D['LIX'][L]]) for L, v in D['dusulmus'].items()}
    D2 = dict(D, C=C2, merkez=yeni_merkez, lemma_say=yeni_lemma, dusulmus=yeni_dus, _karistirildi=True)
    # körlük denetimi: hiçbir karıştırılmış merkez göstergesi gerçek göstergeyle aynı değil; sûre sayım vektörleri de farklı
    den = {}
    for ad in D['merkez']:
        g0 = D['merkez'][ad][0] > 0; g1 = D2['merkez'][ad][0] > 0
        s0 = np.bincount(D['sure'][g0], minlength=115); s1 = np.bincount(D['sure'][g1], minlength=115)
        if np.array_equal(g0, g1) or np.array_equal(s0, s1): sys.exit('HATA: karıştırma merkez göstergesini korudu: %s' % ad)
        v = int(g0.sum()); ort = int((g0 & g1).sum())
        den[ad] = dict(v=v, gercekle_ortak_ayet=ort, rastgele_beklenen=round(v * v / N, 1))
    return D2, den

def _kol_kurulum(D, kol, D5=None):
    """kol → (kullanılacak veri, evren indeksleri, haric ek sütunlar)."""
    if kol == 5: D = D5
    ix = np.arange(D['N'])
    ek_haric = []
    if kol == 1: ix = D['tekil_ix']
    if kol == 2:
        ix = np.flatnonzero(D['merkez']['lafiz'][0] == 0); ek_haric = [D['LIX'][D['ALLAH']]]
    return D, ix, ek_haric

def _olc_gosterge(D, ix, say_vek, Cc_sutun, Cc_mat, ek_haric, P, tk, demet):
    """tek gösterge × üç ölçü. say_vek: ayet başına gösterge kelime sayısı (tam N); Cc_sutun: lemma merkezde kendi sütunu (haric);
    Cc_mat: kalıp / Rab / lafız merkezinde merkez kelimelerinin içerik lemması matrisi."""
    y = say_vek[ix] > 0
    if not y.any(): return dict(T1=float('nan'), T2=float('nan'), T3=float('nan'), aralik=0)
    sure, tab = D['sure'][ix], D['tab15'][ix]
    C = D['C'][ix]
    if Cc_mat is not None:
        Cm = Cc_mat[ix].minimum(C)                       # yalnız ayette gerçekten bulunan merkez kelimeleri çıkarılır (gerçek veride Cm = Cc;
        X = (C - Cm); X.eliminate_zeros(); Cp = (X > 0).astype(np.float32); haric = list(ek_haric)   # iskelette tutarlılık)
        cikar = np.asarray(Cm.sum(axis=1)).ravel()
    else:
        Cp = (C > 0).astype(np.float32); haric = list(ek_haric) + ([Cc_sutun] if Cc_sutun is not None else [])
        cikar = np.asarray(C[:, Cc_sutun].todense()).ravel() if Cc_sutun is not None else 0
    tok = np.asarray(C.sum(axis=1)).ravel()
    ucluk = np.quantile(tok, [1 / 3, 2 / 3])
    hucre = sure * 3 + np.digitize(tok - cikar, ucluk)
    r1 = olcu1(y, sure, tab, P, tk.rng(TOHUM + [1] + demet))
    r2 = olcu2(y, Cp.tocsr(), hucre, P, tk.rng(TOHUM + [2] + demet), haric=haric)
    r3 = olcu3(y, sure, P, tk.rng(TOHUM + [3] + demet))
    mc = dict(T1=r1['sd0'] / (math.sqrt(P) * r1['pbar'] ** 2),                           # T21: MC sd (betimleme)
              T2=(r2['sd0'] / (math.sqrt(P) * r2['mu0'])) if r2['mu0'] > 0 else float('nan'),
              T3=(r3['sd0'] / math.sqrt(P)) if 'sd0' in r3 else float('nan'))
    return dict(T1=r1['T'], rho1=r1['rho'], z1=r1['z'], T2=r2['T'], z2=r2['z'], T3=r3['T'], z3=r3['z'], aralik=r3['aralik'],
                v=int(y.sum()), V1=r1['V'], mu0_1=r1['mu0'], sd0_1=r1['sd0'], pbar=r1['pbar'], D2=r2['D'], mu0_2=r2['mu0'], sd0_2=r2['sd0'],
                Gbar3=r3.get('Gbar'), mu0_3=r3.get('mu0'), sd0_3=r3.get('sd0'), P=P, mc_sd=mc)

def nan_on_denetim(D, ix, havuz_vek):
    """§7.1: ölçü 3 NaN koşulu — yalnız konum sayımı (ölçü değeri değil)."""
    from k3_havuz_kural import sure_ici_aralik_sayisi
    out = {}
    for L, v in havuz_vek.items():
        g = v[ix] > 0; out[L] = sure_ici_aralik_sayisi({(int(s), int(i)) for s, i in zip(D['sure'][ix][g], np.flatnonzero(g))})
    return out

def akis(D, D5, P, iskelet=False, ara_yol=None):
    """Bütün kollar. D (ve D5) iskelet kipinde karistir()'dan geçmiş olmalıdır."""
    if iskelet and not (D.get('_karistirildi') and D5.get('_karistirildi')):
        sys.exit('HATA: iskelet kipinde karıştırılmamış veri ölçüme giremez')
    tk = TohumKaydi(); EV = {L: i for i, L in enumerate(D['evren'])}
    def j_lemma(L):
        if L in EV: return 10 + EV[L]
        if L in D['aktor']: return 1000 + D['aktor'].index(L)
        return 2000 + D['islev'].index(L)
    sonuc = {'kollar': {}}
    for kol in (0, 1, 2, 5, 3, 4, 7):
        Dk, ix, ek = _kol_kurulum(D, kol, D5)
        kayit = {'ad': KOLLAR[kol], 'merkez': {}, 'lemma': {}, 'hitap_dusulmus': {}}
        merkezler = {0: ('lafiz', 'rab', 'hitap'), 1: ('lafiz', 'rab', 'hitap'), 2: ('rab', 'hitap'), 5: ('lafiz', 'rab', 'hitap'),
                     3: ('rab',), 4: ('rab',), 7: ('hitap',)}[kol]
        for m in merkezler:
            ad = {3: 'rab_k1', 4: 'rab_k2', 7: 'hitap_k7'}.get(kol, m)
            v, Cm = Dk['merkez'][ad]
            kayit['merkez'][m] = _olc_gosterge(Dk, ix, v, None, Cm, ek, P, tk, [kol + 1, MERKEZ_J[m] + 1])
        if kol in (0, 1, 2, 5):
            lemmalar = sorted(set().union(*(Dk['havuz'][m] for m in merkezler))) if kol else list(Dk['evren']) + Dk['aktor'] + Dk['islev']
            for L in lemmalar:
                kayit['lemma'][L] = _olc_gosterge(Dk, ix, Dk['lemma_say'][L], Dk['LIX'].get(L), None, ek, P, tk, [kol + 1, j_lemma(L) + 1])
            if 'hitap' in merkezler:
                for L, v in Dk['dusulmus'].items():
                    kayit['hitap_dusulmus'][L] = _olc_gosterge(Dk, ix, v, Dk['LIX'].get(L), None, ek, P, tk, [kol + 1, 5000 + EV[L] + 1])
        else:
            kayit['lemma_kaynagi'] = 'kol 0 (havuz ve evren aynı; yalnız merkez değişir)'
        sonuc['kollar'][str(kol)] = kayit
        if ara_yol: json.dump(dict(sonuc, _ara=True), open(ara_yol, 'w', encoding='utf-8'), ensure_ascii=False)
    sonuc['tohum_sayisi'] = len(tk.goruldu)
    return sonuc

def hitap_hukum(o, ad, T_m, sp):
    """hitap × kol 0 hüküm kuralı (§8). Tanımsız merkez ya da K_eff < 59 → 'koşulamadı' (denetim K1; §5.3, §7)."""
    if T_m is None or not np.isfinite(T_m) or sp.get('tanimsiz'):
        return dict(hukum='koşulamadı', cumle='merkez T tanımsız (§5.3)')
    if sp['K'] < HEDEF_HITAP:
        return dict(hukum='koşulamadı', cumle='K_eff < 59 (§7)')
    if sp['esik_gecer']:
        return dict(hukum='desteklendi', cumle='Hitap, %s\'nda tür, ayet-varlık ve DP bakımından eşleştirilmiş %d lemmanın hepsinden yüksek '
                                                 '(Kur\'an içi; kontrol korpusunda sınanmadı).' % (ad, sp['K']))
    return dict(hukum='desteklenmedi', cumle='Hitap, %s\'nda eşleşik rastgele lemmalardan ayırt edilemedi.' % ad)

def birim_sinama():
    """denetim K1 sınaması (sentetik sayılar): tanımsız merkez 'desteklendi' olamaz."""
    H = list(range(59)); vakalar = {}
    for ad, T in (('nan', float('nan')), ('arti_inf', float('inf')), ('eksi_inf', float('-inf')), ('none', None), ('ust', 100.0), ('orta', 30.0)):
        sp = sira_p(T, H); vakalar[ad] = dict(sira=dict((k, v) for k, v in sp.items() if k != 'esik_gecer') | dict(esik_gecer=bool(sp['esik_gecer'])),
                                              hukum=hitap_hukum('T1', 'ölçü 1', T, sp)['hukum'])
    vakalar['K58_ust'] = dict(hukum=hitap_hukum('T1', 'ölçü 1', 100.0, sira_p(100.0, list(range(58))))['hukum'])
    beklenen = dict(nan='koşulamadı', arti_inf='koşulamadı', eksi_inf='koşulamadı', none='koşulamadı', ust='desteklendi', orta='desteklenmedi', K58_ust='koşulamadı')
    return dict(vakalar=vakalar, beklenen=beklenen, uyumlu=all(vakalar[k]['hukum'] == v for k, v in beklenen.items()))

def havuz_kayit(sonuc, kol, m, D):
    k = sonuc['kollar'][str(kol)] if kol in (0, 1, 2, 5) else sonuc['kollar']['0']
    return [k['hitap_dusulmus'][L] if m == 'hitap' and L in k['hitap_dusulmus'] else k['lemma'][L] for L in D['havuz'][m]]

def havuz_T(sonuc, kol, m, olcu, D):
    """merkez m'nin havuzunun T değerleri (hitapta md. 72g düşülmüş göstergeler)."""
    k = sonuc['kollar'][str(kol)] if kol in (0, 1, 2, 5) else sonuc['kollar']['0']
    out = []
    for L in D['havuz'][m]:
        r = k['hitap_dusulmus'].get(L) if m == 'hitap' and L in k['hitap_dusulmus'] else k['lemma'][L]
        out.append(r[olcu])
    return out

def degerlendir(sonuc, D, tk_boot):
    """sıra p'leri, hüküm (yalnız hitap × kol 0), etki + bootstrap GA (betimleme), evren yüzdelikleri, regresyon kolu."""
    OLCU = {'T1': 'ölçü 1 (sûre düzeyi fazla-yayılım, c²)', 'T2': 'ölçü 2 (birlikte-geçiş derecesi)', 'T3': 'ölçü 3 (sûre içi aralık kümelenmesi)'}
    hucre = {}
    for kol, k in sonuc['kollar'].items():
        for m, r in k['merkez'].items():
            for o in OLCU:
                H = havuz_T(sonuc, int(kol), m, o, D)
                sp = sira_p(r[o], H); Hf = np.array([x for x in H if np.isfinite(x)])
                tanimli = bool(np.isfinite(r[o]))
                rb = tk_boot.rng(TOHUM + [9000 + int(o[1]), int(kol) + 1, MERKEZ_J[m] + 1])
                bs = [r[o] - np.median(rb.choice(Hf, len(Hf), replace=True)) for _ in range(2000)] if len(Hf) and tanimli else []
                d = dict(T=r[o], r=sp['r'], K=sp['K'], p=sp['p'], esik_gecer=bool(sp['esik_gecer']),
                         delta=float(r[o] - np.median(Hf)) if len(Hf) and tanimli else None,
                         delta_ga95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))] if bs else None,
                         std_etki=float((r[o] - Hf.mean()) / Hf.std(ddof=0)) if len(Hf) and Hf.std() > 0 and tanimli else None,
                         yuzdelik=float((Hf < r[o]).mean()) if len(Hf) and tanimli else None)
                if tanimli and len(Hf):                       # T21: r = 0 MC payı (betimleme; hüküm değiştirmez)
                    Hd = havuz_kayit(sonuc, int(kol), m, D); im = int(np.nanargmax([x[o] if np.isfinite(x[o]) else -np.inf for x in Hd]))
                    sm, sx = r['mc_sd'][o], Hd[im]['mc_sd'][o]
                    d['mc_pay'] = float((r[o] - Hd[im][o]) / math.sqrt(sm ** 2 + sx ** 2)) if np.isfinite(sm) and np.isfinite(sx) and sm + sx > 0 else None
                if m == 'hitap' and kol == '0':
                    d.update(hitap_hukum(o, OLCU[o], r[o], sp))
                elif not tanimli:
                    d['etiket'] = 'betimleme; merkez T tanımsız'
                else:
                    d['etiket'] = 'betimleme' + (', eşleşme zayıf' if m in ('lafiz', 'rab') else '') + ('; doğrulayıcı değil' if m in ('lafiz', 'rab') and o == 'T1' else '')
                hucre['%s|%s|%s' % (kol, m, o)] = d
    # evren görünümü (kol 0): merkezlerin ve aktörlerin evren T dağılımındaki yüzdeliği
    k0 = sonuc['kollar']['0']; evr = {o: np.array([k0['lemma'][L][o] for L in D['evren'] if np.isfinite(k0['lemma'][L][o])]) for o in OLCU}
    gorunum = {o: dict(merkez={m: float((evr[o] < k0['merkez'][m][o]).mean()) for m in k0['merkez']},
                       aktor={L: float((evr[o] < k0['lemma'][L][o]).mean()) for L in D['aktor']},
                       islev_medyan_yuzdelik=float(np.median([(evr[o] < k0['lemma'][L][o]).mean() for L in D['islev']])) if D['islev'] else None)
               for o in OLCU}
    # regresyon kolu (§9.5): evrende T ~ 1 + log v + log(n/v) + fiil; merkez artığının LOO artıklar içindeki sırası
    reg = {}
    Ls = [L for L in D['evren']]
    for o in OLCU:
        y = np.array([k0['lemma'][L][o] for L in Ls]); ok = np.isfinite(y)
        X = np.array([[1, math.log(D['v_ham'][L]), math.log(D['n_kelime'][L] / D['v_ham'][L]), float(D['cls'][L] == 'fiil')] for L in Ls])
        b = np.linalg.lstsq(X[ok], y[ok], rcond=None)[0]
        loo = []
        for i in np.flatnonzero(ok):
            mm = ok.copy(); mm[i] = False; bi = np.linalg.lstsq(X[mm], y[mm], rcond=None)[0]; loo.append(float(y[i] - X[i] @ bi))
        reg[o] = {}
        for m, r in k0['merkez'].items():
            v_m = int((D['merkez'][m][0] > 0).sum()); n_m = int(D['merkez'][m][0].sum())
            fiil = float(np.mean([D['cls'][L] == 'fiil' for L in D['havuz'][m]])) if m == 'hitap' else 0.0
            art = float(r[o] - np.array([1, math.log(v_m), math.log(n_m / v_m), fiil]) @ b)
            reg[o][m] = dict(artik=art, p_reg=sira_p(art, loo)['p'], not_='dışdeğerleme' if m in ('lafiz', 'rab') else '')
    return dict(hucre=hucre, evren_gorunumu=gorunum, regresyon=reg)

HEDEF_HITAP = 59

def gercek_kos():
    """--kos: kapı (kos_kip) geçildikten sonra çağrılır."""
    t0 = time.time()
    if not HAVUZ_DONMUS.exists(): sys.exit('HATA: tablolar/k3_havuz.json yok (dondurma adımı)')
    D = veri_kur(False); D5 = veri_kur(True)
    nd = nan_on_denetim(D, np.arange(D['N']), {L: (D['dusulmus'].get(L, D['lemma_say'][L])) for L in D['havuz']['hitap']})
    from k3_havuz_kural import EN_AZ_ARALIK
    K_eff = sum(n >= EN_AZ_ARALIK for n in nd.values())
    if K_eff < HEDEF_HITAP:
        Path(CIKTI).parent.mkdir(parents=True, exist_ok=True)
        json.dump(dict(durum='koşulamadı — ölçüm öncesi NaN denetimi (§7.1)', K_eff=K_eff), open(CIKTI, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('DURDU: K_eff = %d < 59 → hitap testleri "koşulamadı" (ölçüm yapılmadı).' % K_eff); return
    Path(ARA).parent.mkdir(parents=True, exist_ok=True)           # denetim C2
    sonuc = akis(D, D5, P_KOS, iskelet=False, ara_yol=ARA)
    sonuc['degerlendirme'] = degerlendir(sonuc, D, TohumKaydi())
    sonuc['_meta'] = dict(kip='kos', betik_sha=BETIK_SHA, surum=SURUM, P=P_KOS, havuz=D['havuz_meta'], K_eff_on_denetim=K_eff,
                          sure_sn=round(time.time() - t0), korluk='KISMEN BOZUK (ön-kayıt §10)', etiket='Kur\'an içi (md. 53d); Aile 4; aday 1043')
    json.dump(sonuc, open(ARA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(sonuc, open(CIKTI, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for o in ('T1', 'T2', 'T3'):
        d = sonuc['degerlendirme']['hucre']['0|hitap|%s' % o]
        print('%s: r = %d / K = %d · p = %.4f · %s' % (o, d['r'], d['K'], d['p'], d['hukum']))

def iskelet_denemesi():
    """--yapay --iskelet: gerçek veri yüklenir, ölçümden ÖNCE karıştırılır (§13.3). Ekrana ve dosyaya gerçek göstergeden türeyen ölçü değeri yazılmaz."""
    t0 = time.time()
    if os.environ.get('PYTHONHASHSEED') != '0': sys.exit('HATA: PYTHONHASHSEED=0 ile çalıştırın.')
    rng = np.random.default_rng(TOHUM + [800, 1])
    D0 = veri_kur(False); D5_0 = veri_kur(True)
    D, den = karistir(D0, rng); D5, den5 = karistir(D5_0, rng)
    del D0, D5_0                                        # gerçek göstergeler bu noktadan sonra bellekte tutulmaz
    P = 200
    sonuc = akis(D, D5, P, iskelet=True)
    deg = degerlendir(sonuc, D, TohumKaydi())
    # özet: yalnız boru hattı denetimleri (sayılar karıştırılmış veriden); lemma adı ve lemma başına değer YAZILMAZ
    k0 = sonuc['kollar']['0']
    ozet = dict(kollar={k: dict(merkez=sorted(v['merkez']), lemma_sayisi=len(v['lemma']), dusulmus=len(v['hitap_dusulmus'])) for k, v in sonuc['kollar'].items()},
                nan_sayisi={o: int(sum(not np.isfinite(r[o]) for r in k0['lemma'].values())) for o in ('T1', 'T2', 'T3')},
                hitap_K={o: deg['hucre']['0|hitap|%s' % o]['K'] for o in ('T1', 'T2', 'T3')},
                hitap_hukum_KARISTIRILMIS={o: deg['hucre']['0|hitap|%s' % o]['hukum'] for o in ('T1', 'T2', 'T3')},
                hitap_mc_pay_KARISTIRILMIS={o: deg['hucre']['0|hitap|%s' % o].get('mc_pay') for o in ('T1', 'T2', 'T3')},
                birim_sinama_uyumlu=birim_sinama()['uyumlu'],
                p_dagilimi_KARISTIRILMIS=sorted(round(d['p'], 3) for d in deg['hucre'].values()),
                tohum_sayisi=sonuc['tohum_sayisi'], hucre_sayisi=len(deg['hucre']))
    out = dict(_meta=dict(kip='yapay --iskelet', betik_sha=BETIK_SHA, surum=SURUM, P=P, tohum_karistirma='default_rng([20261207, 71, 800, 1])',
                          havuz=D['havuz_meta'], sure_sn=round(time.time() - t0),
                          korluk='Gerçek veri yüklendi ve ÖLÇÜMDEN ÖNCE her gösterge / içerik sütunu bağımsız ayet permütasyonuyla karıştırıldı. '
                                 'Aşağıdaki hiçbir sayı gerçek bir merkezin ya da lemmanın K-3 ölçü değeri değildir. Lemma adı ve lemma başına değer yazılmadı.'),
               karistirma_denetimi=dict(ana=den, kol5=den5), ozet=ozet)
    yol = DEPO / 'ciktilar/k3/iskelet_denemesi.json'; yol.parent.mkdir(parents=True, exist_ok=True)   # denetim C2
    json.dump(out, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('İSKELET (karıştırılmış): kollar', {k: v['lemma_sayisi'] for k, v in ozet['kollar'].items()}, '· NaN', ozet['nan_sayisi'],
          '· hitap K', ozet['hitap_K'], '· tohum', ozet['tohum_sayisi'], '· süre %d sn' % out['_meta']['sure_sn'])
    print('karıştırma denetimi (gerçekle ortak ayet ↔ rastgele beklenen):', {a: (d['gercekle_ortak_ayet'], d['rastgele_beklenen']) for a, d in den.items()})
    print('yazıldı:', yol.relative_to(DEPO))

# ============================================================ yapay kip: sentetik derlem
def sentetik_derlem(tohum, L=3000):
    """Kur'an verisi OKUMAZ. 114 'sûre', ~6200 ayet; lemma oranı = Zipf taban × sûre çarpanı Gamma(a_l) × blok çarpanı Gamma(b_l).
    a_l, b_l lemmadan lemmaya değişir ve sıklıktan BAĞIMSIZDIR (null altında merkez ve havuz değiştirilebilir)."""
    rng = np.random.default_rng(TOHUM + [900, tohum])
    ns = np.clip(np.round(np.exp(rng.normal(3.4, 1.1, 114))), 3, 290).astype(int)
    ns = np.maximum(3, np.round(ns * 6200 / ns.sum())).astype(int)
    sure = np.repeat(np.arange(114), ns); N = len(sure)
    mu_s = np.exp(rng.normal(1.9, 0.4, 114))
    uz = 1 + rng.negative_binomial(4, 4 / (4 + mu_s[sure]))           # ayet başına içerik token sayısı
    blok = np.zeros(N, int); b = 0
    for s in range(114):
        ix = np.flatnonzero(sure == s); i = 0
        while i < len(ix):
            l = rng.geometric(1 / 6); blok[ix[i:i + l]] = b; b += 1; i += l
    nb = b
    pi = (np.arange(L) + 10.0) ** -1.1; pi /= pi.sum()
    a = np.exp(rng.normal(0.3, 0.7, L)); bb = np.exp(rng.normal(0.7, 0.7, L))
    msur = rng.gamma(a[:, None], 1 / a[:, None], (L, 114)).astype(np.float32)
    mblk = rng.gamma(bb[:, None], 1 / bb[:, None], (L, nb)).astype(np.float32)
    R = (pi[:, None].astype(np.float32) * msur[:, sure] * mblk[:, blok]).T      # N × L
    R /= R.sum(axis=1, keepdims=True)
    C = rng.poisson(R * uz[:, None]).astype(np.int16)
    del R
    konum = np.zeros(N, int)
    for s in range(114):
        ix = np.flatnonzero(sure == s); n = len(ix)
        konum[ix] = -(-3 * np.arange(1, n + 1) // n) - 1
    tok = C.sum(axis=1)
    qb = np.digitize(tok, np.quantile(tok, [.2, .4, .6, .8]))
    tab15 = qb * 3 + konum
    return dict(C=sparse.csr_matrix(C), sure=sure, tab15=tab15, tok=tok, N=N, L=L,
                ucluk=np.quantile(tok, [1 / 3, 2 / 3]))

def kovaryat(D):
    Cb = (D['C'] > 0).astype(np.int8).tocsc()
    v = np.diff(Cb.indptr)
    Cc = D['C'].tocsc()
    sk = np.bincount(D['sure'], weights=D['tok'], minlength=114); e = sk / sk.sum()
    dp = np.zeros(D['L'])
    for j in range(D['L']):
        rows = Cc.indices[Cc.indptr[j]:Cc.indptr[j + 1]]; vals = Cc.data[Cc.indptr[j]:Cc.indptr[j + 1]]
        if len(rows) == 0: dp[j] = 1; continue
        o = np.bincount(D['sure'][rows], weights=vals, minlength=114); o = o / o.sum()
        dp[j] = 0.5 * np.abs(o - e).sum()
    return v, dp

def lemma_olc(D, j, P, rng_tohum, sec=None):
    """lemma j'yi merkez sayarak üç ölçü. sec verilirse (etki gömme) merkezin ayet kümesi odur; merkezin kendi sütunu komşu sayılmaz."""
    Ccsc = D['Ccsc']
    ham = np.zeros(D['N'], bool); ham[Ccsc.indices[Ccsc.indptr[j]:Ccsc.indptr[j + 1]]] = True
    y = ham if sec is None else sec
    cnt_j = np.zeros(D['N']); cnt_j[Ccsc.indices[Ccsc.indptr[j]:Ccsc.indptr[j + 1]]] = Ccsc.data[Ccsc.indptr[j]:Ccsc.indptr[j + 1]]
    if sec is not None: cnt_j = np.where(sec, np.maximum(cnt_j, 1), 0)
    uzp = D['tok'] - cnt_j
    hucre = D['sure'] * 3 + np.digitize(uzp, D['ucluk'])
    r1 = olcu1(y, D['sure'], D['tab15'], P, np.random.default_rng(TOHUM + [1, 0, rng_tohum]))
    r2 = olcu2(y, D['Cb'], hucre, P, np.random.default_rng(TOHUM + [2, 0, rng_tohum]), haric=[j])
    r3 = olcu3(y, D['sure'], P, np.random.default_rng(TOHUM + [3, 0, rng_tohum]))
    return {'T1': r1['T'], 'rho1': r1['rho'], 'z1': r1['z'], 'T2': r2['T'], 'z2': r2['z'], 'T3': r3['T'], 'z3': r3['z']}

def etki_gom(D, j, olcu, f, rng):
    """ayet-varlık sayısı v sabit kalacak biçimde merkezin ayet kümesini değiştirir (yalnız yapay)."""
    Ccsc = D['Ccsc']; sure = D['sure']
    y = np.zeros(D['N'], bool); y[Ccsc.indices[Ccsc.indptr[j]:Ccsc.indptr[j + 1]]] = True
    pos = np.flatnonzero(y); m = int(round(f * len(pos)))
    if olcu == 1:                       # f payını, lemmanın en yüksek oranlı 10 sûresindeki boş ayetlere taşı (sûre yığılması)
        oran = np.bincount(sure[pos], minlength=114) / np.bincount(sure, minlength=114)
        ust = np.argsort(-oran, kind='stable')[:10]
        bos = np.flatnonzero(np.isin(sure, ust) & ~y)
        if len(bos) < m: return None
        y[rng.choice(pos, m, replace=False)] = False; y[rng.choice(bos, m, replace=False)] = True
    elif olcu == 3:                     # f payını aynı sûrede başka bir geçişin hemen ardına taşı (sûre sayıları sabit)
        for i in rng.choice(pos, m, replace=False):
            s = sure[i]; ev = np.flatnonzero(y & (sure == s)); ev = ev[ev != i]
            hed = [k + 1 for k in ev if k + 1 < D['N'] and sure[k + 1] == s and not y[k + 1]]
            if hed: y[i] = False; y[rng.choice(hed)] = True
    elif olcu == 2:                     # f payını aynı (sûre × uzunluk) hücresinde en çok yeni komşu getiren ayete taşı
        hucre = sure * 3 + np.digitize(D['tok'], D['ucluk'])
        Cb = D['Cb']; kom = np.asarray(Cb[pos].sum(axis=0)).ravel() > 0
        yeni = np.asarray(Cb @ (~kom).astype(np.float32)).ravel()
        for i in rng.choice(pos, m, replace=False):
            ad = np.flatnonzero((hucre == hucre[i]) & ~y)
            if len(ad): k = ad[np.argmax(yeni[ad])]; y[i] = False; y[k] = True
    return y

def wilson(k, n, z=1.96):
    if n == 0: return None
    ph = k / n; d = 1 + z * z / n; c = (ph + z * z / (2 * n)) / d; h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / d
    return [round(max(0.0, c - h), 4), round(min(1.0, c + h), 4)]

ANAH = ('T1', 'rho1', 'z1', 'T2', 'z2', 'T3', 'z3')

def yapay():
    t0 = time.time()
    if os.environ.get('PYTHONHASHSEED') != '0':
        sys.exit('HATA: PYTHONHASHSEED=0 ile çalıştırın.')
    bs_ = birim_sinama()
    print('birim sınaması (K1):', 'BEKLENENLE UYUMLU' if bs_['uyumlu'] else 'UYUMSUZ', {k: v['hukum'] for k, v in bs_['vakalar'].items()}, flush=True)
    ps = parmak_sinama()
    print('parmak sınaması:', 'BEKLENENLE UYUMLU' if ps['beklenenle_uyumlu'] else 'UYUMSUZ', ps['vakalar'], flush=True)
    P = 300; HED = 59; ETKI = (0.1, 0.25, 0.5); ND = 12; ND_GUC = 3
    sonuc = dict(_meta=dict(kip='yapay', betik_sha=BETIK_SHA, surum=SURUM, P=P, hedef_K=HED, derlem=ND, guc_derlem=ND_GUC,
                            esik='0,05/3 = 1/60 (kesirli)',
                            tohum='default_rng([20261207, 71, ölçü, 0, j]) ölçüler (j = 1000·derlem + lemma; etki 2000000+…); '
                                  '[.., 900, derlem] derlem; [.., 950, derlem] etki',
                            not_='Kur\'an verisi okunmadı. Sentetik derlem; lemma dağılım parametreleri sıklıktan bağımsız. '
                                 'Merkez–havuz kelime örtüşmesi (ön-kayıt AÇIK-6) ve kalıp merkez modellenmedi.'),
                  parmak_sinama=ps, birim_sinama=bs_, derlem={}, merkezler=[])
    for dt in range(ND):
        D = sentetik_derlem(dt)
        D['Ccsc'] = D['C'].tocsc(); D['Cb'] = (D['C'] > 0).astype(np.float32).tocsr()
        v, dp = kovaryat(D)
        uygun = [j for j in range(D['L']) if v[j] >= 20]
        T = {j: lemma_olc(D, j, P, 1000 * dt + j) for j in uygun}
        dusen = 0; ust_merkez = []
        for j in uygun:
            aday = [x for x in uygun if x != j]
            h, k = havuz_R4(v[j], dp[j], v, dp, aday, HED, dp_tavan=0.10)
            hd, kd = havuz_R4(v[j], dp[j], v, dp, aday, HED, dp_tavan=None)          # TANI: DP şartsız (AÇIK-3 (b))
            if h is None: dusen += 1; continue
            kayit = dict(derlem=dt, v=int(v[j]), k=k, carpan=round(1 + .25 * 1.25 ** k, 3), K=len(h),
                         med_v_orani=round(float(np.median(v[h] / v[j])), 3), v_2kat_payi=round(float(np.mean((v[h] / v[j] >= .5) & (v[h] / v[j] <= 2))), 3),
                         K_dpsiz=len(hd) if hd else None, med_v_orani_dpsiz=round(float(np.median(v[hd] / v[j])), 3) if hd else None)
            for k_ in ANAH:
                sp = sira_p(T[j][k_], [T[x][k_] for x in h]); kayit[f'p_{k_}'] = sp['p']; kayit[f'esik_{k_}'] = bool(sp['esik_gecer'])
                if hd:
                    sd_ = sira_p(T[j][k_], [T[x][k_] for x in hd]); kayit[f'p_{k_}_dpsiz'] = sd_['p']; kayit[f'esik_{k_}_dpsiz'] = bool(sd_['esik_gecer'])
            sonuc['merkezler'].append(kayit)
            if kayit['med_v_orani'] <= 0.6: ust_merkez.append((j, h))
        mc = {}
        alt = uygun[::max(1, len(uygun) // 20)][:20]
        if dt < ND_GUC:
            T2b = {j: lemma_olc(D, j, P, 500000 + 1000 * dt + j) for j in alt}
            for k in ('T1', 'T2', 'T3'):
                fark = np.array([T[j][k] - T2b[j][k] for j in alt])
                mc[k] = dict(mc_sd=float(np.nanstd(fark) / math.sqrt(2)), lemmalar_arasi_sd=float(np.nanstd([T[j][k] for j in uygun])))
        guc = {}
        if dt < ND_GUC:
            rng_e = np.random.default_rng(TOHUM + [950, dt])
            secilen = [ust_merkez[i] for i in rng_e.permutation(len(ust_merkez))[:25]]
            for olcu in (1, 2, 3):
                for f in ETKI:
                    say = {k: 0 for k in ('T1', 'T2', 'T3')}; n = 0
                    for (j, h) in secilen:
                        y = etki_gom(D, j, olcu, f, rng_e)
                        if y is None: continue
                        Tj = lemma_olc(D, j, P, 2000000 + 1000 * dt + j, sec=y); n += 1
                        for k_ in say: say[k_] += sira_p(Tj[k_], [T[x][k_] for x in h])['esik_gecer']
                    guc[f'olcu{olcu}_f{f}'] = dict(n=n, **{f'ret_esik_{k_}': (say[k_] / n if n else None) for k_ in say})
        sonuc['derlem'][str(dt)] = dict(N=D['N'], uygun_lemma=len(uygun), havuzu_kurulamayan_merkez=dusen,
                                        ust_uc_merkez=len(ust_merkez), mc=mc, guc=guc)
        print(f'derlem {dt}: N={D["N"]} uygun={len(uygun)} kurulamayan={dusen} üst uç={len(ust_merkez)} ({time.time() - t0:.0f} sn)', flush=True)
    # ---- özet: gruplar, eşli DP / DP'siz karşılaştırma (aynı merkezler), derlem-küme bootstrap
    M = sonuc['merkezler']
    gruplar = {'tum': lambda m: True, 'ust_uc': lambda m: m['med_v_orani'] <= 0.6,
               'hitap_benzeri': lambda m: 0.3 <= m['med_v_orani'] <= 0.5 and m['carpan'] >= 4}
    ozet = {}
    for g, f in gruplar.items():
        S = [m for m in M if f(m)]
        for k_ in ANAH:
            S_ = [m for m in S if m[f'p_{k_}'] is not None]           # tanımsız merkez T'si: koşulamadı, orandan çıkar (K1)
            n = len(S_); a = sum(m[f'p_{k_}'] <= 0.05 for m in S_); b = sum(m[f'esik_{k_}'] for m in S_)
            ozet[f'{g}/{k_}'] = dict(n=n, ret_0_05=round(a / n, 4) if n else None, ga_0_05=wilson(a, n), n_ret_esik=b,
                                     ret_esik=round(b / n, 4) if n else None, ga_esik=wilson(b, n))
    esli = {}
    rng_b = np.random.default_rng(TOHUM + [960])
    for g, f in gruplar.items():
        S = [m for m in M if f(m) and m['K_dpsiz']]                # aynı merkezler: iki havuz da kuruldu
        for duzey, anah in (('0_05', lambda m, e: m[f'p_T1{e}'] <= 0.05), ('esik', lambda m, e: m[f'esik_T1{e}'])):
            x = np.array([anah(m, '') for m in S], int); y = np.array([anah(m, '_dpsiz') for m in S], int)
            n10, n01 = int(((x == 1) & (y == 0)).sum()), int(((x == 0) & (y == 1)).sum())
            from scipy.stats import binomtest
            mcn = float(binomtest(n10, n10 + n01, 0.5).pvalue) if n10 + n01 else 1.0
            der = np.array([m['derlem'] for m in S]); fark = []
            for _ in range(2000):                                   # derlem-küme bootstrap (derlemler iadeli)
                sec = rng_b.choice(ND, ND, replace=True); ix = np.concatenate([np.flatnonzero(der == c) for c in sec])
                if len(ix): fark.append(x[ix].mean() - y[ix].mean())
            esli[f'{g}/T1/{duzey}'] = dict(n=len(S), ret_DP=round(float(x.mean()), 4) if len(S) else None, ret_DPsiz=round(float(y.mean()), 4) if len(S) else None,
                                         yalniz_DP_ret=n10, yalniz_DPsiz_ret=n01, mcnemar_kesin_p=round(mcn, 4),
                                         fark=round(float(x.mean() - y.mean()), 4) if len(S) else None,
                                         fark_ga95_kume_bootstrap=[round(float(np.percentile(fark, 2.5)), 4), round(float(np.percentile(fark, 97.5)), 4)] if fark else None)
    guc = {}
    for key in sonuc['derlem']['0']['guc']:
        n = sum(sonuc['derlem'][str(d)]['guc'][key]['n'] for d in range(ND_GUC))
        guc[key] = {k_: round(sum(sonuc['derlem'][str(d)]['guc'][key][f'ret_esik_{k_}'] * sonuc['derlem'][str(d)]['guc'][key]['n'] for d in range(ND_GUC)) / n, 3)
                    for k_ in ('T1', 'T2', 'T3')} | dict(n=n)
    sonuc['birlesik'] = dict(null=ozet, esli_DP_DPsiz=esli, guc_esikte=guc)
    print('BİRLEŞİK null (n, ret .05 [GA], ret eşik [GA]):')
    for k, d in ozet.items(): print('  %-22s n=%4d  %s %s  %s %s' % (k, d['n'], d['ret_0_05'], d['ga_0_05'], d['ret_esik'], d['ga_esik']))
    print('EŞLİ T1 (aynı merkezler; DP havuzu ↔ DP şartsız havuz):')
    for k, d in esli.items(): print('  ', k, d)
    print('GÜÇ (eşik 1/60):')
    for k, d in guc.items(): print('  ', k, d)
    sonuc['_meta']['sure_sn'] = round(time.time() - t0)
    yol = DEPO / 'ciktilar/k3/yapay_kalibrasyon.json'; yol.parent.mkdir(parents=True, exist_ok=True)
    json.dump(sonuc, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('yazıldı:', yol.relative_to(DEPO))

if __name__ == '__main__':
    if KOS: kos_kip()
    elif '--iskelet' in sys.argv: iskelet_denemesi()
    else: yapay()
