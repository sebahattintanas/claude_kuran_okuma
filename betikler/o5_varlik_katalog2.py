# -*- coding: utf-8 -*-
"""o5_varlik_katalog2.py — O5/4: varlık kataloğu onarımı (KARARLAR md. 54h, 2026-12-06, kullanıcı "A").
Eski dosyalar DEĞİŞMEZ (varlik_makinesi.py, varlik_katalog.py, tablolar/varlik_katalog.json); bu betik onları içe aktarıp
yamar ve tablolar/varlik_katalog2.json üretir. Düzeltmeler (YAPILACAKLAR 'VARLIK KATALOĞU DENETİMİ', 2026-08-22):
  1. Arama anahtarları NFC + korpus biçimi (ayetleri_bul içine normalize).
  2. KATALOG: قدr→قدر · امن→أمن (emanet) · ارض→أرض · امر→أمر · ياجوج|ماجوج→يأجوج|مأجوج; Eyyûb NFC ile çözülür.
  3. zaman_of kümeleri: hamzesiz anahtarlar (ءمن ايي اخر امر) → أمن أيي أخر أمر; kök olmayan 14 anahtar ayrıştırıldı:
     özel adlar PN lemma tarafında (Nûh, İbrâhîm, Mûsâ, Fir'avn, Âd, Semûd, Lût); ارسل→رسل (kök); تقو→وقي;
     قيم→ lemma قِيامَة (kök قوم GEÇMİŞ'teki 'kavm' ile çakışmasın diye lemma); نار→ lemma نار; ساع→ lemma ساعَة.
Sınıflayıcı denetimi: 'zaman' etiketinden 50 ayet (seed 20261206) → ciktilar/o5_zaman_orneklem.txt (elle okunur)."""
import os, sys, json, re, random, tempfile, unicodedata
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEC = tempfile.mkdtemp(prefix='o5v_')
for ad, yol in [('morph.txt', 'veri/morph.txt'), ('kuran_veri.json', 'veri/kuran_veri.json'), ('kok_adlar.json', 'tablolar/kok_adlar.json')]:
    os.symlink(os.path.join(KOK, yol), os.path.join(GEC, ad))
os.chdir(GEC); sys.path.insert(0, os.path.join(KOK, 'betikler'))
import varlik_makinesi as VM
NFC = lambda s: unicodedata.normalize('NFC', s)
# 1. NFC
_eski_bul = VM.ayetleri_bul
def ayetleri_bul(kok=None, kelime=None, lem=None, pn=None):
    return _eski_bul(kok=NFC(kok) if kok else None, kelime=NFC(kelime) if kelime else None,
                     lem=NFC(lem) if lem else None, pn=NFC(pn) if pn else None)
VM.ayetleri_bul = ayetleri_bul
for d in (VM.ay_kok, VM.ay_lem, VM.ay_pn_lem):
    for k in list(d): d[k] = {NFC(x) for x in d[k]}
# 3. zaman_of
KOKLER = {'geçmiş': {'قصص', 'قوم', 'هلك', 'رسل', 'كذب', 'قبل'},
          'gelecek': {'يوم', 'بعث', 'جنن', 'عذب', 'جزي', 'حشر', 'صور', 'أخر', 'خلد'},
          'şimdi': {'أيي', 'أمن', 'عبد', 'وقي', 'أمر', 'قول', 'كتب', 'صلو', 'زكو'}}
LEMLER = {'geçmiş': {'نُوح', 'إِبْراهِيم', 'مُوسَى', 'فِرْعَوْن', 'ثَمُود', 'لُوط'}, 'gelecek': {'قِيامَة', 'نار', 'ساعَة'}, 'şimdi': set()}
PNLER = {'geçmiş': {'عاد'}}   # Âd yalnız PN etiketiyle (fiil 'âde' ile karışmasın)
LEMLER = {z: {NFC(x) for x in s} for z, s in LEMLER.items()}
def zaman_of(k):
    say = {}
    for z in ('geçmiş', 'gelecek', 'şimdi'):
        say[z] = len(VM.ay_kok.get(k, set()) & KOKLER[z]) + len(VM.ay_lem.get(k, set()) & LEMLER[z]) \
                 + len(VM.ay_pn_lem.get(k, set()) & PNLER.get(z, set()))
    g, f, s = say['geçmiş'], say['gelecek'], say['şimdi']
    if g >= f and g >= s and g > 0: return 'geçmiş'
    if f >= s and f > 0: return 'gelecek'
    if s > 0: return 'şimdi'
    return 'nötr'
VM.zaman_of = zaman_of
# kok_adlar.json biçimi sonradan {kök: {'ad': …}} oldu; makine düz dize bekliyor
VM.ADLAR = {k: (v.get('ad', k) if isinstance(v, dict) else v) for k, v in VM.ADLAR.items()}
# 2. KATALOG
import varlik_katalog as VK
DUZ = {'kader/ölçü': ('kok', 'قدر'), 'emanet': ('kok', 'أمن'), 'yer/arz': ('kok', 'أرض'), 'emr': ('kok', 'أمر'),
       "Ye'cûc-Me'cûc": ('kelime', 'يأجوج|مأجوج')}
yeni = []
for ad, (mod, val), tur, zit in VK.KATALOG:
    if ad in DUZ: mod, val = DUZ[ad]
    yeni.append((ad, (mod, val), tur, zit))
VK.KATALOG = yeni; VK.oku = VM.oku
_dump = json.dump
def dump_yonlendir(obj, f, **kw):
    if getattr(f, 'name', '') == 'varlik_katalog.json':
        f.close(); f = open(os.path.join(KOK, 'tablolar/varlik_katalog2.json'), 'w', encoding='utf-8')
    return _dump(obj, f, **kw)
VK.json.dump = dump_yonlendir
kat = VK.calistir()
VK.json.dump = _dump
# Sınıflayıcı örneklemi
etiket = {k: zaman_of(k) for k in VM.order}
dolu = [k for k in VM.order if etiket[k] != 'nötr']
orn = sorted(random.Random(20261206).sample(dolu, 50))
om = json.load(open(os.path.join(KOK, 'notlar/okuma_metni.json'), encoding='utf-8'))
with open(os.path.join(KOK, 'ciktilar/o5_zaman_orneklem.txt'), 'w', encoding='utf-8') as f:
    for s, a in orn:
        f.write('%d:%d  %s  | %s\n' % (s, a, etiket[(s, a)], om[str(s)]['%d:%d' % (s, a)]['meal']))
from collections import Counter
print('etiket dağılımı:', Counter(etiket.values()))
