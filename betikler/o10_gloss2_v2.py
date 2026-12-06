# -*- coding: utf-8 -*-
"""o10_gloss2_v2.py — md. 55o: kok_lemma_turkce karsilik2 varsa onu kullanır; çıktı gloss2_v2.json (indent=1); gloss2.json değişmez.
o10_gloss2.py — O10: token tabanlı gloss alanı (KARARLAR md. 52c, 54p). Eski gloss_gecis / okuma metni DEĞİŞMEZ.
gloss2: her ayet için kökü olan her morph kelimesi → [kelime_no, kök, lemma, karşılık] (karşılık: tablolar/kok_lemma_turkce.json).
Harekesiz iskelet eşleşmesi YOK: gloss yalnız morph'ta o kökü taşıyan token konumuna yazılır.
Sınama (onarım kuralı): Hâmân (28:6, 28:8) 'muheymin' almaz; 'lahum' kelimeleri 'ilham' almaz; fâsıla 'el-muntasırîn' (28:81) 'râne'
almaz; 71:23 put adları kök glossu ('sevgi', 'saat') yerine lemma karşılığı alır; eski geçişin doğru yakaladığı her kök (okuma metni
'kökler' listesi) gloss2'de de var.
Ayrıca okuma metninde iskelet çakışmasından kalan gloss anmaları sayılır (اولهم / لهم vb.) → ciktilar/o10_gloss_tarama.json"""
import os, re, json, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KL = json.load(open(os.path.join(KOK, 'tablolar/kok_lemma_turkce.json'), encoding='utf-8'))
G2 = collections.defaultdict(list); R = collections.defaultdict(set)
for l in open(os.path.join(KOK, 'veri/morph.txt'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t'); r = re.search(r'ROOT:([^|]+)', p[3]); m = re.search(r'LEM:([^|]+)', p[3])
    if not (r and m): continue
    s, a, w, g = map(int, p[0].split(':')); key = '%d:%d' % (s, a)
    e = KL['%s|%s' % (r.group(1), m.group(1))]
    if not G2[key] or G2[key][-1][0] != w: G2[key].append([w, r.group(1), m.group(1), e.get('karsilik2', e['karsilik'])])
    R[key].add(r.group(1))
# md. 63: kelime düzeyinde karşılık düzeltmesi (tablolar/gloss2_token_karsilik2.json; s:a:k → karşılık)
TK = json.load(open(os.path.join(KOK, 'tablolar/gloss2_token_karsilik2.json'), encoding='utf-8'))
for tk, kars in TK.items():
    if tk == '_meta': continue
    s_, a_, w_ = tk.split(':'); hit = [x for x in G2['%s:%s' % (s_, a_)] if x[0] == int(w_)]
    assert len(hit) == 1, tk
    hit[0][3] = kars
# sınama
for k in ('28:6', '28:8'): assert not any(x[1] == 'همن' for x in G2[k]), k
assert not any(x[1] == 'لهم' for k, xs in G2.items() for x in xs if k != '91:8'), 'lahum'
assert not any(x[1] == 'رين' for x in G2['28:81'])
put = [x for x in G2['71:23'] if x[1] in ('ودد', 'سوع')]
assert put and all('sevgi' not in x[3] and 'saat' not in x[3] for x in put), put
om = json.load(open(os.path.join(KOK, 'notlar/okuma_metni.json'), encoding='utf-8'))
pat = re.compile(r'([\u0621-\u064A]{2,4}) \*\((.*?)\)\*')
eksik = []; cakisma = collections.Counter(); cak_ornek = {}
for s in om:
    if not s.isdigit(): continue
    for k, v in om[s].items():
        m = re.match(r'(\d+):(\d+)(?:-(\d+))?$', k)
        if not m or not isinstance(v, dict): continue
        keys = ['%s:%d' % (m[1], a) for a in range(int(m[2]), int(m[3] or m[2]) + 1)]
        ay = set().union(*(R[x] for x in keys))
        f = str(v.get('olcum', '')); i = f.find('kökler'); j = f.find('bağ:', i)
        for mm in pat.finditer(f[i:j] if i >= 0 else ''):
            if mm[1] in ay and not any(x[1] == mm[1] for kk in keys for x in G2[kk]): eksik.append((k, mm[1]))
        for alan in ('olcum', 'mercek'):
            for mm in pat.finditer(str(v.get(alan, ''))):
                if mm[1] not in ay and ('iskelet' in mm[2] or mm[1] in ('لهم', 'همن', 'رين')):
                    cakisma[mm[1]] += 1; cak_ornek.setdefault(mm[1], []).append(k)
assert not eksik, eksik[:5]
json.dump({'_meta': {'karar': 'KARARLAR md. 54p; v2 md. 55o (karsilik2); md. 61 (آمِن → güvende olan); md. 62 (أَعْلام → dağlar); md. 63 (token: Yûsuf 5 rabb → efendi)', 'tarih': '2026-12-06', 'ayet': len(G2), 'token': sum(map(len, G2.values())),
           'sinama': 'Hâmân, lahum, 28:81 fâsıla, 71:23 put adları — geçti; okuma metni kök listelerinin tümü gloss2\'de var'}, **G2},
          open(os.path.join(KOK, 'tablolar/gloss2_v2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'not': "okuma metninde (değişmez) kalan iskelet çakışması anmaları: kök bu ayette yok ve anma 'iskelet' notlu ya da bilinen çakışma kökü",
           'sayim': dict(cakisma), 'ayetler': {k: sorted(set(v)) for k, v in cak_ornek.items()}},
          open(os.path.join(KOK, 'ciktilar/o10_gloss_tarama_v2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(G2), 'ayet', sum(map(len, G2.values())), 'token; çakışma anmaları', dict(cakisma))
