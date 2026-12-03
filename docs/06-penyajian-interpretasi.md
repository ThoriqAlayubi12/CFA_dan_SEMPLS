# Bab 6. Penyajian dan Interpretasi Hasil Analisis SEM

Hasil SEM-PLS disajikan berurutan: model pengukuran, model struktural, daya prediksi, lalu mediasi dan HOC. Tabel di bab ini adalah hasil analisis data dummy (n = 300) dan sekaligus menjadi kunci jawaban latihan Bab 7.

### 6.1 Ketentuan penyajian

- Laporkan perangkat lunak dan versinya, misalnya SmartPLS 4 (Ringle et al., 2024), serta pengaturan algoritma: *path weighting scheme*, 5.000 subsampel bootstrap, CI persentil, uji dua arah.
- Gunakan tiga angka desimal dengan koma desimal; tulis p < 0,001 untuk nilai p yang tampil 0,000.
- Sajikan diagram model akhir dengan loading, koefisien jalur, dan R².
- Laporkan item yang dihapus beserta alasannya.
- Nilai SD, t, p, dan CI bootstrap dapat sedikit berbeda pada setiap *run* karena pengambilan subsampel acak. Estimasi titik (loading, β, R²) akan sama.

### 6.2 Model pengukuran

**Tabel 6.1** Outer loading, reliabilitas, dan validitas konvergen (model akhir, PM4 dihapus)

| Konstruk | Item | Loading | Cronbach's α | ρA | ρC | AVE |
| --- | --- | --- | --- | --- | --- | --- |
| Persepsi Kerentanan (PK) | PK1 / PK2 / PK3 / PK4 | 0,833 / 0,741 / 0,844 / 0,798 | 0,820 | 0,836 | 0,880 | 0,648 |
| Persepsi Keparahan (PS) | PS1 / PS2 / PS3 / PS4 | 0,846 / 0,856 / 0,856 / 0,786 | 0,857 | 0,867 | 0,903 | 0,700 |
| Persepsi Manfaat (PM) | PM1 / PM2 / PM3 | 0,851 / 0,834 / 0,810 | 0,777 | 0,779 | 0,871 | 0,692 |
| Persepsi Hambatan (PH) | PH1 / PH2 / PH3 / PH4 | 0,829 / 0,815 / 0,785 / 0,756 | 0,808 | 0,812 | 0,874 | 0,635 |
| Efikasi Diri (EF) | EF1 / EF2 / EF3 / EF4 | 0,859 / 0,843 / 0,845 / 0,782 | 0,853 | 0,859 | 0,900 | 0,694 |
| Niat PSN (NI) | NI1 / NI2 / NI3 | 0,891 / 0,880 / 0,873 | 0,856 | 0,856 | 0,912 | 0,776 |
| Perilaku PSN (PR) | PR1 / PR2 / PR3 / PR4 | 0,861 / 0,801 / 0,802 / 0,636 | 0,781 | 0,802 | 0,860 | 0,608 |

*Interpretasi.* Pada estimasi awal, item PM4 memiliki loading 0,385 (< 0,40) dan AVE PM sebesar 0,553, sehingga PM4 dihapus. Setelah penghapusan, seluruh loading berada di atas 0,70 kecuali PR4 (0,636). PR4 dipertahankan karena AVE dan reliabilitas komposit PR telah memenuhi ambang, serta item tersebut mewakili komponen "Plus" yang penting secara substansi. Nilai Cronbach's α (0,777–0,857), ρA (0,779–0,867), dan ρC (0,860–0,912) menunjukkan reliabilitas yang memadai tanpa indikasi redundansi item. AVE seluruh konstruk berada pada rentang 0,608–0,776, sehingga validitas konvergen terpenuhi.

**Gambar 6.1** Visualisasi outer loading

![Gambar 6.1 Outer loading model akhir](assets/img/gambar-outer-loading.png)

*Gambar 6.1 Outer loading model akhir.*

Grafik loading memudahkan pembaca melihat sekaligus item mana yang mendekati atau di bawah ambang. Dalam naskah publikasi, cukup pilih salah satu: Tabel 6.1 atau Gambar 6.1.

**Tabel 6.2** Heterotrait–monotrait ratio (HTMT); angka dalam kurung adalah batas atas CI 97,5% bootstrap

|  | PK | PS | PM | PH | EF | NI |
| --- | --- | --- | --- | --- | --- | --- |
| PS | 0,527 (0,631) |  |  |  |  |  |
| PM | 0,137 (0,276) | 0,239 (0,366) |  |  |  |  |
| PH | 0,116 (0,249) | 0,049 (0,160) | 0,387 (0,509) |  |  |  |
| EF | 0,125 (0,254) | 0,173 (0,297) | 0,354 (0,481) | 0,406 (0,523) |  |  |
| NI | 0,373 (0,495) | 0,402 (0,510) | 0,538 (0,645) | 0,450 (0,556) | 0,516 (0,611) |  |
| PR | 0,279 (0,422) | 0,338 (0,458) | 0,323 (0,459) | 0,344 (0,491) | 0,412 (0,520) | 0,691 (0,777) |

