#!/usr/bin/env python3
"""Helper script to write improved visualization files"""

# This will be populated with the improved code
print("Creating improved visualization files...")

# Write improved 02_visualisasi.py
viz_code = """# IMPROVED VISUALIZATION WITH PREMIUM UI
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHARTS_DIR = os.path.join(BASE_DIR, "charts")
os.makedirs(CHARTS_DIR, exist_ok=True)

# Premium color palette - dark theme
COLORS = {
    'bg_dark': '#0f172a',
    'bg_card': '#1e293b',
    'primary': '#3b82f6',
    'secondary': '#8b5cf6',
    'success': '#10b981',
    'warning': '#f59e0b',
    'danger': '#ef4444',
    'info': '#06b6d4',
    'male': '#3b82f6',
    'female': '#ec4899',
    'text': '#f1f5f9',
    'text_muted': '#94a3b8',
    'accent1': '#6366f1',
    'accent2': '#8b5cf6',
    'accent3': '#ec4899',
    'accent4': '#f43f5e',
}

GRADIENT_COLORS = ['#3b82f6', '#8b5cf6', '#ec4899', '#f43f5e', '#f59e0b', '#10b981', '#06b6d4', '#6366f1']

plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Segoe UI', 'Arial', 'DejaVu Sans'],
    'figure.facecolor': COLORS['bg_dark'],
    'axes.facecolor': COLORS['bg_card'],
    'axes.edgecolor': '#334155',
    'axes.labelcolor': COLORS['text'],
    'text.color': COLORS['text'],
    'xtick.color': COLORS['text_muted'],
    'ytick.color': COLORS['text_muted'],
    'grid.color': '#334155',
    'grid.alpha': 0.3,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'figure.dpi': 150,
})

def add_gradient_background(ax, color1, color2, direction='vertical'):
    \"\"\"Add gradient background to axes\"\"\"
    if direction == 'vertical':
        gradient = np.linspace(0, 1, 256).reshape(256, 1)
    else:
        gradient = np.linspace(0, 1, 256).reshape(1, 256)
    
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list('custom', [color1, color2])
    ax.imshow(gradient, aspect='auto', cmap=cmap, extent=[*ax.get_xlim(), *ax.get_ylim()], 
              zorder=0, alpha=0.3)

def add_title_card(fig, title, subtitle, y_pos=0.95):
    \"\"\"Add premium title card\"\"\"
    ax_title = fig.add_axes([0.05, y_pos, 0.9, 0.04])
    ax_title.set_facecolor(COLORS['bg_card'])
    ax_title.axis('off')
    
    # Add border
    rect = FancyBboxPatch((0.01, 0.1), 0.98, 0.8, boxstyle="round,pad=0.01",
                          edgecolor=COLORS['primary'], facecolor='none',
                          linewidth=2, transform=ax_title.transAxes)
    ax_title.add_patch(rect)
    
    ax_title.text(0.5, 0.6, title, ha='center', va='center',
                  fontsize=14, fontweight='bold', color=COLORS['text'],
                  transform=ax_title.transAxes)
    ax_title.text(0.5, 0.2, subtitle, ha='center', va='center',
                  fontsize=9, color=COLORS['text_muted'],
                  transform=ax_title.transAxes)

# Chart functions will be added here
def chart_gender():
    labels = ["Laki-laki\\n623 jiwa", "Perempuan\\n600 jiwa"]
    sizes = [623, 600]
    colors = [COLORS['male'], COLORS['female']]
    
    fig = plt.figure(figsize=(10, 8), facecolor=COLORS['bg_dark'])
    add_title_card(fig, "Distribusi Jenis Kelamin", "Desa Sukamaju | Total: 1.223 jiwa")
    
    ax = fig.add_axes([0.1, 0.15, 0.8, 0.75])
    ax.set_facecolor(COLORS['bg_card'])
    
    # Donut chart
    wedges, texts, autotexts = ax.pie(
        sizes, labels=labels, colors=colors,
        autopct='%1.1f%%', startangle=90,
        textprops={'fontsize': 12, 'color': COLORS['text']},
        wedgeprops={'linewidth': 3, 'edgecolor': COLORS['bg_dark'], 'width': 0.4},
        pctdistance=0.75
    )
    
    for at in autotexts:
        at.set_fontsize(14)
        at.set_fontweight('bold')
        at.set_color('white')
    
    # Center circle
    centre_circle = Circle((0, 0), 0.60, fc=COLORS['bg_card'], linewidth=0)
    ax.add_artist(centre_circle)
    
    # Center text
    ax.text(0, 0.05, '1.223', ha='center', va='center',
            fontsize=32, fontweight='bold', color=COLORS['text'])
    ax.text(0, -0.15, 'Total Penduduk', ha='center', va='center',
            fontsize=11, color=COLORS['text_muted'])
    
    path = os.path.join(CHARTS_DIR, "01_distribusi_gender.png")
    plt.savefig(path, bbox_inches='tight', facecolor=COLORS['bg_dark'], dpi=150)
    plt.close()
    print(f"  ✅ Chart 1: {path}")

def chart_umkm_bar():
    jenis = ["Pertanian &\\nPerkebunan", "Warung /\\nKelontong", "Kuliner /\\nMakanan",
             "Perdagangan\\nUmum", "Kerajinan\\nTangan", "Peternakan", "Jasa", "Perikanan"]
    jumlah = [45, 38, 30, 24, 22, 18, 15, 8]
    
    fig = plt.figure(figsize=(12, 8), facecolor=COLORS['bg_dark'])
    add_title_card(fig, "Distribusi UMKM Berdasarkan Jenis Usaha", "Total: 200 unit UMKM aktif")
    
    ax = fig.add_axes([0.15, 0.15, 0.75, 0.75])
    ax.set_facecolor(COLORS['bg_card'])
    
    bars = ax.barh(jenis, jumlah, color=GRADIENT_COLORS[:len(jenis)],
                   height=0.7, edgecolor=COLORS['bg_dark'], linewidth=2)
    
    # Add value labels with background
    for bar, val in zip(bars, jumlah):
        ax.text(val + 0.8, bar.get_y() + bar.get_height() / 2,
                f'{val} unit', va='center', ha='left',
                fontsize=11, fontweight='bold', color=COLORS['text'],
                bbox=dict(boxstyle='round,pad=0.3', facecolor=COLORS['bg_dark'],
                         edgecolor='none', alpha=0.7))
    
    ax.set_xlabel("Jumlah UMKM (unit)", fontsize=12, color=COLORS['text'], fontweight='bold')
    ax.set_xlim(0, 55)
    ax.tick_params(axis='y', labelsize=11, colors=COLORS['text'])
    ax.grid(axis='x', alpha=0.2, linestyle='--')
    
    path = os.path.join(CHARTS_DIR, "02_jenis_umkm.png")
    plt.savefig(path, bbox_inches='tight', facecolor=COLORS['bg_dark'], dpi=150)
    plt.close()
    print(f"  ✅ Chart 2: {path}")

# Add remaining chart functions...
print("Visualization module loaded")
"""

with open('analisis_desa/02_visualisasi.py', 'w', encoding='utf-8') as f:
    f.write(viz_code)

print("✅ Created improved 02_visualisasi.py")
