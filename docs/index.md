# Modul Pelatihan CFA dan SEM-PLS dengan SmartPLS dalam Konteks Kesehatan

**Penyusun:** Moch. Thoriq Assegaf Al-Ayubi  
**Versi:** 1.0.1 (Desember 2026)

!!! info "Unduhan"
    - [E-book EPUB](unduhan/modul-sem-pls-kesehatan.epub)
    - [Data dummy (CSV)](data/data_dummy_psn_sempls.csv) · [Data + codebook (XLSX)](data/data_dummy_psn_sempls.xlsx) · [Data tahap 2 HOC (CSV)](data/data_dummy_psn_tahap2_hoc.csv)

## Pendahuluan

Modul ini membekali peserta untuk menjalankan, mengevaluasi, dan melaporkan analisis *confirmatory factor analysis* (CFA) serta *structural equation modeling* berbasis *partial least squares* (SEM-PLS) dengan SmartPLS 4. Seluruh contoh menggunakan satu studi kasus kesehatan masyarakat agar alur dari pengukuran hingga interpretasi dapat diikuti secara utuh.

Modul ini mengintegrasikan ringkasan *SEM PLS Mastery: Tuntas dari Pemula hingga Mahir Tanpa Ribet* (Al-Ayubi, 2026), terutama algoritma pengecekan parameter (subbab 3.8), analisis moderasi (subbab 4.6), dan cara kerja algoritma pada HOC (subbab 5.6).

### Tujuan pelatihan

Setelah mengikuti pelatihan, peserta mampu:

1. Menjelaskan konsep dasar SEM, perbedaan CB-SEM dan PLS-SEM, serta dasar pemilihan metode.
2. Menspesifikasikan model pengukuran reflektif dan formatif dalam konteks instrumen kesehatan.
3. Menguji validitas konvergen, validitas diskriminan, reliabilitas, dan kecocokan model.
4. Menjalankan tahapan analisis SEM-PLS standar dan SEM-PLS *higher-order construct* (HOC) di SmartPLS 4.
5. Menyajikan tabel hasil dan menulis interpretasi formal sesuai standar publikasi ilmiah.

### Sasaran dan prasyarat

Sasaran modul adalah peneliti kesehatan, epidemiolog, tenaga promosi kesehatan, dosen, dan mahasiswa pascasarjana. Peserta diharapkan sudah memahami statistik dasar (korelasi, regresi linear, uji hipotesis) dan konsep skala Likert.

### Perangkat

- SmartPLS 4 (versi uji coba 30 hari atau lisensi *student/professional*) dari [smartpls.com](https://www.smartpls.com).
- File data latihan `data_dummy_psn_sempls.csv` dan buku kode `data_dummy_psn_sempls.xlsx` yang menyertai modul ini.
- Microsoft Excel atau perangkat lunak lembar kerja lain untuk menyusun tabel hasil.

### Studi kasus: perilaku PSN 3M Plus

Studi kasus berupa survei potong lintang terhadap 300 kepala rumah tangga di wilayah endemis demam berdarah dengue (DBD). Penelitian menguji faktor *Health Belief Model* (HBM) yang memengaruhi niat dan perilaku Pemberantasan Sarang Nyamuk (PSN) 3M Plus.

| Kode | Konstruk | Jumlah indikator | Peran dalam model |
| --- | --- | --- | --- |
| PK | Persepsi Kerentanan | 4 | Eksogen; dimensi HOC Persepsi Ancaman |
| PS | Persepsi Keparahan | 4 | Eksogen; dimensi HOC Persepsi Ancaman |
| PM | Persepsi Manfaat | 4 | Eksogen |
| PH | Persepsi Hambatan | 4 | Eksogen |
| EF | Efikasi Diri | 4 | Eksogen |
| NI | Niat Melakukan PSN | 3 | Mediator (endogen) |
| PR | Perilaku PSN 3M Plus | 4 | Endogen akhir |

### Rancangan sesi (2 hari, 16 JPL)

| Hari | Sesi | Materi | JPL |
| --- | --- | --- | --- |
| 1 | 1 | Pengantar SEM (Bab 1) | 2 |
| 1 | 2 | CFA dan evaluasi model pengukuran (Bab 2) | 2 |
| 1 | 3 | Validitas, reliabilitas, dan model fit (Bab 3) | 2 |
| 1 | 4 | Praktik model pengukuran dengan data dummy (Bab 7, Latihan 1) | 2 |
| 2 | 5 | Tahapan SEM-PLS standar (Bab 4, Latihan 2) | 3 |
| 2 | 6 | Tahapan SEM-PLS HOC (Bab 5, Latihan 3) | 3 |
| 2 | 7 | Penyajian dan interpretasi hasil (Bab 6) | 2 |
