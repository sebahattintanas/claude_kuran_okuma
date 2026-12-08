#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""irab_tarama.py — Okuma 2 Evre 0-C: i'râb borçlarının tam taraması (KARARLAR md. 85c).

Aday 968  (Tür 1): sâlim müennes çoğul (جمع المؤنث السالم, -ات) nasb konumunda GEN etiketi.
Aday 1038 (Tür 2): gayr-i munsarif (ممنوع من الصرف) ad / sıfat: cer konumunda ACC, nasb konumunda GEN.

SALT OKUR. `veri/` ve `tablolar/morph_duzeltme.json` okunur, hiçbir şey yazılmaz;
yalnız öneri dosyası `tablolar/irab_tarama_oneri.json` ve sayı sınaması üretilir.
Çalıştırma (depo kökünden):  PYTHONHASHSEED=0 python3 -B betikler/irab_tarama.py
  --liste   : elle inceleme için aday listesini ekrana döker (yazmaz)
  --orneklem: tohumlu (20261208) 15 vakalık örneklemi ekrana döker
  --pencere / --kisa / --ters / --sizinti / --sinifdisi : inceleme listeleri (yazmaz)
  argümansız: tablolar/irab_tarama_oneri.json ve notlar/IRAB_TARAMA_968_1038.md yazılır, sayı sınaması yapılır

