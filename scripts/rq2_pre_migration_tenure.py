"""
RQ2: Pre-Migration Tenure Analysis
Analyzes how long contributors stay in an ecosystem before migrating.
"""

import pandas as pd
import numpy as np

# =============================================================================
# CONFIGURATION
# =============================================================================

ECOSYSTEMS = ['npm', 'pypi', 'maven', 'nuget', 'rubygems', 'go', 'cargo', 'packagist', 'cpan', 'cran']
CLASSIFICATIONS = ECOSYSTEMS + ['polyglot']

YEARS = ['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025']

# =============================================================================
# LOAD DATA
# =============================================================================

print("Loading data...")
classification_df = pd.read_csv('contributors_classification.tsv', sep='\t',
                                 index_col='contributor', dtype=str)

seco_active_mask = (classification_df != 'inactive').any(axis=1)
classification_df = classification_df[seco_active_mask]
print(f"Loaded {len(classification_df):,} SECO-active contributors")

# =============================================================================
# IDENTIFY MIGRATIONS WITH TENURE
# =============================================================================

print("\n" + "="*60)
print("Computing Pre-Migration Tenure")
print("="*60)

migrations = []

for contributor in classification_df.index:
    row = classification_df.loc[contributor]

    # Track when contributor entered current ecosystem
    current_eco = None
    entry_year_idx = None

    for i, year in enumerate(YEARS):
        cls = row[year]

        if cls == 'inactive':
            current_eco = None
            entry_year_idx = None
            continue

        if current_eco is None:
            # First active year or re-entry
            current_eco = cls
            entry_year_idx = i
        elif cls != current_eco:
            # Migration detected
            tenure = i - entry_year_idx
            migrations.append({
                'contributor': contributor,
                'source': current_eco,
                'destination': cls,
                'migration_year': year,
                'tenure_years': tenure
            })
            current_eco = cls
            entry_year_idx = i

migrations_df = pd.DataFrame(migrations)
print(f"Total migrations with tenure: {len(migrations_df):,}")

# Save migrations with tenure
migrations_df.to_csv('rq2_migrations_with_tenure.csv', index=False)
print("Saved: rq2_migrations_with_tenure.csv")

# =============================================================================
# TENURE STATISTICS
# =============================================================================

print("\n" + "="*60)
print("Tenure Statistics")
print("="*60)

print(f"\nOverall Statistics:")
print(f"  Mean tenure: {migrations_df['tenure_years'].mean():.2f} years")
print(f"  Median tenure: {migrations_df['tenure_years'].median():.0f} year(s)")
print(f"  Std dev: {migrations_df['tenure_years'].std():.2f} years")

# Tenure distribution
tenure_dist = migrations_df['tenure_years'].value_counts().sort_index()
total = len(migrations_df)
print(f"\nTenure Distribution:")
for tenure, count in tenure_dist.items():
    pct = 100 * count / total
    print(f"  {tenure} year(s): {count:,} ({pct:.1f}%)")

# By source ecosystem
print("\nMean Tenure by Source Ecosystem:")
tenure_by_source = migrations_df.groupby('source')['tenure_years'].agg(['mean', 'median', 'count'])
tenure_by_source = tenure_by_source.sort_values('mean', ascending=False)
print(tenure_by_source.round(2).to_string())

tenure_by_source.to_csv('rq2_tenure_by_source_ecosystem.csv')
print("\nSaved: rq2_tenure_by_source_ecosystem.csv")

# By destination ecosystem
print("\nMean Tenure by Destination Ecosystem:")
tenure_by_dest = migrations_df.groupby('destination')['tenure_years'].agg(['mean', 'median', 'count'])
tenure_by_dest = tenure_by_dest.sort_values('mean', ascending=False)
print(tenure_by_dest.round(2).to_string())

tenure_by_dest.to_csv('rq2_tenure_by_destination.csv')
print("\nSaved: rq2_tenure_by_destination.csv")

print("\nDone!")
