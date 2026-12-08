"""`ritim_kod`, `mora`, `med_yuku_waqf` alanlarının üretim kuralı (ayet düzeyi). Girdi: `ar_saf` (eski, md. 83 öncesi ham alan).

BİRİM: `ar_saf` soldan sağa taranır. Unicode kategorisi Lo olan her kod noktası (harfler, ٱ; U+0640 tatvîl Lm olduğu için HARF DEĞİL) yeni bir birim açar;
  sonraki Lo'ya ya da U+0020'ye kadar gelen öteki bütün kod noktaları (harekeler, U+0670, U+0653, U+0654, U+0640, U+06E5/E6, U+06D6–06ED…) o birimin
  İŞARETİ olur. Token başında Lo'dan önce gelen işaretler (yalnız işaretten oluşan vakıf tokenları) hiçbir birime bağlanmaz. İşaretinde U+06DF ya da
  U+06E0 bulunan birim (okunmayan harf: ا۟, و۟, ا۠) ATLANIR. ritim_kod her birim için tek karakterdir.
TANIMLAR: HAREKE = {U+064E, U+064F, U+0650, U+064B, U+064C, U+064D, U+0652} (şedde U+0651 dahil değil). HEMZE_HARFI = {ء أ إ ؤ ئ}
  (U+0621, U+0623, U+0625, U+0624, U+0626). "harekesiz token" = birimlerinin hiçbirinde HAREKE olmayan token (hurûf-ı mukattaa: الٓمٓ, طه, يسٓ …).
  Bir birimin "sonraki birimi" sözcük sınırını aşar; ayetin son biriminin sonraki birimi yoktur.
BİRİM KODU (ilk tutan kural):
  1. Harekesiz tokendaysa: harf ا ise "1"; işaretinde U+0653 varsa "C"; değilse "A".
  2. İşaretinde U+0653 (medd) varsa ya da harf ا olup işaretinde U+06EC varsa: son birimse "A"; sonraki birimin harfi HEMZE_HARFI ise "B";
     sonraki birimin işaretinde şedde ya da sükûn (U+0651 / U+0652) varsa "C"; değilse "A".
  3. Şedde ve tenvin (U+064B/C/D) birlikteyse "3".
  4. Şedde var, U+0670 yoksa "2".
  5. Tenvin varsa: son birim ve U+064B (fethatân) ise "A"; değilse "2".
  6. İşaretinde U+06E5 ya da U+06E6 (sıla vâvı / yâsı) varsa "1".
  7. MEDD birimi: işaretinde U+0670 varsa; ya da işareti yalnız U+06E2 / U+06ED'den oluşuyor (ya da boş) ve bir önceki birimin işaretinde
     — harf ا ya da ى ise U+064E veya U+064B; harf و ise U+064F; harf ي ise U+0650 — varsa. (ى kesreden sonra MEDD sayılmaz.)
     MEDD biriminde: son birimse "A"; sonraki birimin harfi HEMZE_HARFI ise "B"; sonraki birimin işaretinde şedde ya da sükûn varsa "C";
     değilse geçici "a".
  8. Değilse "1".
  ÂRIZ GEÇİŞİ: ayetin son biriminin kodu "A" değilse, sondan 2. ve sondan 3. birime (bu sırayla) bakılır; ilk rastlanan "a" "B" olur.
  Kalan bütün "a"lar "A" olur.
MORA: 1→1, 2→2, 3→3, A→2, B→4, C→6; mora = toplam. med_yuku_waqf = round((A, B, C birimlerinin mora toplamı) / mora, 4).
  (Python round: ondalık ikili gösterimiyle; kayıtlı değerlerle bayt düzeyinde sınandı.)
Kural tecvîdin mekanik bir yaklaşığıdır; tecvîd açısından doğruluğu ayrı bir konudur ve burada iddia edilmez (ör. فِى'deki ى "1", تَقْوَىٰهُمْ'de ârız "B").

NASIL KEŞFEDİLDİ ("aranırken bulundu"): (i) 1:1, 2:1, 2:2, 112:1, 2:9, 2:10'da kod dizisi harf harf hizalandı; mora = Σ(1,2,A=2,B=4,C=6) ve
  med_yuku = (A+B+C)/mora kayıt başına doğrulandı. (ii) Birim tanımı, ritim_kod uzunluğuyla eşitlik sayısına bakılarak seçildi (Lo, 06DF/06E0 atlanır:
  6236). (iii) (harf sınıfı, işaret, önceki / sonraki birim, konum) bağlamları için gözlenen KOD KÜMELERİ (sayısız) listelendi; belirsiz bağlamlar
  2 örnek adresle okundu; aday kural sürümleri (4 sürüm) ayet eşitliği ve uyuşmayan TİPLERLE sınandı. "3" kodu ve mora değeri 3, bu aşamada
  görüldü. Keşif betikleri raporda listelidir.
Çıktı: `ritim.json` + `deger_ritim.json`. Konsol: yalnız eşitlik / adres.
"""
import sys, os, unicodedata
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ortak as O

