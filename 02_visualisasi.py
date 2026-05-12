"""
=============================================================
  SISTEM ANALISIS POTENSI DESA - MODUL 2: VISUALISASI
  Premium Dark Theme Charts
=============================================================
"""
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle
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


def _add_header(fig, title, subtitle, y_top=0.97):
    """Add a styled header bar to the figure."""
    ax_h = fig.add_axes([0.0, y_top - 0.09, 1.0, 0.09])
    ax_h.set_facecolor(BG_CARD2)
    ax_h.axis("off")
    # accent line
    ax_h.axhline(y=0.0, color=PRIMARY, linewidth=3, xmin=0, xmax=1)
    ax_h.text(0.5, 0.65, title, ha="center", va="center",
              fontsize=15, fontweight="bold", color=TEXT,
              transform=ax_h.transAxes)
    ax_h.text(0.5, 0.22, subtitle, ha="center", va="center",
              fontsize=9, color=TEXT_MUTED, transform=ax_h.transAxes)
    return ax_h


# ─────────────────────────────────────────────────────────────
# 1. DONUT CHART — Distribusi Gender
# ─────────────────────────────────────────────────────────────
def chart_gender():
    fig = plt.figure(figsize=(10, 9), facecolor=BG_DARK)
    _add_header(fig,
                "DISTRIBUSI GENDER PENDUDUK",
                "Desa Sukamaju  |  Total 1.223 Jiwa  |  April 2024")

    ax = fig.add_axes([0.1, 0.22, 0.8, 0.62])
    ax.set_facecolor(BG_DARK)
    ax.axis("off")

    sizes  = [623, 600]
    colors = [MALE_CLR, FEMALE_CLR]
    labels = ["Laki-laki", "Perempuan"]

    wedges, _ = ax.pie(
        sizes,
        colors=colors,
        startangle=90,
        wedgeprops={"width": 0.4, "edgecolor": BG_DARK, "linewidth": 3},
        radius=1.0,
    )

    # Center circle text
    ax.text(0, 0.08, "1.223", ha="center", va="center",
            fontsize=26, fontweight="bold", color=TEXT)
    ax.text(0, -0.18, "Total Penduduk", ha="center", va="center",
            fontsize=10, color=TEXT_MUTED)

    # Stat boxes below
    box_data = [
        (MALE_CLR,   "Laki-laki",  "623 jiwa", "50.9%", -0.32),
        (FEMALE_CLR, "Perempuan",  "600 jiwa", "49.1%",  0.32),
    ]
    for color, lbl, count, pct, xpos in box_data:
        box = FancyBboxPatch((xpos - 0.22, -1.52), 0.44, 0.38,
                             boxstyle="round,pad=0.02",
                             facecolor=BG_CARD, edgecolor=color,
                             linewidth=2, transform=ax.transData)
        ax.add_patch(box)
        ax.text(xpos, -1.24, lbl,   ha="center", va="center",
                fontsize=10, color=color, fontweight="bold")
        ax.text(xpos, -1.42, count, ha="center", va="center",
                fontsize=11, color=TEXT, fontweight="bold")
        ax.text(xpos, -1.58, pct,   ha="center", va="center",
                fontsize=9,  color=TEXT_MUTED)

    # Legend lines
    for i, (w, lbl) in enumerate(zip(wedges, labels)):
        ang = (w.theta2 + w.theta1) / 2
        x   = 1.25 * np.cos(np.deg2rad(ang))
        y   = 1.25 * np.sin(np.deg2rad(ang))
        ax.annotate(lbl, xy=(x, y), ha="center", va="center",
                    fontsize=11, color=colors[i], fontweight="bold")

    path = os.path.join(CHARTS_DIR, "01_distribusi_gender.png")
    plt.savefig(path, bbox_inches="tight", dpi=150, facecolor=BG_DARK)
    plt.close()
    print(f"  OK Chart saved: {path}")
    return path


