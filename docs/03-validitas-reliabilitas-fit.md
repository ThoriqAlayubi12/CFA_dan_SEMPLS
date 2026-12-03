# Bab 3. Uji Validitas, Reliabilitas, dan Model Fit

Bab ini merangkum kriteria evaluasi beserta ambang batas yang lazim dirujuk. Ambang batas adalah pedoman, bukan aturan mutlak; setiap keputusan menghapus item harus mempertimbangkan validitas isi.

### 3.1 Validitas konvergen dan reliabilitas (model reflektif)

| Kriteria | Ukuran | Ambang | Rujukan |
| --- | --- | --- | --- |
| Reliabilitas indikator | *Outer loading* (λ) | ≥ 0,708 ideal; 0,40–0,708 dipertimbangkan; < 0,40 dihapus | Hair et al. (2022) |
| Konsistensi internal | Cronbach's alpha | 0,70–0,95 (≥ 0,60 untuk penelitian eksploratif) | Hair et al. (2019) |
| Reliabilitas komposit | ρA (rho\_A) | 0,70–0,95 | Dijkstra & Henseler (2015) |
| Reliabilitas komposit | ρC (rho\_C, CR) | 0,70–0,95; > 0,95 menandakan redundansi item | Hair et al. (2019) |
| Validitas konvergen | AVE | ≥ 0,50 | Fornell & Larcker (1981) |

Item bermuatan 0,40–0,708 hanya dihapus bila penghapusannya menaikkan AVE atau CR melewati ambang dan tidak merusak validitas isi. Hapus item satu per satu, lalu jalankan ulang algoritma setiap kali.

Rumus utama:

$$
\rho_C = \frac{\left(\sum_{i=1}^{K} \lambda_i\right)^2}{\left(\sum_{i=1}^{K} \lambda_i\right)^2 + \sum_{i=1}^{K} \left(1-\lambda_i^2\right)}
\qquad
\mathrm{AVE} = \frac{1}{K}\sum_{i=1}^{K} \lambda_i^2
$$

### 3.2 Validitas diskriminan

| Kriteria | Aturan | Catatan |
| --- | --- | --- |
| HTMT (utama) | < 0,85 untuk konstruk yang berbeda secara konseptual; < 0,90 untuk konstruk yang mirip | Uji tambahan: batas atas CI 95% bootstrap HTMT < 0,85 atau < 0,90 (Henseler et al., 2015) |
| Fornell–Larcker | √AVE suatu konstruk > korelasinya dengan konstruk lain | Kurang sensitif; dilaporkan sebagai pelengkap |
| *Cross-loading* | Loading item pada konstruknya > loading pada konstruk lain | Kriteria paling longgar |

$$
\mathrm{HTMT}_{ij} = \frac{\bar{r}_{\text{hetero}(i,j)}}{\sqrt{\bar{r}_{\text{mono}(i)} \cdot \bar{r}_{\text{mono}(j)}}}
$$

Pembilang adalah rata-rata korelasi antarindikator lintas konstruk; penyebut adalah rata-rata geometrik korelasi antarindikator di dalam masing-masing konstruk.

### 3.3 Model formatif

| Kriteria | Aturan |
| --- | --- |
| Validitas konvergen | Korelasi konstruk formatif dengan ukuran global (item tunggal) ≥ 0,70 |
| Kolinearitas | VIF < 3 ideal; < 5 masih dapat diterima |
| *Outer weight* | Diuji dengan bootstrapping; indikator dipertahankan bila signifikan |
| *Outer loading* | Bila weight tidak signifikan, indikator tetap dipertahankan bila loading ≥ 0,50 atau signifikan |

### 3.4 Model struktural

| Kriteria | Aturan | Rujukan |
| --- | --- | --- |
| Kolinearitas antarkonstruk | VIF < 3 ideal; < 5 dapat diterima | Hair et al. (2019) |
| Signifikansi jalur | Bootstrapping 5.000–10.000 subsampel; CI persentil 95% tidak memuat nol | Hair et al. (2022) |
| R² | 0,75 / 0,50 / 0,25 = substansial / moderat / lemah (bergantung bidang) | Hair et al. (2019) |
| f² | 0,02 / 0,15 / 0,35 = kecil / sedang / besar | Cohen (1988) |
| Q²predict | > 0 = model lebih baik dari prediksi rerata; 0,25 dan 0,50 = sedang dan besar | Shmueli et al. (2019) |
| RMSE/MAE PLS vs LM | Seluruh item PLS < LM = daya prediksi tinggi; mayoritas = sedang; minoritas = rendah; tidak ada = tidak memiliki daya prediksi | Shmueli et al. (2019) |

