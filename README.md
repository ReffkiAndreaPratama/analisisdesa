# Sistem Analisis Potensi Desa Sukamaju
**KKN Universitas Nusantara | Kec. Cikaret, Kab. Bogor, Jawa Barat**

---

## Struktur Folder

```
analisis_desa/
├── 01_generate_dataset.py   ← Membuat dataset Excel (5 sheet)
├── 02_visualisasi.py        ← Membuat 8 chart PNG
├── 03_analisis.py           ← Analisis + laporan teks + rekomendasi
├── 04_dashboard.py          ← Dashboard ringkasan 1 halaman
├── 05_run_all.py            ← JALANKAN INI untuk eksekusi semua
│
├── data/
│   └── dataset_desa_sukamaju.xlsx   ← Dataset utama (5 sheet)
│
├── charts/
│   ├── 00_dashboard_utama.png       ← Dashboard semua data
│   ├── 01_distribusi_gender.png     ← Pie: gender
│   ├── 02_jenis_umkm.png            ← Bar: jenis UMKM
│   ├── 03_piramida_penduduk.png     ← Piramida penduduk
│   ├── 04_tren_pertumbuhan.png      ← Line: tren 5 tahun
│   ├── 05_masalah_warga.png         ← Pie: masalah warga
│   ├── 06_nilai_sda.png             ← Bar: nilai SDA
│   ├── 07_penetrasi_internet.png    ← Line: internet
│   └── 08_segmentasi_usia.png       ← Bar: segmentasi usia
│
└── laporan/
    └── laporan_analisis_desa.txt    ← Laporan lengkap + rekomendasi
```

---

## Cara Menjalankan

```bash
python analisis_desa/05_run_all.py
```

Atau jalankan modul satu per satu:
```bash
python analisis_desa/01_generate_dataset.py
python analisis_desa/02_visualisasi.py
python analisis_desa/03_analisis.py
python analisis_desa/04_dashboard.py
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
| 00_dashboard_utama | Multi-panel | Ringkasan semua data dalam 1 halaman |
| 01_distribusi_gender | Pie | Laki-laki vs Perempuan |
| 02_jenis_umkm | Bar horizontal | 8 jenis UMKM + jumlah unit |
| 03_piramida_penduduk | Pyramid | Distribusi usia per gender |
| 04_tren_pertumbuhan | Line (dual axis) | UMKM & pendapatan 2020–2024 |
| 05_masalah_warga | Pie | 6 masalah utama dari survei |
| 06_nilai_sda | Bar | Nilai ekonomi 10 komoditas |
| 07_penetrasi_internet | Line + fill | Tren akses internet 2020–2024 |
| 08_segmentasi_usia | Bar grouped | 4 segmen usia per gender |

---

## Rekomendasi Strategis (6 Program)

| Prioritas | Program |
|---|---|
| Tinggi | Akses Modal UMKM (KUR, Koperasi, Dana Bergulir) |
| Tinggi | Digitalisasi Pemasaran (Marketplace, Medsos, WA Business) |
| Menengah | Pengembangan Produk Lokal Unggulan (PIRT, Branding) |
| Menengah | Peningkatan Kapasitas SDM (Vokasi, Literasi Digital) |
| Jangka Panjang | Wisata Desa & Agrowisata |
| Jangka Panjang | Infrastruktur Digital Desa (WiFi Publik, Website Desa) |

---

## Penggunaan untuk Laporan KKN

1. **Dataset** → lampirkan `data/dataset_desa_sukamaju.xlsx` sebagai lampiran data
2. **Dashboard** → gunakan `charts/00_dashboard_utama.png` di halaman ringkasan
3. **Chart per bab**:
   - Bab Demografi → chart 01, 03, 08
   - Bab Ekonomi → chart 02, 04
   - Bab SDA → chart 06
   - Bab Survei → chart 05, 07
4. **Laporan** → salin `laporan/laporan_analisis_desa.txt` sebagai draft

> Sesuaikan semua data dengan kondisi desa yang sebenarnya sebelum digunakan dalam laporan resmi.

---

*Dibuat dengan Python 3 | pandas · matplotlib · openpyxl*
