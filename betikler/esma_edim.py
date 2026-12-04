# -*- coding: utf-8 -*-
"""esma_edim.py — EK ÖN-KAYIT (notlar/ONKAYIT_esma_edim.md) sınıflayıcısı: 'ilahi' kararlı her esmâ tokenı için
üç işaret — Ş (şart cevabı), İ (iliştirme), A (algı / söz nesnesi). Yalnız morph.txt ve esma_kayit.json okur;
hiçbir kaydı değiştirmez. Değerler: 1 (var), 0 (yok), '?' (fail / gönderge mekanik ayrılamadı).

kullanım (calisma/'dan):  python3 esma_edim.py S:A [S:A ...]        → verilen ayetlerin tokenları (deneme)
                          python3 esma_edim.py --kume kesif|dogrulama → küme sayımı (dondurmadan sonra)
Kök anmaları korpus kök biçimindedir; lemma sabiti yazılmaz."""
import json, sys, re, collections
KOK_LAFIZ, KOK_RAB = 'أله', 'ربب'
KOK_ALGI = ('وجد', 'علم', 'رأي', 'ظنن', 'حسب')
KOK_SOZ = 'قول'
KOK_YONETEN = ('كون', 'كفي')
W = collections.defaultdict(lambda: collections.defaultdict(list))
for l in open('morph.txt', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) < 4 or p[0].count(':') != 3: continue
    s, a, w, _ = map(int, p[0].split(':'))
    W[(s, a)][w].append((p[1], p[2], p[3]))
def kok(f):
    m = re.search(r'ROOT:([^|]+)', f); return m.group(1) if m else None
def sahis(f):
    m = re.search(r'(?:^|\|)([123])(?:([MF])?([SDP]))(?:\||$)', f); return m.groups() if m else None
def ilahi_ad(segs): return any(pos == 'N' and kok(f) in (KOK_LAFIZ, KOK_RAB) and ('PN' in f.split('|') or kok(f) == KOK_RAB) for _, pos, f in segs)
def lafiz(segs): return any(kok(f) == KOK_LAFIZ and 'PN' in f.split('|') for _, _, f in segs)
def fiil(segs): return next((f for _, pos, f in segs if pos == 'V'), None)
def fail(ay, w, cond_ad=False):
    """fiil kelimesi w'nin faili: 'varlik' (Allah dışı), 'ilahi', '?'"""
    f = fiil(ay[w]); sh = sahis(f)
    nxt = ay.get(w + 1, [])
    if any(pos == 'N' and 'NOM' in ff.split('|') and 'PRON' not in ff for _, pos, ff in nxt):
        return 'ilahi' if ilahi_ad(nxt) else 'varlik'
    if not sh: return '?'
    kisi, cins, sayi = sh
    if kisi == '2': return 'varlik'
    if kisi == '3' and sayi in ('P', 'D'): return 'varlik'
    if kisi == '3' and sayi == 'S' and cond_ad: return 'varlik'
    return '?'
def cond_ad_once(ay, v):
    """v kelimesinden önce (ya da v'de) ad türünde COND ('men' türü) var mı — 3. tekil fiilin faili o addır"""
    return any(pos == 'N' and 'COND' in f.split('|') for w in sorted(ay) if w <= v for _, pos, f in ay[w])
def zamir_insan(f):
    """PRON bölütü: 1 insan göndergeli sayılır, '?' 3. tekil, 0 değil"""
    if 'PRON' not in f.split('|'): return 0
    sh = sahis(f)
    if not sh: return 0
    kisi, cins, sayi = sh
    if kisi in '12': return 1
    return 1 if sayi in ('P', 'D') else '?'
def birlestir(xs):
    return 1 if 1 in xs else ('?' if '?' in xs else 0)
def rem_var(ay, w1, w2):
    """w1 < w <= w2 aralığında morph REM önekli (yeni cümle başı) kelime var mı"""
    return any(any('REM' in ff.split('|') for _, _, ff in ay.get(w, [])) for w in range(w1 + 1, w2 + 1))
