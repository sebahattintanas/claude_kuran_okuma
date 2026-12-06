# -*- coding: utf-8 -*-
"""o4_kalan_konum_esli.py — O4 kalanları: düz null ile alınmış Allah-mesafesi ölçümlerinin konum-eşli null ile
yeniden ölçümü (KARARLAR md. 54a, 2026-12-06, kullanıcı "A"). KEŞİF / BULAŞMALI — ön-kayıtlı test DEĞİL.

Araç: dikey_oku.anlamlilik_konum_esli (20 dilim, 2000 deneme, seed 0) — gradyan cetveli v2 ile aynı.
Kapsam (tarama 2026-12-06):
  1. bulgu_allah_ekseni_dikey — 8 kavram (hudûd, kizb, nas, namaz=صلو, tekzib, beşer, insan, tuğyan)
  2. aday 415 (سحر, فري), aday 417 (خور, سمر, جسد), aday 268 (لقح tek token + bütün hapaks kökleri birlikte)
  3. bulgu_muzzemmil_73 — 73:1-19 lafız yokluğu / 73:20 yoğunluğu: konum-eşli beklenen (sûrenin dilim yoğunluğu)
Kapsam dışı (gerekçe çıktıda): allah_gradyan (Ek A/B/C + cetvel v2), karsi_kutup (v2_konum_esli_denetim var),
hudud_ekseni ve kevser_koridoru (null'a dayalı etiket yok; ham mesafe geçerli).
Çalıştırma: python3 betikler/o4_kalan_konum_esli.py  (geçici dizinde morph.txt + kavram tablolarına bağ kurar)
Çıktı: ciktilar/o4_kalan_konum_esli.json"""
import os, sys, json, math, random, tempfile
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEC = tempfile.mkdtemp(prefix='o4_')
for ad, yol in [('morph.txt', 'veri/morph.txt'), ('kok_anlam_tablosu.json', 'tablolar/kok_anlam_tablosu.json'),
                ('kok_anlam_istisna.json', 'tablolar/kok_anlam_istisna.json')]:
    os.symlink(os.path.join(KOK, yol), os.path.join(GEC, ad))
os.chdir(GEC); sys.path.insert(0, os.path.join(KOK, 'betikler'))
import dikey_oku as D
from collections import Counter

DENEME, SEED = 2000, 0
ak, allah = D._akis()
D._konum_hazirla()
N = len(ak)