Yöntem özeti (ayrıntı notlar/IRAB_TARAMA_968_1038.md):
 1. Çerçeve: yüzey harekesi iki hâli ayırmayan tokenler (Tür 1: -ات + kesra/kesra tenvin, etiket GEN;
    Tür 2: tenvinsiz, harfi tarifsiz, zamirsiz, fetha ile biten ad, etiket GEN ya da (etiket ACC ve gayr-i munsarif sınıfı)).
 2. Bağlam kuralları (amil): bitişik harf-i cer > atıf (ma'tûf) > ayrı harf-i cer > izafet (muzâf önde) >
    sıfat (mevsûfa uyum) > aksi hâlde nasb adayı.  Kural sonucu `ELLE` tablosundaki elle tahlille
    (ayet metni okunarak) onaylanır ya da düzeltilir; elle karar her zaman kural sonucundan önce gelir.
 3. Sınıf: kesin / tartismali (iki tahlil yazılır) / dogru (mevcut etiket doğru).
"""
import sys, os, re, json, hashlib, unicodedata, random, datetime
from collections import defaultdict, Counter, OrderedDict

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MORPH = os.path.join(KOK, 'veri', 'morph.txt')
KOK_ENV = os.path.join(KOK, 'tablolar', 'kok_envanteri.json')
MEAL = os.path.join(KOK, 'notlar', 'okuma_metni.json')
CIKTI = os.path.join(KOK, 'tablolar', 'irab_tarama_oneri.json')

N = lambda s: unicodedata.normalize('NFC', s)

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

# ---------------------------------------------------------------- harf / hareke yardımcıları
FATHA, KASRA, DAMMA = 'َ', 'ِ', 'ُ'
FATHATAN, KASRATAN, DAMMATAN = 'ً', 'ٍ', 'ٌ'
ISARET = re.compile('[ؐ-ًؚ-ٰٟۖ-ۭـ]')
KURAN_ISARET = re.compile('[ۖ-ۭ]')

def iskelet(s):
    """Harekesiz iskelet: ٰ (hançer elif) → ا, ٱ → ا, آ → ا, ۦ → ي, ۥ → و; diğer işaretler atılır."""
    s = N(s).replace('ٰ', 'ا').replace('ٱ', 'ا').replace('\u06E6', 'ي').replace('\u06E5', 'و').replace('آ', 'ا')
    return ISARET.sub('', s)

def son_hareke(s):
    """Son harfin üzerindeki i'râb harekesi: a / i / u / an / in / un / 0."""
    s = KURAN_ISARET.sub('', N(s))
    j = len(s)
    while j > 0 and (unicodedata.combining(s[j-1]) or s[j-1] in 'ٰـ'):
        j -= 1
    izler = s[j:]
    for ch, k in ((FATHATAN, 'an'), (KASRATAN, 'in'), (DAMMATAN, 'un'),
                  (FATHA, 'a'), (KASRA, 'i'), (DAMMA, 'u')):
        if ch in izler:
            return k
    return '0'

# ---------------------------------------------------------------- morph yükle
class Seg:
    __slots__ = ('adr', 'ar', 'pos', 'f', 'fs')
    def __init__(self, adr, ar, pos, f):
        self.adr, self.ar, self.pos, self.f = adr, N(ar), pos, f
        self.fs = f.split('|')
    def has(self, x): return x in self.fs
    def val(self, k):
        for x in self.fs:
            if x.startswith(k + ':'): return x[len(k)+1:]
        return ''
    @property
    def case(self):
        if self.pos != 'N': return ''
        for c in ('NOM', 'ACC', 'GEN'):
            if c in self.fs: return c
        return ''

AYET = OrderedDict()           # (s,a) -> [kelime]; kelime = [Seg,...]
for ln in open(MORPH, encoding='utf-8'):
    p = ln.rstrip('\n').split('\t')
    if len(p) < 4: continue
    s, a, w, g = map(int, p[0].split(':'))
    kel = AYET.setdefault((s, a), [])
    while len(kel) < w: kel.append([])
    kel[w-1].append(Seg(p[0], p[1], p[2], p[3]))

SIRA = list(AYET)                     # ayet sırası (sûre içi geriye bakış için)
SIRA_IDX = {k: i for i, k in enumerate(SIRA)}

def kok_ad(seg):
    return seg.val('ROOT')

def govde(kel):
    """Kelimenin gövde (ilk ön-ek olmayan) segmenti indeksi."""
    for i, sg in enumerate(kel):
        if not sg.has('PREF'): return i
    return len(kel) - 1

def zamir_ekli(kel):
    g = govde(kel)
    return any(sg.has('SUFF') and sg.has('PRON') for sg in kel[g+1:])

def det_var(kel):
    return any(sg.has('DET') for sg in kel)

def onek(kel, ozellik):
    return [sg for sg in kel[:govde(kel)] if sg.has('PREF') and sg.has(ozellik)]

def onceki(s, a, wi):
    """(s,a,wi) kelimesinden bir önceki kelime: (s,a,wi-1) ya da önceki ayetin son kelimesi (aynı sûre)."""
    if wi > 0: return (s, a, wi-1)
    i = SIRA_IDX[(s, a)]
    if i == 0: return None
    ps, pa = SIRA[i-1]
    if ps != s: return None
    return (ps, pa, len(AYET[(ps, pa)]) - 1)

def kel_al(k):
    return AYET[(k[0], k[1])][k[2]]

# ---------------------------------------------------------------- Tür 1 envanteri: sâlim müennes çoğul
def lem_isk(seg):
    return iskelet(seg.val('LEM'))

def hnorm(x):
    """Karşılaştırma için hemze-elif ve elif maksûre birleştirme (yalnız sâlim çoğul denetiminde)."""
    for a, b in (('ءا', 'ا'), ('آ', 'ا'), ('أ', 'ا'), ('إ', 'ا'), ('ى', 'ي'), ('ئ', 'ي'), ('ؤ', 'و')):
        x = x.replace(a, b)
    return x

def salim_muennes(seg):
    """Kural (yazılı):
      a) ad (N) gövdesi; iskelet 'ات' ile biter;
      b) kök harfi ت olan -ات dışlanır: kök ت ile bitiyor VE iskeletten 'ات' atılınca kalan ت ile bitmiyorsa
         (أَمْوَات، أَصْوَات، مِيقَات، نَبَات، ثَبَات …); قَانِتَات gibi ت + ات korunur;
      c) tekil -ات / -اة dışlanır: sayı etiketi FP değilse yalnız şu üç yolla girer —
         (c1) lemma -ة ile bitiyor ve lemma[:-1]+'ات' = iskelet (رِسَالَات ← رِسَالَة),
         (c2) MP etiketli -ات sıfat (مُتَشَابِهَات), (c3) müzekker tekil (M / MS) etiketi taşımayan ACT/PASS_PCPL -ات (رَاسِيَات),
         (c4) -ات biçimli çoğul yer adı عَرَفَات (PN, tek token).
         Bunların dışındaki FS / F / M / MS etiketli -ات tokenleri tekildir (ذَات، صَلَاة، مَرْضَات، حَيَاة، آت …)."""
    if seg.pos != 'N': return False, ''
    sk = iskelet(seg.ar)
    if not sk.endswith('ات'): return False, ''
    r = kok_ad(seg)
    if r and N(r)[-1] == 'ت' and not sk[:-2].endswith('ت'):
        return False, 'kok_t'
    fs = seg.fs
    if 'FP' in fs: return True, 'FP'
    li = lem_isk(seg)
    if li.endswith('ة') and li[:-1] + 'ات' == sk: return True, 'c1'
    if 'MP' in fs: return True, 'c2'
    if ('ACT_PCPL' in fs or 'PASS_PCPL' in fs) and not ('M' in fs or 'MS' in fs): return True, 'c3'
    if 'PN' in fs and sk == 'عرفات': return True, 'c4'
    return False, 'tekil'

# ---------------------------------------------------------------- Tür 2: gayr-i munsarif sınıfı
def bicim_tenvinli_mi():
    """Gövde iskeleti → korpusta en az bir kez tenvinli (INDEF ya da tenvin harekesi) geçti mi."""
    t = defaultdict(bool)
    for kel_list in AYET.values():
        for kel in kel_list:
            g = govde(kel); sg = kel[g]
            if sg.pos != 'N': continue
            ten = sg.has('INDEF') or son_hareke(sg.ar) in ('an', 'in', 'un') or iskelet(sg.ar).endswith('ا') and FATHATAN in sg.ar
            t[iskelet(sg.ar).rstrip('ا') if FATHATAN in sg.ar else iskelet(sg.ar)] |= bool(ten)
    return t
TENVIN = bicim_tenvinli_mi()

def pn_munsarif_lemmalar():
    """PN lemması munsarif sayılır: korpusta tenvinli ya da (harfi tarifsiz, zamirsiz) kesreli tokeni varsa."""
    m = set()
    for kel_list in AYET.values():
        for kel in kel_list:
            g = govde(kel); sg = kel[g]
            if not sg.has('PN'): continue
            h = son_hareke(sg.ar)
            if sg.has('INDEF') or h in ('an', 'in', 'un') or FATHATAN in sg.ar:
                m.add(sg.val('LEM'))
            elif h == 'i' and not det_var(kel):
                m.add(sg.val('LEM'))
    return m
PN_MUNSARIF = pn_munsarif_lemmalar()

def sesli_cogul_ikil(seg):
    """-ين / -ون sâlim müzekker çoğul ve ikil: fetha nunun harekesidir, i'râb harekesi değildir."""
    sk = hnorm(iskelet(seg.ar))
    if any(x in seg.fs for x in ('MD', 'FD', '3D', '2D')) or any(x.endswith('D') and x[:-1] in ('M', 'F') for x in seg.fs):
        return True
    if sk.endswith(('ين', 'ون')):
        li = hnorm(lem_isk(seg))
        li = li[:-1] if li.endswith('ة') else li
        if li + 'ين' == sk or li + 'ون' == sk: return True
        if li.endswith(('ي', 'ى')) and li[:-1] + 'ين' == sk: return True        # مُصْطَفَيْنَ
        if 'MP' in seg.fs and (seg.has('ACT_PCPL') or seg.has('PASS_PCPL') or seg.has('ADJ')): return True
        if sk in SESLI_OZEL: return True
    return False

# lemması iskeletle eşleşmeyen sâlim müzekker çoğul / mülhak biçimler (elle; kırık çoğul بُطُون، عُيُون، قُرُون … DEĞİL)
SESLI_OZEL = {'بنين', 'بنون', 'عليين', 'عليون', 'ارضين', 'اولين', 'اخرين', 'عشرين', 'ثلثين', 'ثلاثين', 'اربعين',
              'خمسين', 'ستين', 'سبعين', 'ثمنين', 'ثمانين', 'تسعين', 'سنين', 'عضين', 'عزين', 'اهلين', 'اهلون', 'ذوين'}

MEBNI_LEM = {N('عَشَر'), N('عَشْرَة')}     # 11–19 mürekkep sayıları: fetha üzerine mebni

def gm_sinif(seg, kel):
    """Gayr-i munsarif sınıfı (yalnız Tür 2 çerçevesi için). Döner: sınıf adı ya da ''."""
    sk = iskelet(seg.ar)
    if seg.has('PN'):
        L = seg.val('LEM')
        if L in PN_MUNSARIF: return ''
        return 'ozel_ad'
    if TENVIN.get(sk): return ''           # aynı biçim korpusta tenvinli geçiyor → munsarif
    if sk.endswith('ة'): return ''                                     # -ة ile biten ad bu kalıplara girmez (عِمَارَة …)
    bas = seg.ar[:1]
    sedde = '\u0651' in seg.ar
    if sk.endswith('اء'):
        # elif-i memdûde (te'nîs hemzesi) kalıpları; kök hemzeli / mastar -اء (لِقَاء، رِئَاء، ٱبْتِغَاء، إِيتَاء، تِلْقَاء)
        # ve أَفْعَال (أَبْنَاء، أَهْوَاء، آلَاء) munsariftir, girmez.
        if len(sk) == 6 and bas == 'أ': return 'fealaa/efilaa'                 # أَفْعِلَاء: أَوْلِيَاء، أَنْبِيَاء، أَغْنِيَاء
        if len(sk) == 5 and bas == 'أ' and sedde: return 'fealaa/efilaa'       # أَشِدَّاء
        if sk == 'أشياء': return 'fealaa/efilaa'                               # أَشْيَاء (lef'â')
        if len(sk) == 5 and bas not in 'أإاٱت': return 'fealaa/efilaa'          # فُعَلَاء / فَعْلَاء: شُهَدَاء، بَيْضَاء
        if len(sk) == 4 and sedde and bas not in 'أإاٱت': return 'fealaa/efilaa'  # ضَرَّاء، دَكَّاء
        return ''
    if len(sk) >= 5 and sk[2] == 'ا': return 'mefail/mefail'          # مفاعل، مفاعيل (ve benzer çoğul sonu)
    if bas == 'أ' and len(sk) == 4 and not sk.endswith(('ي', 'ى')): return 'efal'   # أفعل (أَيْدِي gibi menkûs çoğul hariç)
    if bas == 'أ' and len(sk) == 3 and '\u0651' in seg.ar: return 'efal'  # أشدّ، أحقّ (muzaaf)
    if sk.endswith('ان') and seg.has('ADJ'): return 'falan'
    if N(seg.val('LEM')) == N('آخَر') or sk in ('اخر',): return 'fual'  # أُخَر
    return ''

# ---------------------------------------------------------------- bağlam (amil) çözümleyici
EDAT_NASB = {N('إِنّ'), N('أَنّ'), N('لَعَلّ'), N('لٰكِنّ'), N('كَأَنّ'), N('لَيْت'), N('كَأَنْ')}

def bagimsiz_belirsiz(kel):
    """Yüzey harekesi i'râbı kendi başına belirlemeyen kelime mi (bağlamdan çözülmeli)?"""
    g = govde(kel); sg = kel[g]
    if sg.pos != 'N': return False
    h = son_hareke(sg.ar)
    ok, _ = salim_muennes(sg)
    if ok and h in ('i', 'in'): return True
    if h == 'a' and not det_var(kel) and not zamir_ekli(kel) and not sg.has('INDEF') and gm_sinif(sg, kel): return True
    if sesli_cogul_ikil(sg) and iskelet(sg.ar).endswith(('ين',)): return True   # -ين: nasb / cer aynı
    return False

def muzaf_mi(kel):
    """Önceki kelime muzâf olabilir mi: harfi tarifsiz, tenvinsiz, zamirsiz ad; özel ad / zamir / işaret / ism-i mevsûl değil;
    nunlu sâlim çoğul / ikil değil."""
    g = govde(kel); sg = kel[-1]
    if sg.pos != 'N': return False, ''
    if any(x.has('SUFF') for x in kel[g+1:]): return False, ''
    if det_var(kel) or sg.has('INDEF') or sg.has('PN') or sg.has('PRON') or sg.has('DEM') or sg.has('REL'): return False, ''
    h = son_hareke(sg.ar)
    if h in ('an', 'in', 'un'): return False, ''
    if sesli_cogul_ikil(sg): return False, ''
    if sg.has('LOC') or sg.has('T'): return True, 'zarf'
    return True, 'ad'

def coz(s, a, wi, derin=0):
    """Kelimenin bağlamdan i'râbı. Döner dict: hal (ACC/GEN/NOM/?), kural, amil, ayrinti."""
    kel = AYET[(s, a)][wi]
    g = govde(kel); sg = kel[g]
    if derin > 6:
        return dict(hal='?', kural='derinlik', amil='', ayrinti='zincir çok uzun')
    # yüzey belirleyici ise morph etiketini al
    if derin > 0 and not bagimsiz_belirsiz(kel):
        return dict(hal=sg.case or '?', kural='yuzey', amil='', ayrinti='yüzey harekesi belirleyici; morph etiketi')
    # R1 bitişik harf-i cer
    p = onek(kel, 'P')
    if p:
        return dict(hal='GEN', kural='R1_bitisik_cer', amil=p[-1].ar, ayrinti='bitişik harf-i cer ' + p[-1].ar)
    onc = onceki(s, a, wi)
    pk = kel_al(onc) if onc else None
    ayet_disi = onc is not None and (onc[0], onc[1]) != (s, a)
    # R2 atıf
    conj = onek(kel, 'CONJ')
    ayri_conj = pk is not None and len(pk) == 1 and pk[0].has('CONJ')
    if conj or ayri_conj:
        bag = conj[-1].ar if conj else pk[0].ar
        # ma'tûfun aleyh: geriye doğru ilk "paralel" ad (harfi tarifi / zamiri eşleşen, gövdesi ad)
        k = onc if conj else onceki(*onc)
        adim = 0
        while k is not None and adim < 6:
            kk = kel_al(k); kg = govde(kk); ks = kk[kg]
            if ks.pos == 'N' and not ks.has('PRON') and not ks.has('ADJ') and ks.case:
                r = coz(k[0], k[1], k[2], derin+1)
                return dict(hal=r['hal'], kural='R2_atif', amil=ks.ar,
                            ayrinti='ma\'tûf (%s); ma\'tûfun aleyh adayı %d:%d:%d %s → %s [%s]' % (bag, k[0], k[1], k[2]+1, ks.ar, r['hal'], r['kural']),
                            aleyh='%d:%d:%d' % (k[0], k[1], k[2]+1), adim=adim)
            k = onceki(*k); adim += 1
        return dict(hal='?', kural='R2_atif', amil=bag, ayrinti='ma\'tûf; aleyh bulunamadı', adim=adim)
    if pk is None:
        return dict(hal='?', kural='R6_bas', amil='', ayrinti='sûre başı')
    son = pk[-1]
    # R3 ayrı harf-i cer
    if son.pos == 'P' and son.has('P'):
        return dict(hal='GEN', kural='R3_cer', amil=son.ar, ayrinti='harf-i cer ' + son.ar + (' (önceki ayet)' if ayet_disi else ''), ayet_disi=ayet_disi)
    # R5 sıfat
    if sg.has('ADJ'):
        r = coz(onc[0], onc[1], onc[2], derin+1)
        return dict(hal=r['hal'], kural='R5_sifat', amil=pk[govde(pk)].ar, ayrinti='sıfat; mevsûf %s → %s [%s]' % (pk[govde(pk)].ar, r['hal'], r['kural']))
    # R4 izafet
    mz, tur = muzaf_mi(pk)
    if mz:
        return dict(hal='GEN', kural='R4_izafet', amil=son.ar, ayrinti='muzâfun ileyh; muzâf %s (%s)%s' % (son.ar, tur, ' (önceki ayet)' if ayet_disi else ''),
                    muzaf_gm=bool(gm_sinif(pk[govde(pk)], pk)) if pk[govde(pk)].pos == 'N' else False, ayet_disi=ayet_disi)
    # R6 nasb adayı: en yakın amil türü (bilgi)
    amil = ''
    k = onc; adim = 0
    while k is not None and adim < 8 and (k[0], k[1]) == (s, a):
        kk = kel_al(k)
        for x in kk:
            if x.pos == 'P' and x.has('ACC'):
                amil = 'inne ailesi ' + x.ar; break
            if x.pos == 'V':
                amil = 'fiil ' + x.ar; break
        if amil: break
        k = onceki(*k); adim += 1
    return dict(hal='ACC', kural='R6_nasb', amil=amil, ayrinti='cer amili yok; en yakın amil: ' + (amil or '—'))

# ---------------------------------------------------------------- çerçeveler
def tur1_cerceve():
    out = []; envanter = Counter(); dis = Counter()
    for (s, a), kl in AYET.items():
        for wi, kel in enumerate(kl):
            g = govde(kel); sg = kel[g]
            if sg.pos != 'N': continue
            ok, neden = salim_muennes(sg)
            if not ok:
                if neden: dis[neden] += 1
                continue
            h = son_hareke(sg.ar)
            envanter[(sg.case, h)] += 1
            if sg.case == 'GEN' and h in ('i', 'in'):
                out.append((s, a, wi))
    return out, envanter, dis

def tur2_cerceve():
    out = []; sinif = Counter(); bilgi = Counter()
    for (s, a), kl in AYET.items():
        for wi, kel in enumerate(kl):
            g = govde(kel); sg = kel[g]
            if sg.pos != 'N' or sg.case not in ('ACC', 'GEN', 'NOM'): continue
            if det_var(kel) or zamir_ekli(kel) or sg.has('INDEF') or sg.has('PRON') or sg.has('DEM') or sg.has('REL'): continue
            if sg.has('LOC') or sg.has('T'): continue
            if son_hareke(sg.ar) != 'a': continue
            if sesli_cogul_ikil(sg): bilgi['sesli_cogul_ikil'] += 1; continue
            if N(sg.val('LEM')) in MEBNI_LEM: bilgi['murekkep_sayi'] += 1; continue
            c = gm_sinif(sg, kel)
            if sg.case == 'NOM' and not c: continue      # fetha + NOM, sınıf dışı: ek gözlem (ek_gozlem_fetha_nom)
            if sg.case == 'GEN' or c:
                out.append((s, a, wi)); sinif[c or 'gen_etiketli_sinif_disi'] += 1
    return out, sinif, bilgi

def ayet_metni(s, a):
    return ' '.join(''.join(x.ar for x in kel) for kel in AYET[(s, a)])

if __name__ == '__main__' and '--liste' in sys.argv:
    t1, env, dis = tur1_cerceve()
    t2, sn, bl = tur2_cerceve()
    print('T1', len(t1), dict(env), dict(dis)); print('T2', len(t2), dict(sn), dict(bl))
    for tur, lst in (('T1', t1), ('T2', t2)):
        for (s, a, wi) in lst:
            kel = AYET[(s, a)][wi]; sg = kel[govde(kel)]
            r = coz(s, a, wi)
            print(tur, '%d:%d:%d' % (s, a, wi+1), sg.adr, sg.ar, sg.case, '→', r['hal'], r['kural'], '|', r['ayrinti'])

def pencere(s, a, wi, n=5):
    kl = AYET[(s, a)]
    w = [''.join(x.ar for x in k) for k in kl]
    lo = max(0, wi-n); hi = min(len(w), wi+n+1)
    return ' '.join(w[lo:wi] + ['«' + w[wi] + '»'] + w[wi+1:hi])

if __name__ == '__main__' and '--pencere' in sys.argv:
    tur = sys.argv[sys.argv.index('--pencere')+1]; kural = sys.argv[sys.argv.index('--pencere')+2]
    lst = tur1_cerceve()[0] if tur == 'T1' else tur2_cerceve()[0]
    for (s, a, wi) in lst:
        r = coz(s, a, wi)
        if kural != 'ALL' and not r['kural'].startswith(kural): continue
        kel = AYET[(s, a)][wi]; sg = kel[govde(kel)]
        print('%d:%d:%d %s %s→%s %s | %s' % (s, a, wi+1, sg.ar, sg.case, r['hal'], r['kural'], pencere(s, a, wi)), '||', r['ayrinti'][:90])

if __name__ == '__main__' and '--kisa' in sys.argv:
    tur = sys.argv[sys.argv.index('--kisa')+1]; filtre = sys.argv[sys.argv.index('--kisa')+2]
    lst = tur1_cerceve()[0] if tur == 'T1' else tur2_cerceve()[0]
    for (s, a, wi) in lst:
        r = coz(s, a, wi)
        kel = AYET[(s, a)][wi]; sg = kel[govde(kel)]
        etiket = '%s→%s %s' % (sg.case, r['hal'], r['kural'])
        if filtre not in etiket: continue
        print('%d:%d:%d %s | %s' % (s, a, wi+1, etiket, pencere(s, a, wi, 3)))

def ters_kontrol():
    """Ters yön (bilgi): ACC etiketli kesreli -ات tokenleri
    için bağlam kuralının ACC dışı dediği yerler (elle okundu; sonuç belgede §7: hepsinde mevcut ACC doğru)."""
    out = []
    for (s, a), kl in AYET.items():
        for wi, kel in enumerate(kl):
            sg = kel[govde(kel)]
            ok, _ = salim_muennes(sg)
            if ok and sg.case == 'ACC' and son_hareke(sg.ar) in ('i', 'in'):
                r = coz(s, a, wi)
                if r['hal'] != 'ACC': out.append((s, a, wi, r))
    return out

if __name__ == '__main__' and '--ters' in sys.argv:
    for s, a, wi, r in ters_kontrol():
        print('%d:%d:%d %s %s | %s' % (s, a, wi+1, r['hal'], r['kural'], pencere(s, a, wi, 3)))

def sizinti_kontrol():
    """Tür 2 çerçeve sızıntısı (bilgi): sınıf dışı (gm_sinif boş), fetha ile biten, harfi tarifsiz / zamirsiz / tenvinsiz,
    ACC etiketli adlardan doğrudan harf-i cer (R1 / R3) arkasında olanlar. Munsarif bir ad cer konumunda fetha alamaz;
    burada çıkan her token ya mebnî ya da sınıf kuralının kaçırdığı bir gayr-i munsariftir."""
    out = []
    for (s, a), kl in AYET.items():
        for wi, kel in enumerate(kl):
            g = govde(kel); sg = kel[g]
            if sg.pos != 'N' or sg.case != 'ACC': continue
            if det_var(kel) or zamir_ekli(kel) or sg.has('INDEF') or sg.has('PRON') or sg.has('DEM') or sg.has('REL'): continue
            if sg.has('LOC') or sg.has('T') or son_hareke(sg.ar) != 'a' or sesli_cogul_ikil(sg): continue
            if gm_sinif(sg, kel): continue
            r = coz(s, a, wi)
            if r['kural'] in ('R1_bitisik_cer', 'R3_cer'): out.append((s, a, wi, r))
    return out

if __name__ == '__main__' and '--sizinti' in sys.argv:
    for s, a, wi, r in sizinti_kontrol():
        print('%d:%d:%d %s | %s' % (s, a, wi+1, r['kural'], pencere(s, a, wi, 3)))

if __name__ == '__main__' and '--sinifdisi' in sys.argv:
    for (s, a, wi) in tur2_cerceve()[0]:
        kel = AYET[(s, a)][wi]; sg = kel[govde(kel)]
        if not gm_sinif(sg, kel): print('%d:%d:%d' % (s, a, wi+1), sg.ar, sg.f, '|', pencere(s, a, wi, 3))

# ================================================================ ELLE TAHLİL TABLOSU
# adres (sûre:ayet:kelime) -> (hal, sınıf, gerekçe, ikinci_hal, ikinci_gerekçe)
#   Yalnız kuralın yanlış ya da eksik gerekçe verdiği vakalar ve tartışmalılar burada. Kaynak: dilbilimci, ayet metni okunarak
#   (2026-12-08). Klasik i'râb kitaplarıyla satır satır karşılaştırma YAPILMADI (dış kaynak Seviye 3); tartışmalılarda iki
#   tahlil geleneğin bilinen iki okuması olarak yazıldı, kaynak künyesi verilmedi.
KASEM = ("kasem: sûre başındaki kasem vâvı (و, harf-i cer) ile mecrur muksemun bih'e ma'tûf; araya giren tenvinli "
         "mansub ad mef'ûl mutlaktır, ma'tûfun aleyh değil")
ELLE = {
  # ---------------- Tür 1 (-ات) — mevcut GEN doğru, kural yanlış
  '11:13:9':  ('GEN', 'kesin', "na't: بِعَشْرِ سُوَرٍ مِّثْلِهِۦ مُفْتَرَيَٰتٍ — mecrur سُوَر'un ikinci sıfatı", None, None),
  '34:13:11': ('GEN', 'kesin', "na't: وَقُدُورٍ رَّاسِيَٰتٍ — قُدُور (مِن مَّحَٰرِيبَ'e ma'tûf, mecrur) sıfatı", None, None),
  '71:25:2':  ('GEN', 'kesin', "مِّمَّا = مِن + مَا (zâide); خَطِيٓـَٰٔتِهِمْ مِن ile mecrur", None, None),
  '51:1:1':   ('GEN', 'kesin', "kasem vâvı (و) harf-i cer; muksemun bih mecrur (morph و'yi CONJ etiketliyor)", None, None),
  # ---------------- Tür 1 — ACC, gerekçe elle
  '9:57:5':   ('ACC', 'kesin', "ma'tûf (أَوْ): لَوْ يَجِدُونَ مَلْجَـًٔا أَوْ مَغَٰرَٰتٍ — مَلْجَأً (يَجِدُونَ'un mef'ûlü, tenvinli mansub) üzerine", None, None),
  '9:68:4':   ('ACC', 'kesin', "ma'tûf: وَعَدَ ٱللَّهُ ٱلْمُنَٰفِقِينَ وَٱلْمُنَٰفِقَٰتِ — وَعَدَ'nin birinci mef'ûlü üzerine", None, None),
  '9:72:4':   ('ACC', 'kesin', "ma'tûf: وَعَدَ ٱللَّهُ ٱلْمُؤْمِنِينَ وَٱلْمُؤْمِنَٰتِ — وَعَدَ'nin birinci mef'ûlü üzerine", None, None),
  '9:72:5':   ('ACC', 'kesin', "وَعَدَ'nin ikinci mef'ûlü: وَعَدَ ... جَنَّٰتٍ", None, None),
  '16:16:1':  ('ACC', 'kesin', "ma'tûf: 16:15 وَأَلْقَىٰ فِى ٱلْأَرْضِ رَوَٰسِىَ ... وَأَنْهَٰرًا وَسُبُلًا üzerine (ya da mahzûf جَعَلَ'in mef'ûlü); iki tahlilde de mansub", None, None),
  '33:50:17': ('ACC', 'kesin', "ma'tûf: إِنَّآ أَحْلَلْنَا لَكَ أَزْوَٰجَكَ ... وَبَنَاتِ عَمِّكَ — أَزْوَاج (أَحْلَلْنَا'nın mef'ûlü) üzerine", None, None),
  '33:50:19': ('ACC', 'kesin', "ma'tûf: أَحْلَلْنَا لَكَ أَزْوَٰجَكَ ... وَبَنَاتِ عَمَّٰتِكَ — أَزْوَاج üzerine", None, None),
  '33:50:21': ('ACC', 'kesin', "ma'tûf: أَحْلَلْنَا لَكَ أَزْوَٰجَكَ ... وَبَنَاتِ خَالِكَ — أَزْوَاج üzerine", None, None),
  '33:50:23': ('ACC', 'kesin', "ma'tûf: أَحْلَلْنَا لَكَ أَزْوَٰجَكَ ... وَبَنَاتِ خَٰلَٰتِكَ — أَزْوَاج üzerine", None, None),
  '9:99:14':  ('ACC', 'kesin', "ma'tûf: يَتَّخِذُ مَا يُنفِقُ قُرُبَٰتٍ ... وَصَلَوَٰتِ ٱلرَّسُولِ — قُرُبَات (ikinci mef'ûl) üzerine; مَا يُنفِقُ üzerine atıf tahlilinde de mansub", None, None),
  '22:72:5':  ('ACC', 'kesin', "hâl: تُتْلَىٰ عَلَيْهِمْ ءَايَٰتُنَا بَيِّنَٰتٍ — marife ءَايَات'tan nekre hâl (sıfat olamaz)", None, None),
  '34:43:5':  ('ACC', 'kesin', "hâl: تُتْلَىٰ عَلَيْهِمْ ءَايَٰتُنَا بَيِّنَٰتٍ — marife ءَايَات'tan nekre hâl", None, None),
  '45:25:5':  ('ACC', 'kesin', "hâl: تُتْلَىٰ عَلَيْهِمْ ءَايَٰتُنَا بَيِّنَٰتٍ — marife ءَايَات'tan nekre hâl", None, None),
  '46:7:5':   ('ACC', 'kesin', "hâl: تُتْلَىٰ عَلَيْهِمْ ءَايَٰتُنَا بَيِّنَٰتٍ — marife ءَايَات'tan nekre hâl", None, None),
  '28:36:5':  ('ACC', 'kesin', "hâl: جَآءَهُم مُّوسَىٰ بِـَٔايَٰتِنَا بَيِّنَٰتٍ — marife ءَايَات'tan nekre hâl (harf-i cerin etkisi hâle geçmez)", None, None),
  '17:21:9':  ('ACC', 'kesin', "temyiz: وَلَلْءَاخِرَةُ أَكْبَرُ دَرَجَٰتٍ وَأَكْبَرُ تَفْضِيلًا — أَكْبَرُ haber (merfû, muzâf değil); paralel تَفْضِيلًا da temyiz", None, None),
  '16:79:5':  ('ACC', 'kesin', "hâl: إِلَى ٱلطَّيْرِ مُسَخَّرَٰتٍ — marife ٱلطَّيْر'den hâl", None, None),
  '24:41:12': ('ACC', 'kesin', "hâl: وَٱلطَّيْرُ صَٰٓفَّٰتٍ — marife ٱلطَّيْر'den hâl", None, None),
  '50:10:2':  ('ACC', 'kesin', "hâl: وَٱلنَّخْلَ بَاسِقَٰتٍ — marife ٱلنَّخْل'den hâl", None, None),
  '22:16:3':  ('ACC', 'kesin', "hâl: أَنزَلْنَٰهُ ءَايَٰتٍۭ بَيِّنَٰتٍ — mef'ûl zamirinden hâl", None, None),
  '35:8:20':  ('ACC', 'kesin', "mef'ûlün leh ya da hâl: فَلَا تَذْهَبْ نَفْسُكَ عَلَيْهِمْ حَسَرَٰتٍ — iki tahlilde de mansub", None, None),
  '12:76:26': ('ACC', 'kesin', "نَرْفَعُ دَرَجَٰتٍ مَّن نَّشَآءُ — mef'ûl / zarf / temyiz tahlillerinin hepsinde mansub", None, None),
  '43:32:16': ('ACC', 'kesin', "وَرَفَعْنَا بَعْضَهُمْ فَوْقَ بَعْضٍ دَرَجَٰتٍ — hâl / temyiz / nez'ü'l-hâfıd tahlillerinin hepsinde mansub", None, None),
  '25:70:12': ('ACC', 'kesin', "يُبَدِّلُ ٱللَّهُ سَيِّـَٔاتِهِمْ حَسَنَٰتٍ — ikinci mef'ûl", None, None),
  '40:45:3':  ('ACC', 'kesin', "فَوَقَىٰهُ ٱللَّهُ سَيِّـَٔاتِ مَا مَكَرُوا۟ — وَقَى'nin ikinci mef'ûlü", None, None),
  '9:99:11':  ('ACC', 'kesin', "يَتَّخِذُ مَا يُنفِقُ قُرُبَٰتٍ — اتَّخَذَ'nin ikinci mef'ûlü", None, None),
  '33:4:15':  ('ACC', 'kesin', "مَا جَعَلَ أَزْوَٰجَكُمُ ٱلَّٰٓـِٔى تُظَٰهِرُونَ مِنْهُنَّ أُمَّهَٰتِكُمْ — جَعَلَ'in ikinci mef'ûlü", None, None),
  '14:23:6':  ('ACC', 'kesin', "وَأُدْخِلَ ٱلَّذِينَ ... جَنَّٰتٍ — ikinci mef'ûl ya da nez'ü'l-hâfıd (mekân); iki tahlilde de mansub", None, None),
  '22:14:8':  ('ACC', 'kesin', "يُدْخِلُ ٱلَّذِينَ ... جَنَّٰتٍ — ikinci mef'ûl / nez'ü'l-hâfıd; mansub", None, None),
  '22:23:8':  ('ACC', 'kesin', "يُدْخِلُ ٱلَّذِينَ ... جَنَّٰتٍ — ikinci mef'ûl / nez'ü'l-hâfıd; mansub", None, None),
  '47:12:8':  ('ACC', 'kesin', "يُدْخِلُ ٱلَّذِينَ ... جَنَّٰتٍ — ikinci mef'ûl / nez'ü'l-hâfıd; mansub", None, None),
  '48:5:4':   ('ACC', 'kesin', "لِّيُدْخِلَ ٱلْمُؤْمِنِينَ وَٱلْمُؤْمِنَٰتِ جَنَّٰتٍ — ikinci mef'ûl / nez'ü'l-hâfıd; mansub", None, None),
  '48:17:18': ('ACC', 'kesin', "يُدْخِلْهُ جَنَّٰتٍ — ikinci mef'ûl / nez'ü'l-hâfıd; mansub", None, None),
  '16:45:4':  ('ACC', 'kesin', "مَكَرُوا۟ ٱلسَّيِّـَٔاتِ — mahzûf mef'ûl mutlakın sıfatı ya da (أَمِنَ ile) mef'ûl; iki tahlilde de mansub", None, None),
  '34:11:3':  ('ACC', 'kesin', "أَنِ ٱعْمَلْ سَٰبِغَٰتٍ — mahzûf mevsûfun (دُرُوعًا) sıfatı, mef'ûl", None, None),
  '25:10:10': ('ACC', 'kesin', "جَعَلَ لَكَ خَيْرًا مِّن ذَٰلِكَ جَنَّٰتٍ — خَيْرًا'dan bedel", None, None),
  # ---------------- Tür 1 — tartışmalı
  '72:23:5':  ('ACC', 'tartismali', "ma'tûf: إِلَّا بَلَٰغًا مِّنَ ٱللَّهِ وَرِسَٰلَٰتِهِۦ — بَلَاغًا (müstesnâ, mansub) üzerine: 'Allah'tan tebliğ ve O'nun risaletleri(ni tebliğ)'",
               'GEN', "ma'tûf: مِّنَ ٱللَّهِ'deki lafzatullah üzerine: 'Allah'tan ve O'nun risaletlerinden (gelen) tebliğ' — mevcut etiket bu tahlile uyar"),
  '12:43:15': ('ACC', 'tartismali', "na't: وَأُخَرَ يَابِسَٰتٍ — أُخَر, سَبْعَ (أَرَىٰ'nın mef'ûlü) üzerine ma'tûf ise ('ve yedi başka kuru') mansub",
               'GEN', "na't: أُخَر, سُنۢبُلَٰتٍ üzerine ma'tûf ise mecrur — mevcut etiket bu tahlile uyar"),
}
# kasem atıfları (Tür 1): mevcut GEN doğru
for _k in ('37:2:1', '37:3:1', '51:2:1', '51:3:1', '51:4:1', '77:2:1', '77:3:1', '77:4:1', '77:5:1',
           '79:2:1', '79:3:1', '79:4:1', '79:5:1', '100:2:1', '100:3:1'):
    ELLE[_k] = ('GEN', 'kesin', KASEM, None, None)

ELLE.update({
  # ---------------- Tür 2 (gayr-i munsarif) — mevcut GEN doğru, kural yanlış (bedel / atf-ı beyan)
  '2:102:22': ('GEN', 'kesin', "bedel: عَلَى ٱلْمَلَكَيْنِ ... هَٰرُوتَ — ٱلْمَلَكَيْنِ'den bedel, fetha ile mecrur", None, None),
  '2:102:23': ('GEN', 'kesin', "ma'tûf: هَٰرُوتَ (ٱلْمَلَكَيْنِ'den bedel, mecrur) üzerine", None, None),
  '2:133:20': ('GEN', 'kesin', "bedel: إِلَٰهَ ءَابَآئِكَ إِبْرَٰهِۦمَ — ءَابَاء'dan bedel, fetha ile mecrur", None, None),
  '2:133:21': ('GEN', 'kesin', "ma'tûf: إِبْرَٰهِيمَ (ءَابَاء'dan bedel, mecrur) üzerine", None, None),
  '2:133:22': ('GEN', 'kesin', "ma'tûf: إِبْرَٰهِيمَ (ءَابَاء'dan bedel, mecrur) üzerine", None, None),
  '5:27:5':   ('GEN', 'kesin', "muzâfun ileyh: نَبَأَ ٱبْنَىْ ءَادَمَ — ٱبْنَىْ ikil, nunu düşmüş muzâf", None, None),
  '6:74:5':   ('GEN', 'kesin', "bedel / atf-ı beyan: لِأَبِيهِ ءَازَرَ — أَبِيه mecrur; fetha ile mecrur", None, None),
  '7:142:15': ('GEN', 'kesin', "bedel: لِأَخِيهِ هَٰرُونَ — أَخِيه mecrur", None, None),
  '22:78:17': ('GEN', 'kesin', "bedel: مِّلَّةَ أَبِيكُمْ إِبْرَٰهِيمَ — أَبِيكُم mecrur (muzâfun ileyh)", None, None),
  '12:38:5':  ('GEN', 'kesin', "ma'tûf: إِبْرَٰهِيمَ (ءَابَآءِىٓ'den bedel, mecrur) üzerine", None, None),
  '12:38:6':  ('GEN', 'kesin', "ma'tûf: إِبْرَٰهِيمَ (ءَابَآءِىٓ'den bedel, mecrur) üzerine", None, None),
  '85:18:1':  ('GEN', 'kesin', "bedel: 85:17 حَدِيثُ ٱلْجُنُودِ → فِرْعَوْنَ — ٱلْجُنُود muzâfun ileyh, mecrur", None, None),
  '85:18:2':  ('GEN', 'kesin', "ma'tûf: فِرْعَوْنَ (ٱلْجُنُود'dan bedel, mecrur) üzerine", None, None),
  '89:7:1':   ('GEN', 'kesin', "bedel / atf-ı beyan: 89:6 بِعَادٍ → إِرَمَ (mecrur)", None, None),
  '12:6:21':  ('GEN', 'kesin', "ma'tûf: عَلَىٰٓ أَبَوَيْكَ مِن قَبْلُ إِبْرَٰهِيمَ وَإِسْحَٰقَ — إِبْرَاهِيم, أَبَوَيْك'ten bedel (قَبْلُ muzâf değil, damme üzere mebnî)", None, None),
  '12:6:20':  ('GEN', 'kesin', "bedel: عَلَىٰٓ أَبَوَيْكَ ... إِبْرَٰهِيمَ — أَبَوَيْك (عَلَى ile mecrur) bedeli; قَبْلُ damme üzere mebnî, muzâf değil", None, None),
  # ---------------- Tür 2 — mevcut ACC yanlış, GEN kesin (kural ya yanlış gerekçe ya yanlış sonuç verdi)
  '12:38:4':  ('GEN', 'kesin', "bedel: مِلَّةَ ءَابَآءِىٓ إِبْرَٰهِيمَ — ءَابَاء (muzâfun ileyh, mecrur) bedeli; aynı ayette ma'tûfları وَإِسْحَٰقَ وَيَعْقُوبَ GEN etiketli", None, None),
  '12:20:4':  ('GEN', 'kesin', "bedel: بِثَمَنٍۭ بَخْسٍ دَرَٰهِمَ مَعْدُودَةٍ — ثَمَن (بِ ile mecrur) bedeli; sıfatı مَعْدُودَةٍ kesreli", None, None),
  '26:48:3':  ('GEN', 'kesin', "ma'tûf: رَبِّ مُوسَىٰ وَهَٰرُونَ — مُوسَى muzâfun ileyh (7:122 aynı dizge GEN etiketli)", None, None),
  '28:3:6':   ('GEN', 'kesin', "ma'tûf: مِن نَّبَإِ مُوسَىٰ وَفِرْعَوْنَ — مُوسَى muzâfun ileyh", None, None),
  '37:46:1':  ('GEN', 'kesin', "na't: 37:45 بِكَأْسٍ مِّن مَّعِينٍۭ → بَيْضَآءَ — كَأْس (بِ ile mecrur) sıfatı, fetha ile mecrur", None, None),
  '12:46:15': ('GEN', 'kesin', "ma'tûf: فِى سَبْعِ بَقَرَٰتٍ ... وَسَبْعِ سُنۢبُلَٰتٍ خُضْرٍ وَأُخَرَ — سُنۢبُلَات'a da سَبْع'e de (ikisi de mecrur) atıfta GEN", None, None),
  # ---------------- Tür 2 — mevcut GEN yanlış, ACC kesin (gerekçe elle)
  '21:85:2':  ('ACC', 'kesin', "ma'tûf: وَإِسْمَٰعِيلَ وَإِدْرِيسَ وَذَا ٱلْكِفْلِ — ذَا elifle mansub; إِسْمَاعِيل ACC (mahzûf ٱذْكُرْ ya da 21:76 نُوحًا'ya atıf)", None, None),
  '53:20:1':  ('ACC', 'kesin', "ma'tûf: أَفَرَءَيْتُمُ ٱللَّٰتَ وَٱلْعُزَّىٰ وَمَنَوٰةَ — ٱللَّات (رَأَيْتُم'ün mef'ûlü) üzerine", None, None),
  '14:29:1':  ('ACC', 'kesin', "bedel: 14:28 دَارَ ٱلْبَوَارِ (أَحَلُّوا۟'nun ikinci mef'ûlü) → جَهَنَّمَ; ya da iştiğal (يَصْلَوْنَهَا) — iki tahlilde de mansub", None, None),
  '38:56:1':  ('ACC', 'kesin', "bedel: 38:55 لَشَرَّ مَـَٔابٍ (inne'nin ismi) → جَهَنَّمَ; ya da iştiğal (يَصْلَوْنَهَا) — iki tahlilde de mansub", None, None),
  '27:36:3':  ('ACC', 'kesin', "فَلَمَّا جَآءَ سُلَيْمَٰنَ — جَاءَ'nin mef'ûlü (fâil: elçi, müstetir zamir)", None, None),
  '21:78:1':  ('ACC', 'kesin', "ma'tûf: 21:76 وَنُوحًا إِذْ نَادَىٰ üzerine (ya da mahzûf ٱذْكُرْ'un mef'ûlü); iki tahlilde de mansub", None, None),
  '21:78:2':  ('ACC', 'kesin', "ma'tûf: دَاوُۥدَ (mansub) üzerine", None, None),
  '21:83:1':  ('ACC', 'kesin', "ma'tûf: 21:76 وَنُوحًا üzerine (ya da mahzûf ٱذْكُرْ'un mef'ûlü); iki tahlilde de mansub", None, None),
  '29:39:1':  ('ACC', 'kesin', "ma'tûf: 29:38 وَعَادًا وَثَمُودَا۟ (mansub) üzerine; aynı ayette وَفِرْعَوْنَ وَهَٰمَٰنَ ACC etiketli", None, None),
  '38:41:3':  ('ACC', 'kesin', "bedel: وَٱذْكُرْ عَبْدَنَآ أَيُّوبَ — عَبْدَنَا (ٱذْكُرْ'un mef'ûlü) bedeli", None, None),
  '38:45:4':  ('ACC', 'kesin', "ma'tûf: إِبْرَٰهِيمَ (عِبَٰدَنَآ'dan bedel, ACC) üzerine", None, None),
  '38:45:5':  ('ACC', 'kesin', "ma'tûf: إِبْرَٰهِيمَ (عِبَٰدَنَآ'dan bedel, ACC) üzerine", None, None),
  '39:23:7':  ('ACC', 'kesin', "na't: كِتَٰبًا مُّتَشَٰبِهًا مَّثَانِىَ — كِتَابًا (mansub) sıfatı; mevcut NOM etiketi fetha yüzeyiyle de çelişiyor", None, None),
  # ---------------- Tür 2 — mevcut ACC doğru, kural yanlış
  '6:86:1':   ('ACC', 'kesin', "ma'tûf: 6:84-85 هَدَيْنَا'nın mef'ûlleri (دَاوُۥدَ ... وَإِلْيَاسَ) üzerine; aynı dizide وَلُوطًا tenvinli mansub", None, None),
  '9:83:21':  ('ACC', 'kesin', "zarf: بِٱلْقُعُودِ أَوَّلَ مَرَّةٍ — zaman zarfı, mansub (sıfat değil)", None, None),
  '18:54:12': ('ACC', 'kesin', "كَانَ'nin haberi: وَكَانَ ٱلْإِنسَٰنُ أَكْثَرَ شَىْءٍ جَدَلًا", None, None),
  '21:85:1':  ('ACC', 'kesin', "mahzûf ٱذْكُرْ'un mef'ûlü ya da 21:76 نُوحًا'ya atıf; aynı dizide ذَا ٱلْكِفْلِ elifle mansub", None, None),
  '27:76:8':  ('ACC', 'kesin', "يَقُصُّ'un mef'ûlü: يَقُصُّ عَلَىٰ بَنِىٓ إِسْرَٰٓءِيلَ أَكْثَرَ ٱلَّذِى", None, None),
  '29:16:1':  ('ACC', 'kesin', "ma'tûf: 29:14 أَرْسَلْنَا نُوحًا üzerine (ya da mahzûf ٱذْكُرْ'un mef'ûlü)", None, None),
  '40:46:12': ('ACC', 'kesin', "أَدْخِلُوٓا۟'nun ikinci mef'ûlü: أَدْخِلُوٓا۟ ءَالَ فِرْعَوْنَ أَشَدَّ ٱلْعَذَابِ", None, None),
  '43:33:15': ('ACC', 'kesin', "ma'tûf: لَّجَعَلْنَا ... سُقُفًا مِّن فِضَّةٍ وَمَعَارِجَ — سُقُفًا (mef'ûl) üzerine", None, None),
  '21:48:4':  ('ACC', 'kesin', "ma'tûf: ءَاتَيْنَا مُوسَىٰ وَهَٰرُونَ ٱلْفُرْقَانَ — مُوسَى birinci mef'ûl (morph مُوسَى'yi NOM etiketliyor; çerçeve dışı, ek gözlem)", None, None),
  '61:12:10': ('ACC', 'kesin', "ma'tûf: يُدْخِلْكُمْ جَنَّٰتٍ ... وَمَسَٰكِنَ طَيِّبَةً — جَنَّات (mansub) üzerine; sıfatı طَيِّبَةً tenvinli mansub", None, None),
  '66:12:1':  ('ACC', 'kesin', "ma'tûf: 66:11 ضَرَبَ ٱللَّهُ مَثَلًا ... ٱمْرَأَتَ فِرْعَوْنَ üzerine", None, None),
  '4:135:7':  ('ACC', 'kesin', "كُونُوا۟'nun ikinci haberi ya da hâl: كُونُوا۟ قَوَّٰمِينَ بِٱلْقِسْطِ شُهَدَآءَ لِلَّهِ", None, None),
  '39:43:6':  ('ACC', 'kesin', "ٱتَّخَذُوا۟'nun mef'ûlü: أَمِ ٱتَّخَذُوا۟ مِن دُونِ ٱللَّهِ شُفَعَآءَ", None, None),
  # ---------------- Tür 2 — tartışmalı
  '11:71:9':  ('ACC', 'tartismali', "mahzûf fiilin mef'ûlü: وَمِن وَرَآءِ إِسْحَٰقَ يَعْقُوبَ — 've İshak'ın ardından Yakub'u (müjdeledik / bağışladık)'",
               'GEN', "إِسْحَاق üzerine ma'tûf (araya câr-mecrur girdiği için Basra nahvinde zayıf sayılan tahlil) — mevcut etiket bu tahlile uyar"),
  '12:43:14': ('ACC', 'tartismali', "ma'tûf: أَرَىٰ سَبْعَ بَقَرَٰتٍ ... وَسَبْعَ سُنۢبُلَٰتٍ خُضْرٍ وَأُخَرَ — سَبْعَ (mef'ûl) üzerine ('ve yedi başka')",
               'GEN', "ma'tûf: سُنۢبُلَٰتٍ (muzâfun ileyh, mecrur) üzerine — mevcut NOM etiketi iki tahlille de uyuşmaz (fetha yüzeyi ref' olamaz)"),
  # C-C2 (denetim rapor_evre0_BC_2): 2:200 ve 4:77 aynı yapı — كَ + mastar + أَوْ أَشَدَّ + temyiz. Morph etiketine bakılmadan,
  # yalnız sözdizimden yeniden tahlil edildi; iki vakaya TEK eğilim: ACC.
  # Gerekçe: (1) كَ-öbeği (كَذِكْرِكُمْ / كَخَشْيَةِ ٱللَّهِ) mahzûf mastarın sıfatı ya da hâl olarak mahallen mansubdur; أَشَدَّ bu
  # öbeğin mahalline ma'tûftur → mansub. (2) أَشَدَّ'yı كَ'nin mecruru olan mastara (ذِكْر / خَشْيَة) atfetmek, ardından gelen temyizle
  # (ذِكْرًا / خَشْيَةً) 'zikirce daha şiddetli zikir' gibi aynı adı kendi kendine temyiz ettirir; bu yüzden zayıf. (3) GEN'in tutarlı
  # tek savunulabilir biçimi 2:200'de كُم zamirine (mastarın muzâfun ileyhine) atıftır ('atalarını anan ya da onlardan daha şiddetle
  # anan kimsenin anması gibi'); bu, câr tekrarlanmadan zamire atıf olduğu için Basra nahvinde zayıf; 4:77'de de aynı (ٱللَّه'a atıf
  # anlamsız düştüğünden GEN ancak خَشْيَة'ya atıfla, yukarıdaki (2) sorunuyla kurulur).
  '2:200:9':  ('ACC', 'tartismali', "كَذِكْرِكُمْ öbeği mahzûf mastarın sıfatı (ذِكْرًا كَذِكْرِكُمْ) / hâl, mahallen mansub; أَشَدَّ bu mahalle ma'tûf → mansub; ذِكْرًا temyiz. 4:77 ile aynı yapı, aynı eğilim",
               'GEN', "atıf: كُم zamirine (ذِكْر'in muzâfun ileyhine) ya da ذِكْر'e — fetha ile mecrur; zamire atıf câr tekrarlanmadan (Basra'da zayıf), ذِكْر'e atıf temyizle çakışır"),
  '4:77:25':  ('ACC', 'tartismali', "كَخَشْيَةِ ٱللَّهِ öbeği mahzûf mastarın sıfatı (خَشْيَةً كَخَشْيَةِ ٱللَّهِ) / hâl, mahallen mansub; أَشَدَّ bu mahalle ma'tûf → mansub; خَشْيَةً temyiz. 2:200 ile aynı yapı, aynı eğilim",
               'GEN', "atıf: خَشْيَة'ya (كَ ile mecrur) — fetha ile mecrur; ardından gelen temyiz خَشْيَةً ile çakışır"),
  '10:61:34': ('ACC', 'tartismali', "لَا nâfiye li'l-cins ismi: وَلَآ أَصْغَرَ مِن ذَٰلِكَ — fetha üzere mebnî, mahallen mansub — mevcut etiket",
               'GEN', "ma'tûf: مِن مِّثْقَالِ ذَرَّةٍ'deki مِثْقَال'e lafzen atıf, fetha ile mecrur"),
  '10:61:38': ('ACC', 'tartismali', "لَا nâfiye li'l-cins ismi: وَلَآ أَكْبَرَ إِلَّا فِى كِتَٰبٍ — fetha üzere mebnî, mahallen mansub — mevcut etiket",
               'GEN', "ma'tûf: مِن مِّثْقَالِ ذَرَّةٍ'deki مِثْقَال'e lafzen atıf, fetha ile mecrur"),
  '58:7:30':  ('ACC', 'tartismali', "لَا nâfiye li'l-cins ismi: وَلَآ أَدْنَىٰ مِن ذَٰلِكَ وَلَآ أَكْثَرَ — fetha üzere mebnî, mahallen mansub — mevcut etiket",
               'GEN', "ma'tûf: مَا يَكُونُ مِن نَّجْوَىٰ'deki نَجْوَى'ya lafzen atıf (مِن zâide ile mecrur), fetha ile mecrur"),
})

# ================================================================ karar kurucu
KURAL_KAYNAK = {
    'R1_bitisik_cer': 'kural R1 (bitişik harf-i cer); tek tek okunmadı, örneklemle denetlendi',
    'R3_cer': 'kural R3 (ayrı harf-i cer doğrudan önde); tek tek okunmadı, örneklemle denetlendi',
    'R4_izafet': 'kural R4 (izafet) + liste tümüyle elle okundu',
    'R5_sifat': 'kural R5 (sıfat) + liste tümüyle elle okundu',
    'R2_atif': 'kural R2 (atıf) + liste tümüyle elle okundu',
    'R6_nasb': 'kural R6 (cer amili yok → nasb) + liste tümüyle elle okundu',
}

NAKIS_KOK = {N(x) for x in ('كون', 'ظلل', 'صير', 'صبح', 'مسي', 'بيت', 'ليس', 'زيل', 'برح', 'فتأ', 'دوم')}

def oto_gerekce(s, a, wi, r):
    k = r['kural']; kel = AYET[(s, a)][wi]
    if k == 'R1_bitisik_cer': return 'harf-i cer (bitişik %s) ile mecrur' % r['amil']
    if k == 'R3_cer': return 'harf-i cer %s ile mecrur%s' % (r['amil'], ' (önceki ayetin sonunda)' if r.get('ayet_disi') else '')
    if k == 'R4_izafet': return 'muzâfun ileyh (muzâf %s)' % r['amil']
    if k == 'R5_sifat': return "na't: mevsûf %s ile uyumlu → %s" % (r['amil'], r['hal'])
    if k == 'R2_atif': return r['ayrinti']
    if k == 'R6_nasb':
        am = r['amil']
        emph = any(x.has('EMPH') for x in kel[:govde(kel)])
        if am.startswith('inne'):
            return '%s ismi%s' % (am.split()[-1], ' (haberden sonra gelen muahhar isim, lâm-ı müzahlaka)' if emph else '')
        onc = onceki(s, a, wi)
        if onc and (onc[0], onc[1]) == (s, a) and any(x.has('RES') or x.has('EXP') for x in kel_al(onc)):
            return "nasb: istisna (إِلَّا'dan sonra müstesnâ)"
        if am.startswith('fiil'):
            # en yakın fiil segmentini bul; nâkıs fiil ise haber
            k = onc
            while k is not None and (k[0], k[1]) == (s, a):
                vs = [x for x in kel_al(k) if x.pos == 'V']
                if vs:
                    if N(vs[0].val('ROOT')) in NAKIS_KOK or N(vs[0].val('LEM')) == N('لَيْسَ'):
                        return "nasb: nâkıs fiilin haberi (%s)" % vs[0].ar
                    break
                k = onceki(*k)
            return "nasb: fiilin mef'ûlü (amil %s)" % am.split()[-1]
        return 'nasb konumu: cer amili yok'
    return r['ayrinti']

def karar_kur():
    t1, env1, dis1 = tur1_cerceve()
    t2, sin2, bil2 = tur2_cerceve()
    cerceve_adr = set()
    kay = []
    for tur, lst in (('968', t1), ('1038', t2)):
        for (s, a, wi) in lst:
            kel = AYET[(s, a)][wi]; sg = kel[govde(kel)]
            adr = '%d:%d:%d' % (s, a, wi+1); cerceve_adr.add(adr)
            r = coz(s, a, wi)
            if adr in ELLE:
                hal, sinif, ger, h2, g2 = ELLE[adr]
                kaynak = 'elle tahlil (ayet metni okunarak); kural sonucu %s [%s]' % (r['hal'], r['kural'])
            else:
                hal, sinif, ger, h2, g2 = r['hal'], 'kesin', oto_gerekce(s, a, wi, r), None, None
                assert hal in ('ACC', 'GEN'), ('elle karar gerekli', adr, r)
                kaynak = KURAL_KAYNAK[r['kural']]
            if sinif == 'tartismali': cls = 'tartismali'
            elif hal == sg.case: cls = 'dogru'
            else: cls = 'kesin'
            rec = OrderedDict([
                ('tur', tur), ('adres', adr), ('morph_adres', sg.adr), ('segment', N(sg.ar)),
                ('lemma', N(sg.val('LEM'))), ('mevcut', sg.case), ('onerilen', hal), ('sinif', cls),
                ('gerekce', ger), ('kural', r['kural']), ('kaynak', kaynak)])
            if tur == '1038': rec['gm_sinif'] = gm_sinif(sg, kel) or 'gen_etiketli_sinif_disi'
            if cls == 'tartismali':
                rec['ikinci_tahlil'] = OrderedDict([('hal', h2), ('gerekce', g2)])
                rec['egilim'] = hal
                rec['onerilen'] = hal if hal != sg.case else sg.case
                rec['mevcut_kesin_yanlis'] = sg.case not in (hal, h2)
            if sg.has('PN'): rec['pn'] = True
            kay.append(rec)
    eksik = sorted(set(ELLE) - cerceve_adr)
    assert not eksik, ('ELLE anahtarı çerçevede yok', eksik)
    return kay, dict(t1=len(t1), t2=len(t2), env1=env1, dis1=dis1, sin2=sin2, bil2=bil2)

# ================================================================ ek gözlemler (çerçeve dışı; "aranırken bulundu")
def ek_gozlemler():
    """(i) -ات tokeni damme ile bitip GEN etiketli (ref' konumu); (ii) fetha ile bitip NOM etiketli, gayr-i munsarif sınıfı dışı ad."""
    g1 = []; g2 = []
    for (s, a), kl in AYET.items():
        for wi, kel in enumerate(kl):
            g = govde(kel); sg = kel[g]
            if sg.pos != 'N': continue
            ok, _ = salim_muennes(sg)
            h = son_hareke(sg.ar)
            if ok and sg.case == 'GEN' and h in ('u', 'un'):
                g1.append(OrderedDict([('adres', '%d:%d:%d' % (s, a, wi+1)), ('morph_adres', sg.adr), ('segment', N(sg.ar)),
                                       ('mevcut', 'GEN'), ('onerilen', 'NOM'), ('not', 'damme yüzeyi; ' + pencere(s, a, wi, 3))]))
            if sg.case == 'NOM' and h == 'a' and not det_var(kel) and not zamir_ekli(kel) and not sg.has('INDEF') \
               and not (sg.has('PRON') or sg.has('DEM') or sg.has('REL')) and not sesli_cogul_ikil(sg) and not gm_sinif(sg, kel):
                g2.append(OrderedDict([('adres', '%d:%d:%d' % (s, a, wi+1)), ('morph_adres', sg.adr), ('segment', N(sg.ar)),
                                       ('mevcut', 'NOM'), ('not', pencere(s, a, wi, 3))]))
    return g1, g2

# Fetha + NOM ek gözlemleri için elle not (öneri değil, bilgi)
EK_NOM_NOT = {
  '8:65:10': "عِشْرُونَ — nun fethası, i'râb harekesi değil; NOM doğru (ek gözlemden düşer)",
  '10:41:9': "بَرِيٓـُٔونَ — sâlim çoğul nunu; NOM doğru",
  '27:66:14': "عَمُونَ — sâlim çoğul nunu; NOM doğru",
  '15:2:1': "رُّبَمَا — رُبَّ harfi; etiket ayrı konu",
  '18:18:6': "ذَاتَ ٱلْيَمِينِ — zarf, mansub; NOM etiketi yanlış görünüyor (ayrı borç)",
  '18:18:8': "وَذَاتَ ٱلشِّمَالِ — zarfa ma'tûf, mansub; NOM etiketi yanlış görünüyor (ayrı borç)",
  '27:60:13': "حَدَآئِقَ ذَاتَ بَهْجَةٍ — mansub حَدَائِق sıfatı; NOM etiketi yanlış görünüyor (ayrı borç)",
  '33:30:1': "يَٰنِسَآءَ ٱلنَّبِىِّ — muzâf münâdâ, mansub; NOM etiketi yanlış görünüyor (ayrı borç)",
  '55:33:1': "يَٰمَعْشَرَ ٱلْجِنِّ — muzâf münâdâ, mansub; NOM etiketi yanlış görünüyor (ayrı borç)",
}
ELLE.update({
  '43:16:5':  ('ACC', 'kesin', "أَمِ ٱتَّخَذَ مِمَّا يَخْلُقُ بَنَاتٍ — ٱتَّخَذَ'nin mef'ûlü (يَخْلُقُ sıla fiilidir, amil değil)", None, None),
  '24:13:5':  ('GEN', 'kesin', "muzâfun ileyh (temyiz): بِأَرْبَعَةِ شُهَدَآءَ — sayı muzâf, fetha ile mecrur; 24:4 aynı dizge GEN etiketli", None, None),
})

# ================================================================ örneklem (tohumlu 15)
ORNEKLEM_TOHUM = 20261208
TARIH = '2026-12-08'   # tarama tarihi (sabit)
def orneklem(kay):
    havuz = sorted(kay, key=lambda r: (r['tur'], tuple(map(int, r['adres'].split(':')))))
    return random.Random(ORNEKLEM_TOHUM).sample(havuz, 15)

if __name__ == '__main__' and '--orneklem' in sys.argv:
    kay, _ = karar_kur()
    for r in orneklem(kay):
        s, a, w = map(int, r['adres'].split(':'))
        print(r['tur'], r['adres'], r['segment'], r['mevcut'], '→', r['onerilen'], r['sinif'], '|', ayet_metni(s, a))
        print('      gerekçe:', r['gerekce'])

# Örneklemin elle doğrulaması (dilbilimci, 2026-12-08; ayet metni okunarak). adres -> (elle hal, not)
ORNEKLEM_ELLE = {
  '26:57:3':  ('GEN', "مِّن جَنَّٰتٍ وَعُيُونٍ — harf-i cer"),
  '17:59:12': ('ACC', "وَءَاتَيْنَا ثَمُودَ ٱلنَّاقَةَ — ءَاتَى'nin birinci mef'ûlü"),
  '3:35:4':   ('GEN', "ٱمْرَأَتُ عِمْرَٰنَ — muzâfun ileyh"),
  '30:25:2':  ('GEN', "وَمِنْ ءَايَٰتِهِۦٓ — harf-i cer"),
  '4:124:4':  ('GEN', "مِنَ ٱلصَّٰلِحَٰتِ — harf-i cer"),
  '60:1:8':   ('ACC', "لَا تَتَّخِذُوا۟ عَدُوِّى وَعَدُوَّكُمْ أَوْلِيَآءَ — ikinci mef'ûl"),
  '10:66:17': ('ACC', "يَدْعُونَ مِن دُونِ ٱللَّهِ شُرَكَآءَ — يَدْعُونَ'un mef'ûlü"),
  '46:7:5':   ('ACC', "ءَايَٰتُنَا بَيِّنَٰتٍ — hâl"),
  '15:75:4':  ('ACC', "إِنَّ فِى ذَٰلِكَ لَءَايَٰتٍ — inne'nin muahhar ismi"),
  '28:8:9':   ('ACC', "إِنَّ فِرْعَوْنَ — inne'nin ismi"),
  '42:53:7':  ('GEN', "مَا فِى ٱلسَّمَٰوَٰتِ — harf-i cer"),
  '27:93:5':  ('ACC', "سَيُرِيكُمْ ءَايَٰتِهِۦ — ikinci mef'ûl"),
  '29:61:5':  ('ACC', "مَّنْ خَلَقَ ٱلسَّمَٰوَٰتِ — mef'ûl"),
  '42:33:12': ('ACC', "إِنَّ فِى ذَٰلِكَ لَءَايَٰتٍ — inne'nin muahhar ismi"),
  '64:4:4':   ('GEN', "مَا فِى ٱلسَّمَٰوَٰتِ — harf-i cer"),
}

ROL = {'NOM': 'fail', 'ACC': 'meful', 'GEN': 'mecrur'}

def aktor_etkisi(kay):
    """aktor.py kuralı (NOM→fail, ACC→meful, GEN→mecrur) ile kesin düzeltmelerin aktör / rol alanlarına etkisi."""
    duz = {r['morph_adres']: r['onerilen'] for r in kay if r['sinif'] == 'kesin'}
    akt = json.load(open(os.path.join(KOK, 'tablolar', 'aktor_tablosu.json'), encoding='utf-8'))
    akt_n = {N(k): {(x[0], x[1]): set(x[2]) for x in v} for k, v in akt.items()}
    degisen = []
    hedef = sorted({(int(r['adres'].split(':')[0]), int(r['adres'].split(':')[1]), N(r['lemma']))
                    for r in kay if r['sinif'] == 'kesin' and r.get('pn')})
    for s, a, L in hedef:
        eski, yeni = set(), set()
        for kel in AYET[(s, a)]:
            for sg in kel:
                if sg.has('PN') and N(sg.val('LEM')) == L and sg.case:
                    eski.add(ROL[sg.case]); yeni.add(ROL[duz.get(sg.adr, sg.case)])
        if eski != yeni:
            tablo = akt_n.get(L, {}).get((s, a))
            degisen.append(OrderedDict([('ayet', '%d:%d' % (s, a)), ('lemma', L), ('eski', sorted(eski)), ('yeni', sorted(yeni)),
                                        ('aktor_tablosunda', tablo is not None),
                                        ('aktor_tablosu_kaydi', sorted(tablo) if tablo is not None else None)]))
    # defter irab alanı (defter2.py: NOM/ACC/GEN sayımı, ayet başına)
    ayet_d = Counter(); net = Counter()
    for r in kay:
        if r['sinif'] != 'kesin': continue
        s, a, _ = map(int, r['adres'].split(':'))
        ayet_d[(s, a)] += 1; net[r['mevcut']] -= 1; net[r['onerilen']] += 1
    # yan gözlem: defter2 irab sayımı edat ACC'lerini de sayıyor
    edat_acc = sum(1 for kl in AYET.values() for kel in kl for sg in kel if sg.pos == 'P' and sg.has('ACC'))
    return degisen, dict(ayet=len(ayet_d), net=dict(net)), edat_acc

def munsarif_kontrol():
    """Munsarif özel ad kontrolü: tenvinli PN tokenleri — yüzey (fethatan→ACC, kesratan→GEN, dammetan→NOM) ile etiket."""
    out = []; uyum = 0
    for (s, a), kl in AYET.items():
        for wi, kel in enumerate(kl):
            sg = kel[govde(kel)]
            if not sg.has('PN'): continue
            beklenen = 'ACC' if FATHATAN in sg.ar else 'GEN' if KASRATAN in sg.ar else 'NOM' if DAMMATAN in sg.ar else None
            if not beklenen: continue
            ok = beklenen == sg.case; uyum += ok
            out.append(('%d:%d:%d' % (s, a, wi+1), N(sg.ar), sg.case, beklenen, ok))
    return out, uyum

def dagilim(kay):
    """Konum gözlemi (aranırken bulundu): nasb konumundaki kesreli -ات tokenlerinde GEN etiketinin sûre aralıklarına göre sayısı."""
    nasb_gen = Counter(); nasb_acc = Counter()
    for r in kay:
        if r['tur'] == '968' and r['sinif'] == 'kesin' and r['onerilen'] == 'ACC':
            nasb_gen[int(r['adres'].split(':')[0])] += 1
    for (s, a), kl in AYET.items():
        for wi, kel in enumerate(kl):
            sg = kel[govde(kel)]
            ok, _ = salim_muennes(sg)
            if ok and sg.case == 'ACC' and son_hareke(sg.ar) in ('i', 'in'): nasb_acc[s] += 1
    araliklar = [(1, 8), (9, 50), (51, 114)]
    tab = []
    for lo, hi in araliklar:
        g = sum(v for k, v in nasb_gen.items() if lo <= k <= hi); c = sum(v for k, v in nasb_acc.items() if lo <= k <= hi)
        tab.append((lo, hi, g, c))
    return tab, sorted(nasb_gen)

# ================================================================ çıktı
MD_YOL = os.path.join(KOK, 'notlar', 'IRAB_TARAMA_968_1038.md')

def meal_al(s, a):
    d = json.load(open(MEAL, encoding='utf-8'))
    x = d.get(str(s), {}).get('%d:%d' % (s, a))
    return (N(x['ar']), x['meal']) if x else (ayet_metni(s, a), '(çalışma mealinde kayıt yok)')

def tablo_satir(i, r):
    return '| %d | %s | %s | %s | %s → **%s** | %s |' % (i, r['adres'], r['morph_adres'], r['segment'], r['mevcut'], r['onerilen'],
                                                     r['gerekce'].replace('|', '/'))

def calistir():
    kay, m = karar_kur()
    say = Counter((r['tur'], r['sinif']) for r in kay)
    S = {}
    for t, cer in (('968', m['t1']), ('1038', m['t2'])):
        S[t] = dict(cerceve=cer, kesin=say[(t, 'kesin')], tartismali=say[(t, 'tartismali')], dogru=say[(t, 'dogru')])
        S[t]['acikta'] = cer - S[t]['kesin'] - S[t]['tartismali'] - S[t]['dogru']
        assert S[t]['acikta'] == 0, S[t]
    yon = Counter((r['tur'], r['mevcut'], r['onerilen']) for r in kay if r['sinif'] == 'kesin')
    orn = orneklem(kay)
    orn_sonuc = []
    for r in orn:
        e = ORNEKLEM_ELLE.get(r['adres'])
        assert e is not None, ('örneklem elle doğrulanmamış', r['adres'])
        orn_sonuc.append(OrderedDict([('tur', r['tur']), ('adres', r['adres']), ('segment', r['segment']), ('mevcut', r['mevcut']),
                                      ('betik', r['onerilen']), ('elle', e[0]), ('uyum', e[0] == r['onerilen']), ('not', e[1])]))
    orn_uyum = sum(x['uyum'] for x in orn_sonuc)
    ters = ters_kontrol(); siz = sizinti_kontrol()
    ek1, ek2 = ek_gozlemler()
    akt, irab_etki, edat_acc = aktor_etkisi(kay)
    mk, mk_uyum = munsarif_kontrol()
    dag, dag_sure = dagilim(kay)
    betik_sha = sha(os.path.abspath(__file__)); morph_sha = sha(MORPH)
    tarih = TARIH   # sabit: çıktı yeniden üretilebilir olsun (date.today() kullanılmaz)

    meta = OrderedDict([
        ('ne', "Okuma 2 Evre 0-C — i'râb borçları tam taraması (aday 968, 1038); KARARLAR md. 85c. YALNIZ ÖNERİ; morph_duzeltme.json'a yazılmadı."),
        ('betik', 'betikler/irab_tarama.py'), ('betik_sha256', betik_sha),
        ('morph', 'veri/morph.txt'), ('morph_sha256', morph_sha), ('tarih', tarih),
        ('calistirma', 'PYTHONHASHSEED=0 python3 -B betikler/irab_tarama.py'),
        ('cerceve_tanimi', OrderedDict([
            ('968', "N gövdesi; iskelet -ات ile biter; kök harfi ت olan -ات dışlanır. FP etiketli -ات tokenleri çerçeveye girer; FP etiketi olmayan -ات tokenleri YALNIZ şu dört durumda çerçeveye ALINIR: "
                    "(c1) lemma -ة ve lemma[:-1]+ات = iskelet (رِسَالَات), (c2) MP etiketli -ات sıfat, (c3) M / MS taşımayan ACT/PASS_PCPL -ات (رَاسِيَات), (c4) yer adı عَرَفَات. "
                    "Bu dört durumdan çerçeveye giren adresler: 7:144:7 رِسَٰلَٰتِ, 34:13:11 رَّاسِيَٰتٍ, 2:198:12 عَرَفَٰتٍ. Bunların dışındaki FP'siz -ات / -اة tokenleri (ذَات، صَلَاة، مَرْضَات، حَيَاة، آتٍ، ٱللَّات …) tekildir, dışlanır. "
                    "Son i'râb harekesi kesra ya da kesra tenvin; morph etiketi GEN."),
            ('1038', "N gövdesi; harfi tarifsiz, zamir eksiz, tenvinsiz; LOC/T zarfı değil; -ين / -ون / ikil değil; 11–19 mürekkep sayı değil; son hareke fetha; "
                     "etiket GEN (sınıf şartsız) ya da etiket ACC / NOM ve gayr-i munsarif sınıfı (özel ad: tenvin ya da kesra almayan PN lemması; "
                     "أَفْعَل, فَعْلَاء / فُعَلَاء / أَفْعِلَاء, مَفَاعِل / مَفَاعِيل, فُعَل أُخَر)."),
            ('esitlik', 'çerçeve = kesin + tartismali + dogru; açıkta kalan 0 (betik assert)')])),
        ('sayimlar', S),
        ('yon', {'%s %s→%s' % k: v for k, v in sorted(yon.items())}),
        ('envanter_968', {'%s/%s' % k: v for k, v in sorted(m['env1'].items())}),
        ('envanter_968_disi', dict(m['dis1'])),
        ('sinif_1038', dict(m['sin2'])),
        ('nfc', 'Bütün dizgi karşılaştırmaları NFC; morph ham okunur, her segment NFC\'lenir. Kök anahtarı kullanılmadı (yalnız ROOT son harfi ت kontrolü).'),
        ('eslesme', "morph_duzeltme'ye ileride eşleme morph_adres ile yapılmalı; segment alanı yalnız bilgi."),
        ('orneklem', OrderedDict([('tohum', ORNEKLEM_TOHUM), ('n', 15), ('uyum', orn_uyum),
                                  ('kor', False), ('beyan', 'elle sütunu betik önerisi görüldükten sonra dolduruldu (kör değil)')])),
        ('elle_tahlil_kaydi', len(ELLE)),
        ('kaynak_notu', "Elle tahlil: dilbilimci, ayet metni okunarak. Klasik i'râb kitaplarıyla satır satır karşılaştırma yapılmadı (dış kaynak Seviye 3)."),
    ])
    J = OrderedDict([('_meta', meta)])
    for t in ('968', '1038'):
        J['tur_' + t] = OrderedDict([
            ('kesin', [r for r in kay if r['tur'] == t and r['sinif'] == 'kesin']),
            ('tartismali', [r for r in kay if r['tur'] == t and r['sinif'] == 'tartismali']),
            ('dogru', [OrderedDict([('adres', r['adres']), ('morph_adres', r['morph_adres']), ('segment', r['segment']),
                                    ('etiket', r['mevcut']), ('kural', r['kural']), ('gerekce', r['gerekce'])])
                       for r in kay if r['tur'] == t and r['sinif'] == 'dogru'])])
    J['kontroller'] = OrderedDict([
        ('orneklem', orn_sonuc),
        ('ters_968_acc_kesreli', OrderedDict([('kural_farki', len(ters)), ('elle_sonuc', 'hepsi mevcut ACC doğru (hâl, ma\'tûf, sıfat); hata 0'),
                                             ('adresler', ['%d:%d:%d' % (s, a, w+1) for s, a, w, _ in ters])])),
        ('sizinti_1038', OrderedDict([('n', len(siz)), ('adresler', ['%d:%d:%d' % (s, a, w+1) for s, a, w, _ in siz])])),
        ('munsarif_kontrol', OrderedDict([('tenvinli_pn', len(mk)), ('etiket_yuzey_uyumu', mk_uyum),
                                          ('uyumsuz', [x[0] for x in mk if not x[4]])])),
    ])
    J['etki'] = OrderedDict([('aktor_rol', akt), ('defter_irab', irab_etki), ('defter_irab_edat_acc', edat_acc)])
    J['ek_gozlem'] = OrderedDict([
        ('etiket', 'aranırken bulundu; çerçeve dışı; öneri listesine girmez'),
        ('ات_damme_GEN', ek1),
        ('fetha_NOM_sinif_disi', [dict(x, elle_not=EK_NOM_NOT.get(x['adres'], '')) for x in ek2]),
        ('dagilim', [OrderedDict([('sure', '%d–%d' % (lo, hi)), ('nasb_GEN_kesin', g), ('nasb_ACC_dogru_etiketli', c)]) for lo, hi, g, c in dag]),
    ])
    json.dump(J, open(CIKTI, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(CIKTI, 'a', encoding='utf-8').write('\n')

    # ------------------------------------------------ Markdown
    L = []; A = L.append
    A("# İ'râb borçları tam taraması — aday 968 (sâlim müennes çoğul) ve 1038 (gayr-i munsarif)")
    A('')
    A("Okuma 2 · Evre 0-C · KARARLAR md. 85c (kullanıcı: \"(c) Önce tam tarama\") · dilbilimci · %s" % tarih)
    A('')
    A("**Durum: yalnız öneri.** `veri/morph.txt` ve `tablolar/morph_duzeltme.json` değişmedi. Uygulama Seviye 3 karardır (bkz. §10 karar kartı).")
    A('')
    A("- Betik: `betikler/irab_tarama.py` (salt okur) · SHA-256 `%s`" % betik_sha)
    A("- Morph: `veri/morph.txt` · SHA-256 `%s`" % morph_sha)
    A("- Çıktı: `tablolar/irab_tarama_oneri.json` · çalıştırma: `PYTHONHASHSEED=0 python3 -B betikler/irab_tarama.py`")
    A("- Ölçüm / yorum: bu belge yalnız dil etiketi ölçümüdür; anlam yorumu yok. Kur'an'a özgülük iddiası yok.")
    A('')
    A('## 1. Özet')
    A('')
    A('| tür | çerçeve | kesin | tartışmalı | gerçekten doğru | açıkta |')
    A('|---|---|---|---|---|---|')
    for t, ad in (('968', '968 sâlim müennes çoğul (-ات)'), ('1038', '1038 gayr-i munsarif')):
        x = S[t]; A('| %s | %d | %d | %d | %d | %d |' % (ad, x['cerceve'], x['kesin'], x['tartismali'], x['dogru'], x['acikta']))
    A('| **toplam** | %d | %d | %d | %d | %d |' % tuple(sum(S[t][k] for t in S) for k in ('cerceve', 'kesin', 'tartismali', 'dogru', 'acikta')))
    A('')
    A('Kesin düzeltmelerin yönü: ' + ' · '.join('%s %s→%s: %d' % (k[0], k[1], k[2], v) for k, v in sorted(yon.items())) + '.')
    A('')
    A('Örneklem (tohum %d, 15 vaka, ayet metni okunarak): betik ile elle tahlil **%d / 15** uyumlu.' % (ORNEKLEM_TOHUM, orn_uyum))
    A('')
    A('## 2. Yöntem')
    A('')
    A("**Neden yüzey yetmiyor.** Sâlim müennes çoğulda nasb da cer de kesra ile olur (ٱلسَّمَٰوَٰتِ); gayr-i munsarif adda cer de nasb da fetha ile olur "
      "(هَٰرُونَ). Bu iki sınıfta hareke iki hâli ayırmaz; etiket ancak amilden (bağlamdan) çıkar. Morph etiketi bu tokenlerde çoğu yerde doğru, ama bir kısmında "
      "yüzey harekesinin \"varsayılan\" okumasına düşmüş görünüyor (kesra → GEN, fetha → ACC; ayrıca ters yönde vakalar var).")
    A('')
    A('**Çerçeve (betikteki `tur1_cerceve`, `tur2_cerceve`):**')
    A('')
    A("- *968:* ad (N) gövdesi; iskelet `ات` ile biter; kök harfi ت olan -ات dışlanır (kök ت ile biter ve iskeletten `ات` atılınca kalan ت ile bitmez: أَمْوَات، أَصْوَات، مِيقَات، نَبَات); "
      "FP etiketli -ات tokenleri envantere girer; FP etiketi olmayan -ات tokenleri **yalnız şu dört durumda envantere alınır**: (c1) lemma -ة ve lemma[:-1] + `ات` = iskelet, "
      "(c2) MP etiketli -ات sıfat, (c3) M / MS taşımayan ACT/PASS_PCPL -ات, (c4) yer adı عَرَفَات. Bu yolla çerçeveye giren adresler: 7:144:7 رِسَٰلَٰتِ, 34:13:11 رَّاسِيَٰتٍ, "
      "2:198:12 عَرَفَٰتٍ (üçü de çerçevede). Bu dört durumun dışındaki FP'siz -ات / -اة tokenleri tekildir ve dışlanır (ذَات، صَلَاة، مَرْضَات، حَيَاة، آتٍ، ٱللَّات). "
      "Envanterden dışlanan: kök-ت %d, tekil %d. Envanterde son i'râb harekesi kesra / kesra tenvin ve etiketi GEN olanlar **çerçeve**dir." % (m['dis1'].get('kok_t', 0), m['dis1'].get('tekil', 0)))
    A("- *1038:* ad gövdesi; harfi tarifsiz, zamir eksiz, tenvinsiz; zarf (LOC / T) değil; -ين / -ون sâlim çoğul ve ikil değil (fetha nun harekesidir); 11–19 mürekkep sayı "
      "(fetha üzere mebnî) değil; son hareke fetha. Etiketi GEN olan her token (fetha + GEN ancak gayr-i munsarifte olur) ile etiketi ACC / NOM olup gayr-i munsarif "
      "sınıfına giren tokenler çerçevededir. Sınıf: özel ad (PN lemması korpusta hiç tenvinli ya da harfi tarifsiz kesreli geçmiyorsa), أَفْعَل, فَعْلَاء / فُعَلَاء / أَفْعِلَاء "
      "(kök hemzeli mastar ve أَفْعَال hariç), مَفَاعِل / مَفَاعِيل, أُخَر. Sınıf dağılımı: " + ', '.join('%s %d' % (k, v) for k, v in sorted(m['sin2'].items())) + '.')
    A('')
    A('**Bağlam kuralları (`coz`), öncelik sırasıyla:** R1 bitişik harf-i cer (بِ، لِ، كَ، kasem وَ / تَ) → GEN · R2 atıf (و / ف / أَوْ / ثُمَّ): geriye doğru ilk ad (sıfat ve zamir '
      'atlanır), onun hâli · R3 ayrı harf-i cer doğrudan önde → GEN · R5 sıfat (ADJ): mevsûfun hâli · R4 izafet: önceki kelime harfi tarifsiz, tenvinsiz, zamirsiz, '
      'özel ad / zamir / işaret / mevsûl değil → GEN · R6 aksi hâlde nasb (amil türü bilgi olarak: fiil / inne ailesi). Yüzeyi belirleyici olmayan aleyh / mevsûf '
      '(-ات, gayr-i munsarif, -ين) zincirleme çözülür.')
    A('')
    A('**Elle tahlil.** Kural sonucu tek başına karar değildir. R2, R4, R5, R6 listelerinin **hepsi** ayet metni okunarak tek tek gözden geçirildi; kuralın yanlış '
      'sonuç ya da eksik gerekçe verdiği %d vaka betikteki `ELLE` tablosunda elle tahlille yazıldı (her kayıtta `kaynak` alanı hangisi olduğunu söyler). R1 / R3 '
      '(harf-i cer doğrudan önde) tek tek okunmadı; örneklem ve ters kontrolle denetlendi. Klasik i\'râb kitaplarıyla satır satır karşılaştırma yapılmadı (dış kaynak '
      'Seviye 3); tartışmalılarda iki tahlil, geleneğin bilinen iki okuması olarak yazıldı, kaynak künyesi verilmedi.' % len(ELLE))
    A('')
    A('**Sınıflar.** `kesin`: elle / kural tahlili tek; mevcut etiketten farklı. `tartismali`: iki tahlil de savunulmuş; ikisi yazılır, eğilim belirtilir (mevcut etiket '
      'eğilime eşitse değişiklik önerilmez). `dogru`: bağlam mevcut etiketi doğruluyor.')
    A('')
    A('**NFC.** Morph ham okunur, her segment NFC\'lenir; bütün dizgi karşılaştırmaları NFC iki taraf üzerinde. Elif-medde (آ) NFC\'de tek kod noktasıdır; iskelette '
      'ا\'ya indirildi (ilk denemede bu yapılmadığı için فَعْلَاء / أَفْعِلَاء sınıfı hiç eşleşmedi ve bu kalıptaki ACC etiketli tokenler çerçeve dışında kaldı; düzeltildi). Kök anahtarı kullanılmadı.')
    A('')
    A('## 3. Çerçeve ve sayımlar')
    A('')
    A('| tür | çerçeve | kesin | tartışmalı | doğru | kesin + tartışmalı + doğru | açıkta |')
    A('|---|---|---|---|---|---|---|')
    for t in ('968', '1038'):
        x = S[t]; A('| %s | %d | %d | %d | %d | %d | %d |' % (t, x['cerceve'], x['kesin'], x['tartismali'], x['dogru'], x['kesin'] + x['tartismali'] + x['dogru'], x['acikta']))
    A('')
    A('968 envanteri (etiket / son hareke): ' + ', '.join('%s %d' % (k, v) for k, v in sorted(meta['envanter_968'].items())) + '.')
    A('')
    for t, baslik in (('968', '## 4. Kesin liste — Tür 1 (968, sâlim müennes çoğul)'), ('1038', '## 5. Kesin liste — Tür 2 (1038, gayr-i munsarif)')):
        A(baslik); A('')
        A('<!-- tablo:%s:kesin -->' % t)
        A('| # | adres | morph adresi | segment | mevcut → önerilen | gerekçe (bağlam, amil) |')
        A('|---|---|---|---|---|---|')
        for i, r in enumerate([r for r in kay if r['tur'] == t and r['sinif'] == 'kesin'], 1): A(tablo_satir(i, r))
        A('<!-- /tablo -->'); A('')
    A('## 6. Tartışmalılar (ayrıntılı)')
    A('')
    A('<!-- tablo:tartismali -->')
    A('| # | tür | adres | morph adresi | segment | mevcut | tahlil A (eğilim) | tahlil B |')
    A('|---|---|---|---|---|---|---|---|')
    for i, r in enumerate([r for r in kay if r['sinif'] == 'tartismali'], 1):
        A('| %d | %s | %s | %s | %s | %s | **%s** — %s | %s — %s |' % (i, r['tur'], r['adres'], r['morph_adres'], r['segment'], r['mevcut'],
                                                              r['egilim'], r['gerekce'], r['ikinci_tahlil']['hal'], r['ikinci_tahlil']['gerekce']))
    A('<!-- /tablo -->')
    A('')
    A("Notlar:")
    A("- **12:43:14 أُخَرَ:** mevcut **NOM etiketi kesin yanlış** (fetha yüzeyi ref' olamaz; iki tahlilin hiçbiri NOM vermez). Tartışma yalnız ACC / GEN arasındadır; "
      "kullanıcı hangisini seçerse seçsin NOM değişir.")
    A("- **2:200:9 ve 4:77:25 (denetim C-C2):** aynı yapı (كَ + mastar + أَوْ أَشَدَّ + temyiz). İlk sürümde eğilim iki ayette farklıydı ve ikisinde de mevcut etikete "
      "eşitti, yani morph'u izlemişti. Morph etiketine bakılmadan yeniden tahlil edildi: iki vaka için **tek eğilim ACC** (كَ-öbeğinin mansub mahalline atıf; "
      "GEN okuması temyizle çakışır ya da câr tekrarlanmadan zamire atıf gerektirir). Bu yüzden 2:200'de eğilim artık mevcut etiketten (GEN) farklıdır. "
      "İkisi kullanıcıya birlikte sorulmalı.")
    A("- 10:61 ve 58:7'de mevcut ACC, لَا nâfiye li'l-cins tahliline (mahallen mansub) uyar; üçü aynı yapı, eğilim üçünde de ACC.")
    A('')
    A('## 7. Kontroller')
    A('')
    A('**Örneklem** (`random.Random(%d).sample`, çerçevenin tamamından 15; elle doğrulama ayet metni okunarak). **Beyan: kör değil** — \"elle\" sütunu, '
      'betiğin önerisi görüldükten sonra dolduruldu; bu yüzden betikten bağımsız bir doğrulama olarak değil, gözden geçirme olarak okunmalı. Kör tekrar için '
      'denetçiye yalnız adres + ayet metni verilmesi önerilir.' % ORNEKLEM_TOHUM)
    A('')
    A('| # | tür | adres | segment | mevcut | betik | elle | uyum | not |')
    A('|---|---|---|---|---|---|---|---|---|')
    for i, x in enumerate(orn_sonuc, 1):
        A('| %d | %s | %s | %s | %s | %s | %s | %s | %s |' % (i, x['tur'], x['adres'], x['segment'], x['mevcut'], x['betik'], x['elle'], 'evet' if x['uyum'] else 'HAYIR', x['not']))
    A('')
    A('Sonuç: %d / 15 uyumlu. Örneklemde %d kesin düzeltme, %d doğru etiket var; %d vaka R1 / R3 (tek tek okunmayan) kuralından.' % (
        orn_uyum, sum(1 for r in orn if r['sinif'] == 'kesin'), sum(1 for r in orn if r['sinif'] == 'dogru'),
        sum(1 for r in orn if r['kural'] in ('R1_bitisik_cer', 'R3_cer'))))
    A('')
    A("**Ters kontrol (968):** ACC etiketli kesreli -ات tokenlerinde kuralın ACC dışı dediği %d vaka elle okundu (%s); hepsinde mevcut ACC doğru "
      "(hâl, mansub ada atıf, mansub ada sıfat). Ters yönde hata: 0." % (len(ters), ', '.join('%d:%d:%d' % (s, a, w+1) for s, a, w, _ in ters)))
    A('')
    A("**Sızıntı kontrolü (1038):** sınıf dışı kalan, fetha ile biten, ACC etiketli bir ad doğrudan harf-i cer arkasında mı? %d. (Munsarif ad cer konumunda fetha alamaz; "
      "çıksaydı sınıf kuralı bir gayr-i munsarifi kaçırmış olurdu.)" % len(siz))
    A('')
    A("**Munsarif kontrol (özel ad):** tenvinli PN tokenlerinde (لُوطًا، نُوحًا، هُودًا، عَادٍ …) etiket yüzeyle uyumlu mu? %d / %d uyumlu. Örnek: 37:133 "
      "وَإِنَّ لُوطًا لَّمِنَ ٱلْمُرْسَلِينَ — لُوطًا ACC (doğru); aynı kalıpta 37:123 إِلْيَاسَ ve 37:139 يُونُسَ GEN (kesin listede). Hata, tenvinin olmadığı yerde "
      "toplanıyor." % (mk_uyum, len(mk)) + (' Uyumsuz: ' + ', '.join(x[0] for x in mk if not x[4]) if mk_uyum != len(mk) else ''))
    A('')
    A('## 8. Etki: aktör rol alanı ve defter i\'râb alanı')
    A('')
    A("`betikler/aktor.py` rolü i'râbdan türetir (NOM → fail, ACC → meful, GEN → mecrur). Kesin düzeltmeler uygulanırsa, ayet başına rol kümesi değişen "
      "(ayet, özel ad) çifti: **%d**; bunların **%d**'i `tablolar/aktor_tablosu.json`'da kayıtlı (kişi / gayb / kavim), kalanı yer / kitap adı "
      "(ör. جَهَنَّم; yalnız defter `rol` alanını etkiler)." % (len(akt), sum(1 for x in akt if x['aktor_tablosunda'])))
    A('')
    A('<!-- tablo:aktor -->')
    A('| # | ayet | özel ad | eski rol | yeni rol | aktor_tablosu |')
    A('|---|---|---|---|---|---|')
    for i, x in enumerate(akt, 1):
        A('| %d | %s | %s | %s | %s | %s |' % (i, x['ayet'], x['lemma'], ', '.join(x['eski']), ', '.join(x['yeni']), 'var' if x['aktor_tablosunda'] else '—'))
    A('<!-- /tablo -->')
    A('')
    A("Defter `irab` alanı (`betikler/defter2.py`, ayet başına NOM / ACC / GEN sayımı): kesin düzeltmeler %d ayetin sayımını değiştirir; net kayma "
      % irab_etki['ayet'] + ', '.join('%s %+d' % (k, v) for k, v in sorted(irab_etki['net'].items())) + '.')
    A('')
    A("Okuma kayıtlarına geçmiş örnek: `notlar/okuma_metni.json` 37:114 ölçüm satırı \"adlı هارُون 5. sırada (kisi, rol meful)\", 37:123 \"adlı إِلْياس … rol mecrur\" "
      "diyor; bağlam 37:114'te mecrur, 37:123'te mansub.")
    A('')
    A('## 9. Ek gözlemler (aranırken bulundu; aday; çerçeve dışı, öneri listesine girmez)')
    A('')
    A("1. **-ات + damme, etiket GEN (%d token):** %s. Yüzey ref' (damme); hepsi mübtedâ / ma'tûf / haber konumunda. Üçüncü bir etiket yönü (GEN → NOM); ayrı borç önerilir."
      % (len(ek1), ', '.join(x['adres'] for x in ek1)))
    yanlis2 = [x for x in ek2 if 'yanlış görünüyor' in EK_NOM_NOT.get(x['adres'], '')]
    A("2. **Fetha + NOM, gayr-i munsarif sınıfı dışı (%d aday token; elle: %d etiket yanlış görünüyor, %d nun / harf fethası, etiket doğru ya da ayrı konu):** "
      % (len(ek2), len(yanlis2), len(ek2) - len(yanlis2)) + '; '.join('%s %s' % (x['adres'], EK_NOM_NOT.get(x['adres'], '')) for x in ek2) + '.')
    A("3. **Elif-i maksûre ile biten adlar (مُوسَى، عِيسَى):** hareke görünmediği için çerçeve dışı. Elle okumada mansub / mecrur konumda NOM etiketli örnekler "
      "görüldü (21:48 ءَاتَيْنَا مُوسَىٰ; 26:48 رَبِّ مُوسَىٰ; 28:3 مِن نَّبَإِ مُوسَىٰ). Sayılmadı: KAPATILAMAZ (bu taramada). Aktör rol alanını aynı yoldan etkiler.")
    A("4. **Defter `irab` sayımı edatları da sayıyor:** `defter2.py` ACC'yi her segmentte arıyor; morph inne ailesi edatlarını (إِنَّ، أَنَّ، لَعَلَّ …) da `ACC` "
      "özelliğiyle etiketliyor → %d edat segmenti ACC sayımına giriyor. Araç açığı; metin örüntüsü kanıtı olarak kullanılmamalı." % edat_acc)
    A("5. **Konum (968):** nasb konumunda kesreli -ات tokenlerinin GEN etiketli (kesin listedeki) ve ACC etiketli (doğru) sayıları sûre aralığına göre: "
      + '; '.join('%d–%d: GEN %d, ACC %d' % (lo, hi, g, c) for lo, hi, g, c in dag)
      + ". Kesin ACC düzeltmesi geçen sûreler: " + ', '.join(str(x) for x in dag_sure)
      + ". **Konum (1038):** kesin düzeltme geçen sûreler: " + ', '.join(str(x) for x in sorted({int(r['adres'].split(':')[0]) for r in kay if r['tur'] == '1038' and r['sinif'] == 'kesin'}))
      + ". Sûre aralıkları betikte önceden sabit (1–8 / 9–50 / 51–114) değil, listeye bakıldıktan sonra seçildi; bu yüzden yalnız konum betimlemesidir, "
        "neden iddiası ve test yok. Aday: morph i'râb etiketinin sûre bloklarına göre farklı yollarla üretilmiş olabileceği metin tarihçisi / korpus dilbilimcisine soru olarak.")
    A('')
    ar1, me1 = meal_al(37, 114); ar2, me2 = meal_al(9, 72)
    A('## 10. Karar kartı')
    A('')
    A('**Soru:** Bu taramanın kesin düzeltmeleri morfoloji katmanına nasıl girsin? (Seviye 3 — `morph_duzeltme.json`)')
    A('')
    A('Örnek ayetler (Türkçe: çalışma meali, `notlar/okuma_metni.json`; Diyanet değil):')
    A('')
    A('- **37:114** %s — "%s"  ' % (ar1, me1))
    A("  هَٰرُونَ: `عَلَىٰ` harf-i cerine bağlı مُوسَىٰ'ya ma'tûf → mecrur (fetha ile, gayr-i munsarif). Morph: ACC → aktör alanı \"meful\".")
    A('- **9:72** %s — "%s"  ' % (ar2, me2))
    A("  ٱلْمُؤْمِنَٰتِ (وَعَدَ'nin mef'ûlüne ma'tûf) ve جَنَّٰتٍ (ikinci mef'ûl) → mansub (kesra ile). Morph: ikisi de GEN.")
    A('')
    A("- **(a)** Liste olduğu gibi `morph_duzeltme.json`'a işlensin: %d kesin kayıt (968: %d, 1038: %d), eşleme morph adresiyle, `cikar` / `yaz` biçiminde; %d tartışmalı "
      "ayrı listede bekler, her biri ayrıca sorulur (%d'inde eğilim mevcut etiketle aynı, değişiklik gerekmez; %d'inde eğilim farklı: %s)." % (
          S['968']['kesin'] + S['1038']['kesin'], S['968']['kesin'], S['1038']['kesin'], S['968']['tartismali'] + S['1038']['tartismali'],
          sum(1 for r in kay if r['sinif'] == 'tartismali' and r['egilim'] == r['mevcut']),
          sum(1 for r in kay if r['sinif'] == 'tartismali' and r['egilim'] != r['mevcut']),
          ', '.join(r['adres'] for r in kay if r['sinif'] == 'tartismali' and r['egilim'] != r['mevcut'])))
    A("- **(b)** Morph katmanına dokunulmasın; ayrı bir `irab_islev` alanı (token başına bağlamdan i'râb) kurulsun; aktör / defter yalnız bu alanı okusun.")
    A("- **(c)** Başka: ör. (a) ile birlikte ek gözlem 1'deki %d GEN → NOM vakası da aynı paketle işlensin; ya da elif-i maksûre (§9.3) taraması bitene kadar bekletilsin." % len(ek1))
    A('')
    A("**Dilbilimcinin eğilimi: (a).** Gerekçe: hata morfolojik etiketin kendisinde; mevcut üst katman ilkesi (md. 54k) tam bu iş için kuruldu, geri izlenebilir "
      "(her kayıt morph adresi + gerekçe). (b) ikinci bir i'râb kaynağı yaratır, iki alanın hangisinin okunacağı her betikte ayrı karar olur. Tartışmalılar (a)'da da "
      "ayrı sorulmalı; ek gözlem 1 kesin nitelikte (yüzey damme) ama bu taramanın çerçevesi dışında kaldığı için ayrı onay ister.")
    A('')
    A("**Sade: bu seçim neyi değiştirir?** (a) seçilirse morfoloji etiketini okuyan her sayım (aktör rolleri, defter i'râb sayıları) %d kelimede yeni etiketi görür; "
      "örneğin Hârûn 37:114'te 'nesne' değil 'harf-i cerle bağlı ad' sayılır. (b) seçilirse eski etiket kalır, yeni bilgi yanında durur; hangi sayımın yeniyi kullanacağı "
      "tek tek kararlaştırılır." % (S['968']['kesin'] + S['1038']['kesin']))
    A('')
    A('## 11. Sayı sınaması')
    A('')
    A('<!-- sinama -->')
    md = '\n'.join(L) + '\n'
    # ---- sınama: özet tablo = §3 tablo = liste satır sayıları = JSON
    def satir_say(etiket):
        i = md.index('<!-- tablo:%s -->' % etiket); j = md.index('<!-- /tablo -->', i)
        return sum(1 for x in md[i:j].splitlines() if x.startswith('| ') and x[2:3].isdigit())
    kontrol = []
    for t in ('968', '1038'):
        kontrol.append(('§4/§5 %s kesin satır = özet' % t, satir_say('%s:kesin' % t), S[t]['kesin']))
        kontrol.append(('JSON %s kesin = özet' % t, len(J['tur_' + t]['kesin']), S[t]['kesin']))
        kontrol.append(('JSON %s tartışmalı = özet' % t, len(J['tur_' + t]['tartismali']), S[t]['tartismali']))
        kontrol.append(('JSON %s doğru = özet' % t, len(J['tur_' + t]['dogru']), S[t]['dogru']))
        kontrol.append(('%s çerçeve = kesin+tartışmalı+doğru' % t, S[t]['cerceve'], S[t]['kesin'] + S[t]['tartismali'] + S[t]['dogru']))
        ozet = '| %s | %d | %d | %d | %d | %d |' % ({'968': '968 sâlim müennes çoğul (-ات)', '1038': '1038 gayr-i munsarif'}[t],
                                                  S[t]['cerceve'], S[t]['kesin'], S[t]['tartismali'], S[t]['dogru'], S[t]['acikta'])
        bolum3 = '| %s | %d | %d | %d | %d | %d | %d |' % (t, S[t]['cerceve'], S[t]['kesin'], S[t]['tartismali'], S[t]['dogru'],
                                                        S[t]['kesin'] + S[t]['tartismali'] + S[t]['dogru'], S[t]['acikta'])
        kontrol.append(('§1 satırı belgede (%s)' % t, md.count(ozet), 1))
        kontrol.append(('§3 satırı belgede (%s)' % t, md.count(bolum3), 1))
    kontrol.append(('§6 tartışmalı satır = özet', satir_say('tartismali'), S['968']['tartismali'] + S['1038']['tartismali']))
    kontrol.append(('§8 aktör satır = JSON', satir_say('aktor'), len(akt)))
    kontrol.append(('§10 (a) kesin toplamı', S['968']['kesin'] + S['1038']['kesin'], sum(len(J['tur_' + t]['kesin']) for t in ('968', '1038'))))
    kontrol.append(('örneklem uyumu (meta = tablo)', meta['orneklem']['uyum'], sum(1 for x in orn_sonuc if x['uyum'])))
    hepsi = all(a == b for _, a, b in kontrol)
    sin = ['| denetim | belge / JSON | beklenen | sonuç |', '|---|---|---|---|'] + \
          ['| %s | %d | %d | %s |' % (k, a, b, 'tutarlı' if a == b else 'TUTARSIZ') for k, a, b in kontrol] + \
          ['', 'Sınama sonucu: **%s** (%d denetim). Belge ve JSON aynı koşuda, aynı sayım nesnesinden yazıldı.' % ('GEÇTİ' if hepsi else 'KALDI', len(kontrol))]
    md = md.replace('<!-- sinama -->', '\n'.join(sin))
    open(MD_YOL, 'w', encoding='utf-8').write(md)
    # yazılan belgeyi geri okuyup aynı sınamayı tekrarla
    md2 = open(MD_YOL, encoding='utf-8').read()
    assert md2 == md
    assert hepsi, [k for k in kontrol if k[1] != k[2]]
    print('968:', S['968']); print('1038:', S['1038']); print('yön:', dict(yon)); print('örneklem uyumu: %d/15' % orn_uyum)
    print('aktör değişen:', len(akt), '· defter irab:', irab_etki, '· ters:', len(ters), '· sızıntı:', len(siz), '· munsarif kontrol: %d/%d' % (mk_uyum, len(mk)))
    print('ek gözlem: ات-damme-GEN', len(ek1), '· fetha-NOM', len(ek2), '· edat ACC', edat_acc)
    print('sınama:', 'GEÇTİ' if hepsi else 'KALDI', '·', CIKTI, '·', MD_YOL)

if __name__ == '__main__' and len(sys.argv) == 1:
    calistir()
