# -*- coding: utf-8 -*-
"""iskele_8.py — sûre 8 (Enfâl) blok başı kayıt dosya ailesini sûre 7 (araf_*) dosyalarından kurar.
OTURUM DIŞI. calisma/ içinde koşar. 2026-12-02 (adlar 'enfal'; blok planı yamalar/blok_plani_8.txt,
10 bölüm / 27 blok — onaylı; okuma_metni.json bölünmeden kalır).

Kurallar (iskele_3 … 7 dersi):
  * dosya eşlemesi ayrı; kaynak != hedef, kaynak var, hedef yok — assert'li
  * genel '7 → 8' değişimi YOK: ad eşlemeleri çapalı, sayısal alanlar ayrı çapalarla (assert'li)
  * boşaltılan: kok_ekle ISTEK, kayıt (CIPA / ARIZA / DUZELTME), metin sözlükleri, AX / AS, BLOKLAR / BASLIK
  * korunan: okuma_metni['8']'deki dört eski blok özeti ('1-20' … '61-75') ve eski '_kapanis' okuma sayılmaz;
    mercek_kayit['8'] eski ◇ notları (36 not) '_sikistirilmis_eski' arşivine
  * cipa_tarama8_adaylari.json = cipa_tarama4_adaylari.json (korpus koşusu) sûre 8 alt kümesi
  * kapanış / paket: BLOK_LISTESI_ELLE tanımsız (sûre sonunda elle)
"""
import os, re, ast, py_compile, importlib, sys, json

C = '/home/claude/calisma'
os.chdir(C)
ESLEME = [
    ('kok_ekle_7.py', 'kok_ekle_8.py'),
    ('araf_metin_1.py', 'enfal_metin_1.py'),
    ('araf_kayit.py', 'enfal_kayit.py'),
    ('uret_blok_7.py', 'uret_blok_8.py'),
    ('aday_ekle_7_araf.py', 'aday_ekle_8_enfal.py'),
    ('duzeltme_7.py', 'duzeltme_8.py'),
    ('yama_retroaktif_gloss_7.py', 'yama_retroaktif_gloss_8.py'),
    ('araf_kapanis.py', 'enfal_kapanis.py'),
    ('araf_paket_md.py', 'enfal_paket_md.py'),
]
for k, h in ESLEME:
    assert k != h and os.path.exists(k) and not os.path.exists(h), (k, h)


def d(t, eski, yeni, adet=1):
    assert t.count(eski) == adet, 'çapa sayısı %d (beklenen %d): %r' % (t.count(eski), adet, eski[:90])
    return t.replace(eski, yeni)


def kes(t, bas, son, yeni):
    i = t.index(bas); j = t.index(son, i) + len(son)
    return t[:i] + yeni + t[j:]


AD = [('aday_ekle_7_araf', 'aday_ekle_8_enfal'), ('araf_metin_1', 'enfal_metin_1'), ('araf_kayit', 'enfal_kayit'),
      ('araf_kapanis', 'enfal_kapanis'), ('araf_paket_md', 'enfal_paket_md'), ('sure7_araf_okuma', 'sure8_enfal_okuma'),
      ('AX_araf', 'AX_enfal'), ('AS_araf', 'AS_enfal'), ('ARAF', 'ENFAL'),
      ('kok_ekle_7', 'kok_ekle_8'), ('duzeltme_7', 'duzeltme_8'), ('yama_retroaktif_gloss_7', 'yama_retroaktif_gloss_8'),
      ('uret_blok_7', 'uret_blok_8'), ('iskele_7', 'iskele_8'), ("A'râf", "Enfâl"), ("a'râf", "enfâl"),
      ('sûre 7', 'sûre 8'), ('Sûre 7', 'Sûre 8'), ('SÛRE 7', 'SÛRE 8'), ("_cipa_tablosu_7", "_cipa_tablosu_8"),
      ("_esma_profil_7", "_esma_profil_8"), ("'_profil_7'", "'_profil_8'"), ("okuma_metni['7']", "okuma_metni['8']"),
      ("mercek_kayit['7']", "mercek_kayit['8']"), ('cipa_tarama7_adaylari', 'cipa_tarama8_adaylari'), ('araf_', 'enfal_')]


