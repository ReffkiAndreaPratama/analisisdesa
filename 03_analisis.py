"""
=============================================================
  SISTEM ANALISIS POTENSI DESA - MODUL 3: ANALISIS & REKOMENDASI
  Menghasilkan laporan teks lengkap + ringkasan eksekutif
=============================================================
"""

import os
import datetime

BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
LAPORAN_DIR = os.path.join(BASE_DIR, "laporan")
os.makedirs(LAPORAN_DIR, exist_ok=True)

# ─────────────────────────────────────────────
# DATA RINGKASAN (dari dataset)
# ─────────────────────────────────────────────
DATA = {
    "desa": "Sukamaju",
    "kecamatan": "Cikaret",
    "kabupaten": "Bogor",
    "provinsi": "Jawa Barat",
    "tanggal_survei": "1–15 April 2024",
    "total_penduduk": 1223,
    "laki_laki": 623,
    "perempuan": 600,
    "total_kk": 312,
    "total_umkm": 200,
    "umkm_terbesar": "Pertanian & Perkebunan (45 unit)",
    "umkm_kedua": "Warung/Kelontong (38 unit)",
    "umkm_ketiga": "Kuliner/Makanan (30 unit)",
    "pendapatan_rata": "Rp 2.600.000",
    "pengguna_internet": "62%",
    "masalah_utama": "Modal Usaha (30%)",
    "masalah_kedua": "Pemasaran (25%)",
    "nilai_ekonomi_total": "Rp 1.395.000.000",
    "sektor_terbesar": "Pertanian (Padi) — Rp 480 juta/tahun",
    "usia_produktif_persen": "~54%",
    "pertumbuhan_umkm": "+37,9% (2020–2024)",
    "pertumbuhan_pendapatan": "+44,4% (2020–2024)",
}

# ─────────────────────────────────────────────
# FUNGSI ANALISIS
# ─────────────────────────────────────────────
def analisis_demografi():
    rasio = DATA["laki_laki"] / DATA["perempuan"]
    return {
        "total": DATA["total_penduduk"],
        "rasio_jk": f"{rasio:.2f}",
        "dominan": "Laki-laki" if DATA["laki_laki"] > DATA["perempuan"] else "Perempuan",
        "usia_produktif": DATA["usia_produktif_persen"],
        "kesimpulan": (
            f"Desa {DATA['desa']} memiliki {DATA['total_penduduk']:,} jiwa dengan rasio jenis kelamin "
            f"{rasio:.2f} (laki-laki per perempuan). Kelompok usia produktif (25–54 tahun) mendominasi "
            f"sekitar {DATA['usia_produktif_persen']} dari total penduduk, menunjukkan potensi tenaga kerja "
            f"yang besar untuk pengembangan ekonomi desa."
        )
    }

def analisis_ekonomi():
    return {
        "total_umkm": DATA["total_umkm"],
        "sektor_unggulan": "Pertanian & Perkebunan",
        "pertumbuhan": DATA["pertumbuhan_umkm"],
        "pendapatan": DATA["pendapatan_rata"],
        "kesimpulan": (
            f"Sektor ekonomi desa didominasi oleh {DATA['umkm_terbesar']}, diikuti "
            f"{DATA['umkm_kedua']} dan {DATA['umkm_ketiga']}. Total {DATA['total_umkm']} unit UMKM "
            f"aktif dengan pertumbuhan {DATA['pertumbuhan_umkm']}. Pendapatan rata-rata warga mencapai "
            f"{DATA['pendapatan_rata']}/bulan, meningkat {DATA['pertumbuhan_pendapatan']} dalam 5 tahun terakhir."
        )
    }

