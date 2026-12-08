# -*- coding: utf-8 -*-
"""o7_morph_duzeltme.py — O7: morfoloji düzeltme üst katmanı (KARARLAR md. 54k, 2026-12-06, kullanıcı "A").
veri/morph.txt DEĞİŞMEZ; donmuş testler bu katmanı OKUMAZ. Sonraki analizler token anahtarıyla (S:A:W:G) üst katman olarak uygular.
Yalnız okumada tek tek görülüp kaydedilmiş hatalar; otomatik tarama ile genelleştirilmedi (NEG/PRO taraması OLCUM_FARKLARI'nda).
Çıktı: tablolar/morph_duzeltme.json"""
import os, json
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = {}
for l in open(os.path.join(KOK, 'veri/morph.txt'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t'); M[p[0]] = (p[1], p[3])
K = []
def ekle(tok, eski, yeni, neden, kaynak):
    assert tok in M, tok
    assert eski in M[tok][1], (tok, eski, M[tok][1])
    K.append({'token': tok, 'bicim': M[tok][0], 'etiket': M[tok][1], 'cikar': eski, 'yaz': yeni, 'neden': neden, 'kaynak': kaynak})
# 1. Sahte PASS — ecvef (orta harfi illetli) fiilin etken kesralı kısa biçimi (lin-te, kil-tum, xif-tu, tib-tum, zid-nâ, mit-nâ, mit-tum)
for t in ['3:159:5:1', '17:35:4:1', '26:21:4:1', '39:73:18:1', '16:88:7:1', '17:97:26:1', '18:13:10:2',
          '23:35:4:1', '23:82:3:1', '37:16:2:1', '37:53:2:1', '50:3:2:1', '56:47:4:1']:
    ekle(t, '|PASS|', '|', 'ecvef fiilin etken kısa biçimi edilgen etiketlenmiş', 'R5 linte; aday 1037 (Ek B §3); 1P turu md. 45')
# 2. Sahte 1S — 'âtâ' / IV. bab mazi 3MS, IMPF 1S etiketlenmiş
for t in ['7:190:2:1', '7:190:8:1', '9:75:6:1', '65:7:20:1']:
    ekle(t, 'IMPF|VF:4|ROOT:أتي|LEM:آتَى|1S|MOOD:IND', 'PERF|VF:4|ROOT:أتي|LEM:آتَى|3MS', "'âtâ' mazi 3MS", '1P turu (OTURUM_2026-12-06_KAPANIS)')
ekle('4:105:10:1', 'IMPF|VF:1|ROOT:رأي|LEM:رَأَى|1S|MOOD:SUBJ', 'PERF|VF:4|ROOT:رأي|LEM:أَرَى|3MS', "'bimâ erâke'llâh' — IV. bab mazi 3MS", '1P turu ajan bulgusu')
ekle('9:74:20:1', 'IMPF|VF:1|ROOT:غني|LEM:أَغْنَى|1S|MOOD:IND', 'PERF|VF:4|ROOT:غني|LEM:أَغْنَى|3MS', "'ağnâhumu'llâh' — IV. bab mazi 3MS", '1P turu ajan bulgusu')
ekle('79:32:2:1', 'IMPF|VF:1|ROOT:رسو|LEM:أَرْسَى|1S|MOOD:IND', 'PERF|VF:4|ROOT:رسو|LEM:أَرْسَى|3MS', "'ersâhâ' — IV. bab mazi 3MS", '1P turu ajan bulgusu')
ekle('42:51:11:2', 'PRON|SUFF|1S', '(segment yok)', "'min verâ'i hicâb' — boş segmente 1S eki yazılmış", '1P turu ajan bulgusu')
# 3. lâ NEG → PRO (nehy: muzâri' meczûm ya da te'kid nûnlu)
for t, n in [('3:176:1:2', "'lâ yahzunke'"), ('3:180:1:2', "'lâ yahsebenne'"), ('3:188:1:1', "'lâ tahsebenne'")]:
    ekle(t, 'NEG|', 'PRO|', n + ' nehy', 'devir_3_179 md. 7; devir_3_200 md. 6')
# 4. muhaffefe 'in' COND
ekle('3:164:19:2', 'COND|', 'EMPH|', "'ve in kânû min qablu' — muhaffefe in (şart değil)", 'devir_3_179 md. 7')
# 5. REM → CONJ
ekle('4:171:20:1', 'REM|', 'CONJ|', "'ve kelimetuhû' rasûl'e atıf", 'md. 52i')
# 6. lâ tağlû 2D → 2MP (md. 55k; md. 55o: elle eklenmişti, betiğe alındı — yeniden koşuda silinmesin)
for a, w in [('4:171', 4), ('5:77', 5)]:
    ekle('%s:%d:1' % (a, w), '|2D|', '|2MP|', "lâ tağlû: 'Ey kitap ehli' çoğul hitap; vav-elif çoğul eki ikil etiketlenmiş", 'E4 ikil taraması md. 55k')
    ekle('%s:%d:2' % (a, w), '|2D', '|2MP', 'aynı; çoğul zamir eki', 'E4 ikil taraması md. 55k')
meta = {'karar': 'KARARLAR md. 54k', 'tarih': '2026-12-06', 'kayit': len(K),
        'kural': 'morph.txt değişmez; donmuş testler okumaz; sonraki analizler üst katman olarak uygular (etiket içinde cikar → yaz).',
        'ek': "md. 55k: 4:171, 5:77 تغلوا 2D→2MP (4 token)"}
# KORUMA (rapor_md89a C-1; 2026-12-08): dosya artık md. 89a (246) ve md. 105 (5) kayıtlarını da taşıyor; bu betik
# yalnız ilk 30 kaydı üretir. Mevcut dosyada sonraki eklemeler varsa YAZMA, dur (yoksa 251 kayıt sessizce silinirdi).
_mevcut = os.path.join(KOK, 'tablolar/morph_duzeltme.json')
if os.path.exists(_mevcut):
    _m = json.load(open(_mevcut, encoding='utf-8'))
    if len(_m.get('duzeltmeler', [])) > len(K) or 'ek_md89a' in _m.get('_meta', {}):
        raise SystemExit('DUR: morph_duzeltme.json md. 89a / 105 eklerini taşıyor; o7 yeniden yazmaz (rapor_md89a C-1).')
json.dump({'_meta': meta, 'duzeltmeler': K}, open(os.path.join(KOK, 'tablolar/morph_duzeltme.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(K), 'kayıt')
