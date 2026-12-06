# -*- coding: utf-8 -*-
"""
u08_sinif.py — U08 ailesi fâsıla sınıfı tablosu (ONKAYIT_U08 §1.1; KARARLAR md. 65, 66j-16, 66k, 66l, 66u K2).

Çıktı: tablolar/u08_sinif.json — her ayet için bir kayıt (mushaf sırası):
  k          [sûre, ayet]
  w_ham      son Arapça harfli kelime, kafiye() silmeleri uygulanmış (defter.json fs[0] ile aynı)
  w_ana      w_ham + U+0653 silinmiş (aynı silme adımında; NFC UYGULANMAZ — md. 66u K2)
  ham        ham sınıf = kafiye() aynen (duyarlılık kolu 3; md. 66l)
  ana        ana kol sınıfı = kafiye() + U+0653 silme (md. 65)
  nm         ن/م ayrı sınıf (duyarlılık kolu 4; md. 57(1)): ana sınıf; N, son harfi ن ise 'Nn', م ise 'Nm'
  mukattaa   md. 66k kapalı listesindeki 20 ayetten biri mi (her kolda dışlanır)

Girdi: veri/kuran_veri.json (ar_saf). Salt-okur doğrulama: ciktilar/defter.json fs[0], fs[2].
defter.py import EDİLMEZ (modül düzeyinde kod çalıştırır); kafiye() satır 51–61'den aynen kopyalandı.
Bu betik ÖLÇÜM YAPMAZ ve hiçbir dağılım / sayı özeti basmaz (yalnız ayet sayısı, doğrulama, SHA-256).
"""
import hashlib
import json
import os
import re

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERI = os.path.join(KOK, 'veri', 'kuran_veri.json')
DEFTER = os.path.join(KOK, 'ciktilar', 'defter.json')
CIKTI = os.path.join(KOK, 'tablolar', 'u08_sinif.json')


# --- betikler/defter.py satır 51–61, AYNEN ---
def kafiye(w):
    w = re.sub(r'[ً-ْٰ۝ۖ-ۭ]', '', w)
    if not w: return '?', '?'
    c = w[-1]
    if w.endswith('ين') or w.endswith('ون'): s = 'N'
    elif c in 'نم': s = 'N'
    elif c in 'ةه': s = 'H'
    elif c in 'اى': s = 'A'
    elif c == 'ر': s = 'R'
    else: s = c
    return c, s
# --- kopya sonu ---


def kafiye_ana(w):
    """kafiye() + U+0653 silme; silme kafiye()'nin silmeleriyle AYNI adımda (md. 66u K2). Gövde başka bakımdan aynen."""
    w = re.sub(r'[ً-ْٰٓ۝ۖ-ۭ]', '', w)
    if not w: return '?', '?'
    c = w[-1]
    if w.endswith('ين') or w.endswith('ون'): s = 'N'
    elif c in 'نم': s = 'N'
    elif c in 'ةه': s = 'H'
    elif c in 'اى': s = 'A'
    elif c == 'ر': s = 'R'
    else: s = c
    return c, s


def nm_sinif(w_ana, ana):
    """md. 57(1): N sınıfı son harfe göre ikiye: ن (‑ين / ‑ون dahil) ve م."""
    if ana != 'N':
        return ana
    c = w_ana[-1]
    if c == 'ن':
        return 'Nn'
    if c == 'م':
        return 'Nm'
    raise AssertionError('N sınıfında son harf ن/م değil: %r' % w_ana)


# md. 66k — kapalı liste (20 ayet)
MUKATTAA = {(2, 1), (3, 1), (7, 1), (19, 1), (20, 1), (26, 1), (28, 1), (29, 1), (30, 1), (31, 1), (32, 1), (36, 1),
            (40, 1), (41, 1), (42, 1), (43, 1), (44, 1), (45, 1), (46, 1), (42, 2)}
assert len(MUKATTAA) == 20

SIL_HAM = re.compile(r'[ً-ْٰ۝ۖ-ۭ]')          # kafiye() silmesi (defter.py satır 80 ile aynı)
SIL_ANA = re.compile(r'[ً-ْٰٓ۝ۖ-ۭ]')


def main():
    d = json.load(open(VERI, encoding='utf-8'))
    defter = json.load(open(DEFTER, encoding='utf-8'))
    kayit = []
    for s in d['sureler']:
        for a in s['ayetler']:
            # defter.py satır 79: son Arapça harfli kelime (ar_saf), aynen
            kel = [w for w in a['ar_saf'].split() if re.search(r'[ء-ي]', w)]
            son = kel[-1] if kel else ''
            _, ham = kafiye(son)
            _, ana = kafiye_ana(son)
            w_ham = SIL_HAM.sub('', son)
            w_ana = SIL_ANA.sub('', son)
            kayit.append({'k': [s['no'], a['no']], 'w_ham': w_ham, 'w_ana': w_ana,
                          'ham': ham, 'ana': ana, 'nm': nm_sinif(w_ana, ana),
                          'mukattaa': (s['no'], a['no']) in MUKATTAA})

    # --- salt-okur doğrulama (md. 66u K2, §1.1): tutmazsa dur ---
    assert len(kayit) == 6236 == len(defter), (len(kayit), len(defter))
    for r, x in zip(kayit, defter):
        assert r['k'] == x['k'], (r['k'], x['k'])
        assert r['w_ham'] == x['fs'][0], ('son kelime', r['k'])
        assert r['w_ana'] == x['fs'][0].replace('ٓ', ''), ('ana son kelime', r['k'])
        assert r['ham'] == x['fs'][2], ('ham sınıf', r['k'])
    assert sum(r['mukattaa'] for r in kayit) == 20
    for r in kayit:
        assert 'ٓ' not in r['w_ana']

    metin = json.dumps(kayit, ensure_ascii=False, separators=(',', ':'))
    with open(CIKTI, 'w', encoding='utf-8') as f:
        f.write(metin)
    sha = hashlib.sha256(open(CIKTI, 'rb').read()).hexdigest()
    print('%d ayet yazıldı, doğrulama geçti, SHA-256 = %s' % (len(kayit), sha))


if __name__ == '__main__':
    main()