FETHA, DAMME, KESRE = O.kp(0x064E), O.kp(0x064F), O.kp(0x0650)
FETHATAN, DAMMETAN, KESRETAN, SUKUN = O.kp(0x064B), O.kp(0x064C), O.kp(0x064D), O.kp(0x0652)
SEDDE, MEDD, HANCERI = O.kp(0x0651), O.kp(0x0653), O.kp(0x0670)
SILA = (O.kp(0x06E5), O.kp(0x06E6))
ATLA = (O.kp(0x06DF), O.kp(0x06E0))
IKLAB = frozenset((O.kp(0x06E2), O.kp(0x06ED)))
TESHIL = O.kp(0x06EC)
TENVIN = (FETHATAN, DAMMETAN, KESRETAN)
HAREKE = frozenset((FETHA, DAMME, KESRE, FETHATAN, DAMMETAN, KESRETAN, SUKUN))
HEMZE_HARFI = frozenset(O.kp(c) for c in (0x0621, 0x0623, 0x0625, 0x0624, 0x0626))
ELIF, ELIF_MAKSURE, VAV, YA = O.kp(0x0627), O.kp(0x0649), O.kp(0x0648), O.kp(0x064A)
MORA = {"1": 1, "2": 2, "3": 3, "A": 2, "B": 4, "C": 6}


def birimler(metin):
    """[(harf, işaret dizgisi, token_no), ...]; 06DF / 06E0 işaretli birimler atlanmış."""
    out, tok = [], 0
    for c in metin:
        if c == " ":
            tok += 1
            continue
        if unicodedata.category(c) == "Lo":
            out.append([c, "", tok])
        elif out and out[-1][2] == tok:
            out[-1][1] += c
    return [tuple(u) for u in out if not any(x in u[1] for x in ATLA)]


def _sonraki_kodu(nx):
    if nx[0] in HEMZE_HARFI:
        return "B"
    if SEDDE in nx[1] or SUKUN in nx[1]:
        return "C"
    return None


def _kod(B, i, harekeli_tok):
    h, m, tok = B[i]
    son = i == len(B) - 1
    nx = None if son else B[i + 1]
    if tok not in harekeli_tok:                                   # 1
        if h == ELIF:
            return "1"
        return "C" if MEDD in m else "A"
    if MEDD in m or (h == ELIF and TESHIL in m):                  # 2
        if son:
            return "A"
        return _sonraki_kodu(nx) or "A"
    tenvin = any(t in m for t in TENVIN)
    if SEDDE in m and tenvin:                                     # 3
        return "3"
    if SEDDE in m and HANCERI not in m:                           # 4
        return "2"
    if tenvin:                                                    # 5
        return "A" if (son and FETHATAN in m) else "2"
    if any(x in m for x in SILA):                                 # 6
        return "1"
    medd = HANCERI in m                                           # 7
    if not medd and i > 0 and set(m) <= IKLAB:
        pm = B[i - 1][1]
        medd = ((h in (ELIF, ELIF_MAKSURE) and (FETHA in pm or FETHATAN in pm))
                or (h == VAV and DAMME in pm) or (h == YA and KESRE in pm))
    if medd:
        if son:
            return "A"
        return _sonraki_kodu(nx) or "a"
    return "1"                                                    # 8


def ritim_kod(metin):
    B = birimler(metin)
    harekeli = {tok for h, m, tok in B if any(c in HAREKE for c in m)}
    r = [_kod(B, i, harekeli) for i in range(len(B))]
    L = len(r)
    if L and r[-1] != "A":
        for j in (L - 2, L - 3):
            if j >= 0 and r[j] == "a":
                r[j] = "B"
                break
    return "".join("A" if x == "a" else x for x in r)


def mora(kod):
    return sum(MORA[c] for c in kod)


def med_yuku_waqf(kod):
    return round(sum(MORA[c] for c in kod if c in "ABC") / mora(kod), 4)


def degerler(metin):
    k = ritim_kod(metin)
    return {"ritim_kod": k, "mora": mora(k), "med_yuku_waqf": med_yuku_waqf(k)}


def uret():
    AY = O.ayetler(); std = O.std_adresler()
    D = {O.adres(s, n): degerler(a["ar_saf"]) for s, n, a in AY}
    r = {}
    for alan in ("ritim_kod", "mora", "med_yuku_waqf"):
        u = [(O.adres(s, n), D[O.adres(s, n)][alan]) for s, n, a in AY]
        k = [(O.adres(s, n), a[alan]) for s, n, a in AY]
        r[alan] = O.karsilastir(alan, u, k, std)
    return r, D


if __name__ == "__main__":
    r, d = uret()
    O.yaz_json("ritim.json", r)
    O.yaz_json("deger_ritim.json", d)
    for v in r.values():
        print(O.kisa(v))
