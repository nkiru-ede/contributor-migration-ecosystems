"""
RQ2: Productivity Visualizations
Generates dual line chart showing productivity by destination and source.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# CONFIGURATION
# =============================================================================

plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'DejaVu Serif'],
    'font.size': 14,
    'axes.labelsize': 16,
    'axes.titlesize': 18,
    'axes.titleweight': 'bold',
    'axes.labelweight': 'bold',
    'xtick.labelsize': 13,
    'ytick.labelsize': 13,
    'legend.fontsize': 12,
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
})

COLORS = {
    'npm': '#C0392B',
    'pypi': '#2471A3',
    'maven': '#E67E22',
    'nuget': '#8E44AD',
    'packagist': '#D4AC0D',
    'rubygems': '#CB4387',
    'go': '#17BECF',
    'cargo': '#8B4513',
    'cran': '#7CB342',
    'cpan': '#006666',
    'polyglot': '#566573',
}

# =============================================================================
# LOAD DATA
# =============================================================================

print("Loading data...")
dest_df = pd.read_csv('rq2_productivity_by_destination.csv', index_col=0)
source_df = pd.read_csv('rq2_productivity_by_source.csv', index_col=0)

# =============================================================================
# PREPARE DATA
# =============================================================================

# Get ecosystem order (sorted by destination median)
eco_order = dest_df.sort_values('median', ascending=False).index.tolist()

destination_data = {eco: dest_df.loc[eco, 'median'] for eco in eco_order if eco in dest_df.index}
source_data = {eco: source_df.loc[eco, 'median'] for eco in eco_order if eco in source_df.index}

# =============================================================================
# DUAL LINE CHART
# =============================================================================

print("Generating productivity dual line chart...")

fig, ax = plt.subplots(figsize=(13, 7))

x = np.arange(len(eco_order))

dest_values = [destination_data.get(eco, np.nan) for eco in eco_order]
source_values = [source_data.get(eco, np.nan) for eco in eco_order]

# Plot lines
ax.plot(x, dest_values, marker='o', markersize=10, linewidth=3.5,
        color='#2471A3', label='Migrating TO (Destination)', zorder=2)
ax.plot(x, source_values, marker='s', markersize=10, linewidth=3.5,
        color='#E67E22', label='Migrating FROM (Source)', zorder=2)

# Horizontal reference line
ax.axhline(y=1.0, color='red', linestyle='--', linewidth=2.5, label='Neutral (1.0)', alpha=0.8)

# Fill areas
ax.fill_between(x, dest_values, 1.0, where=[v > 1 if not np.isnan(v) else False for v in dest_values],
                alpha=0.2, color='#2471A3', interpolate=True)
ax.fill_between(x, dest_values, 1.0, where=[v < 1 if not np.isnan(v) else False for v in dest_values],
                alpha=0.2, color='#2471A3', interpolate=True)

ax.set_xticks(x)
ax.set_xticklabels([e.upper() if e != 'polyglot' else 'Polyglot' for e in eco_order],
                   rotation=45, ha='right', fontweight='bold')
ax.set_ylabel('Median Productivity Ratio (Post / Pre)')
ax.set_xlabel('Ecosystem')
ax.set_title('Post-Migration Productivity: Destination vs Source Perspective')
ax.legend(loc='upper right', framealpha=0.9)
ax.grid(True, alpha=0.4, linewidth=1.2)
ax.set_ylim(0.5, 1.35)

plt.tight_layout()
plt.savefig('fig_rq2_productivity_dual_line.pdf')
plt.savefig('fig_rq2_productivity_dual_line.png', dpi=300)
plt.close()
print("Saved: fig_rq2_productivity_dual_line.pdf/png")

print("\nDone!")
