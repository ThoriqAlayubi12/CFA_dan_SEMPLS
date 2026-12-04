# Bab 7. Data Dummy dan Latihan Praktik SEM-PLS

Data latihan berisi 300 responden, ID dan 4 variabel demografis, serta 27 item Likert untuk 7 konstruk. Data disimulasikan dari model HBM yang diketahui, sehingga hasil analisis dapat dicocokkan dengan kunci di Bab 6. Data ini tidak mewakili populasi nyata dan hanya untuk pelatihan.

### 7.1 File latihan

| File | Isi | Kegunaan |
| --- | --- | --- |
| [`data_dummy_psn_sempls.csv`](data/data_dummy_psn_sempls.csv) | 300 baris × 32 kolom (ID, 4 demografi, 27 item PK1–PR4) | Diimpor ke SmartPLS 4 untuk Latihan 1–3 |
| [`data_dummy_psn_sempls.xlsx`](data/data_dummy_psn_sempls.xlsx) | Sheet *Data*, *Codebook* (bunyi item dan skala), *Data\_Tahap2\_HOC* | Referensi bunyi item; data cadangan tahap 2 |
| [`data_dummy_psn_tahap2_hoc.csv`](data/data_dummy_psn_tahap2_hoc.csv) | Data asli + kolom `PK_LVS` dan `PS_LVS` | Cadangan Latihan 3 bila ekspor skor gagal |

Skala: item PK, PS, PM, PH, EF, NI memakai Likert 1 (sangat tidak setuju) sampai 5 (sangat setuju). Item PR memakai frekuensi 1 (tidak pernah) sampai 5 (selalu) dalam 4 minggu terakhir. Tidak ada data hilang.

### 7.2 Profil data

| Konstruk | Item | Rerata skor item (rentang) | Catatan latihan |
| --- | --- | --- | --- |
| PK | PK1–PK4 | 3,32–3,41 | Dimensi HOC Persepsi Ancaman |
| PS | PS1–PS4 | 3,80–3,87 | Dimensi HOC Persepsi Ancaman |
| PM | PM1–PM4 | 3,71–3,79 | PM4 sengaja dibuat lemah untuk latihan eliminasi item |
| PH | PH1–PH4 | 2,63–2,74 | Berpengaruh negatif |
| EF | EF1–EF4 | 3,40–3,52 |  |
| NI | NI1–NI3 | 3,75–3,79 | Mediator |
| PR | PR1–PR4 | 3,26–3,29 | PR4 bermuatan 0,40–0,70 untuk latihan keputusan mempertahankan item |

### 7.3 Latihan 1: CFA dan evaluasi model pengukuran

- [ ] Buat proyek baru di SmartPLS 4 dan impor `data_dummy_psn_sempls.csv`.
- [ ] (Opsional, CB-SEM) Buat model CB-SEM berisi 7 konstruk tanpa jalur struktural, jalankan CFA, dan catat loading terstandar serta indeks fit. SmartPLS 3 tidak menyediakan CB-SEM; gunakan alternatif Stata di bawah.
- [ ] Buat model PLS-SEM dengan 27 item dan jalur H1–H8, lalu jalankan algoritma PLS-SEM.
- [ ] Identifikasi item dengan loading < 0,40, hapus, lalu jalankan ulang.
- [ ] Lengkapi tabel reliabilitas, validitas konvergen, dan HTMT.

