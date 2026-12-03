# Bab 4. Tahap-tahap Analisis SEM-PLS Standar

Analisis SEM-PLS standar terdiri atas sepuluh tahap: dari spesifikasi model hingga analisis mediasi. Tahap 1–4 menyiapkan model, tahap 5–6 mengevaluasi pengukuran, dan tahap 7–10 menguji hipotesis serta daya prediksi.

### 4.1 Model penelitian dan hipotesis

| Kode | Hipotesis | Jalur |
| --- | --- | --- |
| H1 | Persepsi kerentanan berpengaruh positif terhadap niat PSN | PK → NI |
| H2 | Persepsi keparahan berpengaruh positif terhadap niat PSN | PS → NI |
| H3 | Persepsi manfaat berpengaruh positif terhadap niat PSN | PM → NI |
| H4 | Persepsi hambatan berpengaruh negatif terhadap niat PSN | PH → NI |
| H5 | Efikasi diri berpengaruh positif terhadap niat PSN | EF → NI |
| H6 | Niat berpengaruh positif terhadap perilaku PSN | NI → PR |
| H7 | Efikasi diri berpengaruh positif terhadap perilaku PSN | EF → PR |
| H8 | Persepsi hambatan berpengaruh negatif terhadap perilaku PSN | PH → PR |
| H9a–e | Niat memediasi pengaruh PK, PS, PM, PH, dan EF terhadap perilaku PSN | X → NI → PR |

![Gambar 4.1 Model penelitian HBM dan hipotesis](assets/img/gambar-model-penelitian-hbm.png)

*Gambar 4.1 Model penelitian HBM dan hipotesis.*

Niat menjadi simpul tengah: kelima faktor HBM mengarah ke niat, sedangkan efikasi diri dan hambatan juga diuji pengaruh langsungnya terhadap perilaku.

### 4.2 Langkah analisis di SmartPLS 4

**Cara kerja algoritma PLS-SEM.** Algoritma bekerja secara iteratif dalam dua tahap yang diulang hingga konvergen:

1. **Outer approximation:** skor sementara setiap konstruk dihitung sebagai kombinasi tertimbang indikatornya.
2. **Inner approximation:** skor konstruk diperbarui berdasarkan konstruk lain yang terhubung dengannya dalam model struktural. Bobot hubungan antarkonstruk ditentukan oleh *weighting scheme*; *path weighting scheme* adalah pilihan yang dianjurkan.
3. **Pembaruan bobot:** *outer weight* dihitung ulang dari skor hasil *inner approximation*, dengan Mode A (*correlation weights*) untuk konstruk reflektif atau Mode B (*regression weights*) untuk konstruk formatif.
4. **Uji konvergensi:** iterasi berhenti bila perubahan bobot antariterasi lebih kecil dari kriteria henti (10⁻⁷).
5. **Estimasi akhir:** setelah konvergen, skor konstruk final dipakai untuk menghitung loading, koefisien jalur (regresi OLS), dan R².

Karena estimasi bersifat parsial (satu blok regresi pada satu waktu), PLS tetap dapat berjalan pada model kompleks dengan sampel yang relatif kecil.

**Langkah analisis:**

