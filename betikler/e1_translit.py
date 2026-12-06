# -*- coding: utf-8 -*-
"""e1_translit.py — E1/2: transliterasyon tutarlılık testi + sözlük tabanlı eşitleme (KARARLAR md. 55b, kullanıcı "A").
1. Hizalama: ◇ satırı (mercek) kelime sayısı Arapça ayetle (ar_saf, harf taşıyan kelimeler) eşit olan ayetlerde 1:1 kelime çifti.
2. Test: harf başına (ث ذ ظ ص ض ط ح خ ع) Arapça kelimede harf varken transliterasyondaki karşılığın dağılımı.
3. Eşitleme sözlüğü: aynı Arapça biçimin (harekesiz) çoğunluk yazımı M; sapan yazım D yalnız harf karşılığı farkıysa
   (kanonik eşitlik: x→h, dh→z, th→s, kh→h, noktalı harfler düz) ve D başka bir Arapça biçimin yazımı olarak görülmüyorsa D → M.
   Uygulama: okuma_metni.json'daki bütün dizgelerde D kelime sınırıyla (önünde / ardında harf yok) M olur. --uygula olmadan yalnız rapor.
Çıktılar: ciktilar/e1_translit_test.json, ciktilar/e1_translit_sozluk.json, (uygulamada) ciktilar/e1_translit_gunluk.json"""
import os, re, json, sys, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
om = json.load(open(os.path.join(KOK, 'notlar/okuma_metni.json'), encoding='utf-8'))
v = json.load(open(os.path.join(KOK, 'veri/kuran_veri.json'), encoding='utf-8'))
AR = {(s['no'], a['no']): a.get('ar_saf') or '' for s in v['sureler'] for a in s['ayetler']}
HSZ = lambda s: re.sub(r'[ً-ٰٟۖ-ۭـ]', '', s).replace('ٱ', 'ا')
arw = lambda s: [w for w in s.split() if re.search(r'[ء-ي]', w)]
TEMIZ = lambda t: t.strip('.,;:!?()[]"“”').strip("'")
pairs = []
for s in om:
    if not s.isdigit(): continue
    for k, r in om[s].items():
        if not re.match(r'\d+:\d+$', k) or not isinstance(r, dict): continue
        m = re.search(r"◇ '(.*?)' — ", str(r.get('mercek', '')))
        if not m: continue
        t = [TEMIZ(x) for x in m.group(1).split()]; a = arw(AR.get(tuple(map(int, k.split(':'))), ''))
        if len(t) == len(a): pairs += [(HSZ(x), y, k) for x, y in zip(a, t) if y]
# 2. test
HARF = {'ث': ['th', 's'], 'ذ': ['dh', 'z', 'd'], 'ظ': ['ẓ', 'z', 'd'], 'ص': ['ṣ', 's'], 'ض': ['ḍ', 'd', 'z'], 'ط': ['ṭ', 't'],
        'ح': ['ḥ', 'h'], 'خ': ['x', 'kh', 'h'], 'ع': ["'", '‘', 'ʿ']}
test = {}
for h, adaylar in HARF.items():
    c = collections.Counter()
    for ar, tr, _ in pairs:
        if h not in ar or ar.count(h) != 1: continue
        bul = next((x for x in adaylar if x in tr.lower()), 'yok')
        c[bul] += 1
    test[h] = dict(c)
