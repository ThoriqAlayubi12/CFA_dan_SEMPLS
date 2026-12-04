# Skrip reproduksi data dan kunci latihan

Jalankan dari akar repositori setelah `pip install -r scripts/requirements.txt`.

| Urutan | Skrip | Fungsi | Perkiraan waktu |
| --- | --- | --- | --- |
| 1 | `sim.py` | Membangkitkan `docs/data/data_dummy_psn_sempls.csv` (seed tetap, hasil identik) | < 1 detik |
| 2 | `full.py` | Model pengukuran, model struktural, bootstrapping 5.000, HOC tahap 2; menyimpan skor PK dan PS ke `scripts/output/` | ± 10 menit |
| 3 | `mkxlsx.py` | Membuat file XLSX (data + codebook) dan CSV tahap 2 HOC | < 5 detik |
| – | `extra.py` | CFA berbasis ML (semopy) dan PLSpredict | ± 1 menit |
| – | `gp.py` | Tabel sampel minimum ala G*Power (uji F regresi berganda) | < 5 detik |
| – | `bootdraw.py` | Distribusi bootstrap jalur untuk Gambar 4.3 | ± 4 menit |
| – | `stata/cfa_psn_stata.do` | CFA ML di Stata (`sem`): fit, loading, CR, AVE, Fornell–Larcker, HTMT; untuk peserta tanpa CB-SEM di SmartPLS | < 10 detik |
| – | `pls.py` | Mesin PLS-SEM (Mode A/B, *path weighting scheme*), dipakai skrip lain | – |

Skrip ini untuk verifikasi pengajar. Peserta pelatihan cukup memakai SmartPLS 4.
