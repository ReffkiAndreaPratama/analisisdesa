"""
=============================================================
  SISTEM ANALISIS POTENSI DESA - MODUL 6: INFOGRAFIS REKOMENDASI
  6 Rekomendasi Strategis — Premium Dark Theme
=============================================================
"""
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
import os

BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
CHARTS_DIR = os.path.join(BASE_DIR, "charts")
os.makedirs(CHARTS_DIR, exist_ok=True)

# ── Design System ────────────────────────────────────────────
BG_DARK    = "#0f172a"
BG_CARD    = "#1e293b"
BG_CARD2   = "#162032"
PRIMARY    = "#3b82f6"
SECONDARY  = "#8b5cf6"
SUCCESS    = "#10b981"
WARNING    = "#f59e0b"
DANGER     = "#ef4444"
INFO       = "#06b6d4"
TEXT       = "#f1f5f9"
TEXT_MUTED = "#94a3b8"
BORDER     = "#334155"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "figure.facecolor": BG_DARK,
    "axes.facecolor": BG_CARD,
    "axes.edgecolor": BORDER,
    "axes.labelcolor": TEXT,
    "text.color": TEXT,
    "xtick.color": TEXT_MUTED,
    "ytick.color": TEXT_MUTED,
    "grid.color": BORDER,
    "grid.alpha": 0.4,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.spines.bottom": False,
    "figure.dpi": 150,
})

# ── Recommendation data ──────────────────────────────────────
REKOMENDASI = [
    {
        "priority_color": DANGER,
        "priority_label": "TINGGI",
        "title": "Program Akses Modal UMKM",
        "items": [
            "Fasilitasi KUR melalui BRI/BNI Unit Desa",
            "Koperasi Simpan Pinjam berbasis RT/RW",
            "Dana bergulir APBDes untuk UMKM pemula",
            "Pelatihan manajemen keuangan UMKM",
        ],
        "target": "Target: 200 UMKM",
        "timeline": "6-12 bulan",
    },
    {
        "priority_color": DANGER,
        "priority_label": "TINGGI",
        "title": "Digitalisasi Pemasaran UMKM",
        "items": [
            "Pelatihan marketplace (Shopee, Tokopedia)",
            "Akun media sosial bisnis (Instagram, TikTok)",
            "Workshop fotografi produk via smartphone",
            "Komunitas WA Business UMKM desa",
        ],
        "target": "Target: 50% UMKM digital",
        "timeline": "3-6 bulan",
    },
    {
        "priority_color": WARNING,
        "priority_label": "MENENGAH",
        "title": "Produk Lokal Unggulan",
        "items": [
            "Pendaftaran PIRT produk makanan lokal",
            "Branding kemasan dengan label desa",
            "Pengembangan varian produk keripik",
            "Ekspansi ke toko oleh-oleh Bogor",
        ],
        "target": "Target: 3 produk sertifikat",
        "timeline": "6-12 bulan",
    },
    {
        "priority_color": WARNING,
        "priority_label": "MENENGAH",
        "title": "Peningkatan Kapasitas SDM",
        "items": [
            "Pelatihan vokasi: menjahit, las, memasak",
            "Kelas literasi digital usia 30-50 tahun",
            "Pertanian modern: pupuk organik, hidroponik",
            "Sertifikasi kompetensi Dinas Tenaga Kerja",
        ],
        "target": "Target: 100 warga/tahun",
        "timeline": "Berkelanjutan",
    },
    {
        "priority_color": SUCCESS,
        "priority_label": "JANGKA PANJANG",
        "title": "Wisata Desa & Agrowisata",
        "items": [
            "Pemetaan potensi wisata alam & budaya",
            "Paket agrowisata: panen padi, kebun sayur",
            "Pusat oleh-oleh produk lokal desa",
            "Pelatihan pemandu wisata lokal",
        ],
        "target": "Target: 1 destinasi aktif",
        "timeline": "12-24 bulan",
    },
    {
        "priority_color": SUCCESS,
        "priority_label": "JANGKA PANJANG",
        "title": "Infrastruktur Digital Desa",
        "items": [
            "WiFi publik: balai desa, pasar, sekolah",
            "Program internet desa via Kominfo/BAKTI",
            "Website & aplikasi profil desa",
            "Pembentukan Relawan TIK Desa",
        ],
        "target": "Target: 80% akses 2026",
        "timeline": "12-18 bulan",
    },
]