*Interpretasi.* Seluruh nilai HTMT berada di bawah 0,85, dengan nilai tertinggi pada pasangan NI–PR (0,691). Batas atas CI 97,5% seluruh pasangan juga di bawah 0,85, sehingga validitas diskriminan terpenuhi. Kriteria Fornell–Larcker turut terpenuhi: √AVE setiap konstruk (0,779–0,881) lebih besar daripada korelasinya dengan konstruk lain (maksimum 0,570).

### 6.3 Model struktural

**Tabel 6.3** Hasil pengujian hipotesis jalur langsung (bootstrapping 5.000 subsampel)

| Hipotesis | Jalur | β | SD | t | p | CI 95% | f² | VIF | Keputusan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | PK → NI | 0,162 | 0,052 | 3,117 | 0,002 | \[0,060; 0,263\] | 0,036 | 1,248 | Diterima |
| H2 | PS → NI | 0,185 | 0,046 | 4,035 | < 0,001 | \[0,094; 0,275\] | 0,045 | 1,290 | Diterima |
| H3 | PM → NI | 0,251 | 0,048 | 5,188 | < 0,001 | \[0,156; 0,347\] | 0,090 | 1,188 | Diterima |
| H4 | PH → NI | −0,191 | 0,047 | 4,056 | < 0,001 | \[−0,282; −0,100\] | 0,052 | 1,205 | Diterima |
| H5 | EF → NI | 0,262 | 0,047 | 5,601 | < 0,001 | \[0,170; 0,353\] | 0,098 | 1,193 | Diterima |
| H6 | NI → PR | 0,508 | 0,051 | 9,949 | < 0,001 | \[0,407; 0,607\] | 0,290 | 1,341 | Diterima |
| H7 | EF → PR | 0,090 | 0,051 | 1,785 | 0,074 | \[−0,007; 0,189\] | 0,009 | 1,298 | Ditolak |
| H8 | PH → PR | −0,058 | 0,058 | 1,008 | 0,313 | \[−0,170; 0,055\] | 0,004 | 1,215 | Ditolak |

*Interpretasi.* Nilai VIF antarkonstruk berkisar 1,188–1,341, sehingga tidak terdapat masalah kolinearitas. Lima faktor HBM berpengaruh signifikan terhadap niat PSN. Efikasi diri (β = 0,262; p < 0,001) dan persepsi manfaat (β = 0,251; p < 0,001) merupakan prediktor terkuat, sedangkan persepsi hambatan berpengaruh negatif (β = −0,191; p < 0,001). Niat merupakan determinan utama perilaku PSN (β = 0,508; p < 0,001) dengan efek sedang–besar (f² = 0,290). Efikasi diri dan persepsi hambatan tidak berpengaruh langsung terhadap perilaku setelah niat dikendalikan (H7 dan H8 ditolak).

**Gambar 6.2** *Forest plot* koefisien jalur dan CI 95%

![Gambar 6.2 Forest plot koefisien jalur](assets/img/gambar-forest-plot-jalur.png)

*Gambar 6.2 Forest plot koefisien jalur.*

*Forest plot* menampilkan besar, arah, dan ketelitian setiap jalur dalam satu pandangan. Jalur yang garisnya memotong garis nol tidak signifikan.

**Tabel 6.4** Daya penjelas, daya prediksi, dan kecocokan model

| Konstruk endogen | R² | R² adjusted | Q²predict (rentang item) | Item dengan RMSE PLS < LM |
| --- | --- | --- | --- | --- |
| Niat PSN (NI) | 0,414 | 0,404 | 0,258–0,328 | 3 dari 3 |
| Perilaku PSN (PR) | 0,336 | 0,329 | 0,078–0,137 | 4 dari 4 |

SRMR model jenuh ≈ 0,051 (< 0,08).

*Interpretasi.* Faktor HBM menjelaskan 41,4% variasi niat PSN, sedangkan niat bersama efikasi diri dan hambatan menjelaskan 33,6% variasi perilaku PSN. Kedua nilai tergolong lemah–moderat menurut Hair et al. (2019), tetapi wajar untuk model perilaku kesehatan. Seluruh Q²predict bernilai positif dan seluruh item memiliki RMSE PLS lebih kecil daripada LM, sehingga model memiliki daya prediksi tinggi (Shmueli et al., 2019). Nilai SRMR di bawah 0,08 menunjukkan kecocokan model yang dapat diterima.

### 6.4 Analisis mediasi

**Tabel 6.5** Efek tidak langsung spesifik melalui niat (NI)