def analisis_sda():
    return {
        "nilai_total": DATA["nilai_ekonomi_total"],
        "sektor_terbesar": DATA["sektor_terbesar"],
        "kesimpulan": (
            f"Total nilai ekonomi sumber daya alam mencapai {DATA['nilai_ekonomi_total']}/tahun. "
            f"Sektor terbesar adalah {DATA['sektor_terbesar']}. Produk lokal seperti gula merah, "
            f"keripik singkong, dan anyaman bambu memiliki potensi pengembangan yang signifikan "
            f"melalui branding dan pemasaran digital."
        )
    }

def generate_rekomendasi():
    return [
        {
            "prioritas": "🔴 PRIORITAS TINGGI",
            "judul": "Program Akses Modal UMKM",
            "masalah": f"Modal usaha menjadi masalah utama ({DATA['masalah_utama']})",
            "solusi": [
                "Fasilitasi akses KUR (Kredit Usaha Rakyat) melalui BRI/BNI Unit Desa",
                "Pembentukan Koperasi Simpan Pinjam berbasis RT/RW",
                "Program dana bergulir dari APBDes untuk UMKM pemula",
                "Pelatihan manajemen keuangan sederhana untuk pelaku UMKM"
            ],
            "target": "200 unit UMKM aktif",
            "waktu": "6–12 bulan"
        },
        {
            "prioritas": "🔴 PRIORITAS TINGGI",
            "judul": "Digitalisasi Pemasaran UMKM",
            "masalah": f"Pemasaran menjadi masalah kedua ({DATA['masalah_kedua']}) + penetrasi internet {DATA['pengguna_internet']}",
            "solusi": [
                "Pelatihan penggunaan marketplace (Shopee, Tokopedia, Bukalapak)",
                "Pembuatan akun media sosial bisnis (Instagram, Facebook, TikTok Shop)",
                "Workshop fotografi produk menggunakan smartphone",
                "Pendampingan pembuatan konten promosi digital",
                "Pembentukan grup WhatsApp Business komunitas UMKM desa"
            ],
            "target": "50% UMKM aktif di platform digital",
            "waktu": "3–6 bulan"
        },
        {
            "prioritas": "🟡 PRIORITAS MENENGAH",
            "judul": "Pengembangan Produk Lokal Unggulan",
            "masalah": "Produk lokal (gula merah, keripik, anyaman) belum terstandarisasi",
            "solusi": [
                "Standardisasi kemasan produk dengan label dan branding desa",
                "Pendaftaran PIRT (Pangan Industri Rumah Tangga) untuk produk makanan",
                "Pengembangan varian produk keripik (rasa baru, ukuran berbeda)",
                "Kolaborasi dengan pengrajin anyaman untuk produk premium",
                "Pemasaran ke toko oleh-oleh dan hotel di Bogor"
            ],
            "target": "3 produk unggulan bersertifikat",
            "waktu": "6–12 bulan"
        },
        {
            "prioritas": "🟡 PRIORITAS MENENGAH",
            "judul": "Peningkatan Kapasitas SDM",
            "masalah": "Keahlian dan SDM menjadi hambatan ke-4 (12% responden)",
            "solusi": [
                "Program pelatihan vokasi: menjahit, las, memasak, teknisi HP",
                "Kelas literasi digital untuk warga usia 30–50 tahun",
                "Pelatihan pertanian modern (pupuk organik, hidroponik sederhana)",
                "Kerjasama dengan Dinas Tenaga Kerja untuk sertifikasi kompetensi",
                "Program magang di UMKM sukses di kecamatan/kabupaten"
            ],
            "target": "100 warga terlatih/tahun",
            "waktu": "Berkelanjutan"
        },
        {
            "prioritas": "🟢 PRIORITAS JANGKA PANJANG",
            "judul": "Pengembangan Wisata Desa & Agrowisata",
            "masalah": "Potensi pertanian dan produk lokal belum dimanfaatkan untuk wisata",
            "solusi": [
                "Pemetaan potensi wisata alam dan budaya desa",
                "Pengembangan paket agrowisata (panen padi, kebun sayur, peternakan)",
                "Pembangunan pusat oleh-oleh produk lokal desa",
                "Pelatihan pemandu wisata lokal",
                "Promosi melalui media sosial dan platform wisata (Traveloka, Airbnb Experiences)"
            ],
            "target": "1 destinasi wisata desa aktif",
            "waktu": "12–24 bulan"
        },
        {
            "prioritas": "🟢 PRIORITAS JANGKA PANJANG",
            "judul": "Infrastruktur Digital Desa",
            "masalah": "38% warga belum memiliki akses internet",
            "solusi": [
                "Pengajuan program internet desa ke Kominfo/BAKTI",
                "Pembangunan WiFi publik di balai desa, pasar, dan sekolah",
                "Program subsidi smartphone untuk pelaku UMKM",
                "Pembentukan Relawan TIK Desa",
                "Pengembangan website/aplikasi profil desa"
            ],
            "target": "80% warga akses internet pada 2026",
            "waktu": "12–18 bulan"
        }
    ]

