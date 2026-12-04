# Modul Pelatihan CFA dan SEM-PLS dengan SmartPLS dalam Konteks Kesehatan

[![Lisensi konten: CC BY 4.0](https://img.shields.io/badge/konten-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Lisensi kode: MIT](https://img.shields.io/badge/kode-MIT-blue.svg)](LICENSE-CODE)

Modul pelatihan berbahasa Indonesia untuk *confirmatory factor analysis* (CFA) dan *structural equation modeling* berbasis *partial least squares* (SEM-PLS) dengan SmartPLS 4. Seluruh materi memakai satu studi kasus kesehatan masyarakat: determinan perilaku Pemberantasan Sarang Nyamuk (PSN) 3M Plus menurut *Health Belief Model* (n = 300, data dummy).

**Penyusun:** Moch. Thoriq Assegaf Al-Ayubi · **Versi:** 1.0.1 (Desember 2026)

## Isi modul

| Bab | Topik |
| --- | --- |
| Pendahuluan | Tujuan, sasaran, studi kasus, rancangan sesi 2 hari (16 JPL) |
| 1 | Pengantar SEM, CB-SEM vs PLS-SEM, ukuran sampel (*inverse square root* dan G\*Power) |
| 2 | CFA, perbedaan CFA–EFA–PCA, CCA, model reflektif dan formatif |
| 3 | Validitas, reliabilitas, *model fit*, kamus parameter, algoritma tindakan bila cut-off tidak terpenuhi |
| 4 | Tahapan SEM-PLS standar, cara kerja algoritma PLS, *bootstrapping*, mediasi, moderasi |
| 5 | SEM-PLS *higher-order construct* (repeated indicator, embedded dan disjoint two-stage) |
| 6 | Penyajian tabel, grafik, dan interpretasi formal hasil |
| 7 | Data dummy, codebook, tiga latihan beserta kunci |

Modul ini mengintegrasikan ringkasan *SEM PLS Mastery: Tuntas dari Pemula hingga Mahir Tanpa Ribet* (Al-Ayubi, 2026).

## Struktur repositori

```
.
├── docs/                      # Sumber modul (Markdown) untuk situs web dan EPUB
│   ├── index.md … referensi.md
│   ├── assets/img/            # 11 diagram dan grafik
│   ├── data/                  # Data dummy latihan
│   │   ├── data_dummy_psn_sempls.csv       # impor ke SmartPLS (Latihan 1–2)
│   │   ├── data_dummy_psn_sempls.xlsx      # data + codebook + data tahap 2
│   │   └── data_dummy_psn_tahap2_hoc.csv   # cadangan Latihan 3 (HOC)
│   └── unduhan/               # EPUB untuk diunduh dari situs
├── epub/                      # Metadata, CSS, dan sampul EPUB
├── release/                   # EPUB hasil build
├── scripts/                   # Skrip Python untuk membangkitkan data dan memverifikasi kunci
├── mkdocs.yml                 # Konfigurasi situs (MkDocs Material)
└── .github/workflows/publish.yml   # Build otomatis ke GitHub Pages
```

## Cara memakai

**Membaca:** buka [situs modul](https://thoriqalayubi12.github.io/CFA_dan_SEMPLS/), unduh EPUB dari halaman *Releases* atau folder `release/`, atau baca langsung file di `docs/`.

**Berlatih:** impor `docs/data/data_dummy_psn_sempls.csv` ke SmartPLS 4, lalu ikuti Bab 7. Kunci hasil ada di Bab 6.

**Membangun ulang secara lokal:**

```bash
pip install -r requirements-docs.txt
mkdocs serve                    # pratinjau situs di http://127.0.0.1:8000
bash scripts/build_epub.sh      # membuat release/modul-sem-pls-kesehatan.epub (butuh pandoc)
```

## Situs dan unduhan

- Situs modul: https://thoriqalayubi12.github.io/CFA_dan_SEMPLS/
- E-book EPUB dan data: halaman [Releases](https://github.com/ThoriqAlayubi12/CFA_dan_SEMPLS/releases) atau folder `release/` dan `docs/data/`.

Workflow `publish.yml` membangun ulang situs dan EPUB setiap ada *push* ke `main`, dan melampirkan EPUB serta data ke *Releases* setiap ada *tag* `v*`.

## Catatan tentang data dan hasil

- Data adalah simulasi dari model HBM yang diketahui (`scripts/sim.py`, *seed* tetap). Data tidak mewakili populasi nyata.
- Kunci hasil dihitung dengan implementasi PLS-SEM Python (`scripts/pls.py`) yang meniru pengaturan bawaan SmartPLS (*path weighting*, kriteria henti 10⁻⁷) dan CFA ML dengan `semopy`. Estimasi titik (loading, β, R²) seharusnya sama atau hampir sama dengan SmartPLS; SD, t, p, dan CI bootstrap berbeda sedikit setiap *run*.

## Sitasi

Lihat [`CITATION.cff`](CITATION.cff). Contoh:

> Al-Ayubi, M. T. A. (2026). *Modul pelatihan CFA dan SEM-PLS dengan SmartPLS dalam konteks kesehatan* (Versi 1.0.1) [Modul pelatihan]. GitHub. https://github.com/ThoriqAlayubi12/CFA_dan_SEMPLS

## Lisensi

- Konten modul, gambar, dan data: [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).
- Kode di folder `scripts/`: [MIT](LICENSE-CODE).

SmartPLS adalah merek dagang SmartPLS GmbH. Modul ini tidak berafiliasi dengan SmartPLS GmbH.
