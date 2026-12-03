# Bab 1. Pengantar SEM

SEM adalah teknik analisis multivariat generasi kedua. Teknik ini mengestimasi secara simultan hubungan antara konstruk yang tidak teramati langsung dan indikatornya, sekaligus hubungan antarkonstruk. Dalam kesehatan, banyak variabel kunci bersifat laten: persepsi risiko, literasi kesehatan, efikasi diri, kepatuhan minum obat, kualitas pelayanan, dan kualitas hidup.

### 1.1 Istilah dasar

| Istilah | Pengertian | Contoh pada studi kasus |
| --- | --- | --- |
| Variabel laten (konstruk) | Konsep teoretis yang tidak dapat diukur langsung | Efikasi Diri (EF) |
| Indikator (variabel manifes, item) | Variabel teramati yang mengukur konstruk | EF1–EF4 (skala Likert 1–5) |
| Konstruk eksogen | Konstruk yang tidak dijelaskan oleh konstruk lain dalam model | PK, PS, PM, PH, EF |
| Konstruk endogen | Konstruk yang dijelaskan oleh konstruk lain | NI, PR |
| Model pengukuran (*outer model*) | Hubungan konstruk dengan indikatornya | EF → EF1, EF2, EF3, EF4 |
| Model struktural (*inner model*) | Hubungan antarkonstruk sesuai hipotesis | EF → NI → PR |
| Mediator | Konstruk endogen yang menjembatani pengaruh konstruk lain | NI |

### 1.2 Dua pendekatan SEM

SEM terbagi menjadi dua keluarga besar yang saling melengkapi. Pemilihan didasarkan pada tujuan penelitian, bukan sekadar ukuran sampel atau distribusi data.

| Aspek | CB-SEM (berbasis kovarians) | PLS-SEM (berbasis varians/komposit) |
| --- | --- | --- |
| Tujuan utama | Konfirmasi teori, kecocokan model global | Prediksi dan penjelasan varians konstruk endogen |
| Pandangan konstruk | *Common factor* | Komposit (kombinasi linear indikator) |
| Estimator | *Maximum likelihood* (ML) dan variannya | Rangkaian regresi OLS iteratif |
| Kecocokan model | Inti evaluasi (χ², CFI, TLI, RMSEA, SRMR) | Pelengkap (SRMR, NFI); fokus pada R² dan daya prediksi |
| Konstruk formatif | Terbatas, butuh syarat identifikasi | Mudah ditangani (Mode B) |
| Ukuran sampel | Umumnya besar (≥200) untuk model kompleks | Lebih fleksibel, tetap butuh analisis daya |
| Skor konstruk | Tidak tunggal (*factor indeterminacy*) | Tersedia untuk analisis lanjutan |
| Perangkat | AMOS, Mplus, lavaan, SmartPLS 4 (modul CB-SEM) | SmartPLS 4, seminr (R), ADANCO |

Perbedaan mendasar kedua pendekatan terletak pada cara memandang konstruk dan pada apa yang dioptimalkan saat estimasi.

CB-SEM memandang konstruk sebagai *common factor*: faktor hanya terbentuk dari varians yang dimiliki bersama oleh seluruh indikatornya. Varians yang tidak dimiliki bersama dipisahkan sebagai *measurement error* (δ). Algoritma CB-SEM mencari parameter (loading, koefisien jalur, varians) yang membuat matriks kovarians yang diturunkan dari model, Σ(θ), semirip mungkin dengan matriks kovarians sampel (S). Karena itu, pertanyaan utama CB-SEM adalah: apakah teori yang kita susun mampu mereproduksi pola hubungan dalam data? Jawabannya diberikan oleh uji χ² dan indeks *goodness of fit*.

PLS-SEM memandang konstruk sebagai *composite*, yaitu jumlah tertimbang (*weighted sum*) dari indikatornya. Algoritma PLS menaksir bobot (*weights*) secara iteratif, membentuk skor konstruk, lalu menaksir koefisien jalur dengan regresi OLS. Tujuannya adalah memaksimalkan varians konstruk endogen yang dapat dijelaskan (R²). Pertanyaan utama PLS-SEM adalah: seberapa baik model menjelaskan dan memprediksi konstruk target?

Konsekuensi praktisnya ada empat:

1. **Bias estimasi.** Bila data sesungguhnya mengikuti model *common factor*, komposit PLS ikut memuat sebagian *error*. Akibatnya loading cenderung sedikit lebih tinggi dan koefisien jalur sedikit lebih rendah daripada nilai populasi. Bias ini mengecil seiring bertambahnya jumlah indikator dan ukuran sampel. *Consistent PLS* (PLSc) tersedia di SmartPLS untuk mengoreksinya.
2. **Asumsi distribusi dan inferensi.** Estimator ML pada CB-SEM mengasumsikan normalitas multivariat (tersedia varian *robust*). PLS-SEM tidak mengasumsikan distribusi tertentu; signifikansi diuji dengan *bootstrapping* (subbab 4.3).
3. **Identifikasi model.** CB-SEM memerlukan model yang teridentifikasi (derajat bebas ≥ 0, idealnya ≥ 3 indikator per faktor). PLS-SEM tidak memiliki masalah identifikasi, sehingga konstruk dengan satu atau dua indikator dan konstruk formatif lebih mudah ditangani.
4. **Evaluasi model.** CB-SEM menitikberatkan kecocokan model global. PLS-SEM menitikberatkan kualitas pengukuran, R², f², dan daya prediksi *out-of-sample*.

Sebagai analogi, CB-SEM menguji apakah "peta" (teori) sesuai dengan "wilayah" (data) secara keseluruhan. PLS-SEM menggunakan peta tersebut untuk membangun alat penjelas dan prediksi terbaik bagi tujuan tertentu. Dalam penelitian kesehatan, validasi struktur faktor instrumen kualitas hidup lebih cocok dengan CB-SEM. Analisis determinan perilaku pencegahan penyakit dengan banyak konstruk dan mediator lebih cocok dengan PLS-SEM. Pemilihan metode sebaiknya didasarkan pada tujuan penelitian dan sifat konstruk, bukan semata-mata karena sampel kecil atau data tidak normal.

![Gambar 1.1 Logika estimasi CB-SEM dan PLS-SEM](assets/img/gambar-cbsem-vs-plssem.png)

*Gambar 1.1 Logika estimasi CB-SEM dan PLS-SEM.*

Pada CB-SEM panah mengalir dari faktor ke indikator dan setiap indikator memiliki *error* tersendiri; pada PLS-SEM indikator digabung dengan bobot w menjadi satu skor komposit.