def isaretler(s, a, t):
    """döner: {'S','I','A','G'} ana tanımlar + {'S_genis','A_dar'} duyarlılık kolları"""
    ay = W[(s, a)]
    # ── Ş: şart cevabı (ana: şart fiili ile token arasında REM yok; geniş: REM'e bakılmaz) ──
    S_ = 0; S_genis = 0
    for c in sorted(ay):
        if c >= t: break
        cs = [(pos, f) for _, pos, f in ay[c] if 'COND' in f.split('|')]
        if not cs: continue
        vw = next((w for w in sorted(ay) if c <= w < t and fiil(ay[w])), None)
        if vw is None: continue
        fl = fail(ay, vw, cond_ad=(cs[0][0] == 'N'))
        d = 1 if fl == 'varlik' else ('?' if fl == '?' else 0)
        S_genis = birlestir([S_genis, d])
        if not rem_var(ay, vw, t): S_ = birlestir([S_, d])
    # ── İ: iliştirme ──
    g = None
    for w in range(t - 1, max(0, t - 5), -1):
        segs = ay.get(w, [])
        if lafiz(segs) or any(kok(f) in KOK_YONETEN and pos == 'V' for _, pos, f in segs) or any(pos == 'P' and 'ACC' in f.split('|') for _, pos, f in segs) \
           or any('PRON' in f.split('|') and 'SUFF' not in f and sahis(f) and sahis(f)[0] == '3' and sahis(f)[2] == 'S' for _, pos, f in segs):
            g = w; break
    pencere = list(range(g + 1, t + 1)) if g is not None else [t]
    I_ = birlestir([zamir_insan(f) for w in pencere for _, _, f in ay.get(w, [])])
    # ── A: algı / söz nesnesi (ana: söz ayet sonuna kadar; dar: REM'de kesilir) ──
    A_algi = 0; A_soz = 0; A_soz_dar = 0
    for v in sorted(ay):
        if v >= t: break
        f = fiil(ay[v])
        if not f or 'VF:1' not in f: continue
        if kok(f) in KOK_ALGI:
            if any(fiil(ay[w]) for w in range(v + 1, t)): continue
            fl = fail(ay, v, cond_ad=cond_ad_once(ay, v))
            A_algi = birlestir([A_algi, 1 if fl == 'varlik' else ('?' if fl == '?' else 0)])
        if kok(f) == KOK_SOZ:
            fl = fail(ay, v, cond_ad=cond_ad_once(ay, v))
            d = 1 if fl == 'varlik' else ('?' if fl == '?' else 0)
            A_soz = birlestir([A_soz, d])
            if not rem_var(ay, v, t): A_soz_dar = birlestir([A_soz_dar, d])
    # ── G: emir + gerekçe — tokenı yöneten 'inne' ailesi edatı (en çok 4 kelime geride) ve o edattan önceki en yakın fiil IMPV;
    #    emir fiili ile token arasında REM yok ──
    G_ = 0
    iw = next((w for w in range(t - 1, max(0, t - 5), -1) if any(pos == 'P' and 'ACC' in f.split('|') for _, pos, f in ay.get(w, []))), None)
    if iw is not None:
        ew = next((w for w in range(iw - 1, 0, -1) if fiil(ay.get(w, []))), None)
        if ew is not None and fiil(ay[ew]).split('|')[0] == 'IMPV' and not rem_var(ay, ew, t): G_ = 1
    return {'S': S_, 'I': I_, 'A': birlestir([A_algi, A_soz]), 'G': G_, 'S_genis': S_genis, 'A_dar': birlestir([A_algi, A_soz_dar])}