$$
f^2 = \frac{R^2_{\text{included}} - R^2_{\text{excluded}}}{1 - R^2_{\text{included}}}
$$

Dalam penelitian perilaku kesehatan, R² sekitar 0,30–0,40 lazim dijumpai karena perilaku dipengaruhi banyak faktor di luar model. Interpretasi R² sebaiknya dibandingkan dengan studi sejenis.

Sebagai pembanding, Chin (1998) mengusulkan kategori R² 0,67 / 0,33 / 0,19 = substansial / moderat / lemah. Sebutkan kategori mana yang dirujuk dalam laporan.

**Catatan tentang Q² blindfolding.** Pada SmartPLS 3, relevansi prediktif dinilai dengan Q² Stone–Geisser dari prosedur *blindfolding* (Q² > 0 relevan; 0,02 / 0,15 / 0,35 = kecil / sedang / besar). SmartPLS 4 tidak lagi menyediakan *blindfolding* karena prosedur ini hanya menilai prediksi *in-sample*. Gunakan Q²predict dari PLSpredict sebagai penggantinya. Bila membaca artikel lama yang melaporkan Q² *blindfolding*, pahami bahwa nilainya tidak setara dengan Q²predict.

### 3.5 Kecocokan model (model fit)

**CB-SEM.** Kecocokan global menjadi syarat utama. Ambang yang umum dirujuk (Hu & Bentler, 1999; Kline, 2023):

| Indeks | Baik | Dapat diterima |
| --- | --- | --- |
| χ²/df | ≤ 2 | ≤ 3 |
| CFI, TLI | ≥ 0,95 | ≥ 0,90 |
| RMSEA | ≤ 0,06 | ≤ 0,08 |
| SRMR | ≤ 0,08 | ≤ 0,10 |

**PLS-SEM.** SmartPLS melaporkan SRMR, d\_ULS, d\_G, χ², dan NFI untuk model jenuh (*saturated*) dan model terestimasi. Pedoman yang lazim adalah SRMR < 0,08 dan NFI > 0,90. Uji kecocokan eksak berbasis bootstrap menyatakan model cocok bila d\_ULS dan d\_G berada di bawah kuantil 95% (HI95) atau 99% (HI99) distribusi bootstrap.

Hair et al. (2019; 2022) mengingatkan bahwa indeks kecocokan dalam PLS-SEM masih berkembang. Indeks ini sebaiknya diperlakukan sebagai informasi pelengkap, bukan dasar menolak model. Indeks *Goodness-of-Fit* (GoF) Tenenhaus tidak direkomendasikan karena tidak mampu membedakan model yang valid dari yang tidak valid (Henseler & Sarstedt, 2013).

### 3.6 Bias metode umum (common method bias)

Data survei laporan diri berisiko mengalami bias metode umum. Uji *full collinearity* (Kock, 2015) dilakukan dengan meregresikan skor seluruh konstruk terhadap satu variabel acak. Bila seluruh VIF ≤ 3,3, model dinyatakan bebas dari bias metode umum yang berarti.

### 3.7 Kamus parameter: arti, kegunaan, dan cara membaca

Subbab ini menjelaskan setiap parameter yang muncul pada laporan SmartPLS. Gunakan sebagai rujukan cepat saat membaca output.

**Tabel 3.1** Parameter model pengukuran