# ─────────────────────────────────────────────
# GENERATE LAPORAN TEKS
# ─────────────────────────────────────────────
def generate_laporan():
    dem  = analisis_demografi()
    eko  = analisis_ekonomi()
    sda  = analisis_sda()
    reko = generate_rekomendasi()
    now  = datetime.datetime.now().strftime("%d %B %Y, %H:%M WIB")

    laporan = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║         LAPORAN ANALISIS POTENSI DESA SUKAMAJU                             ║
║         Kuliah Kerja Nyata (KKN) — Universitas Nusantara                   ║
╚══════════════════════════════════════════════════════════════════════════════╝

  Desa        : {DATA['desa']}
  Kecamatan   : {DATA['kecamatan']}
  Kabupaten   : {DATA['kabupaten']}, {DATA['provinsi']}
  Periode KKN : {DATA['tanggal_survei']}
  Dibuat      : {now}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  RINGKASAN EKSEKUTIF
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Desa Sukamaju merupakan desa agraris dengan potensi ekonomi yang signifikan.
  Dengan {DATA['total_penduduk']:,} jiwa penduduk dan {DATA['total_umkm']} unit UMKM aktif, desa ini
  menunjukkan pertumbuhan ekonomi yang konsisten dalam 5 tahun terakhir.
  Sektor pertanian mendominasi, namun peluang digitalisasi dan pengembangan
  produk lokal membuka ruang pertumbuhan yang lebih luas.

  Temuan kunci:
  • Pertumbuhan UMKM  : {DATA['pertumbuhan_umkm']}
  • Penetrasi internet: {DATA['pengguna_internet']} (meningkat dari 15% di 2020)
  • Masalah utama     : Modal usaha & pemasaran (55% responden)
  • Peluang terbesar  : Digitalisasi UMKM & pengembangan produk lokal

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  BAB 1 — ANALISIS DEMOGRAFI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Total Penduduk : {DATA['total_penduduk']:,} jiwa ({DATA['total_kk']} KK)
  Laki-laki      : {DATA['laki_laki']:,} jiwa (50,9%)
  Perempuan      : {DATA['perempuan']:,} jiwa (49,1%)
  Rasio JK       : {dem['rasio_jk']}
  Usia Produktif : ±{dem['usia_produktif']} dari total penduduk

  Analisis:
  {dem['kesimpulan']}

  Implikasi Kebijakan:
  • Besarnya kelompok usia produktif (25–54 tahun) = modal utama pembangunan
  • Perlu program pemberdayaan perempuan mengingat jumlah hampir setara
  • Kelompok remaja (15–24 tahun) perlu program vokasi dan kewirausahaan

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  BAB 2 — ANALISIS EKONOMI & UMKM
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Total UMKM Aktif    : {DATA['total_umkm']} unit
  Sektor Unggulan     : {eko['sektor_unggulan']}
  Pertumbuhan UMKM    : {eko['pertumbuhan']}
  Pendapatan Rata-rata: {eko['pendapatan']}/bulan

  Distribusi UMKM:
  ┌─────────────────────────────────┬──────────┬──────────────────────┐
  │ Jenis Usaha                     │ Jumlah   │ Persentase           │
  ├─────────────────────────────────┼──────────┼──────────────────────┤
  │ Pertanian & Perkebunan          │ 45 unit  │ 22,5%                │
  │ Warung / Toko Kelontong         │ 38 unit  │ 19,0%                │
  │ Kuliner / Makanan               │ 30 unit  │ 15,0%                │
  │ Perdagangan Umum                │ 24 unit  │ 12,0%                │
  │ Kerajinan Tangan                │ 22 unit  │ 11,0%                │
  │ Peternakan                      │ 18 unit  │  9,0%                │
  │ Jasa (Bengkel, Salon, dll)      │ 15 unit  │  7,5%                │
  │ Perikanan                       │  8 unit  │  4,0%                │
  └─────────────────────────────────┴──────────┴──────────────────────┘

  Analisis:
  {eko['kesimpulan']}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  BAB 3 — ANALISIS SUMBER DAYA ALAM
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Total Nilai Ekonomi SDA: {DATA['nilai_ekonomi_total']}/tahun
  Sektor Terbesar        : {DATA['sektor_terbesar']}

  Rincian Nilai Ekonomi:
  ┌──────────────────────┬──────────────────────────┬──────────────────┐
  │ Komoditas            │ Volume                   │ Nilai/Tahun      │
  ├──────────────────────┼──────────────────────────┼──────────────────┤
  │ Padi                 │ 120 Ha                   │ Rp 480.000.000   │
  │ Sapi                 │ 85 ekor                  │ Rp 255.000.000   │
  │ Jagung               │ 45 Ha                    │ Rp 135.000.000   │
  │ Kambing              │ 210 ekor                 │ Rp 126.000.000   │
  │ Ayam                 │ 1.500 ekor               │ Rp  90.000.000   │
  │ Sayuran              │ 25 Ha                    │ Rp  75.000.000   │
  │ Gula Merah           │ 12 unit produksi         │ Rp  72.000.000   │
  │ Singkong             │ 30 Ha                    │ Rp  60.000.000   │
  │ Anyaman Bambu        │ 15 unit produksi         │ Rp  54.000.000   │
  │ Keripik Singkong     │ 8 unit produksi          │ Rp  48.000.000   │
  └──────────────────────┴──────────────────────────┴──────────────────┘

  Analisis:
  {sda['kesimpulan']}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  BAB 4 — ANALISIS SURVEI WARGA (50 RESPONDEN)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Metode Pengumpulan Data:
  • Kuesioner terstruktur (50 responden, usia 18–65 tahun)
  • Wawancara mendalam dengan 5 perangkat desa
  • Observasi langsung di 3 titik sentra ekonomi desa

  Temuan Survei:
  ┌──────────────────────────────────┬──────────────────────────────────┐
  │ Indikator                        │ Hasil                            │
  ├──────────────────────────────────┼──────────────────────────────────┤
  │ Pekerjaan dominan                │ Petani (35%)                     │
  │ Pendidikan terbanyak             │ SMP (30%) & SMA (30%)            │
  │ Memiliki usaha sampingan         │ 45% responden                    │
  │ Akses internet                   │ 62% responden                    │
  │ Minat pelatihan digital          │ 65% (sangat minat + minat)       │
  │ Masalah utama                    │ Modal usaha (30%)                │
  │ Kepuasan layanan desa (1-10)     │ Rata-rata 7,2                    │
  └──────────────────────────────────┴──────────────────────────────────┘

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  BAB 5 — REKOMENDASI STRATEGIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

    for i, r in enumerate(reko, 1):
        laporan += f"""
  {r['prioritas']} — Rekomendasi {i}: {r['judul']}
  {'─' * 70}
  Latar Belakang : {r['masalah']}
  Target         : {r['target']}
  Waktu          : {r['waktu']}

  Program yang Diusulkan:
"""
        for j, s in enumerate(r['solusi'], 1):
            laporan += f"    {j}. {s}\n"

    laporan += f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  BAB 6 — KESIMPULAN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Desa Sukamaju memiliki fondasi ekonomi yang kuat berbasis pertanian dengan
  tren pertumbuhan positif. Tiga faktor kunci keberhasilan pengembangan desa:

  1. MODAL MANUSIA: Dominasi usia produktif (±54%) = aset utama pembangunan
  2. DIGITALISASI  : Penetrasi internet 62% membuka peluang e-commerce UMKM
  3. PRODUK LOKAL  : Keripik singkong, gula merah, anyaman = potensi ekspor

  Dengan implementasi 6 rekomendasi strategis secara bertahap, Desa Sukamaju
  berpotensi meningkatkan pendapatan rata-rata warga sebesar 30–50% dalam
  3 tahun ke depan dan menjadi desa mandiri secara ekonomi.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  LAMPIRAN — DAFTAR PERTANYAAN KUESIONER SURVEI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  BAGIAN A — DATA PRIBADI
  A1. Nama (inisial)    : _______________
  A2. Jenis Kelamin     : □ Laki-laki  □ Perempuan
  A3. Usia              : ___ tahun
  A4. Pendidikan        : □ Tidak Sekolah  □ SD  □ SMP  □ SMA/SMK  □ D3/S1+
  A5. Status Pernikahan : □ Belum Menikah  □ Menikah  □ Janda/Duda

  BAGIAN B — EKONOMI & PEKERJAAN
  B1. Pekerjaan Utama   : □ Petani  □ Pedagang  □ Peternak  □ Pengrajin
                          □ Buruh   □ PNS/TNI   □ IRT       □ Pelajar
  B2. Punya usaha sampingan? □ Ya  □ Tidak
      Jika Ya, jenis usaha: _______________
  B3. Pendapatan bulanan (estimasi):
      □ < Rp 500.000    □ Rp 500.000–1.000.000   □ Rp 1.000.000–2.000.000
      □ Rp 2.000.000–3.000.000                   □ > Rp 3.000.000
  B4. Sumber pendapatan utama: _______________

  BAGIAN C — TEKNOLOGI & DIGITAL
  C1. Apakah memiliki smartphone? □ Ya  □ Tidak
  C2. Apakah memiliki akses internet? □ Ya  □ Tidak
  C3. Platform yang digunakan: □ WhatsApp  □ Facebook  □ Instagram
                                □ TikTok   □ Shopee    □ Lainnya: ___
  C4. Minat pelatihan digital: □ Sangat Minat  □ Minat  □ Kurang Minat  □ Tidak

  BAGIAN D — MASALAH & HARAPAN
  D1. Masalah utama yang dihadapi:
      □ Modal Usaha  □ Pemasaran  □ Infrastruktur  □ SDM/Keahlian
      □ Teknologi    □ Akses Pasar
  D2. Program yang paling dibutuhkan: _______________
  D3. Kepuasan terhadap layanan desa (1–10): ___
  D4. Saran untuk pengembangan desa: _______________

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Laporan ini dibuat oleh Tim KKN Universitas Nusantara
  Desa Sukamaju, Kecamatan Cikaret, Kabupaten Bogor
  © 2024 — Untuk keperluan akademik dan perencanaan desa
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    return laporan

# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
if __name__ == "__main__":
    laporan = generate_laporan()

    # Simpan ke file
    path_txt = os.path.join(LAPORAN_DIR, "laporan_analisis_desa.txt")
    with open(path_txt, "w", encoding="utf-8") as f:
        f.write(laporan)

    print(laporan)
    print(f"\n✅ Laporan disimpan: {path_txt}")