def _draw_reko_card(ax, reko, card_x, card_y, card_w, card_h):
    """Draw a single recommendation card on the given axes."""
    color  = reko["priority_color"]
    label  = reko["priority_label"]
    title  = reko["title"]
    items  = reko["items"]
    target = reko["target"]
    tline  = reko["timeline"]

    # Card background
    bg = FancyBboxPatch((card_x, card_y), card_w, card_h,
                        boxstyle="round,pad=0.008",
                        facecolor=BG_CARD, edgecolor=BORDER,
                        linewidth=1.2, transform=ax.transAxes, clip_on=False)
    ax.add_patch(bg)

    # Left accent border
    accent = FancyBboxPatch((card_x, card_y), 0.012, card_h,
                            boxstyle="round,pad=0.0",
                            facecolor=color, edgecolor="none",
                            transform=ax.transAxes, clip_on=False)
    ax.add_patch(accent)

    # Priority badge
    badge_x = card_x + 0.018
    badge_y = card_y + card_h - 0.038
    badge = FancyBboxPatch((badge_x, badge_y), 0.13, 0.028,
                           boxstyle="round,pad=0.004",
                           facecolor=color, edgecolor="none", alpha=0.25,
                           transform=ax.transAxes, clip_on=False)
    ax.add_patch(badge)
    ax.text(badge_x + 0.065, badge_y + 0.014, label,
            ha="center", va="center", fontsize=6.5, fontweight="bold",
            color=color, transform=ax.transAxes)

    # Title
    ax.text(card_x + 0.018, badge_y - 0.012, title,
            ha="left", va="top", fontsize=9, fontweight="bold",
            color=TEXT, transform=ax.transAxes)

    # Bullet items
    bullet_start_y = badge_y - 0.052
    for i, item in enumerate(items):
        by = bullet_start_y - i * 0.038
        # bullet dot
        ax.plot(card_x + 0.026, by + 0.006, "o",
                color=color, markersize=4, transform=ax.transAxes,
                clip_on=False)
        ax.text(card_x + 0.038, by + 0.006, item,
                ha="left", va="center", fontsize=7.5, color=TEXT_MUTED,
                transform=ax.transAxes)

    # Divider line
    div_y = card_y + 0.048
    ax.plot([card_x + 0.015, card_x + card_w - 0.015], [div_y, div_y],
            color=BORDER, linewidth=0.8, transform=ax.transAxes, clip_on=False)

    # Target + timeline
    ax.text(card_x + 0.018, card_y + 0.034, target,
            ha="left", va="center", fontsize=7.5, fontweight="bold",
            color=color, transform=ax.transAxes)
    ax.text(card_x + card_w - 0.015, card_y + 0.034, tline,
            ha="right", va="center", fontsize=7.5, color=TEXT_MUTED,
            transform=ax.transAxes)


def make_infografis():
    fig = plt.figure(figsize=(16, 20), facecolor=BG_DARK, dpi=150)

    # ── Header ──────────────────────────────────────────────
    ax_hdr = fig.add_axes([0.0, 0.955, 1.0, 0.045])
    ax_hdr.set_facecolor(BG_CARD2)
    ax_hdr.axis("off")
    ax_hdr.axhline(y=0.0, color=DANGER, linewidth=3, xmin=0, xmax=1)
    ax_hdr.text(0.5, 0.70,
                "6 REKOMENDASI STRATEGIS PENGEMBANGAN DESA SUKAMAJU",
                ha="center", va="center", fontsize=16, fontweight="bold",
                color=TEXT, transform=ax_hdr.transAxes)
    ax_hdr.text(0.5, 0.22,
                "KKN Universitas Nusantara  |  Desa Sukamaju, Kec. Cikaret, Kab. Bogor  |  April 2024",
                ha="center", va="center", fontsize=9, color=TEXT_MUTED,
                transform=ax_hdr.transAxes)

    # ── Priority legend ──────────────────────────────────────
    ax_leg = fig.add_axes([0.0, 0.920, 1.0, 0.032])
    ax_leg.set_facecolor(BG_DARK)
    ax_leg.axis("off")
    legend_items = [
        (DANGER,  "Prioritas Tinggi — Segera dilaksanakan (0-12 bulan)"),
        (WARNING, "Prioritas Menengah — Jangka menengah (6-18 bulan)"),
        (SUCCESS, "Jangka Panjang — Pembangunan berkelanjutan (12-24 bulan)"),
    ]
    for i, (clr, lbl) in enumerate(legend_items):
        x = 0.08 + i * 0.31
        dot = FancyBboxPatch((x, 0.25), 0.018, 0.5,
                             boxstyle="round,pad=0.02",
                             facecolor=clr, edgecolor="none",
                             transform=ax_leg.transAxes)
        ax_leg.add_patch(dot)
        ax_leg.text(x + 0.025, 0.5, lbl,
                    ha="left", va="center", fontsize=8, color=TEXT_MUTED,
                    transform=ax_leg.transAxes)

    # ── Cards canvas ─────────────────────────────────────────
    ax = fig.add_axes([0.0, 0.04, 1.0, 0.875])
    ax.set_facecolor(BG_DARK)
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    # 2 columns x 3 rows
    cols = 2
    rows = 3
    pad_x = 0.03
    pad_y = 0.025
    card_w = (1.0 - pad_x * (cols + 1)) / cols
    card_h = (1.0 - pad_y * (rows + 1)) / rows

    for idx, reko in enumerate(REKOMENDASI):
        col = idx % cols
        row = idx // cols
        card_x = pad_x + col * (card_w + pad_x)
        # rows go top to bottom
        card_y = 1.0 - pad_y - (row + 1) * card_h - row * pad_y
        _draw_reko_card(ax, reko, card_x, card_y, card_w, card_h)

    # ── Footer ───────────────────────────────────────────────
    ax_ftr = fig.add_axes([0.0, 0.0, 1.0, 0.038])
    ax_ftr.set_facecolor(BG_CARD2)
    ax_ftr.axis("off")
    ax_ftr.axhline(y=1.0, color=BORDER, linewidth=1, xmin=0, xmax=1)
    ax_ftr.text(0.5, 0.5,
                "Sumber: Survei KKN Desa Sukamaju, April 2024  |  "
                "Tim KKN Universitas Nusantara  |  Untuk keperluan akademik dan perencanaan desa",
                ha="center", va="center", fontsize=8.5, color=TEXT_MUTED,
                transform=ax_ftr.transAxes)

    path = os.path.join(CHARTS_DIR, "09_infografis_rekomendasi.png")
    plt.savefig(path, bbox_inches="tight", dpi=150, facecolor=BG_DARK)
    plt.close()
    print(f"  OK Chart saved: {path}")
    return path


if __name__ == "__main__":
    print("\n  Membuat infografis rekomendasi strategis...\n")
    make_infografis()
    print("\n  Infografis selesai!")
