# Bab 5. Tahap-tahap Analisis SEM-PLS Higher-Order Construct (HOC)

HOC dipakai bila sebuah konsep abstrak tersusun atas beberapa dimensi yang lebih konkret. Dalam HBM, Persepsi Ancaman (PA) dibentuk oleh Persepsi Kerentanan (PK) dan Persepsi Keparahan (PS). Modul ini memodelkan PA sebagai HOC tipe reflektif–formatif dan mengestimasinya dengan pendekatan *disjoint two-stage*.

### 5.1 Alasan menggunakan HOC

- Mengurangi jumlah jalur struktural sehingga model lebih ringkas (*parsimony*).
- Mengatasi kolinearitas tinggi antardimensi yang sama-sama memprediksi konstruk endogen.
- Menyelaraskan model dengan teori yang memandang konsep pada tingkat abstraksi lebih tinggi, misalnya kualitas pelayanan kesehatan, literasi kesehatan, atau kualitas hidup.

### 5.2 Empat tipe HOC

| Tipe | LOC terhadap indikatornya | HOC terhadap LOC | Contoh kesehatan |
| --- | --- | --- | --- |
| I. Reflektif–reflektif | Reflektif | Reflektif (HOC → LOC) | Kualitas hidup dengan dimensi fisik, psikologis, sosial |
| II. Reflektif–formatif | Reflektif | Formatif (LOC → HOC) | Persepsi ancaman = kerentanan + keparahan (studi kasus) |
| III. Formatif–reflektif | Formatif | Reflektif | Kapasitas puskesmas dengan dimensi yang diukur formatif |
| IV. Formatif–formatif | Formatif | Formatif | Indeks kesiapsiagaan fasilitas kesehatan |

Hubungan HOC–LOC dibaca sebagai *loading* pada tipe I dan III, dan sebagai *weight* pada tipe II dan IV.

### 5.3 Pendekatan estimasi

| Pendekatan | Cara kerja | Kelebihan | Keterbatasan |
| --- | --- | --- | --- |
| *Repeated indicators* | Semua indikator LOC dipakai ulang sebagai indikator HOC; HOC Mode A (tipe I) atau Mode B (tipe II) | Satu tahap, estimasi simultan | Bila HOC endogen, R² HOC ≈ 1 oleh LOC sehingga jalur dari konstruk lain mendekati nol; perlu *extended repeated indicators* |
| *Embedded two-stage* | Tahap 1: model *repeated indicators*; tahap 2: skor LOC sebagai indikator HOC, konstruk lain memakai skor tahap 1 | Cocok untuk HOC endogen | Evaluasi struktural dilakukan pada tahap 1 |
| *Disjoint two-stage* | Tahap 1: LOC dihubungkan langsung ke konstruk yang terkait HOC, tanpa HOC; tahap 2: skor LOC sebagai indikator HOC, konstruk lain memakai indikator asli | Sederhana, fleksibel, evaluasi struktural pada tahap 2 | Bergantung pada kualitas skor tahap 1 |

