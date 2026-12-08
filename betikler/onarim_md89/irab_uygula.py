# -*- coding: utf-8 -*-
"""irab_uygula.py — KARARLAR md. 89a uygulaması (kullanıcı: "(a) 246 kesin işlensin"), 2026-12-08. TEK SEFERLİK.

Girdi : tablolar/irab_tarama_oneri.json (md. 85c taraması; yalnız sınıf `kesin`, 968: 162 + 1038: 84 = 246 kayıt),
        veri/morph.txt (DEĞİŞMEZ), tablolar/morph_duzeltme.json (md. 54k / 55k; 30 kayıt).
Çıktı : tablolar/morph_duzeltme.json — 30 kayıt bayt düzeyinde aynı + 246 yeni kayıt sona eklenir; _meta güncellenir.
Eşleme ADRESLE (morph_adres = S:A:W:G); segment dizgisi yalnız bilgi (115 kayıtta öneri dosyasındaki segment morph biçiminin NFC hâli).
Kural (mevcut kayıtlarla aynı): etiket içinde cikar → yaz, ilk eşleşme; burada cikar = '|<MEVCUT>' , yaz = '|<ÖNERİLEN>'
(k3_olcum.morph_kur ham alt dizgi, sunum/okuyucu/uret.morph_oku '|'-sınırlı uygular; ikisinde de tek eşleşme assert edilir).
Tartışmalı 9 kayıt EKLENMEZ.

Kullanım:
  PYTHONHASHSEED=0 python3 -B betikler/onarim_md89/irab_uygula.py            # uygula + doğrula (yeniden koşulursa durur)
  PYTHONHASHSEED=0 python3 -B betikler/onarim_md89/irab_uygula.py --dogrula  # yalnız doğrula (salt okur)
"""
import sys, os, json, hashlib, importlib.util
from pathlib import Path

DEPO = Path(__file__).resolve().parents[2]
MORPH = DEPO / 'veri/morph.txt'
ONERI = DEPO / 'tablolar/irab_tarama_oneri.json'
DUZ = DEPO / 'tablolar/morph_duzeltme.json'
TARAMA_BETIK = DEPO / 'betikler/irab_tarama.py'
ESKI_KAYIT = 30
YENI_KAYIT = 246
KAYNAK = 'md. 85c tarama (irab_tarama.py 0b3d7273…), md. 89a; aday 968 / 1038'
HALLER = ('NOM', 'ACC', 'GEN')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def dok(obj):
    """morph_duzeltme.json'un mevcut yazım biçimi (o7_morph_duzeltme.py ile aynı)."""
    return json.dumps(obj, ensure_ascii=False, indent=1)


def hal(etiket):
    return [t for t in etiket.split('|') if t in HALLER]


def morph_oku():
    M = {}
    for l in open(MORPH, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) >= 4 and p[0].count(':') == 3:
            M[p[0]] = p
    return M


def kesinler():
    O = json.load(open(ONERI, encoding='utf-8'))
    assert O['_meta']['betik_sha256'] == sha(TARAMA_BETIK), 'irab_tarama.py SHA öneri dosyasındakiyle uyuşmuyor'
    assert O['_meta']['betik_sha256'].startswith('0b3d7273')
    assert O['_meta']['morph_sha256'] == sha(MORPH), 'morph.txt SHA öneri dosyasındakiyle uyuşmuyor'
    K = O['tur_968']['kesin'] + O['tur_1038']['kesin']
    T = O['tur_968']['tartismali'] + O['tur_1038']['tartismali']
    assert all(x['sinif'] == 'kesin' for x in K) and all(x['sinif'] == 'tartismali' for x in T)
    assert len(O['tur_968']['kesin']) == 162 and len(O['tur_1038']['kesin']) == 84 and len(K) == YENI_KAYIT
    assert len(T) == 9
    assert not ({x['morph_adres'] for x in K} & {x['morph_adres'] for x in T})
    return K, T


def kayit_kur(K, M, eski_tok):
    adresler = [x['morph_adres'] for x in K]
    assert len(set(adresler)) == YENI_KAYIT, 'adresler benzersiz değil'
    assert not (set(adresler) & eski_tok), 'mevcut 30 kayıtla adres çakışması'
    Y = []
    for x in K:
        a = x['morph_adres']
        assert a in M, ('morph adresi yok', a)
        assert a.rsplit(':', 1)[0] == x['adres']
        bicim, etiket = M[a][1], M[a][3]
        assert hal(etiket) == [x['mevcut']], (a, etiket, x['mevcut'])
        assert x['onerilen'] in HALLER and x['onerilen'] != x['mevcut']
        cikar, yaz = '|' + x['mevcut'], '|' + x['onerilen']
        assert etiket.count(cikar) == 1, ('cikar etiket içinde tek değil (ham)', a, etiket)
        assert ('|' + etiket + '|').count(cikar + '|') == 1, ('cikar etiket içinde tek değil (sınırlı)', a, etiket)
        yeni = etiket.replace(cikar, yaz, 1)
        assert hal(yeni) == [x['onerilen']], (a, yeni)
        assert yeni.split('|') == [x['onerilen'] if t == x['mevcut'] else t for t in etiket.split('|')]   # yalnız hal alanı değişti
        Y.append({'token': a, 'bicim': bicim, 'etiket': etiket, 'cikar': cikar, 'yaz': yaz,
                  'neden': '%s → %s: %s' % (x['mevcut'], x['onerilen'], x['gerekce']), 'kaynak': KAYNAK})
    return Y