| Hipotesis | Jalur tidak langsung | Efek tidak langsung | CI 95% | Efek langsung (p) | Jenis mediasi |
| --- | --- | --- | --- | --- | --- |
| H9a | PK → NI → PR | 0,083 | \[0,031; 0,139\] | Tidak dispesifikasikan | Mediasi sesuai model teoretis |
| H9b | PS → NI → PR | 0,094 | \[0,045; 0,146\] | Tidak dispesifikasikan | Mediasi sesuai model teoretis |
| H9c | PM → NI → PR | 0,127 | \[0,076; 0,182\] | Tidak dispesifikasikan | Mediasi sesuai model teoretis |
| H9d | PH → NI → PR | −0,097 | \[−0,150; −0,049\] | −0,058 (0,313) | *Indirect-only* (penuh) |
| H9e | EF → NI → PR | 0,133 | \[0,082; 0,189\] | 0,090 (0,074) | *Indirect-only* (penuh) |

*Interpretasi.* Seluruh efek tidak langsung signifikan karena CI 95% tidak memuat nol. Pengaruh efikasi diri dan persepsi hambatan terhadap perilaku PSN sepenuhnya disalurkan melalui niat (*indirect-only mediation*). Efek total efikasi diri terhadap perilaku sebesar 0,223 dan efek total persepsi hambatan sebesar −0,155. Untuk PK, PS, dan PM, jalur langsung ke PR tidak dispesifikasikan dalam model, sehingga efek tidak langsung sama dengan efek totalnya.

### 6.5 Hasil HOC Persepsi Ancaman (disjoint two-stage, tahap 2)

**Tabel 6.6** Evaluasi HOC reflektif–formatif Persepsi Ancaman (PA)

| LOC → HOC | Outer weight | t | p | CI 95% | Outer loading | VIF |
| --- | --- | --- | --- | --- | --- | --- |
| PK → PA | 0,519 | 3,989 | < 0,001 | \[0,237; 0,749\] | 0,806 | 1,237 |
| PS → PA | 0,658 | 5,553 | < 0,001 | \[0,402; 0,874\] | 0,885 | 1,237 |

**Tabel 6.7** Jalur struktural model HOC

| Jalur | β | t | p | CI 95% | f² |
| --- | --- | --- | --- | --- | --- |
| PA → NI | 0,295 | 6,346 | < 0,001 | \[0,204; 0,386\] | 0,141 |
| PM → NI | 0,250 | 5,284 | < 0,001 | \[0,158; 0,341\] | 0,090 |
| PH → NI | −0,192 | 4,134 | < 0,001 | \[−0,284; −0,102\] | 0,053 |
| EF → NI | 0,261 | 5,707 | < 0,001 | \[0,169; 0,349\] | 0,098 |
| NI → PR | 0,508 | 10,207 | < 0,001 | \[0,411; 0,605\] | 0,290 |
| EF → PR | 0,090 | 1,834 | 0,067 | \[−0,006; 0,186\] | 0,009 |
| PH → PR | −0,058 | 1,019 | 0,308 | \[−0,171; 0,053\] | 0,004 |
| PA → NI → PR | 0,150 | 5,142 | < 0,001 | \[0,097; 0,210\] | – |

R² NI = 0,414; R² PR = 0,336; SRMR ≈ 0,054.

*Interpretasi.* Kedua dimensi berkontribusi signifikan dalam membentuk Persepsi Ancaman. VIF sebesar 1,237 menunjukkan tidak ada kolinearitas antardimensi. Persepsi keparahan memiliki bobot lebih besar (0,658) dibanding persepsi kerentanan (0,519). Artinya, keyakinan bahwa DBD dapat berakibat serius lebih menentukan persepsi ancaman responden. Sebagai konstruk tunggal, Persepsi Ancaman menjadi prediktor terkuat niat PSN (β = 0,295; f² = 0,141). Model HOC lebih ringkas dengan daya penjelas yang sama (R² NI = 0,414).

### 6.6 Contoh paragraf hasil untuk naskah publikasi

> Model pengukuran memenuhi kriteria reliabilitas dan validitas setelah satu item (PM4) dihapus karena loading di bawah 0,40. Nilai ρC berkisar 0,860–0,912, AVE 0,608–0,776, dan seluruh HTMT < 0,85. Pada model struktural, efikasi diri (β = 0,262; CI 95%: 0,170–0,353), persepsi manfaat (β = 0,251; CI 95%: 0,156–0,347), persepsi keparahan (β = 0,185; CI 95%: 0,094–0,275), dan persepsi kerentanan (β = 0,162; CI 95%: 0,060–0,263) meningkatkan niat PSN, sedangkan persepsi hambatan menurunkannya (β = −0,191; CI 95%: −0,282 sampai −0,100). Niat merupakan determinan utama perilaku PSN 3M Plus (β = 0,508; CI 95%: 0,407–0,607) dan memediasi penuh pengaruh efikasi diri serta persepsi hambatan terhadap perilaku. Model menjelaskan 41,4% varians niat dan 33,6% varians perilaku, dengan daya prediksi out-of-sample yang tinggi berdasarkan PLSpredict. Implikasinya, intervensi promosi kesehatan sebaiknya difokuskan pada peningkatan efikasi diri dan penurunan hambatan praktis PSN untuk membangun niat, disertai strategi yang menjembatani niat menjadi tindakan rutin.
