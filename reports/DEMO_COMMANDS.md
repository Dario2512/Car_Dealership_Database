# DEMO COMMANDS & RUNBOOK

Quick environment: macOS terminal. Use the `scripts/` folder for runnable scripts: `scripts/setup_database.py`, `scripts/benchmark_sqlite.py`, `scripts/stress_test_sqlite.py`, `scripts/create_visualizations.py`.

Open the report (recommended first):
```bash
open reports/PROJECT_STATUS_REPORT.html
```

Recreate the baseline SQLite DB (5k rows):
```bash
python3 scripts/setup_database.py
```

Run the lightweight benchmark (EXPLAIN + timings):
```bash
python3 scripts/benchmark_sqlite.py
# then view results
less ../outputs/benchmarks/sqlite_benchmark_results.txt
```

Run stress test (creates ~100k DB; longer):
```bash
python3 scripts/stress_test_sqlite.py
less ../outputs/benchmarks/stress_test_results.txt
```

Generate visualizations (if matplotlib available; use conda if not):
```bash
# system python
python3 scripts/create_visualizations.py
# or with Anaconda
/opt/anaconda3/bin/python scripts/create_visualizations.py
```

Show appended execution-plan evidence in the SQLite script:
```bash
sed -n '1,200p' sql/CarDealership_Database.sql.sqlite   # schema
sed -n '/EXECUTION PLAN COMPARISONS/,$p' sql/CarDealership_Database.sql.sqlite
```

If short on time: show pre-recorded results/files instead of running long commands.

Optional MySQL reproduction (on a server):
1. Load schema and stored-proc: `mysql -u user -p < CarDealership_Database.sql`
2. Call stored-proc to generate large dataset: `CALL Generate_Inventory_Data();`
3. Run an equivalent timing harness (use Python `time.perf_counter()` and `EXPLAIN`) and compare.

Submission packaging (zip):
```bash
git status --porcelain
git add -A
git commit -m "Prepare submission: add benchmarks and report"
git archive -o car_dealership_submission.zip HEAD
```
