*==============================================================================*
* CFA (CB-SEM) DATA DUMMY PSN 3M PLUS DENGAN STATA
* Modul Pelatihan CFA dan SEM-PLS dalam Konteks Kesehatan, Latihan 1 (Stata)
* Data   : data_dummy_psn_sempls.csv (n = 300; 7 konstruk; 27 item Likert 1-5)
* Versi  : Stata 15 atau lebih baru
* Sumber : https://github.com/ThoriqAlayubi12/CFA_dan_SEMPLS (lisensi kode MIT)
* Isi    : (1) impor dan cek data, (2) CFA awal 27 item, (3) CFA akhir tanpa PM4,
*          (4) loading, CR, AVE, Fornell-Larcker, (5) HTMT
*==============================================================================*

version 15
clear all
set more off
capture log close

*------------------------------------------------------------------------------*
* 0. FOLDER KERJA: ganti dengan folder tempat file CSV disimpan
*    (di repositori: docs/data/data_dummy_psn_sempls.csv)
*------------------------------------------------------------------------------*
cd "C:/pelatihan-sem"
log using "cfa_psn_stata.log", replace text


*------------------------------------------------------------------------------*
* PROGRAM BANTU: loading terstandar, CR, AVE, dan Fornell-Larcker
* Dibaca dari -estat framework, standardized- setelah -sem-:
*   r(Gamma) = loading terstandar (baris = item, kolom = konstruk)
*   r(Phi)   = korelasi antarkonstruk laten
*------------------------------------------------------------------------------*
capture program drop cr_ave
program define cr_ave
    quietly estat framework, standardized
    tempname G P
    matrix `G' = r(Gamma)
    matrix `P' = r(Phi)
    local lat  : colnames `G'
    local item : rownames `G'
    local k    : word count `lat'

    matrix HASIL = J(`k', 5, .)
    matrix colnames HASIL = n_item lambda_min lambda_max CR AVE
    matrix rownames HASIL = `lat'

    display _n as text "Loading terstandar dan keputusan item"
    display as text "{hline 56}"
    display as text %-8s "Item" %-10s "Konstruk" %10s "Loading" "   Keputusan"
    display as text "{hline 56}"

    forvalues c = 1/`k' {
        local nm : word `c' of `lat'
        local s  = 0
        local s2 = 0
        local e  = 0
        local n  = 0
        local mn = 9
        local mx = -9
        forvalues r = 1/`=rowsof(`G')' {
            local l = `G'[`r', `c']
            if (`l') != 0 & !missing(`l') {
                local it : word `r' of `item'
                local flag "dipertahankan"
                if (`l') < 0.40 local flag "hapus (< 0,40)"
                else if (`l') < 0.708 local flag "pertimbangkan (0,40-0,708)"
                display as text %-8s "`it'" %-10s "`nm'" as result %10.3f (`l') as text "   `flag'"
                local s  = `s'  + (`l')
                local s2 = `s2' + (`l')^2
                local e  = `e'  + (1 - (`l')^2)
                local n  = `n' + 1
                local mn = min(`mn', (`l'))
                local mx = max(`mx', (`l'))
            }
        }
        matrix HASIL[`c', 1] = `n'
        matrix HASIL[`c', 2] = `mn'
        matrix HASIL[`c', 3] = `mx'
        matrix HASIL[`c', 4] = (`s')^2 / ((`s')^2 + `e')
        matrix HASIL[`c', 5] = `s2' / `n'
    }
    display as text "{hline 56}"

    matrix list HASIL, format(%6.3f) title("Reliabilitas komposit (CR >= 0,70) dan AVE (>= 0,50)")

    * Fornell-Larcker: diagonal = akar AVE, di luar diagonal = korelasi laten
    matrix FL = `P'
    forvalues c = 1/`k' {
        matrix FL[`c', `c'] = sqrt(HASIL[`c', 5])
    }
    matrix list FL, format(%6.3f) title("Fornell-Larcker: diagonal (akar AVE) harus > korelasi di baris dan kolomnya")
end


*------------------------------------------------------------------------------*
* 1. IMPOR DAN CEK DATA
*    Nama variabel dibuat huruf kecil (pk1 ... pr4). Di -sem-, nama berawalan
*    huruf kecil = variabel teramati; berawalan huruf kapital = variabel laten.
*------------------------------------------------------------------------------*
import delimited "data_dummy_psn_sempls.csv", varnames(1) case(lower) clear
describe, short
misstable summarize pk1-pr4
tabstat pk1-pr4, statistics(mean sd min max skewness kurtosis) columns(statistics) format(%5.2f)

* Daftar item per konstruk
local PK pk1 pk2 pk3 pk4
local PS ps1 ps2 ps3 ps4
local PM pm1 pm2 pm3 pm4
local PH ph1 ph2 ph3 ph4
local EF ef1 ef2 ef3 ef4
local NI ni1 ni2 ni3
local PR pr1 pr2 pr3 pr4
local konstruk PK PS PM PH EF NI PR


*------------------------------------------------------------------------------*
* 2. CFA AWAL (27 ITEM)
*    Kovarians antarkonstruk laten diestimasi bebas (bawaan -sem-).
*    Opsional untuk data Likert yang tidak normal: tambahkan vce(sbentler).
*------------------------------------------------------------------------------*
sem (PK -> `PK') (PS -> `PS') (PM -> `PM') (PH -> `PH') ///
    (EF -> `EF') (NI -> `NI') (PR -> `PR'),               ///
    method(ml) standardized nolog

estat gof, stats(all)
cr_ave
estimates store cfa_awal

* Indeks modifikasi (MI > 3,84). Pakai hanya bila ada dasar teori.
estat mindices


*------------------------------------------------------------------------------*
* 3. CFA AKHIR (26 ITEM, PM4 DIHAPUS)
*    PM4 dihapus karena loading < 0,40 dan isi item tidak mengukur manfaat
*    PSN untuk mencegah DBD ("rumah terlihat lebih bersih").
*------------------------------------------------------------------------------*
local PM pm1 pm2 pm3

sem (PK -> `PK') (PS -> `PS') (PM -> `PM') (PH -> `PH') ///
    (EF -> `EF') (NI -> `NI') (PR -> `PR'),               ///
    method(ml) standardized nolog

estat gof, stats(all)
cr_ave
estat eqgof
estimates store cfa_akhir


*------------------------------------------------------------------------------*
* 4. HTMT (heterotrait-monotrait ratio) dari korelasi item, model akhir
*    Ambang: < 0,85 (konstruk berbeda secara konseptual) atau < 0,90
*------------------------------------------------------------------------------*
local semua
foreach c of local konstruk {
    local semua `semua' ``c''
}
quietly correlate `semua'
matrix R = r(C)

local k : word count `konstruk'
matrix HTMT = J(`k', `k', .)
matrix rownames HTMT = `konstruk'
matrix colnames HTMT = `konstruk'

* rata-rata korelasi antaritem dalam konstruk yang sama (monotrait)
forvalues i = 1/`k' {
    local a : word `i' of `konstruk'
    local s = 0
    local n = 0
    foreach x of local `a' {
        foreach y of local `a' {
            if "`x'" < "`y'" {
                local s = `s' + abs(R[rownumb(R, "`x'"), colnumb(R, "`y'")])
                local n = `n' + 1
            }
        }
    }
    local mono`i' = `s' / `n'
}

* rata-rata korelasi antaritem lintas konstruk (heterotrait) dibagi rerata geometrik monotrait
forvalues i = 2/`k' {
    forvalues j = 1/`=`i'-1' {
        local a : word `i' of `konstruk'
        local b : word `j' of `konstruk'
        local s = 0
        local n = 0
        foreach x of local `a' {
            foreach y of local `b' {
                local s = `s' + abs(R[rownumb(R, "`x'"), colnumb(R, "`y'")])
                local n = `n' + 1
            }
        }
        matrix HTMT[`i', `j'] = (`s' / `n') / sqrt(`mono`i'' * `mono`j'')
    }
}
matrix list HTMT, format(%6.3f) title("HTMT (< 0,85)")

log close


*==============================================================================*
* KUNCI JAWABAN (estimasi ML; angka Stata dapat berbeda pada desimal ketiga,
* dan chi-square dapat bergeser sekitar 1 poin karena Stata memakai N, bukan N-1)
*
* CFA awal (27 item):
*   chi2(303) = 325,1; CFI = 0,993; TLI = 0,992; RMSEA = 0,016
*   PM4 = 0,339 (< 0,40 -> hapus); AVE PM = 0,437 (< 0,50)
*
* CFA akhir (26 item, tanpa PM4):
*   chi2(278) = 298,6; chi2/df = 1,07; CFI = 0,994; TLI = 0,993;
*   RMSEA = 0,016; SRMR = 0,035
*   Loading 0,507 (PR4) s.d. 0,835 (NI1); CR 0,778 s.d. 0,858
*   AVE: PK 0,534 | PS 0,602 | PM 0,540 | PH 0,517 | EF 0,593 | NI 0,665 | PR 0,492
*   PR: AVE sedikit < 0,50 tetapi CR = 0,790 > 0,60 (Fornell & Larcker, 1981);
*       laporkan apa adanya dan pertimbangkan validitas isi PR4.
*   Korelasi laten tertinggi NI-PR = 0,674 < akar AVE PR (0,701) -> lolos Fornell-Larcker
*   HTMT tertinggi NI-PR = 0,691 (< 0,85)
*==============================================================================*
