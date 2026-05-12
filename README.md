# Sistem Analisis Potensi Desa Sukamaju

**KKN Universitas Nusantara | Kec. Cikaret, Kab. Bogor, Jawa Barat**

Sistem berbasis Python untuk menganalisis dan memvisualisasikan data potensi desa. Menghasilkan dataset Excel, 10 chart premium dark theme, laporan analisis lengkap, dan infografis rekomendasi strategis — semuanya dari satu perintah.

---

## Fitur Utama

- **Dataset otomatis** — 5 sheet Excel dengan data demografi, UMKM, SDA, tren 5 tahun, dan survei 50 responden
- **10 visualisasi** — chart dark theme berkualitas tinggi (150 DPI) siap pakai di laporan
- **Laporan teks** — analisis lengkap per bab + 6 rekomendasi strategis + kuesioner survei
- **Dashboard ringkasan** — 1 halaman berisi semua KPI dan mini chart
- **Infografis rekomendasi** — kartu visual 6 program prioritas pengembangan desa

---

## Prasyarat

- Python 3.8 atau lebih baru
- pip

### Instalasi dependensi

```bash
pip install pandas numpy matplotlib openpyxl
```

---

## Cara Menjalankan

### Jalankan semua sekaligus (direkomendasikan)

```bash
python 05_run_all.py
```

### Atau jalankan modul satu per satu

```bash
python 01_generate_dataset.py   # Buat dataset Excel
python 02_visualisasi.py        # Buat 8 chart visualisasi
python 03_analisis.py           # Buat laporan teks + rekomendasi
python 04_dashboard.py          # Buat dashboard ringkasan
python 06_infografis_rekomendasi.py  # Buat infografis rekomendasi
```

---

## Struktur Proyek

```
analisis_desa/
├── 01_generate_dataset.py       ← Membuat dataset Excel (5 sheet)
├── 02_visualisasi.py            ← Membuat 8 chart PNG
├── 03_analisis.py               ← Analisis + laporan teks + rekomendasi
├── 04_dashboard.py              ← Dashboard ringkasan 1 halaman
├── 05_run_all.py                ← Jalankan ini untuk eksekusi semua
├── 06_infografis_rekomendasi.py ← Infografis 6 rekomendasi strategis
│
├── data/
│   └── dataset_desa_sukamaju.xlsx   ← Dataset utama (5 sheet)
│
├── charts/
│   ├── 00_dashboard_utama.png       ← Dashboard semua data
│   ├── 01_distribusi_gender.png     ← Donut: distribusi gender
│   ├── 02_jenis_umkm.png            ← Bar horizontal: jenis UMKM
│   ├── 03_piramida_penduduk.png     ← Piramida penduduk
│   ├── 04_tren_pertumbuhan.png      ← Line dual-axis: tren 5 tahun
│   ├── 05_masalah_warga.png         ← Donut: masalah utama warga
│   ├── 06_nilai_sda.png             ← Bar: nilai ekonomi SDA
│   ├── 07_penetrasi_internet.png    ← Area chart: tren internet
│   ├── 08_segmentasi_usia.png       ← Grouped bar: segmentasi usia
│   └── 09_infografis_rekomendasi.png ← Infografis 6 rekomendasi
│
└── laporan/
    └── laporan_analisis_desa.txt    ← Laporan lengkap + rekomendasi
```

---

## Dataset Excel — 5 Sheet

| Sheet | Isi | Baris |
|---|---|---|
| Demografi | Penduduk per kelompok usia & gender | 14 |
| Data UMKM | Jenis usaha, jumlah, omset, tenaga kerja | 8 |
| Sumber Daya | Pertanian, peternakan, produk lokal + nilai ekonomi | 10 |
| Tren 5 Tahun | Pertumbuhan UMKM, pendapatan, internet 2020–2024 | 5 |
| Survei Warga | 50 responden: pekerjaan, pendapatan, masalah, dll | 50 |

---

## Chart yang Dihasilkan

| File | Jenis | Konten |
|---|---|---|
| `00_dashboard_utama` | Multi-panel | Ringkasan semua data dalam 1 halaman |
| `01_distribusi_gender` | Donut | Laki-laki vs Perempuan (1.223 jiwa) |
| `02_jenis_umkm` | Bar horizontal | 8 jenis UMKM + jumlah unit |
| `03_piramida_penduduk` | Pyramid | Distribusi usia per gender |
| `04_tren_pertumbuhan` | Line dual-axis | UMKM & pendapatan 2020–2024 |
| `05_masalah_warga` | Donut + tabel | 6 masalah utama dari survei |
| `06_nilai_sda` | Bar vertikal | Nilai ekonomi 10 komoditas |
| `07_penetrasi_internet` | Area chart | Tren akses internet 2020–2024 |
| `08_segmentasi_usia` | Grouped bar | 4 segmen usia per gender |
| `09_infografis_rekomendasi` | Infografis | 6 kartu rekomendasi strategis |

---

## Temuan Kunci

| Indikator | Nilai |
|---|---|
| Total penduduk | 1.223 jiwa (312 KK) |
| Total UMKM aktif | 200 unit |
| Pertumbuhan UMKM (2020–2024) | +37,9% |
| Pendapatan rata-rata | Rp 2.600.000/bulan |
| Penetrasi internet | 62% (naik dari 15% di 2020) |
| Nilai ekonomi SDA | Rp 1,4 miliar/tahun |
| Masalah utama warga | Modal usaha (30%) & Pemasaran (25%) |

---

## Rekomendasi Strategis (6 Program)

| Prioritas | Program | Waktu |
|---|---|---|
| 🔴 Tinggi | Akses Modal UMKM (KUR, Koperasi, Dana Bergulir) | 6–12 bulan |
| 🔴 Tinggi | Digitalisasi Pemasaran (Marketplace, Medsos, WA Business) | 3–6 bulan |
| 🟡 Menengah | Pengembangan Produk Lokal Unggulan (PIRT, Branding) | 6–12 bulan |
| 🟡 Menengah | Peningkatan Kapasitas SDM (Vokasi, Literasi Digital) | Berkelanjutan |
| 🟢 Jangka Panjang | Wisata Desa & Agrowisata | 12–24 bulan |
| 🟢 Jangka Panjang | Infrastruktur Digital Desa (WiFi Publik, Website Desa) | 12–18 bulan |

---

## Penggunaan untuk Laporan KKN

1. **Dataset** → lampirkan `data/dataset_desa_sukamaju.xlsx` sebagai lampiran data
2. **Dashboard** → gunakan `charts/00_dashboard_utama.png` di halaman ringkasan
3. **Chart per bab**:
   - Bab Demografi → chart 01, 03, 08
   - Bab Ekonomi → chart 02, 04
   - Bab SDA → chart 06
   - Bab Survei → chart 05, 07
4. **Rekomendasi** → gunakan `charts/09_infografis_rekomendasi.png` di bab penutup
5. **Laporan** → salin `laporan/laporan_analisis_desa.txt` sebagai draft

> Sesuaikan semua data dengan kondisi desa yang sebenarnya sebelum digunakan dalam laporan resmi.

---

## Teknologi

- **Python 3** — bahasa pemrograman utama
- **pandas** — manipulasi dan analisis data
- **numpy** — komputasi numerik & data sintetis
- **matplotlib** — visualisasi chart premium dark theme
- **openpyxl** — ekspor dataset ke format Excel

---

*Dibuat oleh Tim KKN Universitas Nusantara | Desa Sukamaju, Kec. Cikaret, Kab. Bogor | April 2024*