# 3. sözlük
KAN = lambda t: re.sub(r'kh|x', 'h', t.lower().replace('dh', 'z').replace('th', 's')).translate(str.maketrans('ḥṣḍẓṭ', 'hsdzt'))
by = collections.defaultdict(collections.Counter); tr_ar = collections.defaultdict(set)
for ar, tr, _ in pairs: by[ar][tr] += 1; tr_ar[tr].add(ar)
# Sözlük AYET BAZLI (genel değiştirme güvensiz: 'hâviya' 101:9'da هاوية, 2:259'da خاوية): (ayet, D) → M
KURAL = [('خ', 'h', 'x', 'حه'), ('ث', 'th', 's', 'ت'), ('ذ', 'dh', 'z', 'د')]   # ض kuralı hizalama gürültüsü yüzünden çıkarıldı
import difflib
ROM = {'ب':'b','ت':'t','ث':'s','ج':'c','ح':'h','خ':'h','د':'d','ذ':'z','ر':'r','ز':'z','س':'s','ش':'s','ص':'s','ض':'d','ط':'t','ظ':'z','غ':'ğ','ف':'f','ق':'q','ك':'k','ل':'l','م':'m','ن':'n','ه':'h','و':'v','ي':'y','ى':'','ة':'t'}
def iskelet_ar(a): return ''.join(ROM.get(c, '') for c in a).replace('x', 'h')
def iskelet_tr(t2): return re.sub(r"[aeiouâîûAEIOUÂÎÛ'’\-\s]", '', KAN(t2)).replace('ş', 's').replace('w', 'v')
def hizali(a, t2): return difflib.SequenceMatcher(None, iskelet_ar(a), iskelet_tr(t2)).ratio() >= 0.6
soz = {}
for ar, tr, k in pairs:
    if not hizali(ar, tr): continue
    for h, eski, yeni, yasak in KURAL:
        if ar.count(h) != 1 or any(y in ar for y in yasak) or tr.lower().count(eski) != 1: continue
        if h == 'خ' and ('x' in tr or re.search(r'[kscgdt]h', tr)): continue
        soz.setdefault(k, {})[tr] = tr.replace(eski, yeni)
# yayılım: aynı (Arapça biçim, sapan yazım) çifti, Arapçası aynı biçimi taşıyan başka ayetlerin kaydına da uygulanır
GENEL = {}
for ar, tr, k in pairs:
    for h, eski, yeni, yasak in KURAL:
        if k in soz and tr in soz[k] and ar.count(h) == 1: GENEL[(ar, tr)] = soz[k][tr]
for s in om:
    if not s.isdigit(): continue
    for k, r in om[s].items():
        if not re.match(r'\d+:\d+$', k) or not isinstance(r, dict): continue
        biçim = {HSZ(x) for x in arw(AR.get(tuple(map(int, k.split(':'))), ''))}
        metin = json.dumps(r, ensure_ascii=False)
        for (ar, D), M in GENEL.items():
            if ar in biçim and re.search(r"(?<![A-Za-zâîûçğışöüÂÎÛ])" + re.escape(D) + r"(?![A-Za-zâîûçğışöüÂÎÛ])", metin):
                soz.setdefault(k, {})[D] = M
json.dump({'karar': 'KARARLAR md. 55b', 'hizalanan_cift': len(pairs), 'harf': test},
          open(os.path.join(KOK, 'ciktilar/e1_translit_test.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(soz, open(os.path.join(KOK, 'ciktilar/e1_translit_sozluk.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('çift', len(pairs)); print(json.dumps(test, ensure_ascii=False)); print('sözlük', sum(map(len, soz.values())), 'ayet', len(soz))
if '--uygula' in sys.argv:
    p = os.path.join(KOK, 'notlar/okuma_metni.json'); OM = json.load(open(p, encoding='utf-8')); gun = collections.Counter()
    def degis(x, D, M):
        if isinstance(x, str):
            y, n = re.subn(r"(?<![A-Za-zâîûçğışöüÂÎÛ])" + re.escape(D) + r"(?![A-Za-zâîûçğışöüÂÎÛ])", M, x); return y, n
        if isinstance(x, dict):
            n = 0
            for kk in x: x[kk], m = degis(x[kk], D, M); n += m
            return x, n
        if isinstance(x, list):
            n = 0
            for i2 in range(len(x)): x[i2], m = degis(x[i2], D, M); n += m
            return x, n
        return x, 0
    for k, d in soz.items():
        rec = OM[k.split(':')[0]][k]
        for D, M in d.items():
            rec, n = degis(rec, D, M); gun[k + ' ' + D + ' → ' + M] = n
        OM[k.split(':')[0]][k] = rec
    json.dump(OM, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'karar': 'KARARLAR md. 55b', 'toplam': sum(gun.values()), 'degisim': dict(gun)},
              open(os.path.join(KOK, 'ciktilar/e1_translit_gunluk.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('uygulandı', sum(gun.values()))
