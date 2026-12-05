# -*- coding: utf-8 -*-
"""esma_alt_sinif.py — KARARLAR md. 5-8'deki üç alt sınıfın KAPALI token listesi (ön-kayıt §8.14-11 alt sınıf kolu; kural metni §8.14-18i).
Yalnız e_el = 'ilahi' tokenlar sınıflanır. Kural mekaniktir (morph.txt); lemma sabiti yok, kök anmaları korpus kök biçiminde.
Sınıflar: 'temyiz' (kefâ + bi-X + T) · 'vecede' (vecede + lafız / Rab + T) · 'inne_kane' (inne … kâne … T) · yoksa None.
've kâna'llâhu T' (lafız kâne'den SONRA, yalın) alt sınıf DEĞİLDİR (md. 5: ana sınıf). cwd = calisma. Çıktı: esma_alt_sinif.json"""
import sys, json, collections
sys.path.insert(0, '.')
import esma_suzgec as z, esma_el
KOK_VCD = 'وجد'
def fiil_kok(g): return [z.kok(f) for t, f in g if t == 'V']
def KOK_KEFA_VAR(g): return z.KOK_KEFA in fiil_kok(g)
def zincir_basi(ay, w):
    """T'den geriye, bitişik esmâ tokenlarını (sıfat / atıf zinciri: 'alîmen hakîmâ') atlayarak ilk esmâ-dışı kelimenin konumu"""
    v = w - 1
    while v in ay and z.tur(ay[v]) == 'ESMA': v -= 1
    return v
def gecirgen(ay, v):
    """kâne ile haberi arasına girebilen kelimeler: edat, cerli ad / zamir ('bihim', 'alâ külli şey'in'), 'bi-mâ + fiil' ilgi cümlesi"""
    k = z.tur(ay[v])
    if k in ('EDAT', 'AD_GEN'): return 1
    if k == 'FIIL' and v - 1 in ay and z.tur(ay[v - 1]) == 'REL' and z.cer(ay[v - 1]): return 2
    return 0
def sinif(s, a, w):
    ay = z.W[(s, a)]; v = zincir_basi(ay, w)
    if v not in ay: return None
    g = ay[v]; k = z.tur(g)
    # temyiz: [kefâ] [bi + lafız / Rab / zamir] … T   — T nasb ve nekre; kefâ ile T arasında en çok 5 kelime, başka fiil yok
    tf = z.esma_seg(ay[w])[1]
    if 'ACC' in tf and 'INDEF' in tf:
        for u in range(w - 1, max(0, w - 7), -1):
            if u not in ay: break
            if fiil_kok(ay[u]):
                if KOK_KEFA_VAR(ay[u]) and u + 1 < w:
                    gu = ay[u + 1]; ku = z.tur(gu)
                    if z.cer(gu) and (ku in ('LAFIZ', 'RAB') or any('PRON' in f for t, f in gu)): return 'temyiz'
                break
    # vecede: [vecede] [lafız / Rab, nasb] T
    if k in ('LAFIZ', 'RAB') and v - 1 in ay and KOK_VCD in fiil_kok(ay[v - 1]): return 'vecede'
    # inne + kâne: [inne + (lafız / Rab nasb | bitişik zamir)] [kâne] (geçirgen)* T
    u = v
    while u in ay:
        adim = gecirgen(ay, u)
        if not adim: break
        u -= adim
    if u in ay and z.tur(ay[u]) == 'KANE':
        o = u - 1
        if o in ay:
            ko = z.tur(ay[o])
            if ko in ('INNEHU', 'INNE_Z'): return 'inne_kane'
            if ko in ('LAFIZ', 'RAB') and o - 1 in ay and z.tur(ay[o - 1]) == 'INNE': return 'inne_kane'
    return None
if __name__ == '__main__':
    out = collections.OrderedDict(); say = collections.Counter()
    for k in sorted(esma_el.KARAR, key=lambda x: tuple(map(int, x.split(':')))):
        if esma_el.KARAR[k] != 'ilahi': continue
        x = sinif(*map(int, k.split(':')))
        if x: out[k] = x; say[x] += 1
    json.dump(dict(_meta=dict(tanim='KARARLAR md. 5-8 alt sınıfları; yalnız e_el ilahi tokenlar', sayim=say), token=out),
              open('esma_alt_sinif.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(dict(say), sum(say.values()))