def adlar(t):
    for a, b in AD:
        t = t.replace(a, b)
    return t


T = {h: open(k, encoding='utf-8').read() for k, h in ESLEME}

t = T['kok_ekle_8.py']
t = kes(t, 'ISTEK = [\n', '\n]\n',
        "ISTEK = [\n    # sûre 8 (Enfâl) — blok blok eklenir (2026-12-02); korpus geçişleri kok_envanteri ayet_sayisi ile\n]\n")
t = d(t, "# sûre 7 (A'râf) — blok blok eklenir (2026-11-24)", "# sûre 7 (A'râf) — blok blok eklenir (2026-11-24)", 0)
t = adlar(t)
i = t.index('ISTEK = ['); j = t.index('\n]\n', i) + 3
assert ast.literal_eval(t[i:j].split('=', 1)[1].strip()) == []
T['kok_ekle_8.py'] = t

t = T['enfal_metin_1.py']
t = t[:t.index('MEAL = {}\nM = {}\n') + len('MEAL = {}\nM = {}\n')]
T['enfal_metin_1.py'] = adlar(t)

t = T['enfal_kayit.py']
t = t[:t.index('\nS = 7\n')]
t += ("\nS = 8\n\n# Sûre 8'in eski ayet kaydı yok (okuma 1. ayetten). okuma_metni['8']'deki dört eski blok özeti dizgesi\n"
      "# (sıkıştırılmış dönem) bu dosyada YOK; kapanışta '_eski_ozet' altına taşınır (sûre 2-7 emsali).\n"
      '\nCIPA = {}\n\nARIZA = {}\n\nDUZELTME = {}\n')
T['enfal_kayit.py'] = adlar(t)

t = T['uret_blok_8.py']
t = d(t, "S = 7\nMETIN = 'araf_metin_1'\nKAYIT = 'araf_kayit'\n", "S = 8\nMETIN = 'enfal_metin_1'\nKAYIT = 'enfal_kayit'\n")
t = kes(t, 'BLOKLAR = [', '\n}\n', 'BLOKLAR = []\nBASLIK = {\n}\n')
t = d(t, "eski blok özeti anahtarları ('1-20' … '181-206', sıkıştırılmış dönem)", "eski blok özeti anahtarları ('1-20' … '61-75', sıkıştırılmış dönem)")
t = d(t, "# SÛRE 7: mercek_kayit['7']'de eski sıkıştırılmış ◇ notları var (35 not).",
         "# SÛRE 8: mercek_kayit['8']'de eski sıkıştırılmış ◇ notları var (36 not).")
T['uret_blok_8.py'] = adlar(t)

t = T['aday_ekle_8_enfal.py']
t = kes(t, 'ARAF = [\n', '\n]\n', 'ARAF = [\n]\n')
t = kes(t, 'BAGLAR = {"AS_araf": [\n', '\n]}\n', 'BAGLAR = {"AS_araf": [\n]}\n')
T['aday_ekle_8_enfal.py'] = adlar(t)

t = T['duzeltme_8.py']
t = d(t, 'S = 7\n', 'S = 8\n')
T['duzeltme_8.py'] = adlar(t)

t = T['yama_retroaktif_gloss_8.py']
t = d(t, 'if str(s) in OKUNAN and s != 7})', 'if str(s) in OKUNAN and s != 8})')
T['yama_retroaktif_gloss_8.py'] = adlar(t)

t = T['enfal_kapanis.py']
t = re.sub(r"BLOK_LISTESI_ELLE = \[[^\]]*\][^\n]*\n", '', t)
t = d(t, 'S, N = 7, 206\n', 'S, N = 8, 75\n')
t = d(t, "# SÛRE 7 (iskele_7): eski kayıt YOK. okuma_metni['7']'deki on eski blok özeti dizgesi ('1-20' … '181-206') içerik\n",
         "# SÛRE 8 (iskele_8): eski kayıt YOK. okuma_metni['8']'deki dört eski blok özeti dizgesi ('1-20' … '61-75') içerik\n")