| Parameter | Apa itu | Kegunaan | Cara membaca |
| --- | --- | --- | --- |
| *Outer loading* (λ) | Korelasi antara indikator dan skor konstruknya (model reflektif) | Menilai seberapa baik item mencerminkan konstruk | ≥ 0,708 berarti konstruk menjelaskan ≥ 50% varians item |
| *Indicator reliability* (λ²) | Kuadrat loading; proporsi varians item yang dijelaskan konstruk | Dasar keputusan mempertahankan atau menghapus item | ≥ 0,50 |
| *Outer weight* (w) | Bobot relatif indikator saat membentuk skor konstruk | Parameter utama model formatif: menunjukkan kontribusi unik tiap indikator | Diuji signifikansinya dengan *bootstrapping* |
| Cronbach's alpha | Reliabilitas konsistensi internal dengan asumsi semua loading sama | Batas bawah (konservatif) reliabilitas | 0,70–0,95 |
| ρA (rho\_A) | Reliabilitas komposit menurut Dijkstra–Henseler | Estimasi reliabilitas yang paling sesuai untuk PLS; nilainya di antara alpha dan ρC | 0,70–0,95 |
| ρC (rho\_C, *composite reliability*) | Reliabilitas komposit yang memperhitungkan loading berbeda | Batas atas (liberal) reliabilitas | 0,70–0,95; > 0,95 menandakan item terlalu mirip |
| AVE (*average variance extracted*) | Rata-rata λ² seluruh indikator satu konstruk | Validitas konvergen: konstruk menjelaskan lebih dari separuh varians indikatornya | ≥ 0,50 |
| HTMT (*heterotrait–monotrait ratio*) | Perkiraan korelasi antar dua konstruk bila keduanya diukur sempurna | Validitas diskriminan: memastikan dua konstruk benar-benar berbeda | < 0,85 (konsep berbeda) atau < 0,90 (konsep mirip) |
| Kriteria Fornell–Larcker | Perbandingan √AVE dengan korelasi antarkonstruk | Validitas diskriminan pelengkap | √AVE > korelasi dengan konstruk lain |
| *Cross-loading* | Korelasi item dengan konstruk lain | Mendeteksi item yang "salah tempat" | Loading pada konstruk sendiri harus tertinggi |
| *Outer* VIF | *Variance inflation factor* antar indikator satu konstruk | Mendeteksi kolinearitas indikator formatif | < 3 (ideal), < 5 (dapat diterima) |
| *Latent variable score* | Skor konstruk tiap responden (kombinasi linear indikator) | Input HOC dua tahap, IPMA, dan analisis lanjutan | Terstandardisasi: rerata 0, SD 1 |

**Tabel 3.2** Parameter model struktural dan prediksi

| Parameter | Apa itu | Kegunaan | Cara membaca |
| --- | --- | --- | --- |
| *Inner* VIF | Kolinearitas antar konstruk prediktor pada satu konstruk endogen | Memastikan koefisien jalur tidak bias akibat prediktor yang tumpang tindih | < 3 (ideal), < 5 (dapat diterima) |
| *Path coefficient* (β) | Koefisien regresi terstandar antarkonstruk | Besar dan arah pengaruh | Rentang −1 sampai +1; kenaikan 1 SD prediktor diikuti perubahan β SD pada konstruk endogen |
| *Original sample* (O) dan *sample mean* (M) | O = estimasi dari data asli; M = rata-rata estimasi seluruh subsampel bootstrap | Selisih O dan M yang besar menandakan bias atau distribusi tidak stabil | O yang dilaporkan sebagai estimasi |
| *Standard deviation* (STDEV) | Simpangan baku distribusi bootstrap; setara *standard error* | Mengukur ketelitian estimasi | Makin kecil makin presisi |
| *t-statistic* | O dibagi STDEV | Uji signifikansi | ≥ 1,96 (dua arah, α = 0,05); ≥ 1,645 (satu arah) |
| *p-value* | Peluang memperoleh koefisien sebesar itu bila sebenarnya tidak ada pengaruh (H0 benar) | Keputusan hipotesis | < 0,05 berarti signifikan |
| *Confidence interval* (CI 95%) | Rentang nilai koefisien populasi yang masuk akal | Uji signifikansi sekaligus presisi | Tidak memuat nol berarti signifikan |
| R² | Proporsi varians konstruk endogen yang dijelaskan prediktornya | Daya penjelas (*explanatory power*) | 0,25 / 0,50 / 0,75 = lemah / moderat / substansial |
| R² *adjusted* | R² yang dikoreksi jumlah prediktor dan sampel | Membandingkan model dengan jumlah prediktor berbeda | Selalu ≤ R² |
| f² | Perubahan R² bila satu prediktor dikeluarkan | Relevansi praktis (*effect size*) setiap jalur | 0,02 / 0,15 / 0,35 = kecil / sedang / besar |
| *Specific indirect effect* | Hasil kali jalur yang dilalui (a × b) | Analisis mediasi | Signifikan bila CI 95% tidak memuat nol |
| *Total effect* | Efek langsung + seluruh efek tidak langsung | Besar pengaruh keseluruhan; dasar IPMA | Dibaca seperti β |
| Q²predict | 1 − (SSE prediksi PLS / SSE prediksi rerata *training sample*) | Daya prediksi *out-of-sample* | > 0 berarti model lebih baik dari prediksi naif |
| RMSE dan MAE | Rata-rata besar kesalahan prediksi; RMSE lebih peka terhadap kesalahan besar | Membandingkan prediksi PLS dengan model linear (LM) | PLS < LM pada sebagian besar item berarti daya prediksi baik |