# ----------------------------------------------------------------------------- yükleyicilerle sınama
def yukle_modul(ad, yol):
    spec = importlib.util.spec_from_file_location(ad, yol)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def k3_dokum(W):
    """k3_olcum.morph_kur çıktısı → {S:A:W:G: (kaba, özellik listesi)} (segment sırası morph sırasıdır)."""
    D = {}
    for (s, a), ws in W.items():
        for w, seg in ws.items():
            for i, v in enumerate(seg, 1):
                D['%d:%d:%d:%d' % (s, a, w, i)] = (v[0], tuple(v[1]))
    return D


def uret_dokum(kel):
    D = {}
    for (s, a), ws in kel.items():
        for w, seg in ws.items():
            for v in seg:
                D[v['id']] = (tuple(v['oz']), v['kok'], v['lem'], v['y'], v['rol'])
    return D


def sina(duz_tam, K, M):
    """30 kayıtlık taban ile 276 kayıtlık katman arasında yükleyici çıktısı: yalnız 246 adres değişmeli, i'râb = öneri."""
    hedef = {x['morph_adres']: x['onerilen'] for x in K}
    taban = {'_meta': duz_tam['_meta'], 'duzeltmeler': duz_tam['duzeltmeler'][:ESKI_KAYIT]}
    sonuc = {}

    # (1) sunum/okuyucu/uret.py morph_oku (sözlük alır)
    U = yukle_modul('uret_md89', DEPO / 'sunum/okuyucu/uret.py')
    _, k0, u0 = U.morph_oku(str(MORPH), taban)
    _, k1, u1 = U.morph_oku(str(MORPH), duz_tam)
    assert len(u0) == ESKI_KAYIT and len(u1) == ESKI_KAYIT + YENI_KAYIT, (len(u0), len(u1))
    d0, d1 = uret_dokum(k0), uret_dokum(k1)
    assert d0.keys() == d1.keys()
    fark = {a for a in d0 if d0[a] != d1[a]}
    assert fark == set(hedef), ('uret: fark kümesi 246 adres değil', len(fark), sorted(fark ^ set(hedef))[:10])
    for a in fark:
        assert [t for t in d1[a][0] if t in HALLER] == [hedef[a]], a
        assert [t for t in d0[a][0] if t in HALLER] == hal(M[a][3]), a
        assert d0[a][1:] == d1[a][1:]                         # kök, lemma, yüzey, rol aynı
    sonuc['uret.morph_oku'] = dict(token=len(d1), uygulanan_taban=len(u0), uygulanan=len(u1), degisen=len(fark))

    # (2) betikler/k3_olcum.py morph_kur (dosyayı diskten okur → yalnız tam katman; taban = ham + 30 kayıt el ile)
    argv0 = sys.argv
    sys.argv = ['k3_olcum.py', '--yapay']                   # modül başı kip bayrağı ister; yalnız morph_kur çağrılır, akış koşmaz
    try:
        k3 = yukle_modul('k3_olcum_md89', DEPO / 'betikler/k3_olcum.py')
    finally:
        sys.argv = argv0
    ham = k3_dokum(k3.morph_kur(False))
    tam = k3_dokum(k3.morph_kur(True))                      # 276/276 uygulanmazsa sys.exit
    assert ham.keys() == tam.keys()
    bos = {d['token'] for d in duz_tam['duzeltmeler'] if d['yaz'].startswith('(segment yok)')}
    assert ham.keys() - d1.keys() == bos and d1.keys() <= ham.keys()   # uret.py boş segmenti siler (42:51:11:2)
    fark_ham = {a for a in ham if ham[a] != tam[a]}
    eski_tok = {d['token'] for d in duz_tam['duzeltmeler'][:ESKI_KAYIT]}
    assert fark_ham - eski_tok == set(hedef), ('k3: fark kümesi', len(fark_ham - eski_tok))
    for a in hedef:
        assert [t for t in tam[a][1] if t in HALLER] == [hedef[a]], a
    sonuc['k3_olcum.morph_kur'] = dict(token=len(tam), ham_tam_fark=len(fark_ham), eski_30_icinden_degisen=len(fark_ham & eski_tok),
                                       yeni_246_degisen=len(fark_ham - eski_tok))
    return sonuc


