"""
RQ2: Migration Rates Visualizations
Generates charts for total migrations and net rates over time.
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

YEARS = [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]
ECOSYSTEMS_NO_POLYGLOT = ['npm', 'pypi', 'maven', 'nuget', 'rubygems', 'go', 'cargo', 'packagist', 'cpan', 'cran']

# =============================================================================
# LOAD DATA
# =============================================================================

print("Loading data...")
net_rates = pd.read_csv('rq2_net_rates_by_year.csv', index_col=0)
net_rates.columns = [int(c) for c in net_rates.columns]

yearly_totals = pd.read_csv('rq2_yearly_migration_totals.csv')

# =============================================================================
# CHART 1: Total Migrations by Year
# =============================================================================

print("Generating total migrations chart...")

fig, ax = plt.subplots(figsize=(11, 7))

years = yearly_totals['year'].tolist()
migrations = yearly_totals['migrations'].tolist()

ax.plot(years, migrations, color='#2471A3', linewidth=3.5, marker='o', markersize=10)

for year, mig in zip(years, migrations):
    ax.annotate(f'{mig:,}',
                xy=(year, mig),
                xytext=(0, 12), textcoords='offset points',
                ha='center', va='bottom', fontsize=12, fontweight='bold')

ax.set_xlabel('Year')
ax.set_ylabel('Number of Migrations')
ax.set_title('Total Ecosystem Migrations per Year')
ax.set_xticks(years)
ax.set_xticklabels(years, fontweight='bold', fontsize=13)
ax.grid(True, alpha=0.4, linewidth=1.2)

plt.tight_layout()
plt.savefig('fig_rq2_total_migrations_by_year.pdf')
plt.savefig('fig_rq2_total_migrations_by_year.png', dpi=300)
plt.close()
print("Saved: fig_rq2_total_migrations_by_year.pdf/png")

# =============================================================================
# CHART 2: Net Rates - Winners vs Losers
# =============================================================================

print("Generating winners vs losers chart...")

fig, ax = plt.subplots(figsize=(13, 7))

highlight_ecos = ['cargo', 'go', 'rubygems', 'maven']
other_ecos = [e for e in ECOSYSTEMS_NO_POLYGLOT if e not in highlight_ecos]

# Plot others in gray
for eco in other_ecos:
    values = net_rates.loc[eco, YEARS].values
    ax.plot(YEARS, values, marker='o', markersize=5, linewidth=1.5,
            color='#BBBBBB', alpha=0.6)

# Plot highlighted ecosystems
for eco in highlight_ecos:
    values = net_rates.loc[eco, YEARS].values
    ax.plot(YEARS, values, marker='o', markersize=9, linewidth=3.5,
            color=COLORS[eco], label=eco.upper(), alpha=0.95)

ax.axhline(y=0, color='red', linestyle='--', linewidth=2, alpha=0.8)
ax.set_xlabel('Year')
ax.set_ylabel('Net Migration Rate (%)')
ax.set_title('Net Migration Rates: Winners (Cargo, Go) vs Losers (RubyGems, Maven)')
ax.set_xticks(YEARS)
ax.set_xticklabels(YEARS, fontweight='bold', fontsize=13)
ax.legend(loc='upper right', framealpha=0.9)
ax.grid(True, alpha=0.4, linewidth=1.2)

plt.tight_layout()
plt.savefig('fig_rq2_net_rates_winners_losers.pdf')
plt.savefig('fig_rq2_net_rates_winners_losers.png', dpi=300)
plt.close()
print("Saved: fig_rq2_net_rates_winners_losers.pdf/png")

print("\nDone!")
