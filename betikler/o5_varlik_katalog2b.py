# -*- coding: utf-8 -*-
"""o5_varlik_katalog2b.py — md. 55r (kullanıcı "a"): varlik_katalog2.json'u yeniden üretilebilir kılar.
Denetim (dilim 2, B-2/B-3): 54h dosyası 94 hesaplanan + 103 elle kopyalanan kayıttan oluşuyordu; hesaplanan 88 kayıtta eski alanlar
(alt_tur, zaman_yonelim, zit_turu, kok_anlam_filtreli, kok) düşmüş, 7 varlıkta ayet_sayisi açıklamasız değişmişti; komşu sırası
PYTHONHASHSEED'e bağlıydı.
Yeni kural: (1) her varlık için ESKİ katalogdaki kayıt alan alan aynen korunur (tablolar/varlik_katalog.json); (2) o5_varlik_katalog2.py
ile (NFC, anahtar ve zaman_of onarımları) yeniden hesaplanan alanlar 'v2' altına yazılır; eski katalogda olmayan 6 varlıkta 'v2' tek
kaynaktır; (3) kök-anlam tablosunun kapsadığı varlıklarda v2.ayet_sayisi_filtreli (okuma_motoru.py'deki KAVRAM2AD kuralı:
kök|lemma → kavram) — eski katalogun 'kok_anlam_filtreli' sayımının yeniden üretimi; (4) her ayet_sayisi farkına açıklama;
(5) PYTHONHASHSEED=0 ile koşulur (komşu eşitlik sırası sabit). zaman (eski ve v2) kanıt değildir (md. 54d, 54h: %40 hata)."""
import os, sys, json, re, collections, unicodedata, runpy, copy
if os.environ.get('PYTHONHASHSEED') != '0':
    os.environ['PYTHONHASHSEED'] = '0'; os.execv(sys.executable, [sys.executable] + sys.argv)
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = lambda s: unicodedata.normalize('NFC', s)
CIKTI = os.path.join(KOK, 'tablolar/varlik_katalog2.json')
ORN = os.path.join(KOK, 'ciktilar/o5_zaman_orneklem.txt'); orn = open(ORN, encoding='utf-8').read()   # elle işaretli (✓/✗) — korunur
cwd = os.getcwd(); runpy.run_path(os.path.join(KOK, 'betikler/o5_varlik_katalog2.py'), run_name='__main__'); os.chdir(cwd)
yeni = open(ORN, encoding='utf-8').read(); open(ORN, 'w', encoding='utf-8').write(orn)
_ay = lambda t: [re.search(r'(\d+:\d+)', l).group(1) for l in t.splitlines() if re.match(r'^(?:[✓✗] )?\d+:\d+ ', l)]
assert _ay(yeni) == _ay(orn), 'örneklem ayetleri değişti'
V2 = json.load(open(CIKTI, encoding='utf-8'))                     # o5_varlik_katalog2.py'nin ham çıktısı (94 varlık)
ESKI = json.load(open(os.path.join(KOK, 'tablolar/varlik_katalog.json'), encoding='utf-8'))
T = json.load(open(os.path.join(KOK, 'tablolar/kok_anlam_tablosu.json'), encoding='utf-8'))
K2A = {'nehir': 'nehir', 'ilim': 'ilim', 'gök': 'gök(çoğul)', 'melek': 'melek', 'cennet': 'cennet', 'cin': 'cin', 'kavim': 'halk/kavim',
       'zikir': 'zikir', 'rüzgâr': 'rüzgâr', 'ruh': 'ruh', 'kuş': 'kuş', 'nefs': 'nefs', 'esmâ:Kayyûm': 'Kayyûm', 'hac': 'hac',
       'insanlar': 'insanlar/nâs'}                                    # okuma_motoru.py KAVRAM2AD (None olmayanlar)
want = collections.defaultdict(set)
for r, d in T.items():
    for L, s in d.items():
        if s in K2A: want[K2A[s]].add((N(r), N(L)))
FIL = collections.defaultdict(set)
for l in open(os.path.join(KOK, 'veri/morph.txt'), encoding='utf-8'):
    p = l.split('\t'); r = re.search(r'ROOT:([^|]+)', p[3]); m = re.search(r'LEM:([^|]+)', p[3])
    if r and m:
        rl = (N(r[1]), N(m[1]))
        for ad, S in want.items():
            if rl in S: FIL[ad].add(p[0].rsplit(':', 2)[0])
