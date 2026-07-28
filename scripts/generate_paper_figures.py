"""
Generate All Paper Figures
Master script to regenerate all figures used in the paper.
Run this after running the analysis scripts to generate publication-ready figures.
"""

import subprocess
import sys

print("="*60)
print("Generating All Paper Figures")
print("="*60)

scripts = [
    ('rq1_visualizations.py', 'RQ1 Visualizations'),
    ('rq2_migration_analysis.py', 'RQ2 Transition Matrix & Net Flow'),
    ('rq2_migration_rates_charts.py', 'RQ2 Migration Rates Charts'),
    ('rq2_productivity_charts.py', 'RQ2 Productivity Charts'),
]

for script, description in scripts:
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Script: {script}")
    print("="*60)

    try:
        result = subprocess.run([sys.executable, script], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"SUCCESS: {script}")
        else:
            print(f"ERROR in {script}:")
            print(result.stderr)
    except Exception as e:
        print(f"FAILED to run {script}: {e}")

print("\n" + "="*60)
print("COMPLETE")
print("="*60)
print("""
Generated figures:

RQ1:
- fig_rq1_retention_by_ecosystem_over_time.png/pdf
- fig_rq1_volume_by_ecosystem_over_time.png/pdf

RQ2:
- fig_rq2_transition_matrix.png/pdf (Figure 4 in paper)
- fig_rq2_net_flow.png/pdf (Figure 3 in paper)
- fig_rq2_total_migrations_by_year.png/pdf (Figure 1 in paper)
- fig_rq2_net_rates_winners_losers.png/pdf (Figure 2 in paper)
- fig_rq2_productivity_dual_line.png/pdf (Figure 5 in paper)
""")