SmartPLS 4 kini menyediakan PLS-SEM dan CB-SEM dalam satu lingkungan kerja, termasuk CFA berbasis ML ([SmartPLS, CFA](https://smartpls.com/documentation/algorithms-and-techniques/cfa)). Peserta dapat menjalankan CFA klasik dan SEM-PLS pada data yang sama.

### 1.3 Kapan memilih PLS-SEM

PLS-SEM tepat digunakan bila:

- Tujuan penelitian adalah memprediksi atau menjelaskan konstruk target, misalnya faktor penentu perilaku pencegahan penyakit.
- Model kompleks, dengan banyak konstruk, mediator, atau *higher-order construct*.
- Model memuat konstruk formatif, misalnya indeks status sosial ekonomi.
- Skor konstruk dibutuhkan untuk analisis lanjutan, misalnya IPMA atau pemetaan prioritas intervensi.
- Teori masih berkembang dan penelitian bersifat eksploratif-konfirmatori.

CB-SEM lebih tepat bila tujuan utamanya menguji kecocokan teori secara global dengan asumsi *common factor*, misalnya validasi struktur faktor instrumen baru lintas populasi.

### 1.4 Ukuran sampel minimum

Aturan "10 kali jumlah panah" tidak lagi direkomendasikan karena mengabaikan besar efek dan daya uji. Metode *inverse square root* (Kock & Hadaya, 2018) menaksir sampel minimum dari koefisien jalur terkecil yang diharapkan (p\_min), pada α = 5% dan daya 80%:

$$
n_{\min} > \left( \frac{2{,}486}{\left| p_{\min} \right|} \right)^{2}
$$

| Koefisien jalur terkecil yang diharapkan | Sampel minimum |
| --- | --- |
| 0,10 | 619 |
| 0,15 | 275 |
| 0,20 | 155 |
| 0,25 | 99 |
| 0,30 | 69 |

Studi kasus (n = 300) memadai untuk mendeteksi koefisien jalur sekitar 0,15 atau lebih. Alternatif lain adalah analisis daya dengan G\*Power berdasarkan jumlah prediktor maksimum pada satu konstruk endogen.

#### Perhitungan sampel dengan G\*Power

G\*Power (Faul et al., 2009) menghitung sampel minimum berdasarkan analisis daya uji (*power analysis*). Dalam PLS-SEM, perhitungan dilakukan pada bagian model yang paling "berat", yaitu konstruk endogen yang menerima panah terbanyak. Pada studi kasus, konstruk tersebut adalah Niat (NI) yang menerima 5 panah (PK, PS, PM, PH, EF).

Langkah di G\*Power 3.1:

1. **Test family:** pilih *F tests*.
2. **Statistical test:** pilih *Linear multiple regression: Fixed model, R² deviation from zero*.
3. **Type of power analysis:** pilih *A priori: Compute required sample size – given α, power, and effect size*.
4. **Input parameters:**
    - *Effect size f²* = 0,15 (efek sedang menurut Cohen). Bila peneliti memiliki perkiraan R² dari studi terdahulu, klik *Determine* dan masukkan R² tersebut.
    - *α err prob* = 0,05.
    - *Power (1−β err prob)* = 0,80 (secara umum dalam penelitian kesehatan masyarakat berbasis populasi) atau 0,95 (lebih ketat).
    - *Number of predictors* = 5.
5. Klik **Calculate**.

Hasil untuk studi kasus (f² = 0,15; α = 0,05; power = 0,80; 5 prediktor): *noncentrality parameter* λ = 13,80; *critical F* = 2,32; *numerator df* = 5; *denominator df* = 86; *total sample size* = **92**; *actual power* = 0,804. *Dengan power 0,95, sampel minimum menjadi 138.*

![Gambar 1.2 Hasil perhitungan G*Power untuk studi kasus](assets/img/gambar-gpower.png)

*Gambar 1.2 Tampilan G\*Power 3.1.9.7 untuk f² = 0,15; α = 0,05; power = 0,80; 5 prediktor.*

Makna setiap parameter:

| Parameter | Arti | Kegunaan dalam perhitungan |
| --- | --- | --- |
| α (*type I error*) | Peluang menyimpulkan ada pengaruh padahal sebenarnya tidak ada | Menentukan batas penolakan H0; umumnya 0,05 |
| Power (1 − β) | Peluang mendeteksi pengaruh yang memang ada; β adalah peluang *type II error* | Makin tinggi power, makin besar sampel yang dibutuhkan |
| *Effect size* f² | Besar pengaruh yang ingin dideteksi, diturunkan dari R² | Makin kecil efek yang ingin dideteksi, makin besar sampel |
| *Number of predictors* | Jumlah panah terbanyak yang menuju satu konstruk endogen | Menentukan derajat bebas uji F |
| λ (*noncentrality parameter*) | f² × n; ukuran seberapa jauh distribusi F di bawah H1 bergeser dari H0 | Dipakai G\*Power untuk menghitung power aktual |

Hubungan R² dan f² untuk tombol *Determine*:

$$
f^2 = \frac{R^2}{1 - R^2}
$$

Contoh: perkiraan R² = 0,13 menghasilkan f² ≈ 0,15.

**Tabel 1.1** Sampel minimum G\*Power menurut jumlah prediktor, *effect size*, dan power (α = 0,05)

| Jumlah prediktor | f² 0,02; power 0,80 | f² 0,15; power 0,80 | f² 0,35; power 0,80 | f² 0,02; power 0,95 | f² 0,15; power 0,95 | f² 0,35; power 0,95 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 395 | 55 | 25 | 652 | 89 | 40 |
| 2 | 485 | 68 | 31 | 776 | 107 | 48 |
| 3 | 550 | 77 | 36 | 863 | 119 | 54 |
| 4 | 602 | 85 | 40 | 934 | 129 | 59 |
| 5 | 647 | 92 | 43 | 995 | 138 | 63 |
| 6 | 688 | 98 | 46 | 1.050 | 146 | 67 |
| 7 | 725 | 103 | 49 | 1.099 | 153 | 70 |
| 8 | 759 | 109 | 52 | 1.145 | 160 | 74 |

Rekomendasi praktis:

- Hitung sampel dengan G*Power dan metode *inverse square root*, lalu gunakan angka yang lebih besar. Pada studi kasus, G*Power memberi 92 (power 0,80), sedangkan *inverse square root* untuk p\_min = 0,15 memberi 275.
- Tambahkan cadangan untuk *non-response* atau data tidak lengkap: n\_akhir = n / (1 − proporsi *non-response*). Dengan perkiraan *non-response* 10%, 275 menjadi 306.
- Bila desain sampling bertahap (*cluster sampling*), kalikan dengan *design effect*.

### 1.5 Notasi diagram di SmartPLS

- Lingkaran (biru) = konstruk; persegi panjang (kuning) = indikator.
- Panah dari konstruk ke indikator = pengukuran reflektif (Mode A); panah dari indikator ke konstruk = pengukuran formatif (Mode B).
- Panah antarkonstruk = hipotesis jalur struktural; angka di panah adalah koefisien jalur (β) setelah estimasi.
- Angka di dalam lingkaran konstruk endogen adalah R².