# ─────────────────────────────────────────────────────────────
# 2. HORIZONTAL BAR — Jenis UMKM
# ─────────────────────────────────────────────────────────────
def chart_umkm_bar():
    jenis  = ["Pertanian", "Warung", "Kuliner", "Dagang",
              "Kerajinan", "Ternak", "Jasa", "Perikanan"]
    jumlah = [45, 38, 30, 24, 22, 18, 15, 8]
    total  = sum(jumlah)

    fig = plt.figure(figsize=(12, 8), facecolor=BG_DARK)
    _add_header(fig,
                "DISTRIBUSI JENIS UMKM",
                "Desa Sukamaju  |  200 Unit UMKM Aktif  |  April 2024")

    ax = fig.add_axes([0.14, 0.08, 0.78, 0.76])
    ax.set_facecolor(BG_CARD)

    y_pos = np.arange(len(jenis))
    bars  = ax.barh(y_pos, jumlah, color=PALETTE[:len(jenis)],
                    height=0.6, edgecolor=BG_DARK, linewidth=0.8)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(jenis, fontsize=11, color=TEXT)
    ax.set_xlim(0, 58)
    ax.set_xlabel("Jumlah Unit", fontsize=10, color=TEXT_MUTED)
    ax.grid(axis="x", alpha=0.2, color=BORDER)
    ax.tick_params(axis="x", colors=TEXT_MUTED)

    for bar, val, color in zip(bars, jumlah, PALETTE):
        pct = val / total * 100
        # value label with rounded box
        ax.text(val + 0.8, bar.get_y() + bar.get_height() / 2,
                f"{val}",
                va="center", ha="left", fontsize=11,
                fontweight="bold", color=TEXT)
        ax.text(val + 5.5, bar.get_y() + bar.get_height() / 2,
                f"{pct:.1f}%",
                va="center", ha="left", fontsize=9, color=TEXT_MUTED)

    path = os.path.join(CHARTS_DIR, "02_jenis_umkm.png")
    plt.savefig(path, bbox_inches="tight", dpi=150, facecolor=BG_DARK)
    plt.close()
    print(f"  OK Chart saved: {path}")
    return path


# ─────────────────────────────────────────────────────────────
# 3. POPULATION PYRAMID — Piramida Penduduk
# ─────────────────────────────────────────────────────────────
def chart_piramida():
    kelompok = ["0-4", "5-9", "10-14", "15-19", "20-24",
                "25-29", "30-34", "35-39", "40-44", "45-49",
                "50-54", "55-59", "60-64", "65+"]
    laki     = [52, 58, 61, 55, 48, 62, 65, 60, 54, 47, 38, 30, 22, 11]
    perempuan= [50, 55, 58, 52, 46, 60, 63, 58, 52, 45, 36, 28, 20, 17]

    fig = plt.figure(figsize=(12, 9), facecolor=BG_DARK)
    _add_header(fig,
                "PIRAMIDA PENDUDUK",
                "Desa Sukamaju  |  Distribusi Usia & Gender  |  April 2024")

    ax = fig.add_axes([0.08, 0.07, 0.84, 0.77])
    ax.set_facecolor(BG_CARD)

    y_pos = np.arange(len(kelompok))
    ax.barh(y_pos, [-v for v in laki],   color=MALE_CLR,   height=0.7,
            label="Laki-laki",  edgecolor=BG_DARK, linewidth=0.5, alpha=0.9)
    ax.barh(y_pos, perempuan,            color=FEMALE_CLR, height=0.7,
            label="Perempuan",  edgecolor=BG_DARK, linewidth=0.5, alpha=0.9)

    # Center divider
    ax.axvline(0, color=BORDER, linewidth=1.5, alpha=0.8)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(kelompok, fontsize=9, color=TEXT_MUTED, ha="center")
    ax.yaxis.set_tick_params(pad=28)

    max_val = max(max(laki), max(perempuan))
    ax.set_xlim(-max_val * 1.25, max_val * 1.25)
    ax.set_xlabel("Jumlah Penduduk", fontsize=10, color=TEXT_MUTED)

    # X-axis labels as absolute values
    ax.set_xticks(ax.get_xticks())
    xticks = ax.get_xticks()
    ax.set_xticklabels([str(abs(int(x))) for x in xticks],
                       fontsize=9, color=TEXT_MUTED)

    ax.grid(axis="x", alpha=0.15, color=BORDER)

    # Value labels
    for i, (l, p) in enumerate(zip(laki, perempuan)):
        ax.text(-l - 1, i, str(l), va="center", ha="right",
                fontsize=7.5, color=MALE_CLR, alpha=0.85)
        ax.text(p + 1,  i, str(p), va="center", ha="left",
                fontsize=7.5, color=FEMALE_CLR, alpha=0.85)

    # Column headers
    ax.text(-max_val * 0.65, len(kelompok) + 0.3, "LAKI-LAKI",
            ha="center", fontsize=11, fontweight="bold", color=MALE_CLR)
    ax.text(max_val * 0.65,  len(kelompok) + 0.3, "PEREMPUAN",
            ha="center", fontsize=11, fontweight="bold", color=FEMALE_CLR)

    path = os.path.join(CHARTS_DIR, "03_piramida_penduduk.png")
    plt.savefig(path, bbox_inches="tight", dpi=150, facecolor=BG_DARK)
    plt.close()
    print(f"  OK Chart saved: {path}")
    return path


