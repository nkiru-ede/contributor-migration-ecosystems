"""
RQ2: Post-Migration Productivity Analysis
Analyzes contribution volume changes after migration.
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

arrays_df = pd.read_csv('contributors_ecosystem_arrays.tsv', sep='\t',
                         index_col='contributor', dtype=str)

seco_active_mask = (classification_df != 'inactive').any(axis=1)
classification_df = classification_df[seco_active_mask]
print(f"Loaded {len(classification_df):,} SECO-active contributors")

# =============================================================================
# HELPER FUNCTION
# =============================================================================

def get_total_volume(arrays_df, contributor, year):
    """Get total commit volume for a contributor in a year."""
    if contributor not in arrays_df.index:
        return 0
    if year not in arrays_df.columns:
        return 0

    array_str = arrays_df.loc[contributor, year]
    if pd.isna(array_str) or array_str == '':
        return 0

    try:
        counts = [int(x) for x in str(array_str).strip('[]').split(',') if x.strip()]
        return sum(counts)
    except:
        return 0

# =============================================================================
# COMPUTE PRODUCTIVITY CHANGES
# =============================================================================

print("\n" + "="*60)
print("Computing Post-Migration Productivity")
print("="*60)

productivity_data = []

for contributor in classification_df.index:
    row = classification_df.loc[contributor]

    for i in range(len(YEARS) - 1):
        year1, year2 = YEARS[i], YEARS[i+1]
        cls1, cls2 = row[year1], row[year2]

        # Skip if not a migration
        if cls1 == 'inactive' or cls2 == 'inactive' or cls1 == cls2:
            continue

        # Get volumes
        vol_pre = get_total_volume(arrays_df, contributor, year1)
        vol_post = get_total_volume(arrays_df, contributor, year2)

        if vol_pre > 0:
            ratio = vol_post / vol_pre
        else:
            ratio = None

        # Determine migration type
        if cls1 == 'polyglot' and cls2 != 'polyglot':
            migration_type = 'polyglot_to_specialist'
        elif cls1 != 'polyglot' and cls2 == 'polyglot':
            migration_type = 'specialist_to_polyglot'
        else:
            migration_type = 'specialist_to_specialist'

        productivity_data.append({
            'contributor': contributor,
            'year': f"{year1}->{year2}",
            'source': cls1,
            'destination': cls2,
            'migration_type': migration_type,
            'volume_pre': vol_pre,
            'volume_post': vol_post,
            'ratio': ratio
        })

productivity_df = pd.DataFrame(productivity_data)
print(f"Total migrations with productivity data: {len(productivity_df):,}")

# Filter to those with valid ratios
valid_df = productivity_df[productivity_df['ratio'].notna()]
print(f"Migrations with valid ratios: {len(valid_df):,}")

# Save data
productivity_df.to_csv('rq2_migrations_with_productivity.csv', index=False)
print("Saved: rq2_migrations_with_productivity.csv")

# =============================================================================
# PRODUCTIVITY BY MIGRATION TYPE
# =============================================================================

print("\n" + "="*60)
print("Productivity by Migration Type")
print("="*60)

type_stats = valid_df.groupby('migration_type')['ratio'].agg(['median', 'mean', 'count'])
type_stats = type_stats.sort_values('median', ascending=False)
print(type_stats.round(2).to_string())

type_stats.to_csv('rq2_productivity_by_type.csv')
print("\nSaved: rq2_productivity_by_type.csv")

# =============================================================================
# PRODUCTIVITY BY DESTINATION
# =============================================================================

print("\n" + "="*60)
print("Productivity by Destination Ecosystem")
print("="*60)

dest_stats = valid_df.groupby('destination')['ratio'].agg(['median', 'mean', 'count'])
dest_stats = dest_stats.sort_values('median', ascending=False)
print(dest_stats.round(2).to_string())

dest_stats.to_csv('rq2_productivity_by_destination.csv')
print("\nSaved: rq2_productivity_by_destination.csv")

# =============================================================================
# PRODUCTIVITY BY SOURCE
# =============================================================================

print("\n" + "="*60)
print("Productivity by Source Ecosystem")
print("="*60)

source_stats = valid_df.groupby('source')['ratio'].agg(['median', 'mean', 'count'])
source_stats = source_stats.sort_values('median', ascending=False)
print(source_stats.round(2).to_string())

source_stats.to_csv('rq2_productivity_by_source.csv')
print("\nSaved: rq2_productivity_by_source.csv")

print("\nDone!")
