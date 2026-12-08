# -*- coding: utf-8 -*-
"""irab_tartismali_uygula.py — KARARLAR md. 104b–c / 105a–c uygulaması (2026-12-08). TEK SEFERLİK.

md. 89a'da eklenmeyen 9 tartışmalı i'râb kaydından 5'i (kullanıcı kararıyla) tablolar/morph_duzeltme.json'a eklenir:
  12:43:14 أُخَرَ NOM→ACC · 12:43:15 يَابِسَٰتٍ GEN→ACC · 72:23:5 رِسَٰلَٰتِهِۦ GEN→ACC · 2:200:9 أَشَدَّ GEN→ACC · 11:71:9 يَعْقُوبَ GEN→ACC.
4 teyit (4:77:25, 10:61:34, 10:61:38, 58:7:30; ACC kalır) yalnız _meta.teyit_md105'e yazılır.
Adresler tablolar/irab_tarama_oneri.json tartışmalı kayıtlarından okunur (o dosya DEĞİŞMEZ). veri/morph.txt DEĞİŞMEZ.
Mevcut 276 kayıt bayt düzeyinde aynı kalır; 5 kayıt sona eklenir (276 → 281).

  PYTHONHASHSEED=0 python3 -B betikler/onarim_md105/irab_tartismali_uygula.py            # uygula + doğrula (yeniden koşulursa durur)
  PYTHONHASHSEED=0 python3 -B betikler/onarim_md105/irab_tartismali_uygula.py --dogrula  # yalnız doğrula
"""
import sys, json
from pathlib import Path

DEPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(DEPO / 'betikler/onarim_md89'))
from irab_uygula import sha, dok, hal, morph_oku, yukle_modul, k3_dokum, uret_dokum, MORPH, ONERI, DUZ, HALLER   # md. 89a yardımcıları (aynı yazım ve yükleyici dökümü)

ONCEKI = 276
KAYNAK = 'md. 104b–c / 105a–b; IRAB_UYGULAMA_md89 §5'
# adres → (önerilen hal, tahlil); karar maddeleri KARARLAR md. 104b, 104c, 105a, 105b
DEGISIM = {
    '12:43:14': ('ACC', "أُخَرَ, أَرَىٰ'nın mef'ûlü سَبْعَ üzerine ma'tûf (md. 104b, ACC / ACC)"),
    '12:43:15': ('ACC', "يَابِسَٰت, mansub أُخَرَ'in sıfatı (md. 104b, ACC / ACC)"),
    '72:23:5': ('ACC', "بَلَٰغًا (müstesnâ, mansub) üzerine ma'tûf (md. 104c)"),
    '2:200:9': ('ACC', "كَذِكْرِكُمْ (mahzûf mastarın sıfatı / hâl) mahalline ma'tûf; ذِكْرًا temyiz (md. 105a)"),
    '11:71:9': ('ACC', "mahzûf fiilin mef'ûlü: 've İshak'ın ardından Yakub'u (müjdeledik)' (md. 105b)"),
}
TEYIT = ['4:77:25', '10:61:34', '10:61:38', '58:7:30']   # md. 105a (4:77), 105c; ACC kalır


def tartismalilar():
    O = json.load(open(ONERI, encoding='utf-8'))
    T = O['tur_968']['tartismali'] + O['tur_1038']['tartismali']
    assert len(T) == 9 and all(x['sinif'] == 'tartismali' for x in T)
    A = {x['adres']: x for x in T}
    assert len(A) == 9 and set(A) == set(DEGISIM) | set(TEYIT) and not (set(DEGISIM) & set(TEYIT))
    return A


