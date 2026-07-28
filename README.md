# Contributor Migration Across Multiple Open-Source Software Ecosystems

Reproducibility package for the ERA APSEC 2026 paper: *Contributor Migration Across Multiple Open-Source Software Ecosystems: Patterns, Rates, and Pathways*.

## Dataset

The dataset is available on Zenodo: [https://doi.org/10.5281/zenodo.20579141](https://doi.org/10.5281/zenodo.20579141)

**Files:**
| File | Description | Size |
|------|-------------|------|
| `contributors_classification.tsv` | Contributor classification per year (specialist/polyglot/inactive) | 196 MB |
| `contributors_ecosystem_arrays.tsv` | Raw commit counts per ecosystem per year | 659 MB |
| `contributors_ecosystem_percentages.tsv` | Percentage vectors per ecosystem per year | 1.1 GB |

## Reproducing Results

### Prerequisites

1. Python 3.8+ with the following packages:
   - `pandas`
   - `numpy`
   - `matplotlib`
   - `seaborn`
   - `scipy`
2. Download the dataset from [Zenodo](https://doi.org/10.5281/zenodo.20579141)
3. Place the CSV/TSV files in the same directory as the scripts

### Steps

#### Step 1: RQ1 - Specialisation, Retention, and Volume Analysis

| Script | Input | Output |
|--------|-------|--------|
| [`rq1_analysis.py`](scripts/rq1_analysis.py) | `contributors_classification.tsv` | `rq1_volume_by_ecosystem_year.csv`, `rq1_retention_by_ecosystem_year.csv` |
| [`rq1_visualizations.py`](scripts/rq1_visualizations.py) | Above CSV files | `fig_rq1_volume_by_ecosystem_over_time.png`, `fig_rq1_retention_by_ecosystem_over_time.png` |

**Key findings:** Specialists retain at ~2x the rate of polyglots; polyglots show higher aggregate volume.

#### Step 2: RQ2 - Migration Transition Matrix

| Script | Input | Output |
|--------|-------|--------|
| [`rq2_migration_analysis.py`](scripts/rq2_migration_analysis.py) | `contributors_classification.tsv` | `rq2_transition_matrix.csv`, `rq2_ecosystem_flow_summary.csv`, `rq2_top_migration_routes.csv` |

**Key findings:** 75,243 total migrations; npm is dominant destination (+2,196 net); Maven is largest exporter (-2,088 net).

#### Step 3: RQ2 - Migration Rates (Population-Normalised)

| Script | Input | Output |
|--------|-------|--------|
| [`rq2_migration_rates.py`](scripts/rq2_migration_rates.py) | `contributors_classification.tsv` | `rq2_outflow_rates_by_year.csv`, `rq2_inflow_rates_by_year.csv`, `rq2_net_rates_by_year.csv` |
| [`rq2_migration_rates_charts.py`](scripts/rq2_migration_rates_charts.py) | Above CSV files | `fig_rq2_net_rates_winners_losers.png`, `fig_rq2_total_migrations_by_year.png` |

**Key findings:** Cargo shows strongest relative growth (+3.45%); RubyGems shows steepest decline (-1.23%).

#### Step 4: RQ2 - Pre-Migration Tenure

| Script | Input | Output |
|--------|-------|--------|
| [`rq2_pre_migration_tenure.py`](scripts/rq2_pre_migration_tenure.py) | `contributors_classification.tsv` | `rq2_migrations_with_tenure.csv`, `rq2_tenure_by_source_ecosystem.csv` |

**Key findings:** 70.4% of migrations occur after just 1 year; median tenure before migrating is 1 year.

#### Step 5: RQ2 - Post-Migration Productivity

| Script | Input | Output |
|--------|-------|--------|
| [`rq2_post_migration_productivity.py`](scripts/rq2_post_migration_productivity.py) | `contributors_classification.tsv`, `contributors_ecosystem_arrays.tsv` | `rq2_migrations_with_productivity.csv`, `rq2_productivity_by_type.csv` |
| [`rq2_productivity_charts.py`](scripts/rq2_productivity_charts.py) | Above CSV files | `fig_rq2_productivity_dual_line.png` |

**Key findings:** Diversifying to polyglot increases volume (+25%); consolidating from polyglot decreases volume (-42%).

#### Step 6: Generate Final Paper Figures

| Script | Input | Output |
|--------|-------|--------|
| [`generate_paper_figures.py`](scripts/generate_paper_figures.py) | All above CSV files | All figures in `figures/` directory |

## Figures

| Figure | File | Description |
|--------|------|-------------|
| Figure 1 | [`fig_rq2_total_migrations_by_year.png`](figures/fig_rq2_total_migrations_by_year.png) | Total ecosystem migrations per year (2015-2025) |
| Figure 2 | [`fig_rq2_net_rates_winners_losers.png`](figures/fig_rq2_net_rates_winners_losers.png) | Net migration rate: winners vs losers |
| Figure 3 | [`fig_rq2_net_flow.png`](figures/fig_rq2_net_flow.png) | Net migration flow by ecosystem (absolute) |
| Figure 4 | [`fig_rq2_transition_matrix.png`](figures/fig_rq2_transition_matrix.png) | Migration transition matrix |
| Figure 5 | [`fig_rq2_productivity_dual_line.png`](figures/fig_rq2_productivity_dual_line.png) | Post-migration productivity by ecosystem |

## Summary Statistics

| Metric | Value |
|--------|-------|
| Total contributors | 1,472,112 |
| SECO-active contributors | 937,480 (63.7%) |
| Contributor-year records | 1,849,332 |
| Specialist contributor-years | 97.6% |
| Polyglot contributor-years | 2.4% |
| Total migrations (2015-2025) | 75,243 |
| Contributors who ever migrated | 6.5% |

## License

This project is licensed under the MIT License.
