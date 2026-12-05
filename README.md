# Car Dealership Database — Performance & Indexing

Advanced Databases (Master) project. It models a car dealership inventory and shows how an indexing strategy affects query performance, with reproducible benchmarks, stress tests and execution-plan comparisons.

## Overview

- **Relational schema** with 4 tables: `Manufacturers`, `Car_Models`, `Inventory`, `Sales`
- **Two SQL dialects:** a MySQL/MariaDB script (with a stored procedure that generates up to ~500k inventory rows) and an SQLite version for running locally
- **5 targeted indexes** on the `Inventory` table, with the reasoning for each
- **Benchmarks** with `EXPLAIN QUERY PLAN` output and timings on a 5k-row database
- **Stress tests** with concurrent read and mixed read/write workloads on a 100k-row database
- **Visualizations**, a status report and presentation slides

## Schema

![Schema diagram](outputs/visualizations/01_schema_diagram.png)

| Table | Purpose | Key columns |
|-------|---------|-------------|
| `Manufacturers` | Car brands | `manufacturer_id`, `manufacturer_name` (unique), `country` |
| `Car_Models` | Model specs | `model_id`, `manufacturer_id` (FK), `horsepower`, `engine_type`, `base_price` |
| `Inventory` | Individual cars in stock (main performance table) | `inventory_id`, `model_id` (FK), `vin` (unique), `price`, `status`, `acquisition_date` |
| `Sales` | Sales transactions | `sale_id`, `inventory_id` (FK, unique), `sale_price`, `sale_date` |

## Indexes

| Index | Columns | Supports |
|-------|---------|----------|
| `idx_inventory_price` | `price` | Price range searches (covering index for counts) |
| `idx_inventory_vin` | `vin` | Exact VIN lookups |
| `idx_inventory_model_status` | `model_id, status` | "Available cars of model X" filters |
| `idx_inventory_model_price` | `model_id, price` | Price filtering/sorting within a model |
| `idx_inventory_acquisition_date` | `acquisition_date` | Date-range and aging reports |

## Results

**Benchmark (5k rows, SQLite):**

| Query | Plan | Mean time |
|-------|------|-----------|
| Price range 30k–50k | Covering index `idx_inventory_price` | ~0.10 ms |
| VIN exact lookup | Unique index on `vin` | ~0.13 ms |
| 3-table join (price > 50k, hp > 300) | Index on price + PK lookups | ~1.3–2.6 ms |
| Model + status filter | Covering index `idx_inventory_model_status` | ~0.3 ms |

**Stress test (100k rows, concurrent):**

| Workload | Samples | Mean | Median |
|----------|---------|------|--------|
| Concurrent reads | 1600 | ~11.3 ms | ~0.3 ms |
| Mixed reads/writes | 800 | ~5.0 ms | ~0.03 ms |
| Cold vs warm read | — | ~2.5 ms vs ~1.2 ms | — |

Full output: [`outputs/benchmarks/`](outputs/benchmarks/)

![Performance improvement](outputs/visualizations/02_performance_improvement.png)

## Project structure

```
├── sql/
│   ├── CarDealership_Database.sql          # MySQL/MariaDB schema, data generator, indexes, queries
│   └── CarDealership_Database.sql.sqlite   # SQLite version + appended benchmark evidence
├── scripts/
│   ├── setup_database.py / .sh             # Build data/car_dealership.db
│   ├── test_database.py                    # Sanity checks and sample queries
│   ├── benchmark_sqlite.py                 # EXPLAIN + timing benchmarks
│   ├── stress_test_sqlite.py               # 100k-row concurrent stress test
│   └── create_visualizations.py            # Generate charts (matplotlib)
├── outputs/
│   ├── benchmarks/                         # Recorded benchmark and stress results
│   └── visualizations/                     # PNG charts
├── reports/                                # Proposal, milestone report, status report, guides
├── slides/slides.html                      # Presentation
└── data/                                   # Generated SQLite databases (git-ignored)
```

## Getting started

Requirements: Python 3 (standard library `sqlite3`); `matplotlib` only for charts.

```bash
# 1. Build the database
python3 scripts/setup_database.py

# 2. Run sanity tests
python3 scripts/test_database.py

# 3. Run benchmarks (results appended to outputs/benchmarks/)
python3 scripts/benchmark_sqlite.py

# 4. Optional: 100k-row stress test
python3 scripts/stress_test_sqlite.py

# 5. Optional: regenerate charts
python3 scripts/create_visualizations.py

# Explore interactively
sqlite3 data/car_dealership.db
```

### MySQL / MariaDB

```bash
mysql -u <user> -p < sql/CarDealership_Database.sql
```

The MySQL script includes the `Generate_Inventory_Data()` stored procedure for large datasets, plus `SELECT ... FOR UPDATE` examples for concurrency (these need a running server).

## Documentation

- [Benchmark reproduction guide](reports/BENCHMARK_README.md)
- [Demo commands](reports/DEMO_COMMANDS.md)
- [One-page summary](reports/ONE_PAGE_SUMMARY.md)
- [Quick start guide](reports/QUICK_START_GUIDE.md)
- [Project status report](reports/PROJECT_STATUS_REPORT.md)
- Proposal and milestone report: `reports/*.pdf`

## Author

Dario Friskan — Advanced Databases, 2026