1. **Persiapan data.** Periksa data hilang, *straight-lining*, dan outlier. Beri kode data hilang yang seragam (misalnya −99). Simpan data dalam format .csv, .xlsx, .txt, atau .sav. Baris pertama berisi nama variabel tanpa spasi.
2. **Impor data.** Buat proyek baru (*New project*), lalu pilih *Import data file*. Periksa ringkasan deskriptif (rerata, simpangan baku, skewness, kurtosis) dan pastikan jumlah observasi sesuai (n = 300).
3. **Gambar model.** Pilih *Create model* dengan tipe PLS-SEM. Seret indikator ke kanvas, beri nama konstruk, lalu hubungkan konstruk dengan panah sesuai hipotesis. Indikator demografis (ID, Umur, JK, Pendidikan, Wilayah) tidak dimasukkan ke model.
4. **Atur dan jalankan algoritma PLS-SEM.** Pengaturan bawaan: *path weighting scheme*, iterasi maksimum 3.000, kriteria henti 10⁻⁷, data distandardisasi. Pastikan algoritma konvergen (jumlah iterasi jauh di bawah batas maksimum).
5. **Evaluasi model pengukuran (Bab 3).** Baca *Outer loadings*, *Construct reliability and validity*, dan *Discriminant validity* (HTMT, Fornell–Larcker, *cross loadings*). Hapus item bermasalah satu per satu dan ulangi tahap 4.
6. **Uji signifikansi HTMT.** Jalankan *Bootstrapping* dan baca batas atas CI 97,5% HTMT pada laporan *Discriminant validity*.
7. **Evaluasi kolinearitas struktural.** Baca *Collinearity statistics (VIF) – Inner model*; seluruh nilai sebaiknya < 3.
8. **Bootstrapping jalur.** Jalankan *Bootstrapping* dengan 5.000 subsampel (10.000 untuk hasil akhir publikasi), metode CI persentil, uji dua arah (atau satu arah bila hipotesis berarah dan dinyatakan sejak awal), α = 0,05. Pilih opsi hasil lengkap agar *Specific indirect effects* dan *Total effects* tersedia.
9. **Evaluasi daya penjelas dan prediksi.** Laporkan R², R² adjusted, dan f² dari hasil algoritma PLS-SEM. Jalankan *PLSpredict* (k = 10 fold, 10 repetisi), lalu bandingkan Q²predict, RMSE, dan MAE terhadap model regresi linear (LM). Sejak SmartPLS 4, *blindfolding* tidak lagi tersedia dan digantikan oleh PLSpredict dan CVPAT ([SmartPLS, Blindfolding](https://smartpls.com/documentation/algorithms-and-techniques/resampling-and-inference/blindfolding)).
10. **Analisis mediasi.** Klasifikasikan mediasi berdasarkan signifikansi efek tidak langsung dan efek langsung (tabel 4.3).

### 4.3 Bootstrapping

*Bootstrapping* adalah teknik *resampling* nonparametrik untuk menaksir ketelitian (*standard error*) dan signifikansi suatu estimasi tanpa mengasumsikan bentuk distribusi data (Efron & Tibshirani, 1993). Teknik ini wajib dalam PLS-SEM karena PLS tidak memiliki rumus *standard error* analitis seperti regresi biasa.

**Mengapa diperlukan.** Koefisien jalur yang kita peroleh hanya berasal dari satu sampel. Bila penelitian diulang pada sampel lain, nilainya akan sedikit berbeda. Pertanyaannya: seberapa besar variasi tersebut, dan apakah nilai nol (tidak ada pengaruh) masih termasuk dalam rentang variasi itu? Karena kita tidak dapat mengulang survei ribuan kali, *bootstrapping* menyimulasikannya dengan memperlakukan sampel sebagai "miniatur populasi".

![Gambar 4.2 Proses bootstrapping](assets/img/gambar-proses-bootstrapping.png)

*Gambar 4.2 Proses bootstrapping.*

**Langkah kerja:**

1. Estimasi model pada data asli (n = 300) menghasilkan koefisien asli, disebut *original sample* (O).
2. Ambil sampel baru berukuran sama (300) secara acak **dengan pengembalian** (*with replacement*). Akibatnya satu responden bisa terambil dua kali atau lebih, sementara responden lain tidak terambil.
3. Jalankan ulang algoritma PLS pada sampel baru tersebut dan simpan seluruh koefisiennya.
4. Ulangi langkah 2–3 sebanyak 5.000 kali (disebut *subsamples*).
5. Dari 5.000 nilai tersebut, hitung rata-rata (M), simpangan baku (STDEV, sebagai *standard error*), nilai t = O/STDEV, nilai p, dan *confidence interval*.

**Membaca hasil.** Pada metode persentil, CI 95% adalah nilai ke-2,5% dan ke-97,5% dari 5.000 koefisien yang telah diurutkan. Bila rentang tersebut tidak memuat nol, pengaruh dinyatakan signifikan pada α = 0,05.

![Gambar 4.3 Distribusi bootstrap koefisien jalur EF → PR dan NI → PR](assets/img/gambar-distribusi-bootstrap.png)

*Gambar 4.3 Distribusi bootstrap koefisien jalur EF → PR dan NI → PR.*

Distribusi NI → PR berada jauh di kanan nol, sehingga pengaruh niat terhadap perilaku signifikan. Distribusi EF → PR sebagian melewati nol, sehingga pengaruh langsung efikasi diri terhadap perilaku tidak dapat dibedakan dari nol.

**Pengaturan bootstrapping di SmartPLS 4:**

| Pengaturan | Pilihan yang dianjurkan | Penjelasan |
| --- | --- | --- |
| *Subsamples* | 5.000 (eksplorasi); 10.000 (hasil akhir publikasi) | Makin banyak subsampel, makin stabil nilai p dan CI; waktu komputasi bertambah |
| *Amount of results* | *Complete* | Diperlukan agar *specific indirect effects*, *total effects*, dan CI HTMT tersedia |
| *Confidence interval method* | *Percentile bootstrap* | Metode yang dianjurkan Hair et al. (2022); BCa dipakai bila distribusi bootstrap sangat miring |
| *Test type* | *Two tailed* | *One tailed* hanya bila arah hipotesis ditetapkan sebelum analisis |
| *Significance level* | 0,05 | Menentukan batas CI (95%) dan nilai t kritis |
| *Random seed* | *Fixed seed* | Membuat hasil dapat direplikasi; dengan *random seed* nilai STDEV, t, p sedikit berubah tiap *run* |

**Catatan.** *Bootstrapping* tidak mengubah estimasi koefisien (O). Yang dihasilkan adalah ketelitian dan signifikansinya. Karena itu, koefisien dibaca dari algoritma PLS, sedangkan signifikansi dibaca dari *bootstrapping*.

### 4.4 Klasifikasi mediasi (Zhao et al., 2010; Nitzl et al., 2016)

| Efek tidak langsung (a×b) | Efek langsung (c′) | Jenis mediasi |
| --- | --- | --- |
| Signifikan | Tidak signifikan | *Indirect-only* (mediasi penuh) |
| Signifikan | Signifikan, arah sama dengan a×b | Komplementer (mediasi parsial) |
| Signifikan | Signifikan, arah berlawanan | Kompetitif (mediasi parsial) |
| Tidak signifikan | Signifikan | *Direct-only* (tidak ada mediasi) |
| Tidak signifikan | Tidak signifikan | Tidak ada efek |

Uji Sobel tidak dianjurkan karena mengasumsikan distribusi normal efek tidak langsung. Gunakan confidence interval (CI) bootstrap persentil.

### 4.5 Analisis lanjutan (opsional)

- **Multigroup analysis (MGA):** membandingkan koefisien jalur antara wilayah perkotaan dan perdesaan (variabel `Wilayah`), didahului uji invariansi pengukuran MICOM.
- **Importance–performance map analysis (IPMA):** memetakan konstruk dengan pengaruh total tinggi tetapi kinerja rendah sebagai prioritas intervensi promosi kesehatan.
- **CVPAT:** menguji apakah daya prediksi model lebih baik secara signifikan dibanding *indicator average* dan model linear.

### 4.6 Analisis moderasi

Moderasi menguji apakah kekuatan atau arah hubungan antara dua konstruk bergantung pada konstruk ketiga (moderator). Contoh dalam kesehatan: apakah dukungan keluarga memperkuat pengaruh niat terhadap perilaku PSN, sehingga kesenjangan niat–perilaku (*intention–behavior gap*) lebih kecil pada keluarga dengan dukungan tinggi.

**Jenis moderator.** Moderator kontinu (skor konstruk) diuji dengan *interaction term*. Moderator kategorik (misalnya wilayah perkotaan dan perdesaan) lebih tepat diuji dengan *multigroup analysis* (MGA).

**Cara membentuk interaction term di SmartPLS 4:**

| Pendekatan | Cara kerja | Kapan dipakai |
| --- | --- | --- |
| *Two-stage* (bawaan SmartPLS 4) | Skor konstruk dari tahap 1 dikalikan untuk membentuk *interaction term* tunggal | Pilihan umum; wajib bila prediktor atau moderator formatif |
| *Product indicator* | Setiap indikator prediktor dikalikan dengan setiap indikator moderator | Hanya untuk konstruk reflektif; jumlah indikator cepat membengkak |
| *Orthogonalizing* | Residu dari regresi produk indikator terhadap indikator asal dipakai sebagai indikator interaksi | Bila ingin mengurangi kolinearitas antara efek utama dan interaksi |

Becker et al. (2018) menganjurkan pendekatan *two-stage* dengan data terstandardisasi untuk sebagian besar situasi.

**Langkah di SmartPLS 4:**

1. Klik kanan konstruk endogen, lalu pilih *Add moderating effect*.
2. Tentukan konstruk moderator dan prediktor yang dimoderasi; pilih metode *two-stage*.
3. Jalankan *PLS-SEM algorithm* dan *bootstrapping* (5.000 subsampel).
4. Uji signifikansi jalur *interaction term* terhadap konstruk endogen.
5. Baca grafik *simple slope analysis* yang disediakan SmartPLS: garis hubungan prediktor–endogen pada moderator rendah (−1 SD), rata-rata, dan tinggi (+1 SD).

**Interpretasi:**

- *Interaction term* positif dan signifikan: moderator memperkuat hubungan.
- *Interaction term* negatif dan signifikan: moderator memperlemah hubungan.
- Efek utama prediktor dibaca sebagai efek pada nilai moderator rata-rata (karena data terstandardisasi).
- Ukuran efek moderasi (f²) umumnya kecil. Kenny (2018) menyarankan ambang 0,005 / 0,01 / 0,025 untuk efek kecil / sedang / besar.

**Praktik baik pelaporan.** Laporkan β, *t-statistic*, *p-value*, CI 95%, f², dan keputusan hipotesis dalam satu tabel. Sertakan grafik *simple slope* untuk moderasi yang signifikan.
