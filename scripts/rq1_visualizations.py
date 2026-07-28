"""
RQ1: Visualizations for Retention and Volume Analysis
Generates line charts showing trends over time by ecosystem.
"""

import pandas as pd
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
    'legend.fontsize': 11,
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
retention_df = pd.read_csv('rq1_retention_by_ecosystem_year.csv', index_col=0)
volume_df = pd.read_csv('rq1_volume_by_ecosystem_year.csv', index_col=0)

# =============================================================================
# CHART 1: Retention Over Time
# =============================================================================

print("Generating retention chart...")

fig, ax = plt.subplots(figsize=(12, 7))

ecosystems = [c for c in retention_df.columns if c in COLORS]
years = retention_df.index.tolist()

for eco in ecosystems:
    values = retention_df[eco].values * 100
    ax.plot(years, values, marker='o', markersize=6, linewidth=2.5,
            color=COLORS[eco], label=eco.upper() if eco != 'polyglot' else 'Polyglot', alpha=0.85)

ax.set_xlabel('Year Transition')
ax.set_ylabel('Retention Rate (%)')
ax.set_title('Year-over-Year Retention Rate by Ecosystem')
ax.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
ax.grid(True, alpha=0.4)

plt.tight_layout()
plt.savefig('fig_rq1_retention_by_ecosystem_over_time.pdf')
plt.savefig('fig_rq1_retention_by_ecosystem_over_time.png', dpi=300)
plt.close()
print("Saved: fig_rq1_retention_by_ecosystem_over_time.pdf/png")

# =============================================================================
# CHART 2: Volume Over Time
# =============================================================================

print("Generating volume chart...")

fig, ax = plt.subplots(figsize=(12, 7))

for eco in ecosystems:
    if eco in volume_df.columns:
        values = volume_df[eco].values
        ax.plot(volume_df.index, values, marker='o', markersize=6, linewidth=2.5,
                color=COLORS[eco], label=eco.upper() if eco != 'polyglot' else 'Polyglot', alpha=0.85)

ax.set_xlabel('Year')
ax.set_ylabel('Median Contribution Volume (commits)')
ax.set_title('Median Contribution Volume by Ecosystem Over Time')
ax.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
ax.grid(True, alpha=0.4)

plt.tight_layout()
plt.savefig('fig_rq1_volume_by_ecosystem_over_time.pdf')
plt.savefig('fig_rq1_volume_by_ecosystem_over_time.png', dpi=300)
plt.close()
print("Saved: fig_rq1_volume_by_ecosystem_over_time.pdf/png")

print("\nDone!")
