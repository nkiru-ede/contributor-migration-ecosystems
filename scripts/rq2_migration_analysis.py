"""
RQ2: Migration Transition Matrix Analysis
Computes migration counts between ecosystems and generates transition matrix.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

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
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
})

CLASSIFICATIONS = ['npm', 'pypi', 'maven', 'nuget', 'rubygems', 'go', 'cargo', 'packagist', 'cpan', 'cran', 'polyglot']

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

YEARS = ['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025']
YEAR_PAIRS = [(YEARS[i], YEARS[i+1]) for i in range(len(YEARS)-1)]

# =============================================================================
# LOAD DATA
# =============================================================================

print("Loading data...")
classification_df = pd.read_csv('contributors_classification.tsv', sep='\t',
                                 index_col='contributor', dtype=str)

# Filter to SECO-active
seco_active_mask = (classification_df != 'inactive').any(axis=1)
classification_df = classification_df[seco_active_mask]
print(f"Loaded {len(classification_df):,} SECO-active contributors")

# =============================================================================
# COMPUTE TRANSITION MATRIX
# =============================================================================

print("\n" + "="*60)
print("Computing Transition Matrix")
print("="*60)

matrix = pd.DataFrame(0, index=CLASSIFICATIONS, columns=CLASSIFICATIONS)

for year1, year2 in YEAR_PAIRS:
    print(f"  Processing {year1} -> {year2}...")

    for contributor in classification_df.index:
        class1 = classification_df.loc[contributor, year1]
        class2 = classification_df.loc[contributor, year2]

        # Skip if either is inactive
        if class1 == 'inactive' or class2 == 'inactive':
            continue

        # Skip if same classification
        if class1 == class2:
            continue

        # Count the transition
        matrix.loc[class1, class2] += 1

total_migrations = matrix.sum().sum()
print(f"\nTotal migrations: {total_migrations:,}")

# Save transition matrix
matrix.to_csv('rq2_transition_matrix.csv')
print("Saved: rq2_transition_matrix.csv")

# =============================================================================
# COMPUTE FLOW SUMMARY
# =============================================================================

print("\n" + "="*60)
print("Migration Flow Summary")
print("="*60)

outflow = matrix.sum(axis=1)
inflow = matrix.sum(axis=0)
net_flow = inflow - outflow

summary = pd.DataFrame({
    'Outflow': outflow,
    'Inflow': inflow,
    'Net Flow': net_flow
})
summary = summary.sort_values('Net Flow', ascending=False)

print("\nEcosystem Flow Summary:")
print(summary.to_string())

summary.to_csv('rq2_ecosystem_flow_summary.csv')
print("\nSaved: rq2_ecosystem_flow_summary.csv")

# =============================================================================
# TOP MIGRATION ROUTES
# =============================================================================

print("\n" + "="*60)
print("Top Migration Routes")
print("="*60)

routes = []
for from_eco in CLASSIFICATIONS:
    for to_eco in CLASSIFICATIONS:
        if from_eco != to_eco:
            count = matrix.loc[from_eco, to_eco]
            if count > 0:
                routes.append({
                    'From': from_eco,
                    'To': to_eco,
                    'Count': count
                })

routes_df = pd.DataFrame(routes)
routes_df = routes_df.sort_values('Count', ascending=False).head(20)
print(routes_df.to_string(index=False))

routes_df.to_csv('rq2_top_migration_routes.csv', index=False)
print("\nSaved: rq2_top_migration_routes.csv")

# =============================================================================
# VISUALIZATIONS
# =============================================================================

print("\nGenerating visualizations...")

# Transition Matrix Heatmap
fig, ax = plt.subplots(figsize=(13, 11))
labels = [c.upper() if c != 'polyglot' else 'Polyglot' for c in CLASSIFICATIONS]

sns.heatmap(matrix, annot=True, fmt=',d', cmap='YlOrRd',
            xticklabels=labels, yticklabels=labels,
            ax=ax, cbar_kws={'label': 'Number of Migrations'},
            annot_kws={'size': 11, 'weight': 'bold'})

ax.set_xlabel('To (Year Y+1)')
ax.set_ylabel('From (Year Y)')
ax.set_title('Migration Transition Matrix (2015-2025)')
plt.xticks(rotation=45, ha='right', fontsize=12, fontweight='bold')
plt.yticks(rotation=0, fontsize=12, fontweight='bold')

cbar = ax.collections[0].colorbar
cbar.ax.tick_params(labelsize=11)
cbar.set_label('Number of Migrations', fontsize=13, fontweight='bold')

plt.tight_layout()
plt.savefig('fig_rq2_transition_matrix.pdf')
plt.savefig('fig_rq2_transition_matrix.png', dpi=300)
plt.close()
print("Saved: fig_rq2_transition_matrix.pdf/png")

# Net Flow Bar Chart
fig, ax = plt.subplots(figsize=(11, 7))
summary_sorted = summary.sort_values('Net Flow')
colors = [COLORS.get(eco, '#666666') for eco in summary_sorted.index]

ax.barh(range(len(summary_sorted)), summary_sorted['Net Flow'],
        color=colors, alpha=0.85, edgecolor='black', linewidth=0.8)

ax.set_yticks(range(len(summary_sorted)))
ax.set_yticklabels([e.upper() if e != 'polyglot' else 'Polyglot' for e in summary_sorted.index],
                   fontweight='bold')
ax.set_xlabel('Net Migration Flow (Inflow - Outflow)')
ax.set_title('Net Migration Flow by Ecosystem (2015-2025)')
ax.axvline(x=0, color='black', linewidth=1.5)

for i, (idx, row) in enumerate(summary_sorted.iterrows()):
    val = row['Net Flow']
    ax.annotate(f'{val:+,.0f}', xy=(val, i),
                xytext=(6 if val >= 0 else -6, 0),
                textcoords='offset points',
                ha='left' if val >= 0 else 'right',
                va='center', fontsize=12, fontweight='bold')

ax.grid(True, alpha=0.4, axis='x', linewidth=1.2)

plt.tight_layout()
plt.savefig('fig_rq2_net_flow.pdf')
plt.savefig('fig_rq2_net_flow.png', dpi=300)
plt.close()
print("Saved: fig_rq2_net_flow.pdf/png")

print("\nDone!")
