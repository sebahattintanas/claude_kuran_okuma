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
def isaretler(s, a, t):
    ay = W[(s, a)]
    # ── Ş: şart cevabı ──
    S_ = 0
    for c in sorted(ay):
        if c >= t: break
        cs = [(pos, f) for _, pos, f in ay[c] if 'COND' in f.split('|')]
        if not cs: continue
        vw = next((w for w in sorted(ay) if w >= c and w < t and fiil(ay[w]) and not (w == c and False)), None)
        if vw is None: continue
        fl = fail(ay, vw, cond_ad=(cs[0][0] == 'N'))
        S_ = birlestir([S_, 1 if fl == 'varlik' else ('?' if fl == '?' else 0)])
    # ── İ: iliştirme ──
    g = None
    for w in range(t - 1, max(0, t - 5), -1):
        segs = ay.get(w, [])
        if lafiz(segs) or any(kok(f) in KOK_YONETEN and pos == 'V' for _, pos, f in segs) or any(pos == 'P' and 'ACC' in f.split('|') for _, pos, f in segs) \
           or any('PRON' in f.split('|') and 'SUFF' not in f and sahis(f) and sahis(f)[0] == '3' and sahis(f)[2] == 'S' for _, pos, f in segs):
            g = w; break
    pencere = list(range(g + 1, t + 1)) if g is not None else [t]
    I_ = birlestir([zamir_insan(f) for w in pencere for _, _, f in ay.get(w, [])])
    # ── A: algı / söz nesnesi ──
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
            # söz sınırı: ayet sonu (ana tanım); morph REM'de kesen dar tanım duyarlılık kolu (A dar)
            fl = fail(ay, v, cond_ad=cond_ad_once(ay, v))
            d = 1 if fl == 'varlik' else ('?' if fl == '?' else 0)
            A_soz = birlestir([A_soz, d])
            if not any(any('REM' in ff.split('|') for _, _, ff in ay[w]) for w in range(v + 1, t + 1)): A_soz_dar = birlestir([A_soz_dar, d])
    return S_, I_, birlestir([A_algi, A_soz]), birlestir([A_algi, A_soz_dar])
if __name__ == '__main__':
    E = json.load(open('esma_kayit.json', encoding='utf-8'))
    if sys.argv[1:] and sys.argv[1] != '--kume':
        for k in sys.argv[1:]:
            s, a = map(int, k.split(':'))
            for key, v in sorted(E[k]['esma_el'].items(), key=lambda x: int(x[0].split(':')[2])):
                if v != 'ilahi': continue
                t = int(key.split(':')[2]); S_, I_, A_, Ad = isaretler(s, a, t)
                print('%-9s %-10s Ş=%s İ=%s A=%s (A dar=%s)' % (key, ''.join(x[0] for x in W[(s, a)][t]), S_, I_, A_, Ad))
    else:
        print('küme sayımı dondurmadan sonra etkinleştirilir (ön-kayıt §6)')
