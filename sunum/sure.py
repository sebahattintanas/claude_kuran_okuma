# sûre parametresi (sûre 5 hazırlığı, 2026-11-15; sûre 6 hazırlığı 2026-11-18; sûre 7 hazırlığı 2026-11-24; sûre 8 hazırlığı 2026-12-02): sûreye bağlı araçlar S değerini buradan okur.
# SURE / BKOK ortam değişkenleri: önceki sûrenin blok dizinleriyle koşu (mutasyon_sina sûre 5 sınamaları: SURE=5 BKOK=/home/claude/s5/; sûre 6 sınamaları: SURE=6 BKOK=/home/claude/s6/; sûre 7 sınamaları: SURE=7 BKOK=/home/claude/s7/)
import os as _os
S = int(_os.environ.get('SURE', '8'))
BK = _os.environ.get('BKOK', '/home/claude/')