# ─────────────────────────────────────────────────────────────
# 4. DUAL-AXIS LINE CHART — Tren Pertumbuhan
# ─────────────────────────────────────────────────────────────
def chart_tren():
    tahun     = [2020, 2021, 2022, 2023, 2024]
    umkm      = [145, 158, 172, 185, 200]
    pendapatan= [1.8, 2.0, 2.2, 2.4, 2.6]   # juta

    fig = plt.figure(figsize=(12, 7), facecolor=BG_DARK)
    _add_header(fig,
                "TREN PERTUMBUHAN 5 TAHUN",
                "UMKM & Pendapatan Rata-rata  |  2020 - 2024")

    ax1 = fig.add_axes([0.10, 0.10, 0.80, 0.74])
    ax1.set_facecolor(BG_CARD)
    ax2 = ax1.twinx()
    ax2.set_facecolor(BG_CARD)

    # UMKM line
    ax1.fill_between(tahun, umkm, alpha=0.15, color=PRIMARY)
    ax1.plot(tahun, umkm, "-", color=PRIMARY, linewidth=2.5, zorder=5)
    ax1.plot(tahun, umkm, "o", color="white", markersize=9,
             markeredgecolor=PRIMARY, markeredgewidth=2.5, zorder=6)
    for x, y in zip(tahun, umkm):
        ax1.annotate(f"{y}", (x, y), xytext=(0, 12),
                     textcoords="offset points", ha="center",
                     fontsize=9, fontweight="bold", color=PRIMARY)

    # Pendapatan line
    ax2.fill_between(tahun, pendapatan, alpha=0.12, color=WARNING)
    ax2.plot(tahun, pendapatan, "--", color=WARNING, linewidth=2.5, zorder=5)
    ax2.plot(tahun, pendapatan, "o", color="white", markersize=9,
             markeredgecolor=WARNING, markeredgewidth=2.5, zorder=6)
    for x, y in zip(tahun, pendapatan):
        ax2.annotate(f"Rp{y}jt", (x, y), xytext=(0, -18),
                     textcoords="offset points", ha="center",
                     fontsize=9, fontweight="bold", color=WARNING)

    ax1.set_xticks(tahun)
    ax1.set_xticklabels([str(t) for t in tahun], fontsize=10, color=TEXT_MUTED)
    ax1.set_ylabel("Jumlah UMKM (unit)", fontsize=10, color=PRIMARY)
    ax2.set_ylabel("Pendapatan Rata-rata (juta Rp)", fontsize=10, color=WARNING)
    ax1.tick_params(axis="y", colors=PRIMARY)
    ax2.tick_params(axis="y", colors=WARNING)
    ax1.set_ylim(120, 230)
    ax2.set_ylim(1.4, 3.2)
    ax1.grid(axis="y", alpha=0.15, color=BORDER)

    # Spines
    for spine in ax1.spines.values():
        spine.set_visible(False)
    for spine in ax2.spines.values():
        spine.set_visible(False)

    # Legend
    leg_items = [
        mpatches.Patch(color=PRIMARY, label="Jumlah UMKM"),
        mpatches.Patch(color=WARNING, label="Pendapatan Rata-rata"),
    ]
    ax1.legend(handles=leg_items, loc="upper left",
               facecolor=BG_CARD2, edgecolor=BORDER,
               labelcolor=TEXT, fontsize=9)

    path = os.path.join(CHARTS_DIR, "04_tren_pertumbuhan.png")
    plt.savefig(path, bbox_inches="tight", dpi=150, facecolor=BG_DARK)
    plt.close()
    print(f"  OK Chart saved: {path}")
    return path


