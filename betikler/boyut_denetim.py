# -*- coding: utf-8 -*-
"""boyut_denetim.py — depodaki büyük dosya koruması (KARARLAR md. 53b, 2026-12-06).
GitHub tek dosyada 50 MB'ta uyarır, 100 MB'ta reddeder. Commit öncesi koşulur:
  python3 betikler/boyut_denetim.py      → 40 MB üstü dosyaları listeler; 50 MB üstü varsa çıkış kodu 1.
İsteğe bağlı kanca: echo 'python3 betikler/boyut_denetim.py' > .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit"""
import os, subprocess, sys
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UYARI, SINIR = 40 * 2**20, 50 * 2**20
dosyalar = subprocess.run(['git', 'ls-files'], cwd=KOK, capture_output=True, text=True).stdout.split('\n')
asan = []
for f in filter(None, dosyalar):
    p = os.path.join(KOK, f)
    if os.path.isfile(p) and os.path.getsize(p) > UYARI:
        b = os.path.getsize(p); print(f'{b / 2**20:6.1f} MB  {f}'); asan += [f] if b > SINIR else []
if asan: print('SINIR (50 MB) AŞILDI:', ', '.join(asan)); sys.exit(1)
