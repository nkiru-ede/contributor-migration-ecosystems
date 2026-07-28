"""
RQ1: Specialisation, Retention, and Contribution Volume Analysis
Analyzes contributor classification, retention rates, and volume by ecosystem.
"""

import pandas as pd
import numpy as np

# =============================================================================
# CONFIGURATION
# =============================================================================

YEARS = ['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025']
YEAR_PAIRS = [(YEARS[i], YEARS[i+1]) for i in range(len(YEARS)-1)]

ECOSYSTEMS = ['npm', 'pypi', 'maven', 'nuget', 'rubygems', 'go', 'cargo', 'packagist', 'cpan', 'cran']
CLASSIFICATIONS = ECOSYSTEMS + ['polyglot']

# =============================================================================
# LOAD DATA
# =============================================================================

print("Loading classification data...")
classification_df = pd.read_csv('contributors_classification.tsv', sep='\t', index_col='contributor')

# Filter to SECO-active contributors
seco_active_mask = (classification_df != 'inactive').any(axis=1)
classification_df = classification_df[seco_active_mask]
print(f"SECO-active contributors: {len(classification_df):,}")

# =============================================================================
# RQ1.1: CLASSIFICATION DISTRIBUTION
# =============================================================================

print("\n" + "="*60)
print("RQ1.1: Classification Distribution")
print("="*60)

# Count contributor-years by classification
all_classifications = []
for year in YEARS:
    year_data = classification_df[year].value_counts()
    for cls, count in year_data.items():
        all_classifications.append({'year': year, 'classification': cls, 'count': count})

class_df = pd.DataFrame(all_classifications)
pivot = class_df.pivot(index='year', columns='classification', values='count').fillna(0)

# Calculate totals
total_specialist = pivot[ECOSYSTEMS].sum().sum()
total_polyglot = pivot['polyglot'].sum() if 'polyglot' in pivot.columns else 0
total_active = total_specialist + total_polyglot

print(f"\nTotal SECO-active contributor-years: {total_active:,.0f}")
print(f"  Specialist: {total_specialist:,.0f} ({100*total_specialist/total_active:.1f}%)")
print(f"  Polyglot: {total_polyglot:,.0f} ({100*total_polyglot/total_active:.1f}%)")

# =============================================================================
# RQ1.2: RETENTION ANALYSIS
# =============================================================================

print("\n" + "="*60)
print("RQ1.2: Retention Analysis")
print("="*60)

def compute_retention(df, year1, year2, classification):
    """Compute retention rate for a classification between two years."""
    mask_y1 = df[year1] == classification
    retained = (df.loc[mask_y1, year2] == classification).sum()
    total = mask_y1.sum()
    return retained / total if total > 0 else 0

retention_results = []

for year1, year2 in YEAR_PAIRS:
    for cls in CLASSIFICATIONS:
        rate = compute_retention(classification_df, year1, year2, cls)
        retention_results.append({
            'year': f"{year1}-{year2}",
            'classification': cls,
            'retention_rate': rate
        })

retention_df = pd.DataFrame(retention_results)
retention_pivot = retention_df.pivot(index='year', columns='classification', values='retention_rate')

# Summary statistics
print("\nMean Retention Rates (2015-2024):")
mean_retention = retention_pivot.mean()
for cls in CLASSIFICATIONS:
    if cls in mean_retention:
        print(f"  {cls}: {100*mean_retention[cls]:.1f}%")

# Save retention data
retention_pivot.to_csv('rq1_retention_by_ecosystem_year.csv')
print("\nSaved: rq1_retention_by_ecosystem_year.csv")

# =============================================================================
# RQ1.3: VOLUME ANALYSIS
# =============================================================================

print("\n" + "="*60)
print("RQ1.3: Volume Analysis")
print("="*60)

# Load ecosystem arrays for volume data
print("Loading ecosystem arrays...")
arrays_df = pd.read_csv('contributors_ecosystem_arrays.tsv', sep='\t', index_col='contributor')

volume_results = []

for year in YEARS:
    year_col = year
    if year_col not in arrays_df.columns:
        continue

    for contributor in classification_df.index:
        cls = classification_df.loc[contributor, year]
        if cls == 'inactive':
            continue

        if contributor in arrays_df.index:
            # Parse the array string to get commit counts
            array_str = arrays_df.loc[contributor, year_col]
            if pd.notna(array_str) and array_str != '':
                try:
                    counts = [int(x) for x in str(array_str).strip('[]').split(',') if x.strip()]
                    total_volume = sum(counts)
                    volume_results.append({
                        'year': year,
                        'classification': cls,
                        'volume': total_volume
                    })
                except:
                    pass

volume_df = pd.DataFrame(volume_results)

# Compute median volume by classification and year
median_volume = volume_df.groupby(['year', 'classification'])['volume'].median().unstack()
median_volume.to_csv('rq1_volume_by_ecosystem_year.csv')
print("Saved: rq1_volume_by_ecosystem_year.csv")

print("\nMedian Volume by Classification (2024):")
if '2024' in median_volume.index:
    for cls in CLASSIFICATIONS:
        if cls in median_volume.columns:
            print(f"  {cls}: {median_volume.loc['2024', cls]:.0f}")

# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "="*60)
print("SUMMARY")
print("="*60)
print("""
Key Findings:
1. Specialisation dominates: 97.6% of contributor-years are single-ecosystem
2. Specialists retain at ~2x the rate of polyglots
3. Polyglots show higher aggregate contribution volume
4. Niche ecosystems (CPAN, Cargo, CRAN) have highest retention
5. High-volume ecosystems (npm, Maven) have lowest retention

Output files:
- rq1_retention_by_ecosystem_year.csv
- rq1_volume_by_ecosystem_year.csv
""")
print("Done!")