# ─────────────────────────────────────────────────────────────
# 5. DONUT CHART — Masalah Utama Warga
# ─────────────────────────────────────────────────────────────
def chart_masalah():
    masalah = ["Modal Usaha", "Pemasaran", "Infrastruktur",
               "SDM/Keahlian", "Teknologi", "Akses Pasar"]
    persen  = [30, 25, 15, 12, 10, 8]
    colors  = [DANGER, WARNING, PRIMARY, SECONDARY, INFO, SUCCESS]

    fig = plt.figure(figsize=(13, 8), facecolor=BG_DARK)
    _add_header(fig,
                "MASALAH UTAMA WARGA",
                "Berdasarkan Survei 50 Responden  |  April 2024")

    ax = fig.add_axes([0.02, 0.06, 0.52, 0.80])
    ax.set_facecolor(BG_DARK)
    ax.axis("off")

    wedges, _ = ax.pie(
        persen,
        colors=colors,
        startangle=90,
        wedgeprops={"width": 0.45, "edgecolor": BG_DARK, "linewidth": 3},
        radius=1.0,
    )

    ax.text(0, 0.06, "6", ha="center", va="center",
            fontsize=28, fontweight="bold", color=TEXT)
    ax.text(0, -0.18, "Masalah Utama", ha="center", va="center",
            fontsize=10, color=TEXT_MUTED)

    # Right-side legend table
    ax_leg = fig.add_axes([0.54, 0.10, 0.44, 0.76])
    ax_leg.set_facecolor(BG_CARD)
    ax_leg.axis("off")

    ax_leg.text(0.5, 0.97, "Rincian Masalah", ha="center", va="top",
                fontsize=11, fontweight="bold", color=TEXT,
                transform=ax_leg.transAxes)

    row_h = 0.13
    for i, (lbl, pct, clr) in enumerate(zip(masalah, persen, colors)):
        y = 0.85 - i * row_h
        # color swatch
        swatch = FancyBboxPatch((0.02, y - 0.025), 0.06, 0.05,
                                boxstyle="round,pad=0.005",
                                facecolor=clr, edgecolor="none",
                                transform=ax_leg.transAxes)
        ax_leg.add_patch(swatch)
        # label
        ax_leg.text(0.12, y + 0.005, lbl, va="center", fontsize=10,
                    color=TEXT, transform=ax_leg.transAxes)
        # percentage
        ax_leg.text(0.98, y + 0.005, f"{pct}%", va="center", ha="right",
                    fontsize=10, fontweight="bold", color=clr,
                    transform=ax_leg.transAxes)
        # mini bar
        bar_w = pct / 100 * 0.55
        bar_bg = FancyBboxPatch((0.12, y - 0.018), 0.55, 0.025,
                                boxstyle="round,pad=0.002",
                                facecolor=BORDER, edgecolor="none",
                                transform=ax_leg.transAxes)
        bar_fg = FancyBboxPatch((0.12, y - 0.018), bar_w, 0.025,
                                boxstyle="round,pad=0.002",
                                facecolor=clr, edgecolor="none", alpha=0.7,
                                transform=ax_leg.transAxes)
        ax_leg.add_patch(bar_bg)
        ax_leg.add_patch(bar_fg)

    path = os.path.join(CHARTS_DIR, "05_masalah_warga.png")
    plt.savefig(path, bbox_inches="tight", dpi=150, facecolor=BG_DARK)
    plt.close()
    print(f"  OK Chart saved: {path}")
    return path


