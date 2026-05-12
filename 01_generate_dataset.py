"""
=============================================================
  SISTEM ANALISIS POTENSI DESA - MODUL 1: GENERATE DATASET
  Membuat dataset realistis untuk Desa Sukamaju
=============================================================
"""

import pandas as pd
import numpy as np
import os

# Seed untuk reprodusibilitas
np.random.seed(42)

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR   = os.path.join(OUTPUT_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# ─────────────────────────────────────────────
# 1. DATA DEMOGRAFI
# ─────────────────────────────────────────────
kelompok_umur = [
    "0-4 tahun", "5-9 tahun", "10-14 tahun", "15-19 tahun",
    "20-24 tahun", "25-29 tahun", "30-34 tahun", "35-39 tahun",
    "40-44 tahun", "45-49 tahun", "50-54 tahun", "55-59 tahun",
    "60-64 tahun", "65+ tahun"
]
laki_laki = [85, 92, 98, 105, 110, 118, 125, 120, 112, 98, 85, 72, 55, 48]
perempuan  = [80, 88, 95, 102, 108, 115, 122, 118, 110, 95, 82, 70, 58, 52]

df_demografi = pd.DataFrame({
    "Kelompok Umur": kelompok_umur,
    "Laki-laki": laki_laki,
    "Perempuan": perempuan,
    "Total": [l + p for l, p in zip(laki_laki, perempuan)]
})

# ─────────────────────────────────────────────
# 2. DATA UMKM
# ─────────────────────────────────────────────
jenis_usaha = [
    "Pertanian & Perkebunan", "Peternakan", "Kerajinan Tangan",
    "Warung / Toko Kelontong", "Kuliner / Makanan", "Jasa (Bengkel, Salon, dll)",
    "Perikanan", "Perdagangan Umum"
]
jumlah_umkm   = [45, 18, 22, 38, 30, 15, 8, 24]
omset_rata    = [3500000, 2800000, 1500000, 4200000, 3800000, 2500000, 3200000, 5000000]
tenaga_kerja  = [2, 2, 1, 2, 3, 2, 2, 3]

df_umkm = pd.DataFrame({
    "Jenis Usaha": jenis_usaha,
    "Jumlah UMKM": jumlah_umkm,
    "Omset Rata-rata (Rp/bulan)": omset_rata,
    "Rata-rata Tenaga Kerja": tenaga_kerja,
    "Total Tenaga Kerja": [j * t for j, t in zip(jumlah_umkm, tenaga_kerja)]
})

# ─────────────────────────────────────────────
# 3. DATA SUMBER DAYA ALAM
# ─────────────────────────────────────────────
df_sda = pd.DataFrame({
    "Kategori": ["Pertanian", "Pertanian", "Pertanian", "Pertanian",
                 "Peternakan", "Peternakan", "Peternakan",
                 "Produk Lokal", "Produk Lokal", "Produk Lokal"],
    "Jenis": ["Padi", "Jagung", "Singkong", "Sayuran",
              "Sapi", "Kambing", "Ayam",
              "Gula Merah", "Keripik Singkong", "Anyaman Bambu"],
    "Satuan": ["Ha", "Ha", "Ha", "Ha", "Ekor", "Ekor", "Ekor", "Unit Produksi", "Unit Produksi", "Unit Produksi"],
    "Jumlah": [120, 45, 30, 25, 85, 210, 1500, 12, 8, 15],
    "Nilai Ekonomi (Rp/tahun)": [
        480_000_000, 135_000_000, 60_000_000, 75_000_000,
        255_000_000, 126_000_000, 90_000_000,
        72_000_000, 48_000_000, 54_000_000
    ]
})

# ─────────────────────────────────────────────
# 4. DATA TREN PERTUMBUHAN (5 TAHUN)
# ─────────────────────────────────────────────
tahun = [2020, 2021, 2022, 2023, 2024]
df_tren = pd.DataFrame({
    "Tahun": tahun,
    "Jumlah UMKM": [145, 158, 172, 185, 200],
    "Pendapatan Rata-rata (Rp/bulan)": [1_800_000, 1_950_000, 2_100_000, 2_350_000, 2_600_000],
    "Jumlah Penduduk": [1_180, 1_195, 1_210, 1_218, 1_223],
    "Pengguna Internet (%)": [15, 22, 35, 48, 62]
})

# ─────────────────────────────────────────────
# 5. DATA KUESIONER SURVEI (50 RESPONDEN)
# ─────────────────────────────────────────────
n = 50
pekerjaan_list = ["Petani", "Pedagang", "Peternak", "Pengrajin", "Buruh", "PNS/TNI/Polri", "Ibu Rumah Tangga", "Pelajar/Mahasiswa"]
pendidikan_list = ["Tidak Sekolah", "SD", "SMP", "SMA/SMK", "D3/S1"]
masalah_list = ["Modal Usaha", "Pemasaran", "Infrastruktur", "SDM/Keahlian", "Teknologi", "Akses Pasar"]

np.random.seed(42)
df_survei = pd.DataFrame({
    "No": range(1, n + 1),
    "Nama (Inisial)": [f"Resp-{i:02d}" for i in range(1, n + 1)],
    "Jenis Kelamin": np.random.choice(["Laki-laki", "Perempuan"], n, p=[0.52, 0.48]),
    "Usia": np.random.randint(18, 65, n),
    "Pendidikan Terakhir": np.random.choice(pendidikan_list, n, p=[0.05, 0.25, 0.30, 0.30, 0.10]),
    "Pekerjaan Utama": np.random.choice(pekerjaan_list, n, p=[0.35, 0.15, 0.10, 0.08, 0.12, 0.05, 0.10, 0.05]),
    "Memiliki Usaha Sampingan": np.random.choice(["Ya", "Tidak"], n, p=[0.45, 0.55]),
    "Pendapatan Bulanan (Rp)": np.random.choice(
        [500_000, 1_000_000, 1_500_000, 2_000_000, 2_500_000, 3_000_000, 4_000_000],
        n, p=[0.10, 0.20, 0.25, 0.20, 0.12, 0.08, 0.05]
    ),
    "Akses Internet": np.random.choice(["Ya", "Tidak"], n, p=[0.62, 0.38]),
    "Masalah Utama": np.random.choice(masalah_list, n, p=[0.30, 0.25, 0.15, 0.12, 0.10, 0.08]),
    "Minat Pelatihan Digital": np.random.choice(["Sangat Minat", "Minat", "Kurang Minat", "Tidak Minat"], n, p=[0.25, 0.40, 0.25, 0.10]),
    "Skor Kepuasan Layanan Desa (1-10)": np.random.randint(5, 10, n)
})

# ─────────────────────────────────────────────
# 6. SIMPAN KE EXCEL (MULTI-SHEET)
# ─────────────────────────────────────────────
excel_path = os.path.join(DATA_DIR, "dataset_desa_sukamaju.xlsx")

with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
    df_demografi.to_excel(writer, sheet_name="Demografi",      index=False)
    df_umkm.to_excel(     writer, sheet_name="Data UMKM",      index=False)
    df_sda.to_excel(      writer, sheet_name="Sumber Daya",    index=False)
    df_tren.to_excel(     writer, sheet_name="Tren 5 Tahun",   index=False)
    df_survei.to_excel(   writer, sheet_name="Survei Warga",   index=False)

print("✅ Dataset berhasil dibuat:", excel_path)
print(f"   • Sheet Demografi    : {len(df_demografi)} baris")
print(f"   • Sheet Data UMKM   : {len(df_umkm)} baris")
print(f"   • Sheet Sumber Daya : {len(df_sda)} baris")
print(f"   • Sheet Tren 5 Tahun: {len(df_tren)} baris")
print(f"   • Sheet Survei Warga: {len(df_survei)} baris")

# Kembalikan dataframes untuk dipakai modul lain
if __name__ == "__main__":
    print("\n📊 Preview Data UMKM:")
    print(df_umkm.to_string(index=False))
    print("\n📊 Preview Demografi (Total):")
    total_lk = sum(laki_laki)
    total_pr = sum(perempuan)
    print(f"   Laki-laki : {total_lk:,} jiwa")
    print(f"   Perempuan : {total_pr:,} jiwa")
    print(f"   Total     : {total_lk + total_pr:,} jiwa")