def kayit_kur(A, M, eski_tok):
    Y = []
    for adr, (onerilen, tahlil) in DEGISIM.items():
        x = A[adr]
        a = x['morph_adres']
        assert a.rsplit(':', 1)[0] == adr and a in M, a
        assert x['onerilen'] == onerilen and x['egilim'] == onerilen, a     # kullanıcı kararı = öneri dosyasındaki eğilim
        assert a not in eski_tok, ('adres zaten kayıtlı', a)
        bicim, etiket = M[a][1], M[a][3]
        assert hal(etiket) == [x['mevcut']], (a, etiket)
        cikar, yaz = '|' + x['mevcut'], '|' + onerilen
        assert etiket.count(cikar) == 1 and ('|' + etiket + '|').count(cikar + '|') == 1, (a, etiket)
        yeni = etiket.replace(cikar, yaz, 1)
        assert hal(yeni) == [onerilen]
        assert yeni.split('|') == [onerilen if t == x['mevcut'] else t for t in etiket.split('|')]
        Y.append({'token': a, 'bicim': bicim, 'etiket': etiket, 'cikar': cikar, 'yaz': yaz,
                  'neden': 'md. 104/105 kullanıcı kararı: %s → %s; %s' % (x['mevcut'], onerilen, tahlil), 'kaynak': KAYNAK})
    assert len({y['token'] for y in Y}) == 5
    return Y


def teyit_kur(A, M, toks):
    R = []
    for adr in TEYIT:
        a = A[adr]['morph_adres']
        assert hal(M[a][3]) == ['ACC'] and A[adr]['egilim'] == 'ACC' and a not in toks, a
        R.append({'token': a, 'bicim': M[a][1], 'karar': 'ACC teyit', 'madde': 'md. 105a' if adr == '4:77:25' else 'md. 105c'})
    return R


def sina(D, M, A):
    hedef = {A[adr]['morph_adres']: DEGISIM[adr][0] for adr in DEGISIM}
    taban = {'_meta': D['_meta'], 'duzeltmeler': D['duzeltmeler'][:ONCEKI]}
    sonuc = {}
    U = yukle_modul('uret_md105', DEPO / 'sunum/okuyucu/uret.py')
    _, k0, u0 = U.morph_oku(str(MORPH), taban)
    _, k1, u1 = U.morph_oku(str(MORPH), D)
    assert len(u0) == ONCEKI and len(u1) == ONCEKI + 5
    d0, d1 = uret_dokum(k0), uret_dokum(k1)
    assert d0.keys() == d1.keys()
    fark = {a for a in d0 if d0[a] != d1[a]}
    assert fark == set(hedef), sorted(fark ^ set(hedef))
    for a in fark:
        assert [t for t in d1[a][0] if t in HALLER] == [hedef[a]] and d0[a][1:] == d1[a][1:], a
    sonuc['uret.morph_oku'] = dict(uygulanan_taban=len(u0), uygulanan=len(u1), degisen_276_ile_281_arasi=len(fark))
    argv0 = sys.argv
    sys.argv = ['k3_olcum.py', '--yapay']
    try:
        k3 = yukle_modul('k3_olcum_md105', DEPO / 'betikler/k3_olcum.py')
    finally:
        sys.argv = argv0
    ham, tam = k3_dokum(k3.morph_kur(False)), k3_dokum(k3.morph_kur(True))
    assert ham.keys() == tam.keys()
    fark_ham = {a for a in ham if ham[a] != tam[a]}
    toks = [d['token'] for d in D['duzeltmeler']]
    assert fark_ham == set(toks) and len(toks) == 30 + 246 + 5, len(fark_ham)
    for a in hedef:
        assert [t for t in tam[a][1] if t in HALLER] == [hedef[a]], a
    for t in D['_meta']['teyit_md105']:
        assert ham[t['token']] == tam[t['token']] and 'ACC' in tam[t['token']][1]
    sonuc['k3_olcum.morph_kur'] = dict(ham_tam_fark=len(fark_ham), beklenen='30 + 246 + 5 = 281')
    return sonuc