def dogrula(eski_metin=None):
    M = morph_oku()
    K, T = kesinler()
    metin = open(DUZ, encoding='utf-8').read()
    D = json.loads(metin)
    assert dok(D) == metin, 'dosya yazım biçimi beklenen değil'
    assert D['_meta']['kayit'] == len(D['duzeltmeler']) == ESKI_KAYIT + YENI_KAYIT
    eski = D['duzeltmeler'][:ESKI_KAYIT]
    yeni = D['duzeltmeler'][ESKI_KAYIT:]
    assert yeni == kayit_kur(K, M, {d['token'] for d in eski})
    toks = [d['token'] for d in D['duzeltmeler']]
    assert len(set(toks)) == len(toks)
    # mevcut 30 kayıt bayt düzeyinde aynı: dosyadaki her eski kayıt bloğu, eski dosyadaki blokla aynı dizgi
    if eski_metin is not None:
        E = json.loads(eski_metin)
        assert E['duzeltmeler'] == eski
        for a, b in zip(E['duzeltmeler'], eski):
            sa = json.dumps(a, ensure_ascii=False, indent=1).replace('\n', '\n  ')
            assert sa in eski_metin and sa in metin
        govde_eski = eski_metin[eski_metin.index('"duzeltmeler"'):].rstrip('\n]} ')
        assert govde_eski in metin, '30 kaydın bloğu bayt düzeyinde korunmadı'
    sonuc = sina(D, K, M)
    sonuc['tartismali_eklenmedi'] = not ({x['morph_adres'] for x in T} & set(toks))
    assert sonuc['tartismali_eklenmedi']
    return sonuc


def main():
    morph_sha0 = sha(MORPH)
    if '--dogrula' in sys.argv:
        print(json.dumps(dogrula(), ensure_ascii=False, indent=1))
        assert sha(MORPH) == morph_sha0
        print('DOĞRULAMA GEÇTİ; morph.txt', morph_sha0)
        return
    eski_metin = open(DUZ, encoding='utf-8').read()
    eski_sha = sha(DUZ)
    D = json.loads(eski_metin)
    assert dok(D) == eski_metin, 'mevcut dosya beklenen yazım biçiminde değil'
    K, T = kesinler()
    if {x['morph_adres'] for x in K} & {d['token'] for d in D['duzeltmeler']} or len(D['duzeltmeler']) != ESKI_KAYIT:
        sys.exit('DUR: md. 89a kayıtları zaten ekli görünüyor (kayıt %d). Yeniden uygulanmadı; yalnız doğrulama için --dogrula.'
                 % len(D['duzeltmeler']))
    assert D['_meta']['kayit'] == ESKI_KAYIT
    M = morph_oku()
    Y = kayit_kur(K, M, {d['token'] for d in D['duzeltmeler']})
    meta = dict(D['_meta'])
    meta['tarih'] = '2026-12-08'
    meta['kayit'] = ESKI_KAYIT + YENI_KAYIT
    meta['ek_md89a'] = ("md. 89a (2026-12-08; kullanıcı: \"(a) 246 kesin işlensin\"): md. 85c i'râb taraması kesin 246 kayıt "
                        "(968: 162 GEN→ACC; 1038: 43 GEN→ACC, 40 ACC→GEN, 1 NOM→ACC), adresle; tartışmalı 9 kayıt eklenmedi. "
                        "Betik betikler/onarim_md89/irab_uygula.py; ilk 30 kayıt (md. 54k, 2026-12-06) değişmedi. "
                        "UYARI: o7_morph_duzeltme.py yeniden koşulursa bu 246 kaydı siler.")
    yeni = {'_meta': meta, 'duzeltmeler': D['duzeltmeler'] + Y}
    open(DUZ, 'w', encoding='utf-8').write(dok(yeni))
    try:
        sonuc = dogrula(eski_metin)
    except BaseException:
        open(DUZ, 'w', encoding='utf-8').write(eski_metin)  # doğrulama düşerse eski dosya geri yazılır
        assert sha(DUZ) == eski_sha
        print('DOĞRULAMA DÜŞTÜ: morph_duzeltme.json eski hâline döndürüldü.', file=sys.stderr)
        raise
    assert sha(MORPH) == morph_sha0, 'morph.txt değişti!'
    sonuc.update(eski_sha=eski_sha, yeni_sha=sha(DUZ), morph_sha=morph_sha0, eklenen=len(Y),
                 gecis={'%s→%s' % k: sum(1 for x in K if (x['mevcut'], x['onerilen']) == k)
                        for k in [('GEN', 'ACC'), ('ACC', 'GEN'), ('NOM', 'ACC')]})
    print(json.dumps(sonuc, ensure_ascii=False, indent=1))
    print('UYGULANDI VE DOĞRULANDI.')


if __name__ == '__main__':
    main()