# ─────────────────────────────────────────────────────────────
# 6. VERTICAL BAR — Nilai SDA
# ─────────────────────────────────────────────────────────────
def chart_sda():
    categories = {
        "Pertanian": {
            "items": ["Padi", "Jagung", "Sayuran", "Singkong"],
            "values": [480, 135, 75, 60],
            "color": SUCCESS,
        },
        "Peternakan": {
            "items": ["Sapi", "Kambing", "Ayam"],
            "values": [255, 126, 90],
            "color": WARNING,
        },
        "Produk Lokal": {
            "items": ["Gula Merah", "Anyaman", "Keripik"],
            "values": [72, 54, 48],
            "color": SECONDARY,
        },
    }

    all_items  = []
    all_values = []
    all_colors = []
    cat_spans  = []   # (start_idx, end_idx, label, color)

    idx = 0
    for cat_name, cat_data in categories.items():
        start = idx
        for item, val, clr in zip(cat_data["items"], cat_data["values"],
                                  [cat_data["color"]] * len(cat_data["items"])):
            all_items.append(item)
            all_values.append(val)
            all_colors.append(clr)
            idx += 1
        cat_spans.append((start, idx - 1, cat_name, cat_data["color"]))

    fig = plt.figure(figsize=(13, 7), facecolor=BG_DARK)
    _add_header(fig,
                "NILAI EKONOMI SUMBER DAYA ALAM",
                "Desa Sukamaju  |  Total Rp 1,4 Miliar/Tahun  |  April 2024")

    ax = fig.add_axes([0.07, 0.14, 0.88, 0.72])
    ax.set_facecolor(BG_CARD)

    x_pos = np.arange(len(all_items))
    bars  = ax.bar(x_pos, all_values, color=all_colors,
                   width=0.65, edgecolor=BG_DARK, linewidth=0.8)

    for bar, val in zip(bars, all_values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 6,
                f"{val}jt", ha="center", va="bottom",
                fontsize=8.5, fontweight="bold", color=TEXT)

    ax.set_xticks(x_pos)
    ax.set_xticklabels(all_items, fontsize=9, color=TEXT_MUTED, rotation=15, ha="right")
    ax.set_ylabel("Nilai (Juta Rp/tahun)", fontsize=10, color=TEXT_MUTED)
    ax.set_ylim(0, 560)
    ax.grid(axis="y", alpha=0.15, color=BORDER)

    # Category underline labels
    for start, end, cat_name, cat_color in cat_spans:
        mid = (start + end) / 2
        ax.annotate("", xy=(end + 0.4, -68), xytext=(start - 0.4, -68),
                    xycoords=("data", "axes fraction"),
                    textcoords=("data", "axes fraction"),
                    arrowprops=dict(arrowstyle="-", color=cat_color, lw=2.5))
        ax.text(mid, -0.14, cat_name, ha="center", va="top",
                fontsize=9, fontweight="bold", color=cat_color,
                transform=ax.get_xaxis_transform())

    path = os.path.join(CHARTS_DIR, "06_nilai_sda.png")
    plt.savefig(path, bbox_inches="tight", dpi=150, facecolor=BG_DARK)
    plt.close()
    print(f"  OK Chart saved: {path}")
    return path


# ─────────────────────────────────────────────────────────────
# 7. AREA CHART — Penetrasi Internet
# ─────────────────────────────────────────────────────────────
def chart_internet():
    tahun    = [2020, 2021, 2022, 2023, 2024]
    internet = [15, 22, 35, 48, 62]

    fig = plt.figure(figsize=(12, 7), facecolor=BG_DARK)
    _add_header(fig,
                "TREN PENETRASI INTERNET",
                "Desa Sukamaju  |  Persentase Warga Berakses Internet  |  2020-2024")

    ax = fig.add_axes([0.10, 0.10, 0.82, 0.74])
    ax.set_facecolor(BG_CARD)

    ax.fill_between(tahun, internet, alpha=0.20, color=SECONDARY)
    ax.fill_between(tahun, internet, alpha=0.08, color=INFO)
    ax.plot(tahun, internet, "-", color=SECONDARY, linewidth=3, zorder=5)
    ax.plot(tahun, internet, "o", color="white", markersize=10,
            markeredgecolor=SECONDARY, markeredgewidth=2.5, zorder=6)

    for x, y in zip(tahun, internet):
        ax.annotate(f"{y}%", (x, y), xytext=(0, 13),
                    textcoords="offset points", ha="center",
                    fontsize=10, fontweight="bold", color=SECONDARY)

    # Milestone 2022
    ax.annotate("Melewati 30%",
                xy=(2022, 35), xytext=(2021.2, 50),
                fontsize=9, color=WARNING, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=WARNING,
                                connectionstyle="arc3,rad=-0.2", lw=1.5))

    # Milestone 2024
    ax.annotate("62% - Target Tercapai",
                xy=(2024, 62), xytext=(2023.1, 72),
                fontsize=9, color=SUCCESS, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=SUCCESS,
                                connectionstyle="arc3,rad=0.2", lw=1.5))

    # 50% reference line
    ax.axhline(y=50, color=WARNING, linestyle="--", alpha=0.5, linewidth=1.5)
    ax.text(2020.05, 52, "Batas 50%", fontsize=8.5, color=WARNING, alpha=0.8)

    ax.set_xticks(tahun)
    ax.set_xticklabels([str(t) for t in tahun], fontsize=10, color=TEXT_MUTED)
    ax.set_ylabel("Persentase (%)", fontsize=10, color=TEXT_MUTED)
    ax.set_ylim(0, 85)
    ax.grid(axis="y", alpha=0.15, color=BORDER)

    path = os.path.join(CHARTS_DIR, "07_penetrasi_internet.png")
    plt.savefig(path, bbox_inches="tight", dpi=150, facecolor=BG_DARK)
    plt.close()
    print(f"  OK Chart saved: {path}")
    return path