t = d(t, "# aynen '_eski_ozet' altına taşınır (sûre 2-6 kapanış emsali; silinen 0).\n",
         "# aynen '_eski_ozet' altına taşınır (sûre 2-7 kapanış emsali; silinen 0; eski '_kapanis' anahtarı yerinde kalır).\n")
t = d(t, "'TAM SAYIM — sûre 7, 206 ayet'", "'TAM SAYIM — sûre 8, 75 ayet'")
t = d(t, "assert len(ESKI) == 10 and", "assert len(ESKI) == 4 and")
t = d(t, "I['not'] = \"Sûre 1-7, 9-114 TAM. Devam: sûre 8'den.\"", "I['not'] = \"Sûre 1-114 TAM. Okuma tamamlandı.\"")
t = d(t, "I['son_oturum'] = 'OTURUM_PROMPT_sure7 (sûre 7 araf sonu)'", "I['son_oturum'] = 'OTURUM_PROMPT_sure8 (sûre 8 enfal sonu)'")
t = d(t, "'sûre 7 kaydı eksik — DUR'", "'sûre 8 kaydı eksik — DUR'")
t = d(t, "'sûre 7 anahtar sayısı — DUR'", "'sûre 8 anahtar sayısı — DUR'")
t = adlar(t)
assert 'BLOK_LISTESI_ELLE = ' not in t and "esma_kayit.py', str(S)" in t
T['enfal_kapanis.py'] = t

t = T['enfal_paket_md.py']
t = re.sub(r"BLOK_LISTESI_ELLE = \[[^\]]*\][^\n]*\n", '', t)
t = d(t, 'S = 7\n', 'S = 8\n')
t = d(t, '"# Sûre 7 (A\'râf) — hesaplamalı okuma, 206 ayet (TAM; blok başı kayıt)\\n\\n"',
         '"# Sûre 8 (Enfâl) — hesaplamalı okuma, 75 ayet (TAM; blok başı kayıt)\\n\\n"')
t = adlar(t)
assert 'BL = BLOK_LISTESI_ELLE\n' in t and 'BLOK_LISTESI_ELLE = ' not in t
T['enfal_paket_md.py'] = t

YASAK_RX = [r'(?<![a-zçğıöşü])araf', 'ARAF']
YASAK = [ "A'râf", "a'râf", '\nS = 7\n', 'S, N = 7', 'kok_ekle_7', 'duzeltme_7', 'uret_blok_7',
         "'_profil_7'", '_esma_profil_7', '_cipa_tablosu_7', "okuma_metni['7']", "mercek_kayit['7']", 'sûre 7', 'Sûre 7',
         'cipa_tarama7_adaylari', '206']
for h, t in T.items():
    kalan = [y for y in YASAK if y in t] + [y for y in YASAK_RX if re.search(y, t)]
    assert not kalan, 'sûre 7 izi kaldı: %s %s' % (h, kalan)
for h, t in T.items():
    open(h, 'w', encoding='utf-8').write(t)
    py_compile.compile(h, doraise=True)

TV = json.load(open('cipa_tarama4_adaylari.json', encoding='utf-8'))
T8 = [x for x in TV if x['ayet'].startswith('8:')]
assert not os.path.exists('cipa_tarama8_adaylari.json')
json.dump(T8, open('cipa_tarama8_adaylari.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

sys.path.insert(0, C)
M = importlib.import_module('enfal_metin_1'); assert M.MEAL == {} and M.M == {}
K = importlib.import_module('enfal_kayit'); assert K.CIPA == {} and K.ARIZA == {} and K.DUZELTME == {} and K.S == 8
s = open('aday_ekle_8_enfal.py', encoding='utf-8').read()
assert 'ENFAL = [\n]\n' in s and 'BAGLAR = {"AS_enfal": [\n]}\n' in s
s = open('uret_blok_8.py', encoding='utf-8').read()
assert 'BLOKLAR = []\nBASLIK = {\n}\n' in s and "\nS = 8\n" in s
print('iskele_8: %d dosya kuruldu; cipa_tarama8 %d aday' % (len(T), len(T8)))
