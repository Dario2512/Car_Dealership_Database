# ONE-PAGE SUMMARY — Car Dealership DB (Performance & Indexing)

Objective
- Show indexing and performance improvements on a realistic car-inventory schema and provide reproducible benchmarks and evidence for grading.

What to present (2–3 minutes each)
-- Architecture & data sources: `../sql/CarDealership_Database.sql` (MySQL) and `../sql/CarDealership_Database.sql.sqlite` (SQLite). Visual: `../outputs/visualizations/01_schema_diagram.png`.
- Index strategy: five indexes (price, vin, model+status, model+price, acquisition_date) and rationale.
-- Benchmarks: representative query EXPLAINs + timings (`../outputs/benchmarks/sqlite_benchmark_results.txt`) and stress test (`../outputs/benchmarks/stress_test_results.txt`).
- Execution-plan comparisons: Query A/B (equivalent) and Query C/D (index usage vs function-wrapped) — appended into `sql/CarDealership_Database.sql.sqlite`.
- Concurrency: documented `SELECT ... FOR UPDATE` examples in `CarDealership_Database.sql`. Note: full `FOR UPDATE` live demo requires MySQL/Postgres server.

Key results (relevant numbers)
-- Benchmark (5k DB): price-range mean ~0.00010s; VIN lookup mean ~0.00013s; join mean ~0.00133s. See `../outputs/benchmarks/sqlite_benchmark_results.txt`.
-- Stress (100k DB): reads mean 0.011424s (1600 samples); mixed ops mean 0.004963s (800 samples); cold vs warm: 0.002484s vs 0.001222s. See `../outputs/benchmarks/stress_test_results.txt`.

Evidence & reproducibility
-- All evidence files are in `../outputs/benchmarks/` and appended to `../sql/CarDealership_Database.sql.sqlite` for submission. Reproduction steps: see `../reports/BENCHMARK_README.md`.

Suggested demo order (5–10 min)
1. Open `PROJECT_STATUS_REPORT.html` and show visuals.
2. Show index definitions in SQL file and explain rationale.
3. Run `python3 ../scripts/benchmark_sqlite.py` (fast) and tail the results file.
4. Show execution-plan blocks in `CarDealership_Database.sql.sqlite`.
5. (Optional) Run `python3 ../scripts/stress_test_sqlite.py` or show pre-run stress output.

Notes for professor
- I can provide a MySQL-compatible harness and a `FOR UPDATE` concurrency demo to be run on a server if required.

Files to attach when submitting
- `../sql/CarDealership_Database.sql` (MySQL script)
- `../sql/CarDealership_Database.sql.sqlite` (SQLite script with appended evidence)
- `../outputs/benchmarks/*.txt` and `../outputs/visualizations/*.png`
- `../reports/BENCHMARK_README.md` (repro steps)
