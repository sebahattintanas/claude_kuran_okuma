# -*- coding: utf-8 -*-
"""p1_girdi.py — tanrısal 1P işaret turu: parti girdi dosyaları ve uyum örneklemi (KARARLAR md. 45 a-i).
cwd = calisma. Çıktı: p1/parti_NN.json, p1/ornek_1..4.json, p1/ornek_listesi.json, p1/PROTOKOL.md (notlar/PROTOKOL_1P_isaret.md kopyası).
Test sonucu, ölçüm satırı, dikey tablo, çıpa ve esmâ alanı GİRMEZ (45h). Mercek alanında 'medyan mesafe' ile ölçüm / esmâ / mühür / dikey cümleleri atılır (45i soru 4)."""
import json, re, os, math, hashlib, collections, shutil
import numpy as np

K = '/home/claude/k/'
O = json.load(open(K + 'notlar/okuma_metni.json', encoding='utf-8'))
V = json.load(open(K + 'veri/kuran_veri.json', encoding='utf-8'))['sureler']
def ar(s, a):
    t = V[s - 1]['ayetler'][a - 1]['ar'].lstrip('\ufeff')
    if a == 1 and s not in (1, 9):                      # denetim 21/1: besmele = ilk dört kelime (hareke sırasından bağımsız)
        w = t.split(' ')
        assert re.sub('[\u064B-\u0670\u06D6-\u06ED]', '', w[0]) == 'بسم', (s, a, w[0])
        t = ' '.join(w[4:])
    return t
def kayit(s, a):
    x = O.get(str(s), {}).get('%d:%d' % (s, a)); return x if isinstance(x, dict) else {}
YASAK = re.compile(r'[^.;—\n]*medyan mesafe[^.;\n]*[.;]?')
# md. 45i soru 4 (a): ölçüm / esmâ / mühür / e_el / dikey / z= / okuyucu kararı taşıyan cümleler atılır; '(ölçüm …)' parantezleri silinir.
PAREN = re.compile(r'\([^()]*ölçüm[^()]*\)')
ATILAN = re.compile(r'ölçüm|[Ee]smâ|esma|[Mm]ühür|MÜHÜR|mühr|e_el|e_oto|[Dd]ikey|z=|okuyucu kararı|▸|§4\.3|ilahi|ilâhî', re.I)
SAYAC = collections.Counter()
def suz(m):
    bas = re.match(r'^(◈[A-Z]\s*—\s*)', m); bas = bas.group(1) if bas else ''      # denetim 22/2: ◈ işareti korunur
    m = PAREN.sub('', m[len(bas):])
    parca = re.split(r'(?<=[^\d][.;])\s+', m); kal = []      # denetim 22/2: sıra sayısı noktasında bölme
    for c in parca:
        if ATILAN.search(c): SAYAC['cumle_atilan'] += 1
        else: kal.append(c)
    return (bas + ' '.join(kal)) if (kal or not bas) else ''
def mercek(s, a):
    # ◇ ilk 700 karakter + ◈A satırı tam (boyut sınırı; ajan bağlamı taşabilsin). ◈K / ◈B / ◈D satırları girmez.
    m = YASAK.sub('', kayit(s, a).get('mercek') or '')
    m = '\n'.join(suz(x) for x in m.split('\n'))
    satir = m.split('\n'); a_ = [x for x in satir if x.startswith('◈A')]
    elm = '\n'.join(x for x in satir if not x.startswith('◈')).strip()
    elm = elm if (not a_ or len(elm) <= 700) else elm[:700] + ' […]'      # md. 45i soru 5b: ◈A'sız ayette ◇ tam
    return '\n'.join(t for t in [elm] + a_ if t).strip()

# birinci şahıs kelimeleri
KEL = collections.OrderedDict()
for l in open('morph.txt', encoding='utf-8'):
    loc, form, tag, f = l.rstrip('\n').split('\t'); s, a, w, _ = map(int, loc.split(':'))
    KEL.setdefault((s, a, w), []).append((form, tag, f))
# md. 45i soru 3 (a): morfoloji hatası — 'ءَاتَىٰ' (PERF 3MS) kaynakta IMPF 1S etiketli; bu bölütlerin 1S'i yok sayılır.
MORF_HATA = {(7, 190, 2, 1), (7, 190, 8, 1), (9, 75, 6, 1), (65, 7, 20, 1)}
BIR = collections.OrderedDict(); BIR_HAM = collections.OrderedDict()
for (s, a, w), seg in KEL.items():
    if any(x in ('1S', '1P') for _, t, f in seg for x in f.split('|')): BIR_HAM.setdefault((s, a), []).append(w)
    kis = [x for i, (_, t, f) in enumerate(seg, 1) for x in f.split('|') if x in ('1S', '1P') and (s, a, w, i) not in MORF_HATA]
    if kis:
        BIR.setdefault((s, a), []).append(dict(kelime=w, biçim=''.join(fo for fo, _, _ in seg),
            etiket=' + '.join('%s[%s]' % (t, '|'.join(x for x in f.split('|') if (x in ('1S', '1P', 'PRON', 'PERF', 'IMPF', 'IMPV', 'PASS', 'SUFF', 'PREF')
                                                                   or x.startswith('LEM:')) and not ((s, a, w, i) in MORF_HATA and x in ('1S', 'IMPF'))))
                              for i, (fo, t, f) in enumerate(seg, 1))))
