# Bab 2. CFA dan Evaluasi Model Pengukuran

Model struktural hanya dapat ditafsirkan bila model pengukurannya valid dan reliabel. Karena itu, evaluasi model pengukuran selalu mendahului pengujian hipotesis. Bab ini membahas dua jalur evaluasi: CFA klasik berbasis kovarians dan *confirmatory composite analysis* (CCA) dalam PLS-SEM.

### 2.1 CFA klasik (CB-SEM)

CFA menguji apakah struktur faktor yang dihipotesiskan secara teoretis sesuai dengan data. Peneliti menetapkan sejak awal indikator mana yang memuat konstruk mana. Setiap indikator dimodelkan sebagai fungsi dari faktor ditambah measurement error (bagian varians indikator yang tidak dijelaskan oleh faktor, yaitu kesalahan acak pengukuran dan varians unik item):

$$
x_i = \lambda_i \xi + \delta_i
$$

Parameter yang dinilai adalah *standardized loading* (λ), signifikansinya, korelasi antarfaktor, dan kecocokan model global. Di SmartPLS 4, CFA dijalankan melalui modul CB-SEM dengan estimator ML (Hair et al., 2025).

Langkah CFA di SmartPLS 4:

1. Buat model baru dan pilih tipe model CB-SEM.
2. Gambar seluruh konstruk beserta indikatornya; jangan tambahkan panah jalur antarkonstruk. Konstruk dibiarkan saling berkorelasi.
3. Jalankan algoritma CB-SEM (estimator ML; gunakan varian robust bila data tidak normal).
4. Baca *standardized loadings*, nilai p, CR, AVE, serta indeks kecocokan (χ²/df, CFI, TLI, RMSEA, SRMR).
5. Lakukan respesifikasi hanya bila didukung teori, misalnya menghapus item bermuatan rendah. Hindari menambah error covariance (korelasi antar-error) semata-mata untuk memperbaiki fit.

**Kegunaan CFA dalam penelitian kesehatan:**

- **Validasi konstruk instrumen.** Membuktikan bahwa kuesioner (misalnya skala efikasi diri atau stigma TB) benar-benar mengukur dimensi yang dirancang.
- **Uji adaptasi lintas budaya.** Menguji apakah struktur faktor instrumen asing (misalnya WHOQOL-BREF) tetap berlaku setelah diterjemahkan ke bahasa Indonesia.
- **Uji invariansi pengukuran.** Menguji apakah instrumen bermakna sama pada kelompok berbeda (laki-laki dan perempuan, kota dan desa) sebelum membandingkan skornya.
- **Langkah awal SEM.** Memastikan model pengukuran valid sebelum menguji hubungan struktural (pendekatan dua langkah Anderson & Gerbing, 1988).
- **Memperoleh estimasi reliabilitas yang lebih tepat.** CR dan AVE dihitung dari loading terstandar yang telah memperhitungkan *measurement error*.

### 2.2 Perbedaan CFA, EFA, dan PCA

Ketiga teknik sering tertukar karena sama-sama menghasilkan "muatan" (*loadings*). Perbedaannya terletak pada tujuan, asumsi tentang varians, dan seberapa jauh struktur ditentukan sebelum analisis.

*Principal component analysis* (PCA) adalah teknik reduksi data. PCA merangkum seluruh varians indikator (varians bersama, varians unik, dan *error*) menjadi sejumlah kecil komponen. Komponen adalah kombinasi linear indikator, sehingga panah mengarah dari indikator ke komponen. PCA tidak mengasumsikan adanya variabel laten dan tidak memisahkan *error*. PCA tepat dipakai untuk membuat indeks, misalnya indeks kekayaan rumah tangga dari kepemilikan aset dalam data SDKI.

*Exploratory factor analysis* (EFA) adalah teknik untuk menemukan struktur laten ketika teori belum kuat. EFA hanya menganalisis varians bersama (*common variance*). Jumlah faktor ditentukan dari data (misalnya *eigenvalue* > 1, *scree plot*, *parallel analysis*), dan setiap item boleh memuat semua faktor. Hasilnya dirotasi (varimax, promax, oblimin) agar mudah ditafsirkan. EFA tepat dipakai pada tahap pengembangan instrumen baru.

*Confirmatory factor analysis* (CFA) menguji struktur yang telah ditetapkan teori. Peneliti menentukan jumlah faktor, item mana yang memuat faktor mana, dan muatan silang ditetapkan nol. CFA menghasilkan uji statistik kecocokan model (χ², CFI, RMSEA) sehingga teori dapat diterima atau ditolak. Urutan yang dianjurkan adalah EFA pada satu sampel, lalu CFA pada sampel lain, bukan pada data yang sama.

![Gambar 2.1 Perbandingan PCA, EFA, dan CFA](assets/img/gambar-pca-efa-cfa.png)

*Gambar 2.1 Perbandingan PCA, EFA, dan CFA.*

**Tabel 2.1** Ringkasan perbedaan PCA, EFA, dan CFA