**Alternatif CFA dengan Stata.** Jalankan [`scripts/stata/cfa_psn_stata.do`](https://github.com/ThoriqAlayubi12/CFA_dan_SEMPLS/blob/main/scripts/stata/cfa_psn_stata.do) (Stata 15 atau lebih baru) setelah mengubah baris `cd` ke folder berisi `data_dummy_psn_sempls.csv`. Skrip menjalankan CFA awal 27 item dan CFA akhir tanpa PM4 dengan perintah `sem`, lalu menampilkan indeks fit (`estat gof`), loading terstandar beserta keputusan item, CR, AVE, Fornell–Larcker, dan HTMT. Kunci jawaban tercantum di akhir skrip.

```stata
sem (PK -> pk1 pk2 pk3 pk4) (PS -> ps1 ps2 ps3 ps4) (PM -> pm1 pm2 pm3) ///
    (PH -> ph1 ph2 ph3 ph4) (EF -> ef1 ef2 ef3 ef4) (NI -> ni1 ni2 ni3)  ///
    (PR -> pr1 pr2 pr3 pr4), method(ml) standardized
estat gof, stats(all)
```

Di Stata, nama berawalan huruf kapital (PK) dibaca sebagai variabel laten dan nama berawalan huruf kecil (pk1) sebagai variabel teramati.

Kunci Latihan 1:

- Estimasi awal: loading PM4 = 0,385; AVE PM = 0,553. PM4 dihapus; AVE PM naik menjadi 0,692.
- Model akhir PLS-SEM: Tabel 6.1 dan 6.2.
- CFA CB-SEM (ML, 26 item tanpa PM4): χ² = 298,6; df = 278; χ²/df = 1,07; CFI = 0,994; TLI = 0,993; RMSEA = 0,016; SRMR = 0,035. Loading terstandar 0,507 (PR4) sampai 0,835 (NI1). Angka dari SmartPLS atau Stata dapat sedikit berbeda bergantung pada varian estimator ML. AVE CFA: PK 0,534; PS 0,602; PM 0,540; PH 0,517; EF 0,593; NI 0,665; PR 0,492 (CR PR = 0,790).
- Catatan diskusi: fit CFA yang sangat baik merupakan konsekuensi data simulasi yang dibangkitkan dari model yang benar. Pada data lapangan, fit seperti ini jarang dijumpai.

### 7.4 Latihan 2: SEM-PLS standar

- [ ] Jalankan *Bootstrapping* 5.000 subsampel (CI persentil, dua arah, opsi hasil lengkap).
- [ ] Lengkapi tabel uji hipotesis H1–H8, termasuk VIF dan f².
- [ ] Baca *Specific indirect effects* dan klasifikasikan mediasi H9a–e.
- [ ] Jalankan *PLSpredict* (k = 10, 10 repetisi) dan bandingkan RMSE PLS dengan LM.
- [ ] Tulis satu paragraf interpretasi hasil.

Kunci Latihan 2: Tabel 6.3–6.5. Pertanyaan diskusi: mengapa EF → PR tidak signifikan, padahal korelasi EF–PR = 0,335?

### 7.5 Latihan 3: SEM-PLS HOC (disjoint two-stage)

- [ ] Dari model akhir Latihan 2 (sebagai tahap 1), ekspor skor variabel laten PK dan PS.
- [ ] Tambahkan kolom `PK_LVS` dan `PS_LVS` ke data, lalu impor ulang. Bila gagal, gunakan `data_dummy_psn_tahap2_hoc.csv`.
- [ ] Buat model tahap 2 dengan konstruk PA (indikator `PK_LVS` dan `PS_LVS`, Mode B).
- [ ] Jalankan algoritma PLS-SEM dan bootstrapping 5.000 subsampel.
- [ ] Evaluasi VIF, outer weight, dan outer loading PA, lalu jalur struktural.

Kunci Latihan 3: Tabel 6.6 dan 6.7. Korelasi skor PK dan PS = 0,438. Pertanyaan diskusi: apa konsekuensinya bila PA dimodelkan reflektif–reflektif dengan hanya dua LOC?

### 7.6 Latihan mandiri (pengayaan)

1. Tambahkan jalur langsung PK → PR, PS → PR, dan PM → PR. Apakah jenis mediasi H9a–c berubah?
2. Jalankan MGA berdasarkan `Wilayah` (1 = perkotaan, 2 = perdesaan) setelah uji MICOM.
3. Jalankan IPMA dengan target konstruk PR, lalu tentukan prioritas intervensi.
