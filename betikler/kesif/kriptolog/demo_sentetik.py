"""Kriptolog tur 3 — test mekanizmalarının YALNIZ SENTETİK metin üzerinde gösterimi.
Kur'an korpusu bu betikte OKUNMAZ (körlük korunur). Amaç: önerilen testlerin ne yaptığını ve
neyi GÖSTERMEDİĞİNİ yapay örnekle somutlaştırmak. Tohum sabit; PYTHONHASHSEED=0.
Çıktı: ciktilar/kesif/kriptolog/demo_sentetik.json
Demolar:
 D1 Friedman IC + periyot otokorelasyonu: Markov 'dil' / Vigenère şifreli / düzgün rastgele
 D2 Rastgele yazım (Li 1992) Zipf benzeri sıra-sıklık eğimi verir → Zipf 'anlam' teşhisi değildir
 D3 ELS 'başka yere bakma' etkisi: rastgele harf dizisinde kısa sözcükler her atlama aralığında çıkar
 D4 Karıştırma null'u: Markov metinde n-gram koşullu entropi karıştırılmışa göre düşük; anahtar/şifre gerektirmez
"""
import json, math, random, collections, os
R = random.Random(20261206)
K = os.path.dirname(os.path.abspath(__file__)) + "/../../.."
AL = [chr(ord('a') + i) for i in range(26)] + ["#", "$"]  # 28 sembol (Arapça alfabe büyüklüğü kadar)
M = len(AL)

def markov_metin(n, sert=0.75):
    # her sembolün 'tercihli' 4 ardılı var → dil-benzeri yerel yapı, eşit olmayan tek-harf frekansı
    agirlik = [R.random() ** 2 for _ in AL]
    tercih = {a: R.sample(AL, 4) for a in AL}
    s = [R.choice(AL)]
    for _ in range(n - 1):
        if R.random() < sert:
            s.append(R.choice(tercih[s[-1]]))
        else:
            s.append(R.choices(AL, weights=agirlik)[0])
    return s

def ic(s):
    c = collections.Counter(s); n = len(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))

def vigenere(s, anahtar):
    idx = {a: i for i, a in enumerate(AL)}
    return [AL[(idx[ch] + idx[anahtar[i % len(anahtar)]]) % M] for i, ch in enumerate(s)]

def otokor(s, maxd=20):
    n = len(s)
    return {d: round(sum(1 for i in range(n - d) if s[i] == s[i + d]) / (n - d), 4) for d in range(1, maxd + 1)}

def H_kosullu(s, k):
    # H(X_k | X_1..X_{k-1}) eklenti tahmini (yanlı; yalnız göreli karşılaştırma)
    def Hn(m):
        if m == 0: return 0.0
        c = collections.Counter(tuple(s[i:i + m]) for i in range(len(s) - m + 1)); t = sum(c.values())
        return -sum(v / t * math.log2(v / t) for v in c.values())
    return Hn(k) - Hn(k - 1)

out = {"etiket": "SENTETİK gösterim; Kur'an verisi kullanılmadı", "tohum": 20261206}
N = 80000
duz = markov_metin(N)
sif = vigenere(duz, list("kalem#"))  # periyot 6
rnd = [R.choice(AL) for _ in range(N)]
out["D1_IC"] = {"markov_duz": round(ic(duz), 4), "vigenere_p6": round(ic(sif), 4),
                "duzgun_rastgele": round(ic(rnd), 4), "beklenen_duzgun_1_bolu_M": round(1 / M, 4)}
oa = otokor(sif); out["D1_otokor_vigenere"] = oa
out["D1_otokor_en_yuksek_4_kayma_vigenere"] = sorted(oa, key=lambda d: -oa[d])[:4]
od = otokor(duz); out["D1_otokor_en_yuksek_4_kayma_duz"] = sorted(od, key=lambda d: -od[d])[:4]
# her 6. harfi al → IC düz metne döner (Friedman yöntemi)
out["D1_IC_sutun_p6_ort"] = round(sum(ic(sif[j::6]) for j in range(6)) / 6, 4)
out["D1_IC_sutun_p5_ort"] = round(sum(ic(sif[j::5]) for j in range(5)) / 5, 4)
# D2 rastgele yazım
yazi = "".join(R.choice("abcde ") for _ in range(300000)).split()
c = collections.Counter(yazi); fr = sorted(c.values(), reverse=True)[:200]
xs = [math.log(i + 1) for i in range(len(fr))]; ys = [math.log(f) for f in fr]
mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
egim = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
out["D2_rastgele_yazim_zipf_egim_ilk200"] = round(egim, 3)
# D3 ELS: 28 sembollü düzgün rastgele dizide 4 harfli 20 'sözcük' için atlama 2..1000, ileri yön
kelimeler = ["".join(R.choice(AL[:26]) for _ in range(4)) for _ in range(20)]
S = "".join(rnd); n = len(S); bul = collections.Counter()
pos = collections.defaultdict(list)
for i, ch in enumerate(S): pos[ch].append(i)
for w in kelimeler:
    for i in pos[w[0]]:
        for d in range(2, 1001):
            j = i + 3 * d
            if j >= n: break
            if S[i + d] == w[1] and S[i + 2 * d] == w[2] and S[j] == w[3]:
                bul[w] += 1
beklenen = round(sum(max(0, n - 3 * d) for d in range(2, 1001)) / M ** 4, 1)
out["D3_ELS_rastgele"] = {"sozcuk_basina_beklenen": beklenen, "gozlenen_ort": round(sum(bul.values()) / 20, 1),
                          "hic_bulunamayan_sozcuk": sum(1 for w in kelimeler if bul[w] == 0)}
# D4 koşullu entropi: düz vs karıştırılmış
kar = duz[:]; R.shuffle(kar)
out["D4_H_kosullu_bit"] = {f"k{k}": {"markov": round(H_kosullu(duz, k), 3), "karistirilmis": round(H_kosullu(kar, k), 3)} for k in (1, 2, 3)}
json.dump(out, open(f"{K}/ciktilar/kesif/kriptolog/demo_sentetik.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
