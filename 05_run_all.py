"""
=============================================================
  SISTEM ANALISIS POTENSI DESA — RUNNER UTAMA
  Jalankan file ini untuk mengeksekusi seluruh sistem
=============================================================
"""

import os
import sys
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

def separator(title=""):
    print("\n" + "═" * 65)
    if title:
        print(f"  {title}")
        print("═" * 65)

def run_step(step_num, title, func):
    separator(f"LANGKAH {step_num}: {title}")
    t0 = time.time()
    func()
    elapsed = time.time() - t0
    print(f"\n  ⏱  Selesai dalam {elapsed:.1f} detik")

# ─────────────────────────────────────────────
# STEP 1 — Generate Dataset
# ─────────────────────────────────────────────
def step1_dataset():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "gen_dataset", os.path.join(BASE_DIR, "01_generate_dataset.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

# ─────────────────────────────────────────────
# STEP 2 — Visualisasi
# ─────────────────────────────────────────────
def step2_visualisasi():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "visualisasi", os.path.join(BASE_DIR, "02_visualisasi.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.chart_gender()
    mod.chart_umkm_bar()
    mod.chart_piramida()
    mod.chart_tren()
    mod.chart_masalah()
    mod.chart_sda()
    mod.chart_internet()
    mod.chart_segmentasi()

# ─────────────────────────────────────────────
# STEP 3 — Analisis & Laporan
# ─────────────────────────────────────────────
def step3_analisis():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "analisis", os.path.join(BASE_DIR, "03_analisis.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    laporan = mod.generate_laporan()
    laporan_dir = os.path.join(BASE_DIR, "laporan")
    os.makedirs(laporan_dir, exist_ok=True)
    path = os.path.join(laporan_dir, "laporan_analisis_desa.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(laporan)
    print(f"  ✅ Laporan teks disimpan: {path}")

# ─────────────────────────────────────────────
# STEP 4 — Dashboard
# ─────────────────────────────────────────────
def step4_dashboard():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "dashboard", os.path.join(BASE_DIR, "04_dashboard.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.make_dashboard()

# ─────────────────────────────────────────────
# STEP 4b — Infografis Rekomendasi
# ─────────────────────────────────────────────
def step4b_infografis():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "infografis", os.path.join(BASE_DIR, "06_infografis_rekomendasi.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.make_infografis()

# ─────────────────────────────────────────────
# STEP 5 — Ringkasan Output
# ─────────────────────────────────────────────
def step5_ringkasan():
    separator("RINGKASAN OUTPUT YANG DIHASILKAN")

    data_dir    = os.path.join(BASE_DIR, "data")
    charts_dir  = os.path.join(BASE_DIR, "charts")
    laporan_dir = os.path.join(BASE_DIR, "laporan")

    print("\n  📁 STRUKTUR FOLDER:")
    print(f"     analisis_desa/")
    print(f"     ├── data/")
    for f in sorted(os.listdir(data_dir)):
        size = os.path.getsize(os.path.join(data_dir, f)) / 1024
        print(f"     │   └── {f}  ({size:.0f} KB)")
    print(f"     ├── charts/")
    for f in sorted(os.listdir(charts_dir)):
        size = os.path.getsize(os.path.join(charts_dir, f)) / 1024
        print(f"     │   └── {f}  ({size:.0f} KB)")
    print(f"     └── laporan/")
    for f in sorted(os.listdir(laporan_dir)):
        size = os.path.getsize(os.path.join(laporan_dir, f)) / 1024
        print(f"         └── {f}  ({size:.0f} KB)")

    print("\n  📊 CHART YANG DIHASILKAN:")
    chart_desc = {
        "00_dashboard_utama.png"         : "Dashboard ringkasan semua data (1 halaman)",
        "01_distribusi_gender.png"       : "Donut chart distribusi jenis kelamin",
        "02_jenis_umkm.png"              : "Bar chart jenis & jumlah UMKM",
        "03_piramida_penduduk.png"       : "Piramida penduduk per kelompok usia",
        "04_tren_pertumbuhan.png"        : "Dual-axis line chart tren UMKM & pendapatan",
        "05_masalah_warga.png"           : "Donut chart masalah utama warga",
        "06_nilai_sda.png"               : "Bar chart nilai ekonomi sumber daya alam",
        "07_penetrasi_internet.png"      : "Area chart tren penetrasi internet",
        "08_segmentasi_usia.png"         : "Grouped bar chart segmentasi usia produktif",
        "09_infografis_rekomendasi.png"  : "Infografis 6 rekomendasi strategis",
    }
    for fname, desc in chart_desc.items():
        fpath = os.path.join(charts_dir, fname)
        status = "✅" if os.path.exists(fpath) else "❌"
        print(f"     {status} {fname}")
        print(f"        → {desc}")

    print("\n  📋 DATASET EXCEL (5 sheet):")
    sheets = [
        ("Demografi",    "Data penduduk per kelompok usia & gender"),
        ("Data UMKM",    "Jenis usaha, jumlah, omset, tenaga kerja"),
        ("Sumber Daya",  "Pertanian, peternakan, produk lokal + nilai ekonomi"),
        ("Tren 5 Tahun", "Pertumbuhan UMKM, pendapatan, internet 2020–2024"),
        ("Survei Warga", "50 responden: pekerjaan, pendapatan, masalah, dll"),
    ]
    for sheet, desc in sheets:
        print(f"     ✅ Sheet '{sheet}': {desc}")

    print("\n  📝 LAPORAN TEKS:")
    print("     ✅ laporan_analisis_desa.txt")
    print("        → Analisis demografi, ekonomi, SDA")
    print("        → 6 rekomendasi strategis")
    print("        → Kuesioner survei lengkap")
    print("        → Tabel data terformat")

    separator("SISTEM SELESAI DIJALANKAN")
    print("""
  🎯 CARA PENGGUNAAN UNTUK LAPORAN KKN:

  1. Buka  data/dataset_desa_sukamaju.xlsx  → lampirkan sebagai dataset
  2. Buka  charts/00_dashboard_utama.png   → halaman ringkasan laporan
  3. Gunakan chart 01–08 untuk ilustrasi bab-bab laporan
  4. Salin isi laporan/laporan_analisis_desa.txt sebagai draft laporan
  5. Sesuaikan data dengan kondisi desa yang sebenarnya

  📌 Urutan chart untuk laporan:
     Bab Demografi  → chart 01, 03, 08
     Bab Ekonomi    → chart 02, 04
     Bab SDA        → chart 06
     Bab Survei     → chart 05, 07
    """)

# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
if __name__ == "__main__":
    separator("SISTEM ANALISIS POTENSI DESA SUKAMAJU")
    print("""
  Kuliah Kerja Nyata (KKN) — Universitas Nusantara
  Desa Sukamaju, Kec. Cikaret, Kab. Bogor, Jawa Barat
  Versi 1.0 | April 2024
    """)

    run_step(1, "GENERATE DATASET EXCEL",         step1_dataset)
    run_step(2, "BUAT VISUALISASI (8 CHART)",     step2_visualisasi)
    run_step(3, "ANALISIS & LAPORAN TEKS",        step3_analisis)
    run_step(4, "BUAT DASHBOARD UTAMA",           step4_dashboard)
    run_step(5, "BUAT INFOGRAFIS REKOMENDASI",    step4b_infografis)
    step5_ringkasan()