AYET = list(BIR_HAM)                                    # örneklem dizini ham listeden (45g tohumu yeniden üretilebilir kalsın)
assert len(AYET) == 2277 and sum(len(v) for v in BIR_HAM.values()) == 4880
assert len(BIR) == 2275 and sum(len(v) for v in BIR.values()) == 4877 and (7, 190) not in BIR and (65, 7) not in BIR

# partiler: sûre sırasıyla ~95 ayet, sûre bölünmez
sure_say = collections.Counter(s for s, a in BIR)
parti, cur, n = [], [], 0
for s in sorted(sure_say):
    if cur and n + sure_say[s] > 95 * 1.25:                          # md. 45i soru 5a: büyük birleşme yok
        parti.append(cur); cur, n = [], 0
    cur.append(s); n += sure_say[s]
    if n >= 95: parti.append(cur); cur, n = [], 0
if cur:
    if parti and sum(sure_say[x] for x in cur) < 30: parti[-1] += cur     # çok küçük son parti öncekine katılır
    else: parti.append(cur)

def kayit_ayet(s, a):
    return dict(ayet='%d:%d' % (s, a), mercek=mercek(s, a) or None, birinci_sahis=BIR[(s, a)],
                baglam=['%d:%d' % (s, b) for b in range(max(1, a - 3), min(len(V[s - 1]['ayetler']), a + 3) + 1)])
def metin(ay):                                          # bağlam tekilleştirilir: ayet ±3 birleşimi, her ayet bir kez (Arapça + meal)
    ks = sorted({tuple(map(int, b.split(':'))) for x in ay for b in kayit_ayet(*x)['baglam']})
    return {'%d:%d' % k: dict(ar=ar(*k), meal=kayit(*k).get('meal')) for k in ks}
os.makedirs('p1', exist_ok=True)
ozet = []
for i, ss in enumerate(parti, 1):
    ay = [x for x in BIR if x[0] in ss]
    json.dump(dict(parti=i, sureler=ss, ayet_sayisi=len(ay), kelime_sayisi=sum(len(BIR[x]) for x in ay),
                   ayetler=[kayit_ayet(*x) for x in ay], metin=metin(ay)),
              open('p1/parti_%02d.json' % i, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ozet.append((i, ss[0], ss[-1], len(ay), sum(len(BIR[x]) for x in ay)))

# uyum örneklemi (45g)
rng = np.random.default_rng([20261206, 1])
k = math.ceil(0.15 * len(AYET))
sec = sorted(rng.choice(len(AYET), k, replace=False).tolist())
orn = [AYET[j] for j in sec]
ORN_HAM = len(orn); orn = [x for x in orn if x in BIR]          # 65:7 morfoloji hatası nedeniyle düşer
json.dump(['%d:%d' % x for x in orn], open('p1/ornek_listesi.json', 'w', encoding='utf-8'))
for j in range(4):                                       # örneklem 4 parçaya (sıra korunur)
    par = orn[j * len(orn) // 4:(j + 1) * len(orn) // 4]
    json.dump(dict(ornek=True, parca=j + 1, ayet_sayisi=len(par), kelime_sayisi=sum(len(BIR[x]) for x in par),
                   ayetler=[kayit_ayet(*x) for x in par], metin=metin(par)),
              open('p1/ornek_%d.json' % (j + 1), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
shutil.copy(K + 'notlar/PROTOKOL_1P_isaret.md', 'p1/PROTOKOL.md')
mercek_yok = sum(1 for x in BIR if not mercek(*x))
print('parti', len(parti)); [print('  %02d  sûre %d-%d  ayet %d  kelime %d' % o) for o in ozet]
print('örneklem ayet %d (ham %d) kelime %d · merceksiz ayet %d · girdi ayet %d kelime %d' % (len(orn), ORN_HAM, sum(len(BIR[x]) for x in orn), mercek_yok, len(BIR), sum(len(v) for v in BIR.values())))
print('süzgeç: atılan cümle (tekrarlı sayım) %d' % SAYAC['cumle_atilan'])
print('betik sha', hashlib.sha256(open(__file__, 'rb').read()).hexdigest()[:16])
