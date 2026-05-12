"""
=============================================================
  SISTEM ANALISIS POTENSI DESA - MODUL 4: DASHBOARD UTAMA
  Premium Dark Theme — Single-page summary dashboard
=============================================================
"""
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.patches as mpatches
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
MALE_CLR   = "#3b82f6"
FEMALE_CLR = "#ec4899"
TEXT       = "#f1f5f9"
TEXT_MUTED = "#94a3b8"
BORDER     = "#334155"

PALETTE = ["#3b82f6", "#8b5cf6", "#ec4899", "#f59e0b",
           "#10b981", "#06b6d4", "#f43f5e", "#6366f1"]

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


# ── Helper: draw KPI card ────────────────────────────────────
def _draw_kpi_card(fig, rect, label, value, unit, trend, accent_color):
    """rect = [left, bottom, width, height] in figure coords."""
    ax = fig.add_axes(rect)
    ax.set_facecolor(BG_CARD)
    ax.axis("off")

    # Left accent border
    accent_patch = FancyBboxPatch((0.0, 0.08), 0.025, 0.84,
                                  boxstyle="round,pad=0.0",
                                  facecolor=accent_color, edgecolor="none",
                                  transform=ax.transAxes, clip_on=False)
    ax.add_patch(accent_patch)

    ax.text(0.12, 0.78, label, transform=ax.transAxes,
            fontsize=8.5, color=TEXT_MUTED, va="center")
    ax.text(0.12, 0.50, value, transform=ax.transAxes,
            fontsize=17, fontweight="bold", color=TEXT, va="center")
    ax.text(0.12, 0.24, unit, transform=ax.transAxes,
            fontsize=8, color=TEXT_MUTED, va="center")

    # Trend badge
    trend_color = SUCCESS if "+" in trend else DANGER
    ax.text(0.88, 0.50, trend, transform=ax.transAxes,
            fontsize=8.5, fontweight="bold", color=trend_color,
            va="center", ha="right")

    # Subtle border rect
    border = FancyBboxPatch((0.0, 0.0), 1.0, 1.0,
                            boxstyle="round,pad=0.0",
                            facecolor="none", edgecolor=BORDER,
                            linewidth=0.8, transform=ax.transAxes)
    ax.add_patch(border)


# ── Mini chart helpers ───────────────────────────────────────
def _mini_gender(ax):
    sizes  = [623, 600]
    colors = [MALE_CLR, FEMALE_CLR]
    ax.pie(sizes, colors=colors, startangle=90,
           wedgeprops={"width": 0.42, "edgecolor": BG_CARD, "linewidth": 2})
    ax.text(0, 0.08, "1.223", ha="center", va="center",
            fontsize=11, fontweight="bold", color=TEXT)
    ax.text(0, -0.22, "jiwa", ha="center", va="center",
            fontsize=7.5, color=TEXT_MUTED)
    ax.set_title("Distribusi Gender", fontsize=9, fontweight="bold",
                 color=TEXT, pad=6)


def _mini_umkm(ax):
    jenis  = ["Pertanian", "Warung", "Kuliner", "Dagang",
              "Kerajinan", "Ternak", "Jasa", "Ikan"]
    jumlah = [45, 38, 30, 24, 22, 18, 15, 8]
    y_pos  = np.arange(len(jenis))
    ax.barh(y_pos, jumlah, color=PALETTE[:len(jenis)],
            height=0.6, edgecolor=BG_CARD, linewidth=0.5)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(jenis, fontsize=7, color=TEXT_MUTED)
    ax.set_xlim(0, 58)
    ax.tick_params(axis="x", labelsize=7, colors=TEXT_MUTED)
    ax.grid(axis="x", alpha=0.15, color=BORDER)
    for i, (val, clr) in enumerate(zip(jumlah, PALETTE)):
        ax.text(val + 0.5, i, str(val), va="center",
                fontsize=7, color=TEXT, fontweight="bold")
    ax.set_title("Jenis UMKM", fontsize=9, fontweight="bold",
                 color=TEXT, pad=6)