**Tabel 3.3** Parameter kecocokan model (*model fit*)

| Parameter | Apa itu | Kegunaan | Cara membaca |
| --- | --- | --- | --- |
| SRMR (*standardized root mean square residual*) | Rata-rata selisih antara korelasi observasi dan korelasi yang diturunkan model | Indeks fit absolut; tersedia di PLS-SEM dan CB-SEM | < 0,08 |
| NFI (*normed fit index*) | 1 − (χ² model / χ² model *null*) | Perbaikan fit dibanding model tanpa hubungan | > 0,90 |
| d\_ULS dan d\_G | Jarak kuadrat Euclidean dan jarak geodesik antara matriks korelasi empiris dan yang diturunkan model | Uji kecocokan eksak berbasis *bootstrapping* | Nilai < kuantil HI95 berarti model cocok |
| χ² (*chi-square*) | Uji perbedaan matriks kovarians sampel (S) dan model (Σ) | Uji kecocokan eksak pada CB-SEM | p > 0,05 berarti cocok; sangat peka terhadap ukuran sampel |
| χ²/df | χ² dibagi derajat bebas | Mengurangi kepekaan χ² terhadap ukuran sampel | ≤ 3 |
| CFI (*comparative fit index*) | Perbaikan fit relatif terhadap model *null*, dikoreksi derajat bebas | Indeks fit inkremental utama | ≥ 0,95 (baik), ≥ 0,90 (dapat diterima) |
| TLI (*Tucker–Lewis index*) | Mirip CFI dengan penalti untuk model yang kompleks | Menghindari model yang terlalu banyak parameter | ≥ 0,95 (baik), ≥ 0,90 (dapat diterima) |
| RMSEA (*root mean square error of approximation*) | Besar ketidakcocokan per derajat bebas | Indeks fit yang memperhitungkan parsimoni | ≤ 0,06 (baik), ≤ 0,08 (dapat diterima) |
| *Standardized loading* (CFA) | Loading faktor terstandar pada CB-SEM | Validitas konvergen pada CFA | ≥ 0,50 (minimum), ≥ 0,70 (ideal) |

### 3.8 Algoritma pengecekan parameter: tindakan dan konsekuensi bila tidak memenuhi cut-off

Evaluasi SEM-PLS bukan sekadar mencocokkan output dengan angka ambang. Evaluasi adalah prosedur keputusan berjenjang (*decision rule*): parameter apa yang diperiksa, apa tindakannya bila tidak memenuhi cut-off, dan apa konsekuensi metodologis bila kondisi itu dibiarkan tanpa perbaikan (*remedial action*).

![Gambar 3.1 Logika umum algoritma evaluasi parameter](assets/img/gambar-algoritma-evaluasi.png)

*Gambar 3.1 Logika umum algoritma evaluasi parameter.*

**Prinsip kehati-hatian.** Penghapusan indikator tidak boleh dilakukan semata-mata untuk mengejar angka statistik. Setiap keputusan perlu ditimbang bersama validitas isi (*content validity*) dan dilakukan satu per satu, karena menghapus satu indikator mengubah struktur korelasi dan parameter indikator lain.

**Tabel 3.4** Algoritma *outer loading* (konstruk reflektif)

| Kondisi | Tindakan | Konsekuensi bila diabaikan |
| --- | --- | --- |
| ≥ 0,708 | Pertahankan indikator | – |
| 0,40–0,708 | Hapus hanya bila penghapusan menaikkan ρC atau AVE hingga memenuhi cut-off; bila tidak, pertahankan | Konstruk berisiko memuat item yang tidak konsisten dengan domain konsepnya |
| < 0,40 | Hapus indikator | Item menyumbang varians *error* besar, menurunkan AVE dan ρC, serta dapat mendistorsi koefisien jalur |

