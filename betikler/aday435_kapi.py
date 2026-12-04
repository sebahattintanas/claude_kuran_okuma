# -*- coding: utf-8 -*-
"""aday435_kapi.py — ONKAYIT_esma_katmanlari.md §4.4 KAPI testi (aday 435 borcu), tanım §8.11 (2026-12-04).
35 kavram (bulgu_allah_gradyan.json'daki adlar, aynen) · ölçü: mushaf akışında en yakın Allah lafzına mutlak kelime
mesafesi, medyan · null: konum-eşli (kavramın D-dilimlik konum profilini taklit eden rastgele köklü kelime örneği) ·
10.000 permütasyon · tohum 20261204 · iki yönlü p · Bonferroni 0,05/35. Kapı kararını YALNIZ D=20 verir; D=10 ve D=40
duyarlılık. Bant: gözlenen medyan ≤5 merkez · 6-20 orta · >20 çeper (yalnız anlamlı kavramlar).
kullanım (cwd = calisma): python3 aday435_kapi.py GRADYAN.json  → aday435_kapi.json
Kavram adları ve kökler dosyadan okunur; betikte lemma / kök sabiti yoktur."""
import sys, json, re
import numpy as np
import dikey_oku as d
PERM, TOHUM, ALFA = 10000, 20261204, 0.05
ARAP = re.compile('[؀-ۿ]')
adlar = [x['kavram'] for x in json.load(open(sys.argv[1], encoding='utf-8'))['gradyan_cetveli']]
assert len(adlar) == 35 and len(set(adlar)) == 35
d._konum_hazirla(); ak, _ = d._akis(); N = len(ak)
MES = d._MESAFE                                        # köklü kelime indeksi -> en yakın lafza mesafe
tum = np.array(sorted(MES)); mes = np.array([MES[t] for t in tum])
def medyan(v):                                         # dikey_oku ile aynı tanım: sıralı dizinin len//2'nci elemanı
    v = np.sort(v, axis=-1); return v[..., v.shape[-1] // 2]
def hedef(ad):
    ar = bool(ARAP.search(ad))
    return [t for t in d._hedef_indeksler(kok=ad if ar else None, kavram_ad=None if ar else ad) if t in MES], ('kok' if ar else 'kavram')
def test(idx, D, rng):
    dil = np.minimum(D - 1, tum * D // N)              # her köklü kelimenin dilimi
    hd = np.minimum(D - 1, np.array(idx) * D // N)
    goz = int(medyan(np.array([MES[t] for t in idx])))
    parca = []
    for k in range(D):
        n = int((hd == k).sum())
        if not n: continue
        havuz = mes[dil == k]; assert n <= len(havuz)
        # PERM adet, yerine koymasız n'lik örnek: her satır için rastgele anahtarların en küçük n'i
        if n * 4 >= len(havuz):
            sec = np.argsort(rng.random((PERM, len(havuz))), axis=1)[:, :n]
        else:
            sec = np.stack([rng.choice(len(havuz), n, replace=False) for _ in range(PERM)])
        parca.append(havuz[sec])
    nul = medyan(np.concatenate(parca, axis=1))        # PERM adet null medyanı
    alt = (int((nul <= goz).sum()) + 1) / (PERM + 1); ust = (int((nul >= goz).sum()) + 1) / (PERM + 1)
    p2 = min(1.0, 2 * min(alt, ust)); nm = float(np.median(nul))
    return dict(gozlenen_medyan=goz, null_medyan=nm, null_aralik95=[float(np.percentile(nul, 2.5)), float(np.percentile(nul, 97.5))],
                yon='yakin' if goz < nm else ('uzak' if goz > nm else 'esit'), p_alt=alt, p_ust=ust, p_iki_yonlu=p2)
esik = ALFA / len(adlar); sonuc = []
for i, ad in enumerate(adlar):
    idx, tur = hedef(ad); assert idx, 'çözülemeyen ad: %r' % ad
    r = dict(ad=ad, tur=tur, gecis=len(idx))
    for D in (20, 10, 40):
        r['D%d' % D] = test(idx, D, np.random.default_rng([TOHUM, i, D]))
    a = r['D20']; r['anlamli'] = a['p_iki_yonlu'] <= esik
    r['bant'] = (None if not r['anlamli'] else 'merkez' if a['gozlenen_medyan'] <= 5 else 'orta' if a['gozlenen_medyan'] <= 20 else 'ceper')
    r['duyarlilik_tutarli'] = all((r['D%d' % D]['p_iki_yonlu'] <= esik) == r['anlamli'] for D in (10, 40))
    sonuc.append(r)
    print('%-12s n=%4d medyan %3d null %5.1f %-5s p2=%.4f %s %s | D10 p2=%.4f D40 p2=%.4f' % (
        ad, r['gecis'], a['gozlenen_medyan'], a['null_medyan'], a['yon'], a['p_iki_yonlu'], 'ANLAMLI' if r['anlamli'] else '-', r['bant'] or '',
        r['D10']['p_iki_yonlu'], r['D40']['p_iki_yonlu']))
gec = [r for r in sonuc if r['anlamli']]
print('\nBonferroni eşiği %.5f · anlamlı %d / 35 · bantlar: %s' % (esik, len(gec), {b: [r['ad'] for r in gec if r['bant'] == b] for b in ('merkez', 'orta', 'ceper')}))
print('KAPI: %s' % ('AÇIK — H3 test edilebilir' if gec else 'KAPALI — H3 "test edilemedi"'))
json.dump(dict(tanim='ONKAYIT_esma_katmanlari.md §4.4 + §8.11', perm=PERM, tohum=TOHUM, esik=esik, akis_kelime=N, koklu_kelime=len(tum),
               kapi_acik=bool(gec), sonuc=sonuc), open('aday435_kapi.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