def _mini_tren(ax):
    tahun = [2020, 2021, 2022, 2023, 2024]
    umkm  = [145, 158, 172, 185, 200]
    ax.fill_between(tahun, umkm, alpha=0.15, color=PRIMARY)
    ax.plot(tahun, umkm, "-o", color=PRIMARY, linewidth=2,
            markersize=5, markerfacecolor="white",
            markeredgecolor=PRIMARY, markeredgewidth=1.5)
    for x, y in zip(tahun, umkm):
        ax.annotate(str(y), (x, y), xytext=(0, 7),
                    textcoords="offset points", ha="center",
                    fontsize=7, color=PRIMARY, fontweight="bold")
    ax.set_xticks(tahun)
    ax.set_xticklabels([str(t) for t in tahun], fontsize=7, color=TEXT_MUTED)
    ax.set_ylim(120, 220)
    ax.grid(axis="y", alpha=0.15, color=BORDER)
    ax.set_title("Tren UMKM 2020-2024", fontsize=9, fontweight="bold",
                 color=TEXT, pad=6)


def _mini_masalah(ax):
    persen = [30, 25, 15, 12, 10, 8]
    colors = [DANGER, WARNING, PRIMARY, SECONDARY, INFO, SUCCESS]
    labels = ["Modal", "Pemasaran", "Infrastruktur",
              "SDM", "Teknologi", "Akses Pasar"]
    ax.pie(persen, colors=colors, startangle=140,
           wedgeprops={"width": 0.42, "edgecolor": BG_CARD, "linewidth": 2})
    ax.text(0, 0.08, "6", ha="center", va="center",
            fontsize=11, fontweight="bold", color=TEXT)
    ax.text(0, -0.22, "masalah", ha="center", va="center",
            fontsize=7.5, color=TEXT_MUTED)
    ax.set_title("Masalah Utama Warga", fontsize=9, fontweight="bold",
                 color=TEXT, pad=6)


def _mini_sda(ax):
    komoditas = ["Padi", "Sapi", "Jagung", "Kambing", "Ayam", "Sayuran", "Gula\nMerah"]
    nilai     = [480, 255, 135, 126, 90, 75, 72]
    colors    = [SUCCESS, WARNING, SUCCESS, WARNING, WARNING, SUCCESS, SECONDARY]
    x_pos     = np.arange(len(komoditas))
    bars      = ax.bar(x_pos, nilai, color=colors,
                       width=0.65, edgecolor=BG_CARD, linewidth=0.5)
    for bar, val in zip(bars, nilai):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 4,
                f"{val}jt", ha="center", fontsize=6.5, fontweight="bold", color=TEXT)
    ax.set_xticks(x_pos)
    ax.set_xticklabels(komoditas, fontsize=7, color=TEXT_MUTED, rotation=15, ha="right")
    ax.set_ylim(0, 560)
    ax.grid(axis="y", alpha=0.15, color=BORDER)
    ax.set_title("Nilai Ekonomi SDA", fontsize=9, fontweight="bold",
                 color=TEXT, pad=6)


def _mini_internet(ax):
    tahun    = [2020, 2021, 2022, 2023, 2024]
    internet = [15, 22, 35, 48, 62]
    ax.fill_between(tahun, internet, alpha=0.18, color=SECONDARY)
    ax.plot(tahun, internet, "-s", color=SECONDARY, linewidth=2,
            markersize=5, markerfacecolor="white",
            markeredgecolor=SECONDARY, markeredgewidth=1.5)
    for x, y in zip(tahun, internet):
        ax.annotate(f"{y}%", (x, y), xytext=(0, 8),
                    textcoords="offset points", ha="center",
                    fontsize=7, color=SECONDARY, fontweight="bold")
    ax.axhline(y=50, color=WARNING, linestyle="--", alpha=0.5, linewidth=1)
    ax.set_xticks(tahun)
    ax.set_xticklabels([str(t) for t in tahun], fontsize=7, color=TEXT_MUTED)
    ax.set_ylim(0, 80)
    ax.grid(axis="y", alpha=0.15, color=BORDER)
    ax.set_title("Penetrasi Internet (%)", fontsize=9, fontweight="bold",
                 color=TEXT, pad=6)