# ─────────────────────────────────────────────────────────────
# 8. GROUPED BAR — Segmentasi Usia
# ─────────────────────────────────────────────────────────────
def chart_segmentasi():
    segmen  = ["Anak\n(0-14)", "Remaja\n(15-24)", "Produktif\n(25-54)",
               "Pra-Lansia\n(55-64)", "Lansia\n(65+)"]
    laki    = [171, 103, 227, 52, 11]
    perempuan=[163,  98, 221, 48, 17]
    totals  = [l + p for l, p in zip(laki, perempuan)]
    grand   = sum(totals)

    fig = plt.figure(figsize=(12, 8), facecolor=BG_DARK)
    _add_header(fig,
                "SEGMENTASI USIA PENDUDUK",
                "Desa Sukamaju  |  Distribusi per Kelompok Usia  |  April 2024")

    ax = fig.add_axes([0.09, 0.12, 0.84, 0.74])
    ax.set_facecolor(BG_CARD)

    x     = np.arange(len(segmen))
    width = 0.35

    bars_l = ax.bar(x - width / 2, laki,     width, color=MALE_CLR,
                    label="Laki-laki",  edgecolor=BG_DARK, linewidth=0.8, alpha=0.9)
    bars_p = ax.bar(x + width / 2, perempuan, width, color=FEMALE_CLR,
                    label="Perempuan",  edgecolor=BG_DARK, linewidth=0.8, alpha=0.9)

    # Value labels on bars
    for bar in bars_l:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2,
                str(int(bar.get_height())), ha="center", va="bottom",
                fontsize=8.5, color=MALE_CLR, fontweight="bold")
    for bar in bars_p:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2,
                str(int(bar.get_height())), ha="center", va="bottom",
                fontsize=8.5, color=FEMALE_CLR, fontweight="bold")

    # Percentage of total above each group
    for i, (tot, seg) in enumerate(zip(totals, segmen)):
        pct = tot / grand * 100
        y_top = max(laki[i], perempuan[i]) + 18
        label = f"{pct:.1f}%"
        color = SUCCESS if "Produktif" in seg else TEXT_MUTED
        ax.text(i, y_top, label, ha="center", va="bottom",
                fontsize=9, fontweight="bold", color=color)

    # Highlight "Produktif" with annotation box
    prod_idx = 2
    prod_tot = totals[prod_idx]
    ax.annotate("Usia Produktif\nTerbesar (54%)",
                xy=(prod_idx, max(laki[prod_idx], perempuan[prod_idx]) + 35),
                xytext=(prod_idx + 1.1, max(laki[prod_idx], perempuan[prod_idx]) + 55),
                fontsize=8.5, color=SUCCESS, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=SUCCESS, lw=1.5),
                bbox=dict(boxstyle="round,pad=0.3", facecolor=BG_CARD2,
                          edgecolor=SUCCESS, linewidth=1.5))

    ax.set_xticks(x)
    ax.set_xticklabels(segmen, fontsize=10, color=TEXT_MUTED)
    ax.set_ylabel("Jumlah Penduduk (jiwa)", fontsize=10, color=TEXT_MUTED)
    ax.set_ylim(0, 310)
    ax.grid(axis="y", alpha=0.15, color=BORDER)
    ax.legend(facecolor=BG_CARD2, edgecolor=BORDER,
              labelcolor=TEXT, fontsize=9, loc="upper right")

    path = os.path.join(CHARTS_DIR, "08_segmentasi_usia.png")
    plt.savefig(path, bbox_inches="tight", dpi=150, facecolor=BG_DARK)
    plt.close()
    print(f"  OK Chart saved: {path}")
    return path


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n  Membuat 8 visualisasi premium dark theme...\n")
    chart_gender()
    chart_umkm_bar()
    chart_piramida()
    chart_tren()
    chart_masalah()
    chart_sda()
    chart_internet()
    chart_segmentasi()
    print("\n  Semua chart selesai dibuat.")