Kedua versi *two-stage* umumnya menghasilkan kesimpulan serupa (Sarstedt et al., 2019). SmartPLS 4 mendukung seluruh pendekatan di atas ([SmartPLS, Higher-order models](https://smartpls.com/documentation/algorithms-and-techniques/extended-relationships/higher-order)).

### 5.4 Langkah disjoint two-stage di SmartPLS 4

**Tahap 1 – model LOC**

1. Gambar model tanpa HOC: PK dan PS dihubungkan langsung ke NI, bersama PM, PH, EF, NI, dan PR. Pada studi kasus, model tahap 1 identik dengan model standar Bab 4.
2. Jalankan algoritma PLS-SEM dan evaluasi model pengukuran seluruh LOC (loading, ρA, ρC, AVE, HTMT).
3. Buka laporan *Latent variable scores*, lalu ekspor atau salin skor PK dan PS ke Excel.
4. Tambahkan skor tersebut sebagai kolom baru pada data asli (`PK_LVS`, `PS_LVS`), pastikan urutan baris tetap sama, lalu impor ulang sebagai file data baru.

**Tahap 2 – model HOC**

5. Buat model baru pada data yang telah diperbarui. Buat konstruk PA dengan indikator `PK_LVS` dan `PS_LVS`.
6. Atur mode pengukuran PA menjadi formatif (Mode B) karena tipe II. Untuk tipe I, PA tetap Mode A.
7. Konstruk lain (PM, PH, EF, NI, PR) diukur dengan indikator aslinya. Hubungkan PA → NI dan jalur struktural lain seperti tahap 1.
8. Jalankan algoritma PLS-SEM dan bootstrapping 5.000 subsampel.

![Gambar 5.1 Disjoint two-stage HOC Persepsi Ancaman](assets/img/gambar-hoc-disjoint-two-stage.png)

*Gambar 5.1 Disjoint two-stage HOC Persepsi Ancaman.*

Skor PK dan PS dari tahap 1 menjadi dua indikator formatif PA di tahap 2; angka bobot dan koefisien jalur adalah hasil data latihan (Tabel 6.6 dan 6.7).

### 5.5 Evaluasi HOC

| Aspek | HOC reflektif–formatif (tipe II) | HOC reflektif–reflektif (tipe I) |
| --- | --- | --- |
| LOC | Kriteria reflektif tahap 1 (loading, ρA, ρC, AVE, HTMT) | Sama |
| Hubungan HOC–LOC | VIF LOC < 3; *weight* signifikan; bila tidak, loading ≥ 0,50 | Loading LOC ≥ 0,708 |
| Reliabilitas dan validitas HOC | Tidak berlaku | ρA, ρC ≥ 0,70; AVE ≥ 0,50 dihitung dari loading LOC |
| Validitas diskriminan HOC | Tidak berlaku | HTMT HOC dengan konstruk lain < 0,85 |
| Validitas konvergen | Analisis redundansi bila tersedia ukuran global PA | Tidak diperlukan |
| Model struktural | Dievaluasi pada tahap 2 | Dievaluasi pada tahap 2 |

Catatan: HTMT antar-LOC dari HOC yang sama tidak harus rendah, karena LOC memang diharapkan saling terkait. Pada studi kasus, HTMT PK–PS = 0,527 menunjukkan keduanya berkaitan tetapi tetap berbeda secara empiris.

### 5.6 Cara algoritma bekerja pada HOC

Konstruk order pertama memperoleh skor langsung dari indikator empiris. HOC tidak memiliki indikator empiris sendiri; skornya diturunkan dari LOC yang menjadi dimensinya. Karena itu, algoritma PLS memerlukan penyesuaian teknis pada setiap pendekatan.

**Repeated indicator approach.** Seluruh indikator LOC ditautkan ulang sebagai indikator HOC, sehingga HOC memiliki indikator sebanyak total indikator LOC-nya. Algoritma dijalankan sekali: *outer approximation* menghitung skor LOC dan HOC bersamaan, sedangkan *inner approximation* memperbarui skor melalui semua hubungan, termasuk LOC–HOC. Setelah konvergen, hubungan HOC–LOC dibaca sebagai loading (HOC reflektif) atau *weight* (HOC formatif). Pendekatan ini sederhana, tetapi jumlah indikator menjadi besar relatif terhadap sampel dan dapat membiaskan jalur dari HOC formatif ke konstruk berikutnya.

**Disjoint two-stage approach.** Tahap 1 mengestimasi model tanpa HOC untuk memperoleh *latent variable scores* LOC. Tahap 2 membangun model baru dengan skor tersebut sebagai indikator HOC, lalu menjalankan ulang algoritma dan *bootstrapping*. Pendekatan ini fleksibel untuk HOC formatif dan untuk pengujian moderasi pada level HOC, dengan konsekuensi dua kali estimasi dan pengelolaan skor secara manual.

**Embedded two-stage approach.** Tahap 1 memakai model *repeated indicator* lengkap. Skor LOC dari tahap 1 kemudian dipakai di tahap 2, sementara konstruk lain diukur dengan skor tahap 1 sebagai indikator tunggal. Karena itu, evaluasi struktural dilakukan pada tahap 1.

**Mode pembobotan pada dua level.** Algoritma HOC memerlukan dua keputusan mode: hubungan indikator–LOC dan hubungan LOC–HOC. Mode A dipakai untuk hubungan reflektif, Mode B untuk hubungan formatif. Kombinasi keduanya menentukan tipe HOC pada Tabel subbab 5.2.

**Pertimbangan praktis dan potensi masalah:**

- **Rasio indikator terhadap sampel.** *Repeated indicator* dapat menghasilkan sangat banyak indikator; *two-stage* lebih aman untuk HOC dengan banyak dimensi.
- **Kolinearitas antar-LOC.** LOC berasal dari domain konsep yang berdekatan, sehingga skornya dapat berkorelasi tinggi saat menjadi indikator formatif HOC. Pemeriksaan VIF pada level ini wajib.
- **Membaca hubungan HOC–LOC.** Nilai yang tampil di SmartPLS berbentuk *path coefficient*, tetapi harus dimaknai sebagai loading atau *weight*, bukan koefisien jalur antarkonstruk biasa.
- **Evaluasi berlapis.** Algoritma tidak memvalidasi HOC secara otomatis. Evaluasi tetap dilakukan pada level LOC (terhadap indikator) dan level HOC (terhadap LOC) secara terpisah, mengikuti algoritma subbab 3.8.

**Ringkasan pemilihan pendekatan.** Untuk HOC reflektif–reflektif dengan sampel memadai dan tanpa moderasi pada level HOC, *repeated indicator* umumnya sudah cukup. Untuk HOC yang melibatkan hubungan formatif pada level mana pun, atau bila HOC diuji sebagai moderator, gunakan pendekatan *two-stage* (*disjoint* atau *embedded*).
