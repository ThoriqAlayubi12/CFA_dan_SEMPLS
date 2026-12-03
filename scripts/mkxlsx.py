import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'docs' / 'data'
OUT = ROOT / 'scripts' / 'output'
OUT.mkdir(exist_ok=True)
df = pd.read_csv(DATA / 'data_dummy_psn_sempls.csv')
lv = pd.read_csv(OUT / 'lv_scores_PK_PS.csv')
t2 = df.merge(lv, on="ID")
t2["PK_LVS"] = t2["PK_LVS"].round(6); t2["PS_LVS"] = t2["PS_LVS"].round(6)
df.to_csv(DATA / 'data_dummy_psn_sempls.csv', index=False)
t2.to_csv(DATA / 'data_dummy_psn_tahap2_hoc.csv', index=False)

items = [
("ID","Identitas","Kode responden","Teks (R001–R300)"),
("Umur","Demografi","Umur kepala rumah tangga (tahun)","Numerik 20–70"),
("JK","Demografi","Jenis kelamin","1 = Laki-laki; 2 = Perempuan"),
("Pendidikan","Demografi","Pendidikan terakhir","1 = SD/tidak tamat; 2 = SMP; 3 = SMA; 4 = Perguruan tinggi"),
("Wilayah","Demografi","Wilayah tempat tinggal (untuk latihan MGA)","1 = Perkotaan; 2 = Perdesaan"),
("PK1","Persepsi Kerentanan (PK)","Keluarga saya berisiko tertular DBD.","Likert A"),
("PK2","Persepsi Kerentanan (PK)","Lingkungan rumah saya memungkinkan nyamuk Aedes berkembang biak.","Likert A"),
("PK3","Persepsi Kerentanan (PK)","Anggota keluarga saya dapat terkena DBD sewaktu-waktu.","Likert A"),
("PK4","Persepsi Kerentanan (PK)","Risiko DBD di wilayah saya meningkat saat musim hujan.","Likert A"),
("PS1","Persepsi Keparahan (PS)","DBD dapat menyebabkan kematian.","Likert A"),
("PS2","Persepsi Keparahan (PS)","DBD dapat menyebabkan anggota keluarga harus dirawat di rumah sakit.","Likert A"),
("PS3","Persepsi Keparahan (PS)","DBD mengganggu pekerjaan atau sekolah anggota keluarga dalam waktu lama.","Likert A"),
("PS4","Persepsi Keparahan (PS)","Biaya pengobatan DBD memberatkan keluarga.","Likert A"),
("PM1","Persepsi Manfaat (PM)","PSN 3M Plus efektif mengurangi jentik nyamuk di rumah.","Likert A"),
("PM2","Persepsi Manfaat (PM)","PSN 3M Plus melindungi keluarga saya dari DBD.","Likert A"),
("PM3","Persepsi Manfaat (PM)","PSN 3M Plus lebih efektif mencegah DBD daripada fogging saja.","Likert A"),
("PM4","Persepsi Manfaat (PM)","PSN 3M Plus membuat rumah terlihat lebih bersih. [item lemah: latihan eliminasi]","Likert A"),
("PH1","Persepsi Hambatan (PH)","Saya tidak punya cukup waktu untuk melakukan PSN setiap minggu.","Likert A"),
("PH2","Persepsi Hambatan (PH)","Menguras dan menyikat tempat penampungan air terasa melelahkan.","Likert A"),
("PH3","Persepsi Hambatan (PH)","Larvasida (abate) sulit diperoleh.","Likert A"),
("PH4","Persepsi Hambatan (PH)","Tetangga yang tidak melakukan PSN membuat upaya saya sia-sia.","Likert A"),
("EF1","Efikasi Diri (EF)","Saya yakin mampu menguras tempat penampungan air seminggu sekali.","Likert A"),
("EF2","Efikasi Diri (EF)","Saya yakin mampu menutup rapat semua tempat penampungan air.","Likert A"),
("EF3","Efikasi Diri (EF)","Saya yakin mampu mendaur ulang atau menyingkirkan barang bekas yang dapat menampung air.","Likert A"),
("EF4","Efikasi Diri (EF)","Saya yakin tetap melakukan PSN walaupun sedang sibuk.","Likert A"),
("NI1","Niat PSN (NI)","Saya berniat melakukan PSN 3M Plus setiap minggu dalam satu bulan ke depan.","Likert A"),
("NI2","Niat PSN (NI)","Saya berencana memeriksa jentik di rumah secara rutin.","Likert A"),
("NI3","Niat PSN (NI)","Saya akan mengajak anggota keluarga melakukan PSN.","Likert A"),
("PR1","Perilaku PSN (PR)","Dalam 4 minggu terakhir, saya menguras tempat penampungan air.","Likert B"),
("PR2","Perilaku PSN (PR)","Dalam 4 minggu terakhir, saya menutup rapat tempat penampungan air.","Likert B"),
("PR3","Perilaku PSN (PR)","Dalam 4 minggu terakhir, saya mendaur ulang atau menyingkirkan barang bekas.","Likert B"),
("PR4","Perilaku PSN (PR)","Dalam 4 minggu terakhir, saya memakai kelambu atau obat antinyamuk saat tidur siang.","Likert B"),
("PK_LVS","Skor LOC (hanya file tahap 2)","Skor variabel laten PK dari model tahap 1 (terstandardisasi)","Numerik"),
("PS_LVS","Skor LOC (hanya file tahap 2)","Skor variabel laten PS dari model tahap 1 (terstandardisasi)","Numerik"),
]
cb = pd.DataFrame(items, columns=["Variabel","Konstruk/Kelompok","Pernyataan/Keterangan","Kode/Skala"])
note = pd.DataFrame({"Keterangan":[
 "Likert A: 1 = Sangat tidak setuju; 2 = Tidak setuju; 3 = Netral; 4 = Setuju; 5 = Sangat setuju.",
 "Likert B: 1 = Tidak pernah; 2 = Jarang; 3 = Kadang-kadang; 4 = Sering; 5 = Selalu.",
 "Data adalah data simulasi (dummy) untuk pelatihan; tidak mewakili populasi nyata. n = 300, tanpa data hilang.",
 "Impor ke SmartPLS 4 menggunakan file CSV (data_dummy_psn_sempls.csv) atau sheet 'Data' pada file ini.",
 "File/sheet tahap 2 berisi kolom PK_LVS dan PS_LVS sebagai cadangan bila peserta belum berhasil mengekspor skor dari SmartPLS.",
]})
with pd.ExcelWriter(DATA / 'data_dummy_psn_sempls.xlsx', engine="openpyxl") as w:
    df.to_excel(w, sheet_name="Data", index=False)
    cb.to_excel(w, sheet_name="Codebook", index=False)
    note.to_excel(w, sheet_name="Codebook", index=False, startrow=len(cb)+2)
    t2.to_excel(w, sheet_name="Data_Tahap2_HOC", index=False)

wb = load_workbook(DATA / 'data_dummy_psn_sempls.xlsx')
hdr = PatternFill("solid", start_color="1F4E78"); thin = Side(style="thin", color="BFBFBF")
for ws in wb:
    for row in ws.iter_rows():
        for c in row:
            c.font = Font(name="Arial", size=10)
    for c in ws[1]:
        c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF"); c.fill = hdr
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.freeze_panes = "B2" if ws.title != "Codebook" else "A2"
    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width = 9
ws = wb["Codebook"]
for col, wdt in zip("ABCD", [12, 30, 80, 55]):
    ws.column_dimensions[col].width = wdt
r0 = len(items) + 3
c = ws.cell(r0, 1); c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF"); c.fill = hdr
for r in range(2, ws.max_row + 1):
    for cc in ws[r]:
        cc.alignment = Alignment(vertical="top", wrap_text=(cc.column in (3, 4)))
wb["Data_Tahap2_HOC"].column_dimensions["AG"].width = 12
wb["Data_Tahap2_HOC"].column_dimensions["AH"].width = 12
wb.save(DATA / 'data_dummy_psn_sempls.xlsx')
print(len(df), t2.shape)