ACIK = {'cennet': "v2 araması katalog anahtarı 'kelime: الجنة|جنة' (yalnız tekil biçim; جنات / جنتين yok) → 76. Eski sayı kök-anlam filtreli "
                  "(جنن kökünün 'cennet' lemmaları: جَنَّة, جِنَّة, أَجِنَّة, جُنَّة) → 156; filtre bugün 155 veriyor.",
        'gök(çoğul)': "v2 araması katalog anahtarı 'kelime: سماوات|سموت' (yalnız çoğul; adla uyumlu) → 188. Eski sayı kök-anlam filtreli "
                      "(سمو kökünün 'gök' lemması سَماء, tekil + çoğul) → 297.",
        'nehir': "v2 kök araması (نهر) filtresiz: nehâr 'gündüz' ve 'azarlama' dahil → 102. Eski = filtreli 51 (yalnız نَهَر).",
        'ilim': "v2 kök araması (علم) filtresiz: 'âlem' (âlemîn) ve 'alâmet' dahil → 728. Eski = filtreli 655.",
        'rüzgâr': "v2 kök araması (روح) filtresiz: rûh, ravh, reyhân dahil → 52. Eski = filtreli 28 (yalnız رِيح).",
        'kuş': "v2 kök araması (طير) filtresiz: ıttayyur 'uğursuzluk' dahil → 24. Eski = filtreli 22.",
        'hac': "v2 kök araması (حجج) filtresiz: hâcce 'tartışma' dahil → 26. Eski 25; bugünkü filtre 16 — kök-anlam tablosu حُجَّة (delil) ve "
               "حِجَج (yıllar) lemmalarını 'hac' sayıyor, tablo kaydı sorunlu (ayrı onarım)."}
out = {}
for ad in list(ESKI) + [a for a in V2 if a not in ESKI]:
    r = copy.deepcopy(ESKI[ad]) if ad in ESKI else {}
    if ad in V2:
        v = V2[ad]
        if ad in FIL: v['ayet_sayisi_filtreli'] = len(FIL[ad])
        if ad in ESKI:
            r['v2'] = v
            if v.get('ayet_sayisi') != r.get('ayet_sayisi'):
                assert ad in ACIK, ('açıklamasız fark', ad, r.get('ayet_sayisi'), v.get('ayet_sayisi'))
                r['v2_fark_aciklama'] = ACIK[ad]
        else:
            r = dict(v); r['yeni_varlik'] = '54h: eski katalogda yoktu (arama anahtarı onarımıyla bulundu); alanlar yalnız v2'
    else:
        r['katalog2_not'] = 'varlik_katalog.py KATALOG listesi dışından gelmiş kayıt; aynen korundu, yeniden hesaplanamaz.'
        if 'zaman' in r: r['zaman_kullanilmaz'] = 'eski zaman_of ile, arama anahtarı bilinmeden üretilmiş; onarılamadı'
    out[ad] = r
fark = sorted(a for a in out if a in ESKI and 'v2' in out[a] and out[a]['v2'].get('ayet_sayisi') != out[a].get('ayet_sayisi'))
meta = {'karar': 'KARARLAR md. 54h; yeniden üretilebilir sürüm md. 55r', 'tarih': '2026-12-06', 'varlik': len(out),
        'hesaplanan_v2': sum(1 for a in out if a in V2), 'yalniz_eski': sum(1 for a in out if a not in V2), 'yeni_varlik': sorted(a for a in V2 if a not in ESKI),
        'ayet_sayisi_farki': fark, 'uretim': 'PYTHONHASHSEED=0 python3 betikler/o5_varlik_katalog2b.py (kendini bu ortamla yeniden başlatır)',
        'zaman_UYARI': "zaman alanları (eski 'zaman' ve 'v2.zaman') hiçbir teste / bulguya kanıt olarak girmez: onarılmış sınıflayıcı da 50 ayetlik "
                       "örneklemde %40 hata verdi (ciktilar/o5_zaman_orneklem.txt; md. 54d, 54h).",
        'alan_kurali': 'üst düzey alanlar = eski katalog (aynen); v2 = 54h onarımlı yeniden hesap; ayet_sayisi_filtreli = kök-anlam filtresi'}
json.dump({'_meta': meta, **out}, open(CIKTI, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'varlık;', meta['hesaplanan_v2'], 'v2;', meta['yalniz_eski'], 'yalnız eski; fark', fark)
