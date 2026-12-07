# -*- coding: utf-8 -*-
"""k3_havuz_kural.py — K-3 / H1-k2 eşleşik havuz kuralının TEK tanımı (KARARLAR md. 71l; ONKAYIT_K3_H1k2 §6).
k3_havuz.py (gerçek kovaryatlar → havuz listesi) ve k3_olcum.py (yalnız yapay kip) bu işlevi içe aktarır. Veri okumaz.

Kural: aday kümesi (tür ve dışlama süzgecinden geçmiş) içinden v ≥ v_alt ve |DP − DP_m| ≤ dp_tavan olanlar;
adım k = 0, 1, …: t_v = 0,25·1,25^k; v bandı log-simetrik  v_m / (1 + t_v) ≤ v ≤ v_m·(1 + t_v) (uçlar dahil);
durma: K ≥ hedef olan ilk k; havuz = o adımdaki bandın BÜTÜN üyeleri. Hedefe kmax'a kadar ulaşılamazsa None döner (sessiz kısmi liste yok).
dp_tavan=None → DP şartı yok (yalnız tanı / AÇIK-3 (b) seçeneği)."""

def adim_havuz(v_m, dp_m, adaylar, v, dp, hedef, dp_tavan=0.10, v_alt=20, kmax=80):
    el = [x for x in adaylar if v[x] >= v_alt and (dp_tavan is None or abs(dp[x] - dp_m) <= dp_tavan)]
    for k in range(kmax + 1):
        tv = .25 * 1.25 ** k
        h = [x for x in el if v_m / (1 + tv) <= v[x] <= v_m * (1 + tv)]
        if len(h) >= hedef:
            return k, tv, h
    return None

def tavan_alti(dp_m, adaylar, v, dp, dp_tavan=0.10, v_alt=20):
    """bilgi: DP tavanı altında, v ≥ v_alt bütün adaylar (ulaşılabilecek en büyük K)."""
    return [x for x in adaylar if v[x] >= v_alt and (dp_tavan is None or abs(dp[x] - dp_m) <= dp_tavan)]

# ---- ölçüm öncesi NaN denetimi (denetim 2 N1; ONKAYIT §7). Ölçü 3 T'si, sûre içi ardışık geçiş çifti sayısı EN_AZ_ARALIK'tan azsa tanımsızdır.
# Bu sayı yalnız KONUM sayımıdır (Σ_s max(0, c_s − 1), c_s = göstergenin sûre s'deki ayet sayısı); ölçü 3'ün değeri hesaplanmaz.
EN_AZ_ARALIK = 5

def sure_ici_aralik_sayisi(ayetler):
    """ayetler: {(sûre, ayet)} kümesi (evrenle kesişmiş). Dönen: sûre içi ardışık çift (aralık) sayısı."""
    c = {}
    for s, a in ayetler:
        c[s] = c.get(s, 0) + 1
    return sum(n - 1 for n in c.values())
