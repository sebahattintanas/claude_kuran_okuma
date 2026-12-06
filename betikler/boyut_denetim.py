# -*- coding: utf-8 -*-
"""boyut_denetim.py — depodaki büyük dosya koruması (KARARLAR md. 53b, 2026-12-06).
GitHub tek dosyada 50 MB'ta uyarır, 100 MB'ta reddeder. Commit öncesi koşulur:
  python3 betikler/boyut_denetim.py      → 40 MiB (41,9 MB) üstü dosyaları listeler; 50 MiB üstü varsa çıkış kodu 1.
  md. 55o: git ls-files -z (Türkçe / Arapça adlar tırnaklanıp atlanıyordu); birimler MiB.
İsteğe bağlı kanca: echo 'python3 betikler/boyut_denetim.py' > .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit"""
import os, subprocess, sys
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UYARI, SINIR = 40 * 2**20, 50 * 2**20
dosyalar = subprocess.run(['git', 'ls-files', '-z'], cwd=KOK, capture_output=True).stdout.decode('utf-8').split('\0')
asan = []
for f in filter(None, dosyalar):
    p = os.path.join(KOK, f)
    if os.path.isfile(p) and os.path.getsize(p) > UYARI:
        b = os.path.getsize(p); print(f'{b / 2**20:6.1f} MiB  {f}'); asan += [f] if b > SINIR else []
if asan: print('SINIR (50 MiB) AŞILDI:', ', '.join(asan)); sys.exit(1)