if __name__ == '__main__':
    E = json.load(open('esma_kayit.json', encoding='utf-8'))
    AD = (('Ş', 'S'), ('İ', 'I'), ('A', 'A'), ('G', 'G'))
    def sinif(r, keys=('S', 'I', 'A', 'G')):
        x = [r[k] for k in keys]
        return 'E+' if 1 in x else ('?' if '?' in x else 'E0')
    if sys.argv[1:] and sys.argv[1] != '--kume':
        for k in sys.argv[1:]:
            s, a = map(int, k.split(':'))
            for key, v in sorted(E[k]['esma_el'].items(), key=lambda x: int(x[0].split(':')[2])):
                if v != 'ilahi': continue
                t = int(key.split(':')[2]); r = isaretler(s, a, t)
                print('%-9s %-10s %s  (Ş geniş=%s, A dar=%s)  → %s' % (key, ''.join(x[0] for x in W[(s, a)][t]), ' '.join('%s=%s' % (n, r[kx]) for n, kx in AD), r['S_genis'], r['A_dar'], sinif(r)))
    else:
        kume = sys.argv[2]
        # dışlananlar: gözlemi doğuran ayetler + ölçüt yazılırken örnek kullanılan ayetler (ön-kayıt §6)
        DISLA = {'3:126', '3:150', '3:173', '4:64', '4:110', '4:1', '4:29', '4:96', '2:199', '4:100', '5:95'}
        KESIF = set(range(2, 9)) | set(range(33, 115)); DOGRU = {1} | set(range(9, 33))
        if kume == 'dogrulama' and '--dondurma-sonrasi' not in sys.argv:
            print('doğrulama kümesi dondurmadan sonra, bir kez koşulur (ön-kayıt §6)'); sys.exit()
        SU = KESIF if kume == 'kesif' else DOGRU
        TON = json.load(open('esma_ton.json', encoding='utf-8'))['tablo']
        rows = []
        for k, v in E.items():
            if k.startswith('_') or k in DISLA: continue
            s, a = map(int, k.split(':'))
            if s not in SU: continue
            son = max(W[(s, a)])
            lem = {w: l for w, l in v['esma']}
            for key, d in v['esma_el'].items():
                if d != 'ilahi': continue
                t_ = int(key.split(':')[2]); r = isaretler(s, a, t_)
                r.update({'k': key, 'lem': lem.get(t_), 'ton': TON.get(lem.get(t_), {}).get('ton', 'tabloda yok'), 'n': son, 'son_kelime': t_ == son})
                r['sinif'] = sinif(r); r['sinif_genis'] = sinif(r, ('S_genis', 'I', 'A', 'G')); r['sinif_dar'] = sinif(r, ('S', 'I', 'A_dar', 'G'))
                rows.append(r)
        json.dump({'etiket': 'KEŞİF — doğrulama değildir' if kume == 'kesif' else 'DOĞRULAMA', 'kume': kume, 'dislanan': sorted(DISLA), 'token': rows},
                  open('esma_edim_%s.json' % kume, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        C = collections.Counter
        print('token', len(rows), 'ana', dict(C(r['sinif'] for r in rows)), '| Ş geniş', dict(C(r['sinif_genis'] for r in rows)), '| A dar', dict(C(r['sinif_dar'] for r in rows)))
        print('işaret sayıları (=1):', {n: sum(1 for r in rows if r[kx] == 1) for n, kx in AD}, '| ?:', {n: sum(1 for r in rows if r[kx] == '?') for n, kx in AD})
        print('işaret birleşimleri:', dict(C(''.join(n for n, kx in AD if r[kx] == 1) or '-' for r in rows).most_common()))
        def bant(n): return '≤10' if n <= 10 else ('11-20' if n <= 20 else ('21-30' if n <= 30 else '>30'))
        print('ayet uzunluğu bandına göre (E+ / E0 / ?):')
        for b in ('≤10', '11-20', '21-30', '>30'):
            X = [r for r in rows if bant(r['n']) == b]; c = C(r['sinif'] for r in X)
            print('  %-6s n=%d  E+ %d (%.0f%%)  E0 %d  ? %d' % (b, len(X), c['E+'], 100 * c['E+'] / max(1, len(X)), c['E0'], c['?']))
            for cl in ('E+', 'E0'):
                Y = [r for r in X if r['sinif'] == cl]
                if Y: print('      %s ton: %s | ayet sonu %.0f%%' % (cl, ', '.join('%s %.0f%%' % (k_, 100 * v_ / len(Y)) for k_, v_ in C(r['ton'] for r in Y).most_common()), 100 * sum(r['son_kelime'] for r in Y) / len(Y)))
        import statistics as st
        for cl in ('E+', 'E0'):
            Y = [r for r in rows if r['sinif'] == cl]
            print(cl, len(Y), 'ayet uzunluğu medyan', st.median(r['n'] for r in Y), '| ton', dict(C(r['ton'] for r in Y)), '| ayet sonu %.1f%%' % (100 * sum(r['son_kelime'] for r in Y) / len(Y)))
        L = collections.defaultdict(C)
        for r in rows: L[r['lem']][r['sinif']] += 1
        print('lemma E+ payı (n ≥ 12):', ', '.join('%s %d → %.0f%%' % (TON.get(l, {}).get('ad', l), sum(c.values()), 100 * c['E+'] / sum(c.values())) for l, c in sorted(L.items(), key=lambda x: -sum(x[1].values())) if sum(c.values()) >= 12))