def konum_esli_idx(idx):
    """anlamlilik_konum_esli ile birebir aynı prosedür, verilen indeks kümesi için (hapaks kümesi)."""
    idx = [ti for ti in idx if ti in D._MESAFE]
    med = lambda ii: sorted(D._MESAFE[t] for t in ii)[len(ii) // 2]
    gm = med(idx); profil = Counter(min(D._N_DILIM - 1, ti * D._N_DILIM // N) for ti in idx)
    rnd = random.Random(SEED); dag = []
    for _ in range(DENEME):
        orn = []
        for d, n in profil.items():
            h = D._DILIM_HAVUZ[d]; orn.extend(rnd.sample(h, n) if n <= len(h) else h)
        dag.append(med(orn))
    dag.sort(); nm = dag[len(dag) // 2]; yon = 'yakin' if gm < nm else 'uzak'
    p = (sum(x <= gm for x in dag) if yon == 'yakin' else sum(x >= gm for x in dag)) / len(dag)
    return {'medyan': gm, 'p': round(p, 5), 'yon': yon, 'anlamli': p < 0.05, 'gecis': len(idx), 'null_medyan_medyani': nm}

R = {'tarih': '2026-12-06', 'karar': 'KARARLAR md. 54a', 'statu': 'keşif / bulaşmalı — ön-kayıtlı değil',
     'arac': 'dikey_oku.anlamlilik_konum_esli, %d dilim, %d deneme, seed %d' % (D._N_DILIM, DENEME, SEED),
     'akis_kelime': N, 'lafiz_token': len(allah)}

eski_dikey = json.load(open(os.path.join(KOK, 'bulgular/bulgu_allah_ekseni_dikey.json'), encoding='utf-8'))['gradyan_mesafe']
R['allah_ekseni_dikey'] = {}
for kv, eski in [('hudûd', 'hudûd'), ('kizb', 'kizb'), ('nas', 'nâs'), ('صلو', 'namaz'), ('tekzib', 'tekzîb'),
                 ('beşer', 'beşer'), ('insan', 'insân'), ('tuğyan', 'tuğyân')]:
    r = D.anlamlilik_konum_esli(kavram_ad=kv, deneme=DENEME, seed=SEED); r['eski_duz_medyan'] = eski_dikey.get(eski)
    R['allah_ekseni_dikey'][eski] = r

R['adaylar'] = {}
for no, kokler in [(415, ['سحر', 'فري']), (417, ['خور', 'سمر', 'جسد']), (268, ['لقح'])]:
    R['adaylar'][str(no)] = {k: D.anlamlilik_konum_esli(kok=k, deneme=DENEME, seed=SEED) for k in kokler}
kc = Counter(x['kok'] for x in ak if x['kok'])
hap = [x['i'] for x in ak if x['kok'] and kc[x['kok']] == 1]
R['adaylar']['268']['hapaks_tumu'] = dict(konum_esli_idx(hap), tanim='akışta tek tokenli kökler (%d kök)' % len(hap))

# Müzzemmil: sûre 73'ün kelimeleri; konum-eşli beklenen = kelimenin düştüğü dilimin lafız yoğunluğu
dil_yog = Counter(min(D._N_DILIM - 1, a * D._N_DILIM // N) for a in allah)
dil_boy = Counter(min(D._N_DILIM - 1, x['i'] * D._N_DILIM // N) for x in ak)
yog = {d: dil_yog[d] / dil_boy[d] for d in dil_boy}
s73 = [x for x in ak if x['wid'][0] == 73]
def parca(kos):
    xs = [x for x in s73 if kos(x)]
    lam = sum(yog[min(D._N_DILIM - 1, x['i'] * D._N_DILIM // N)] for x in xs)
    gozlenen = sum(1 for x in xs if x['is_allah'])
    p0 = math.exp(-lam)  # P(X=0) Poisson
    p_ust = 1 - sum(math.exp(-lam) * lam ** k / math.factorial(k) for k in range(gozlenen))  # P(X>=g)
    return {'kelime': len(xs), 'lafiz': gozlenen, 'beklenen_konum_esli': round(lam, 2),
            'p_sifir': round(p0, 5), 'p_en_az_gozlenen': round(p_ust, 5)}
if s73:
    ayet = lambda x: x['wid'][1]
    R['muzzemmil_73'] = {'ayet_1_19': parca(lambda x: ayet(x) <= 19), 'ayet_20': parca(lambda x: ayet(x) == 20),
                         'not': 'Poisson; beklenen = her kelimenin dilimindeki lafız oranı toplamı (düz null: korpus ortalaması)'}
else:
    R['muzzemmil_73'] = {'HATA': 'akışta sûre alanı bulunamadı'}

R['kapsam_disi'] = {
    'bulgu_allah_gradyan': '35 kavram — ONKAYIT_435_ek birincil + Ek A/B/C (konum-eşli, ön-kayıtlı) ve bulgu_gradyan_cetveli v2 ile yeniden ölçüldü.',
    'bulgu_karsi_kutup_mesafe': 'v2_konum_esli_denetim alanı (2026-08-06) zaten konum-eşli.',
    'bulgu_hudud_ekseni': 'Allah bitişikliği ham sayı (12/14 d=1, izafet); pencere zenginleşmesi ve makro kutuplar Allah-mesafesi null\'u kullanmıyor.',
    'bulgu_kevser_koridoru': 'Ham kalan-mesafe dökümü; null\'a dayalı etiket yok.',
    'dikey_satirlari_allah_med': 'Ham medyan, etiket verilmemiş — geçerli; onarım gerekmez.'}
yol = os.path.join(KOK, 'ciktilar/o4_kalan_konum_esli.json')
json.dump(R, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(R, ensure_ascii=False, indent=1))