| Aspek | PCA | EFA | CFA |
| --- | --- | --- | --- |
| Tujuan | Reduksi data, membuat indeks | Menemukan struktur laten | Menguji struktur yang dihipotesiskan |
| Varians yang dianalisis | Total (bersama + unik + *error*) | Bersama saja | Bersama saja; *error* dimodelkan eksplisit |
| Arah hubungan | Indikator → komponen | Faktor → indikator | Faktor → indikator |
| Jumlah faktor | Ditentukan dari data | Ditentukan dari data | Ditetapkan teori sebelum analisis |
| Muatan silang (*cross-loading*) | Semua diestimasi | Semua diestimasi | Ditetapkan nol kecuali dihipotesiskan |
| Rotasi | Opsional | Diperlukan | Tidak ada |
| Uji kecocokan model | Tidak ada | Terbatas | Ada (χ², CFI, TLI, RMSEA, SRMR) |
| Perangkat | SPSS, Stata, R | SPSS, Stata, R (psych), JASP | SmartPLS 4 (CB-SEM), AMOS, Mplus, lavaan |
| Contoh kesehatan | Indeks kekayaan rumah tangga | Pengembangan skala kepatuhan baru | Validasi WHOQOL-BREF versi Indonesia |

### 2.3 Confirmatory composite analysis (CCA) dalam PLS-SEM

CCA adalah prosedur sistematis untuk mengonfirmasi model pengukuran dalam PLS-SEM (Hair et al., 2020). CCA tidak bergantung pada indeks kecocokan global, tetapi pada serangkaian kriteria kualitas pengukuran.

| Langkah | Model reflektif | Model formatif |
| --- | --- | --- |
| 1 | *Outer loading* dan signifikansinya | Validitas konvergen (analisis redundansi) |
| 2 | Reliabilitas indikator (λ²) | Kolinearitas indikator (VIF) |
| 3 | Reliabilitas komposit (ρA, ρC) dan Cronbach's alpha | Besar dan signifikansi *outer weight* |
| 4 | Validitas konvergen (AVE) | *Outer loading* indikator dengan *weight* tidak signifikan |
| 5 | Validitas diskriminan (HTMT) | Validitas nomologis |
| 6 | Validitas nomologis dan prediktif | Validitas prediktif |

### 2.4 Model pengukuran reflektif dan formatif

Arah hubungan konstruk–indikator harus ditetapkan berdasarkan teori sebelum analisis. Kesalahan spesifikasi akan menghasilkan koefisien jalur yang bias.

| Kriteria | Reflektif (Mode A) | Formatif (Mode B) |
| --- | --- | --- |
| Arah kausal | Konstruk → indikator | Indikator → konstruk |
| Hubungan antarindikator | Saling berkorelasi tinggi, dapat dipertukarkan | Tidak harus berkorelasi, tidak dapat dipertukarkan |
| Dampak menghapus indikator | Makna konstruk tidak berubah | Makna konstruk berubah |
| Evaluasi | Loading, AVE, CR, HTMT | VIF, weight, loading, redundansi |
| Contoh kesehatan | Efikasi diri, niat, persepsi kerentanan | Indeks sosial ekonomi (pendidikan, pendapatan, pekerjaan); indeks akses layanan |

![Gambar 2.2 Model pengukuran reflektif dan formatif](assets/img/gambar-reflektif-formatif.png)

*Gambar 2.2 Model pengukuran reflektif dan formatif.*

**Model reflektif.** Konstruk dianggap sebagai penyebab jawaban responden pada setiap item. Seseorang dengan efikasi diri tinggi cenderung menjawab "sangat setuju" pada semua item efikasi diri, sehingga item-item tersebut berkorelasi tinggi. Setiap indikator memiliki *measurement error* sendiri:

$$
x_i = \lambda_i \, \xi + \delta_i
$$

Karena semua item mencerminkan konstruk yang sama, item dapat dipertukarkan. Menghapus satu item yang lemah tidak mengubah makna konstruk, asalkan item yang tersisa masih mewakili cakupan isinya. Evaluasinya menggunakan loading, reliabilitas komposit, AVE, dan HTMT.

**Model formatif.** Indikator dianggap sebagai komponen yang secara bersama-sama membentuk konstruk. Status sosial ekonomi naik karena pendidikan, pendapatan, atau pekerjaan meningkat, bukan sebaliknya. Ketiga indikator tidak harus berkorelasi: pendidikan tinggi tidak menjamin pendapatan tinggi. Konstruk adalah kombinasi linear indikatornya:

$$
\eta = \sum_{i=1}^{K} w_i \, x_i \; (+\, \zeta \text{ pada CB-SEM})
$$

Setiap indikator menyumbang aspek yang unik, sehingga menghapus satu indikator mengubah definisi konstruk. Reliabilitas internal (alpha, CR, AVE) tidak relevan untuk model formatif. Evaluasinya menggunakan VIF, besar dan signifikansi *outer weight*, *outer loading*, dan validitas konvergen melalui analisis redundansi.

