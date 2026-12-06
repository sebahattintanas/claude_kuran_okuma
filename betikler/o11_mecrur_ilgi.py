# -*- coding: utf-8 -*-
"""o11_mecrur_ilgi.py — O11: 'mecrur ilgi aktörü' alanı (KARARLAR md. 52e, 54q). A1 ve okuma metni DEĞİŞMEZ.
Kural (yalnız morfoloji; ARIZA notları serbest metin olduğundan yalnız sınama için kullanıldı):
  ilgi zamiri (LEM الَّذِي, REL) + sonraki kelimede fiil, ve
   (a) 'harfcer': aynı kelimede jar öneki (P|PREF: bi / li / ke) ya da önceki kelime jar harfi (P|LEM:…: min, 'alâ, ilâ, fî …)
   (b) 'izafet' (yaklaşık): önceki kelime isim, belirlilik takısız, tenvinsiz, zamir eksiz, özel ad değil (ör. 'veliyyu'llezîne')
  Alt tür: sayı (tekil / ikil / çoğul).
Mecrur olmayan ilgi zamirleri adsiz3_mevsul alanında (md. 54f). Sınama: 3:15 'li'llezîne'ttekav' (harfcer), 2:257 'veliyyu'llezîne' (izafet).
Çıktı: tablolar/mecrur_ilgi_aktoru.json; aktör sayımları iki sürümle: yalnız A1 / A1 + bu alan."""
import os, re, json, collections
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = collections.defaultdict(dict)
for l in open(os.path.join(KOK, 'veri/morph.txt'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t'); s, a, w, g = map(int, p[0].split(':'))
    W[(s, a)].setdefault(w, []).append((p[2], p[3]))
N = lambda s: re.sub(r'[ً-ْٰ]', '', s)
harfcer = lambda f: f.split('|')[0] == 'P'
OUT = {}; say = collections.Counter()
for (s, a), ws in W.items():
    for w in sorted(ws):
        segs = ws[w]
        rel = [f for t, f in segs if 'REL' in f.split('|') and N(re.search(r'LEM:([^|]+)', f).group(1)) == 'الذي']
        if not rel or not any(t == 'V' for t, _ in ws.get(w + 1, [])): continue
        once = ws.get(w - 1, [])
        tur = None
        if any(harfcer(f) for _, f in segs) or (once and harfcer(once[-1][1])): tur = 'harfcer'
        elif once and once[-1][0] == 'N' and not any('DET' in f or 'INDEF' in f or 'PN' in f.split('|') or ('PRON' in f and 'SUFF' in f) for _, f in once) \
                and any('ROOT:' in f for _, f in once):
            tur = 'izafet'
        if not tur: continue
        sayi = 'çoğul' if re.search(r'\|(MP|FP)\b', rel[0]) else 'ikil' if re.search(r'\|(MD|FD)\b', rel[0]) else 'tekil'
        OUT.setdefault('%d:%d' % (s, a), []).append([w, tur, sayi]); say[(tur, sayi)] += 1
assert any(x[1] == 'harfcer' for x in OUT.get('3:15', [])), OUT.get('3:15')
assert any(x[1] == 'izafet' for x in OUT.get('2:257', [])), OUT.get('2:257')
meta = {'karar': 'KARARLAR md. 54q', 'tarih': '2026-12-06', 'ayet': len(OUT), 'token': sum(say.values()),
        'dagilim': {'%s/%s' % k: n for k, n in sorted(say.items())}, 'sinama': '3:15 harfcer, 2:257 izafet — geçti',
        'not': "izafet türü yaklaşık (önceki kelimenin biçiminden); aktör sayımlarında iki sürüm: yalnız A1 / A1 + bu alan"}
json.dump({'_meta': meta, **OUT}, open(os.path.join(KOK, 'tablolar/mecrur_ilgi_aktoru.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(meta, ensure_ascii=False, indent=1))