# ── Main dashboard ───────────────────────────────────────────
def make_dashboard():
    fig = plt.figure(figsize=(22, 16), facecolor=BG_DARK, dpi=150)

    # ── Header ──────────────────────────────────────────────
    ax_hdr = fig.add_axes([0.0, 0.935, 1.0, 0.065])
    ax_hdr.set_facecolor(BG_CARD2)
    ax_hdr.axis("off")
    ax_hdr.axhline(y=0.0, color=PRIMARY, linewidth=4, xmin=0, xmax=1)
    ax_hdr.text(0.5, 0.68,
                "DASHBOARD ANALISIS POTENSI DESA SUKAMAJU",
                ha="center", va="center", fontsize=20, fontweight="bold",
                color=TEXT, transform=ax_hdr.transAxes)
    ax_hdr.text(0.5, 0.22,
                "Kecamatan Cikaret, Kabupaten Bogor  |  KKN Universitas Nusantara  |  April 2024",
                ha="center", va="center", fontsize=11, color=TEXT_MUTED,
                transform=ax_hdr.transAxes)

    # ── KPI Cards ───────────────────────────────────────────
    kpis = [
        ("Total Penduduk",       "1.223",    "jiwa",          "+0.7%",  PRIMARY),
        ("Total UMKM",           "200",      "unit aktif",    "+8.1%",  SUCCESS),
        ("Pendapatan Rata-rata", "Rp 2,6jt", "/bulan",        "+10.6%", WARNING),
        ("Akses Internet",       "62%",      "warga online",  "+14pp",  SECONDARY),
        ("Nilai SDA",            "Rp 1,4M",  "/tahun",        "+5.2%",  INFO),
    ]
    card_w = 0.185
    card_gap = 0.01
    total_w = len(kpis) * card_w + (len(kpis) - 1) * card_gap
    start_x = (1.0 - total_w) / 2

    for i, (label, value, unit, trend, color) in enumerate(kpis):
        x = start_x + i * (card_w + card_gap)
        _draw_kpi_card(fig, [x, 0.855, card_w, 0.075],
                       label, value, unit, trend, color)

    # ── 2x3 Mini Charts Grid ─────────────────────────────────
    gs = gridspec.GridSpec(
        2, 3, figure=fig,
        left=0.04, right=0.97,
        top=0.845, bottom=0.06,
        hspace=0.42, wspace=0.22,
    )

    mini_funcs = [
        _mini_gender,
        _mini_umkm,
        _mini_tren,
        _mini_masalah,
        _mini_sda,
        _mini_internet,
    ]

    for idx, func in enumerate(mini_funcs):
        row, col = divmod(idx, 3)
        ax = fig.add_subplot(gs[row, col])
        ax.set_facecolor(BG_CARD)
        for spine in ax.spines.values():
            spine.set_visible(False)
        func(ax)

    # ── Footer ───────────────────────────────────────────────
    ax_ftr = fig.add_axes([0.0, 0.0, 1.0, 0.038])
    ax_ftr.set_facecolor(BG_CARD2)
    ax_ftr.axis("off")
    ax_ftr.axhline(y=1.0, color=BORDER, linewidth=1, xmin=0, xmax=1)
    ax_ftr.text(0.5, 0.5,
                "Sumber: Survei KKN Desa Sukamaju, April 2024  |  "
                "Tim KKN Universitas Nusantara  |  Data bersifat representatif",
                ha="center", va="center", fontsize=9, color=TEXT_MUTED,
                transform=ax_ftr.transAxes)

    path = os.path.join(CHARTS_DIR, "00_dashboard_utama.png")
    plt.savefig(path, bbox_inches="tight", dpi=150, facecolor=BG_DARK)
    plt.close()
    print(f"  OK Chart saved: {path}")
    return path


if __name__ == "__main__":
    print("\n  Membuat dashboard utama premium dark theme...\n")
    make_dashboard()
    print("\n  Dashboard selesai!")