**Empat aturan keputusan (Jarvis et al., 2003).** Ajukan empat pertanyaan berikut. Bila jawabannya cenderung "ya", gunakan model formatif.

1. **Arah kausalitas:** apakah perubahan indikator menyebabkan perubahan konstruk (bukan sebaliknya)?
2. **Keterpertukaran:** apakah setiap indikator mewakili aspek berbeda, sehingga menghapusnya mengubah makna konstruk?
3. **Kovariasi:** apakah perubahan satu indikator tidak harus diikuti perubahan indikator lain?
4. **Jaringan nomologis:** apakah setiap indikator dapat memiliki anteseden dan konsekuensi yang berbeda?

**Contoh pada penelitian kesehatan:**

| Konstruk | Spesifikasi yang lazim | Alasan |
| --- | --- | --- |
| Efikasi diri minum obat TB | Reflektif | Item mencerminkan satu keyakinan yang sama |
| Persepsi risiko DBD | Reflektif | Item mencerminkan penilaian risiko yang sama |
| Status sosial ekonomi | Formatif | Pendidikan, pendapatan, dan pekerjaan membentuk status |
| Akses pelayanan kesehatan | Formatif | Jarak, biaya, waktu tunggu, dan jam layanan adalah aspek berbeda |
| Kesiapan puskesmas (sarana, SDM, logistik) | Formatif | Kekurangan satu aspek tidak tercermin pada aspek lain |
| Perilaku PSN 3M Plus | Dapat diperdebatkan | Reflektif bila dipandang sebagai kecenderungan umum; formatif bila dipandang sebagai gabungan tindakan |

**Akibat salah spesifikasi.** Memperlakukan konstruk formatif sebagai reflektif adalah kesalahan paling umum. Peneliti lalu menghapus indikator berloading rendah yang sebenarnya penting, sehingga makna konstruk berubah dan koefisien jalur menjadi bias. Simulasi Jarvis et al. (2003) menunjukkan bias koefisien struktural dapat sangat besar akibat kesalahan ini.

**Pengecekan empiris.** Keputusan reflektif atau formatif terutama didasarkan pada teori. Sebagai pelengkap, SmartPLS 4 menyediakan *confirmatory tetrad analysis* (CTA-PLS) untuk menguji secara statistik apakah data lebih konsisten dengan model reflektif atau formatif.

**Cara mengatur di SmartPLS 4.** Arah indikator diubah melalui menu klik kanan pada konstruk (*Invert measurement model*) atau atur *weighting mode* di pengaturan algoritma: Mode A untuk reflektif, Mode B untuk formatif.

**Tahapan praktis pembentukan konstruk di SmartPLS:**

1. Definisikan konstruk laten berdasarkan kajian teori dan tinjauan literatur.
2. Tentukan sifat pengukuran setiap konstruk (reflektif atau formatif) berdasarkan definisi konseptual, bukan berdasarkan hasil statistik.
3. Susun indikator (item kuesioner atau variabel terukur) untuk setiap konstruk.
4. Gambar diagram jalur (*path diagram*) dan hubungkan indikator ke konstruk sesuai jenis pengukurannya.
5. Hubungkan antarkonstruk sesuai hipotesis penelitian (*inner model*).
6. Impor data dan jalankan *PLS-SEM algorithm* untuk memperoleh estimasi awal.

**Tips praktis.** Kesalahan paling umum pemula adalah menetapkan seluruh konstruk sebagai reflektif tanpa menimbang definisi konseptualnya. Kesalahan spesifikasi ini berdampak pada seluruh interpretasi *outer model* dan koefisien jalur.

Catatan untuk studi kasus: Perilaku PSN (PR) di modul ini dispesifikasikan reflektif, dengan asumsi keempat item mencerminkan kecenderungan umum melakukan PSN. Bila peneliti memandang perilaku sebagai gabungan tindakan yang berbeda (menguras, menutup, mendaur ulang, memakai kelambu), spesifikasi formatif lebih tepat dan harus dijustifikasi secara teoretis.

### 2.5 Perbandingan CFA dan CCA pada data latihan

Kedua pendekatan menghasilkan kesimpulan yang sejalan, tetapi besaran loading berbeda. Loading PLS cenderung lebih tinggi karena komposit memuat sebagian varians error.

| Item | Loading CFA (CB-SEM) | Loading PLS-SEM | Keputusan |
| --- | --- | --- | --- |
| PM4 | 0,339 | 0,385 | Dihapus pada kedua pendekatan (< 0,40) |
| PR4 | 0,507 | 0,636 | Dipertahankan pada PLS-SEM; pada CB-SEM AVE PR = 0,492, tetapi CR = 0,790 |
| PK2 | 0,677 | 0,741 | Dipertahankan |

Pada CFA, AVE PR sedikit di bawah 0,50. Fornell dan Larcker (1981) menyatakan validitas konvergen masih dapat diterima bila CR > 0,60. Keputusan ini perlu dilaporkan secara transparan.