def dogrula(eski_metin=None):
    M = morph_oku()
    A = tartismalilar()
    metin = open(DUZ, encoding='utf-8').read()
    D = json.loads(metin)
    assert dok(D) == metin
    assert D['_meta']['kayit'] == len(D['duzeltmeler']) == ONCEKI + 5
    toks = [d['token'] for d in D['duzeltmeler']]
    assert len(set(toks)) == len(toks), 'adresler benzersiz değil'
    assert D['duzeltmeler'][ONCEKI:] == kayit_kur(A, M, set(toks[:ONCEKI]))
    assert D['_meta']['teyit_md105'] == teyit_kur(A, M, set(toks))
    if eski_metin is not None:
        E = json.loads(eski_metin)
        assert E['duzeltmeler'] == D['duzeltmeler'][:ONCEKI]
        govde = eski_metin[eski_metin.index('"duzeltmeler"'):eski_metin.rindex('\n ]')]
        assert govde + ',\n' in metin, 'mevcut 276 kaydın bloğu bayt düzeyinde korunmadı'
        assert {k: v for k, v in D['_meta'].items() if k not in ('kayit', 'ek_md105', 'teyit_md105')} == \
               {k: v for k, v in E['_meta'].items() if k != 'kayit'}, '_meta beklenmeyen alan değişti'
    return sina(D, M, A)


def main():
    morph0 = sha(MORPH)
    oneri0 = sha(ONERI)
    if '--dogrula' in sys.argv:
        print(json.dumps(dogrula(), ensure_ascii=False, indent=1))
        assert sha(MORPH) == morph0 and sha(ONERI) == oneri0
        print('DOĞRULAMA GEÇTİ')
        return
    eski_metin = open(DUZ, encoding='utf-8').read()
    eski_sha = sha(DUZ)
    D = json.loads(eski_metin)
    assert dok(D) == eski_metin
    A = tartismalilar()
    toks = {d['token'] for d in D['duzeltmeler']}
    if {A[a]['morph_adres'] for a in DEGISIM} & toks or len(D['duzeltmeler']) != ONCEKI or 'teyit_md105' in D['_meta']:
        sys.exit('DUR: md. 105 kayıtları zaten ekli görünüyor (kayıt %d). Yalnız doğrulama için --dogrula.' % len(D['duzeltmeler']))
    assert D['_meta']['kayit'] == ONCEKI
    M = morph_oku()
    Y = kayit_kur(A, M, toks)
    meta = dict(D['_meta'])
    meta['kayit'] = ONCEKI + 5
    meta['ek_md105'] = ("md. 104b–c / 105a–b (2026-12-08): md. 89a'da bekleyen tartışmalı 9 i'râb kaydından 5'i kullanıcı kararıyla eklendi "
                        "(12:43:14 NOM→ACC, 12:43:15, 72:23:5, 2:200:9, 11:71:9 GEN→ACC); 4'ü mevcut ACC etiketiyle teyit edildi (teyit_md105; "
                        "düzeltme kaydı değil). Betik betikler/onarim_md105/irab_tartismali_uygula.py; önceki 276 kayıt değişmedi.")
    meta['teyit_md105'] = teyit_kur(A, M, toks | {y['token'] for y in Y})
    open(DUZ, 'w', encoding='utf-8').write(dok({'_meta': meta, 'duzeltmeler': D['duzeltmeler'] + Y}))
    try:
        sonuc = dogrula(eski_metin)
    except BaseException:
        open(DUZ, 'w', encoding='utf-8').write(eski_metin)
        assert sha(DUZ) == eski_sha
        print('DOĞRULAMA DÜŞTÜ: morph_duzeltme.json eski hâline döndürüldü.', file=sys.stderr)
        raise
    assert sha(MORPH) == morph0 and sha(ONERI) == oneri0, 'morph.txt ya da öneri dosyası değişti!'
    sonuc.update(eski_sha=eski_sha, yeni_sha=sha(DUZ), morph_sha=morph0, oneri_sha=oneri0, eklenen=[y['token'] for y in Y])
    print(json.dumps(sonuc, ensure_ascii=False, indent=1))
    print('UYGULANDI VE DOĞRULANDI.')


if __name__ == '__main__':
    main()