**Tabel 3.5** Algoritma reliabilitas konstruk (Cronbach's alpha, ρA, ρC)

| Kondisi | Tindakan | Konsekuensi bila diabaikan |
| --- | --- | --- |
| 0,70–0,95 | Pertahankan | – |
| 0,60–0,70 | Dapat diterima untuk penelitian eksploratif; perbaiki item pada studi lanjutan | Interpretasi perlu lebih hati-hati |
| < 0,60 | Telusuri item bermasalah melalui loading; revisi item atau kumpulkan data ulang | Konstruk tidak diukur konsisten; koefisien jalur tidak dapat diandalkan |
| > 0,95 | Periksa redundansi item (isi terlalu mirip); pertimbangkan penyederhanaan | Konstruk diukur terlalu sempit sehingga validitas isi berkurang |

**Tabel 3.6** Algoritma AVE

| Kondisi | Tindakan | Konsekuensi bila diabaikan |
| --- | --- | --- |
| ≥ 0,50 | Lanjutkan ke validitas diskriminan | – |
| < 0,50 | Hapus indikator dengan loading terendah satu per satu, estimasi ulang, hitung ulang AVE; bila tetap gagal, tinjau definisi konstruk (mungkin tidak unidimensional) | Varians *error* lebih besar daripada varians yang dijelaskan; semua jalur yang melibatkan konstruk ini meragukan meskipun signifikan |

**Tabel 3.7** Algoritma validitas diskriminan

| Kondisi | Tindakan | Konsekuensi bila diabaikan |
| --- | --- | --- |
| HTMT ≥ 0,85 (atau ≥ 0,90) | Periksa CI bootstrap HTMT; bila batas atas di bawah cut-off, validitas masih dapat didukung; bila tidak, gabungkan konstruk atau revisi item | Efek satu konstruk "tertukar" dengan konstruk lain sehingga β dan R² bias |
| Fornell–Larcker: √AVE < korelasi | Tinjau perbedaan konseptual kedua konstruk; hapus item yang tumpang tindih; konfirmasi dengan HTMT | Dua konstruk sebenarnya mengukur hal yang sama; jalur antarkeduanya tidak bermakna |
| *Cross-loading* lebih tinggi pada konstruk lain | Hapus indikator atau pindahkan ke konstruk yang lebih sesuai secara konseptual | Batas konseptual antarkonstruk kabur |

**Tabel 3.8** Algoritma konstruk formatif

| Kondisi | Tindakan | Konsekuensi bila diabaikan |
| --- | --- | --- |
| VIF ≥ 5 (idealnya < 3) | Gabungkan indikator yang sangat berkorelasi menjadi indeks, hapus indikator redundan, atau bentuk HOC | *Outer weight* tidak stabil; tandanya bisa berbalik dari teori |
| *Weight* tidak signifikan, loading ≥ 0,50 | Pertahankan: kontribusi absolutnya memadai | Bila langsung dihapus, dimensi konseptual dapat hilang |
| *Weight* tidak signifikan, loading < 0,50 | Pertimbangkan penghapusan, kecuali ada alasan teoretis kuat | Menambah *noise* pada skor konstruk tanpa kontribusi berarti |

**Tabel 3.9** Algoritma *inner model*

| Kondisi | Tindakan | Konsekuensi bila diabaikan |
| --- | --- | --- |
| VIF *inner* ≥ 5 (idealnya < 3) | Gabungkan prediktor yang sangat berkorelasi, hapus salah satu, atau bentuk HOC | *Standard error* membesar; jalur yang sebenarnya berpengaruh tampak tidak signifikan (*type II error*) dan tanda koefisien menyesatkan |
| Jalur tidak signifikan | Tinjau dasar teori; periksa kemungkinan mediasi penuh, moderasi, atau sampel kurang sebelum menyimpulkan hipotesis ditolak | Efek tidak langsung yang signifikan terlewat |
| R² rendah (< 0,25) | Tinjau kelengkapan model; mungkin ada prediktor relevan yang belum dimasukkan | R² rendah disalahartikan sebagai model gagal, padahal lazim pada perilaku kesehatan |
| Q²predict ≤ 0 | Periksa spesifikasi struktural dan pengukuran konstruk endogen; nilai relevansi prediktif prediktor | Klaim manfaat prediktif model tidak berdasar |
| SRMR > 0,08 | Tinjau kemungkinan salah spesifikasi (arah hubungan, jalur yang hilang) | Kecocokan model dengan data dipertanyakan |

**Konsekuensi lintas tahap.** *Inner model* hanya dievaluasi setelah *outer model* dinyatakan valid dan reliabel. Kegagalan *outer model* yang tidak ditindaklanjuti terbawa ke *inner model*: koefisien jalur, R², f², dan Q²predict dari konstruk yang pengukurannya belum valid tidak dapat ditafsirkan secara sahih, betapa pun signifikan angkanya.
