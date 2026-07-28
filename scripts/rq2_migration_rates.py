"""
RQ2: Migration Rates Analysis
Computes population-normalised inflow, outflow, and net migration rates.
"""

import pandas as pd
import numpy as np

# =============================================================================
# CONFIGURATION
# =============================================================================

ECOSYSTEMS = ['npm', 'pypi', 'maven', 'nuget', 'rubygems', 'go', 'cargo', 'packagist', 'cpan', 'cran']
CLASSIFICATIONS = ECOSYSTEMS + ['polyglot']

YEARS = ['2015', '2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025']
YEAR_PAIRS = [(YEARS[i], YEARS[i+1]) for i in range(len(YEARS)-1)]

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
# COMPUTE RATES BY YEAR
# =============================================================================

print("\n" + "="*60)
print("Computing Migration Rates by Year")
print("="*60)

outflow_rates = pd.DataFrame(index=CLASSIFICATIONS, columns=[int(y) for y in YEARS[1:]])
inflow_rates = pd.DataFrame(index=CLASSIFICATIONS, columns=[int(y) for y in YEARS[1:]])
net_rates = pd.DataFrame(index=CLASSIFICATIONS, columns=[int(y) for y in YEARS[1:]])

for year1, year2 in YEAR_PAIRS:
    year_label = int(year2)
    print(f"  Processing {year1} -> {year2}...")

    for eco in CLASSIFICATIONS:
        # Active population in year1 for this ecosystem
        if eco == 'polyglot':
            active = (classification_df[year1] == eco).sum()
        else:
            active = (classification_df[year1] == eco).sum()

        if active == 0:
            outflow_rates.loc[eco, year_label] = 0
            inflow_rates.loc[eco, year_label] = 0
            net_rates.loc[eco, year_label] = 0
            continue

        # Outflow: left this ecosystem
        out_mask = (classification_df[year1] == eco) & (classification_df[year2] != eco) & (classification_df[year2] != 'inactive')
        outflow = out_mask.sum()

        # Inflow: arrived to this ecosystem
        in_mask = (classification_df[year1] != eco) & (classification_df[year1] != 'inactive') & (classification_df[year2] == eco)
        inflow = in_mask.sum()

        outflow_rate = (outflow / active) * 100
        inflow_rate = (inflow / active) * 100
        net_rate = inflow_rate - outflow_rate

        outflow_rates.loc[eco, year_label] = outflow_rate
        inflow_rates.loc[eco, year_label] = inflow_rate
        net_rates.loc[eco, year_label] = net_rate

# Save results
outflow_rates.to_csv('rq2_outflow_rates_by_year.csv')
inflow_rates.to_csv('rq2_inflow_rates_by_year.csv')
net_rates.to_csv('rq2_net_rates_by_year.csv')

print("\nSaved: rq2_outflow_rates_by_year.csv")
print("Saved: rq2_inflow_rates_by_year.csv")
print("Saved: rq2_net_rates_by_year.csv")

# =============================================================================
# AGGREGATE RATES
# =============================================================================

print("\n" + "="*60)
print("Aggregate Migration Rates (2016-2025)")
print("="*60)

aggregate = pd.DataFrame(index=CLASSIFICATIONS)
aggregate['outflow_rate_pct'] = outflow_rates.mean(axis=1)
aggregate['inflow_rate_pct'] = inflow_rates.mean(axis=1)
aggregate['net_rate_pct'] = net_rates.mean(axis=1)
aggregate = aggregate.sort_values('net_rate_pct', ascending=False)

print(aggregate.round(2).to_string())

aggregate.to_csv('rq2_migration_rates_aggregate.csv')
print("\nSaved: rq2_migration_rates_aggregate.csv")

# =============================================================================
# YEARLY MIGRATION TOTALS
# =============================================================================

print("\n" + "="*60)
print("Yearly Migration Totals")
print("="*60)

yearly_totals = []
for year1, year2 in YEAR_PAIRS:
    migrations = ((classification_df[year1] != 'inactive') &
                  (classification_df[year2] != 'inactive') &
                  (classification_df[year1] != classification_df[year2])).sum()
    yearly_totals.append({'year': int(year2), 'migrations': migrations})

yearly_df = pd.DataFrame(yearly_totals)
print(yearly_df.to_string(index=False))

yearly_df.to_csv('rq2_yearly_migration_totals.csv', index=False)
print("\nSaved: rq2_yearly_migration_totals.csv")

print("\nDone!")
