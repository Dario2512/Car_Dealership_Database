#!/usr/bin/env python3
"""
Lightweight SQLite benchmark and EXPLAIN capture for Car Dealership DB.
Generates timings and EXPLAIN QUERY PLAN output for representative queries,
writes results to `outputs/benchmarks/sqlite_benchmark_results.txt` and appends a
commented block into `sql/CarDealership_Database.sql.sqlite` for submission evidence.

Run: python3 scripts/benchmark_sqlite.py
"""

import sqlite3
import time
import statistics
from pathlib import Path
import os
from datetime import datetime

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
DATA_DIR = PROJECT_ROOT / 'data'
SQL_DIR = PROJECT_ROOT / 'sql'
OUTPUTS_DIR = PROJECT_ROOT / 'outputs'
DB_PATH = DATA_DIR / "car_dealership.db"
SQLITE_SCRIPT = SQL_DIR / "CarDealership_Database.sql.sqlite"
OUT_DIR = OUTPUTS_DIR / "benchmarks"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = OUT_DIR / "sqlite_benchmark_results.txt"

QUERIES = {
    'price_range': (
        "Price range 30k-50k",
        "SELECT COUNT(*) FROM Inventory WHERE price BETWEEN 30000 AND 50000"
    ),
    'vin_lookup': (
        "VIN exact lookup",
        "SELECT * FROM Inventory WHERE vin = 'VIN000000000000001'"
    ),
    'join_query': (
        "Join inventory/models/manufacturers (price>50k & hp>300)",
        "SELECT COUNT(*) FROM Inventory i JOIN Car_Models cm ON i.model_id = cm.model_id JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id WHERE i.price > 50000 AND cm.horsepower > 300"
    ),
    'model_status': (
        "Model+Status filter (model_id=1, Available)",
        "SELECT COUNT(*) FROM Inventory WHERE model_id = 1 AND status = 'Available'"
    ),
}

ITERATIONS = 5


def run_explain(conn, sql):
    cur = conn.cursor()
    cur.execute("EXPLAIN QUERY PLAN " + sql)
    rows = cur.fetchall()
    # Each row in SQLite's EXPLAIN QUERY PLAN is a tuple; the detail is typically at index 3
    lines = []
    for r in rows:
        # stringify full row for robustness
        lines.append(" | ".join(str(x) for x in r))
    return lines


def time_query(db_path, sql, iterations=5):
    times = []
    for i in range(iterations):
        # Re-open connection to reduce in-process caching effects
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        start = time.perf_counter()
        cur.execute(sql)
        _ = cur.fetchall()
        elapsed = time.perf_counter() - start
        times.append(elapsed)
        conn.close()
    return times


def main():
    if not DB_PATH.exists():
        print(f"Database not found at {DB_PATH}. Run setup_database.py first.")
        return 1

    timestamp = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
    summary_lines = [f"SQLite Benchmark Results - {timestamp}", ""]

    for key, (label, sql) in QUERIES.items():
        print(f"Running: {label}")
        conn = sqlite3.connect(DB_PATH)
        explain = run_explain(conn, sql)
        conn.close()

        times = time_query(DB_PATH, sql, iterations=ITERATIONS)
        mean = statistics.mean(times)
        median = statistics.median(times)
        minimum = min(times)
        maximum = max(times)

        summary_lines.append(f"-- QUERY: {label}")
        summary_lines.append(f"-- SQL: {sql}")
        summary_lines.append("-- EXPLAIN QUERY PLAN:")
        for line in explain:
            summary_lines.append(f"--   {line}")
        summary_lines.append("-- TIMINGS (seconds):")
        summary_lines.append(f"--   runs: {['{:.6f}'.format(t) for t in times]}")
        summary_lines.append(f"--   mean: {mean:.6f}, median: {median:.6f}, min: {minimum:.6f}, max: {maximum:.6f}")
        summary_lines.append("")

        # also print to stdout
        print("  EXPLAIN:")
        for line in explain:
            print("   ", line)
        print(f"  Times: {['{:.6f}'.format(t) for t in times]} (mean {mean:.6f}s)")
        print("")

    # Write textual results to OUT_FILE
    with open(OUT_FILE, 'a') as f:
        f.write("\n" + "#" * 80 + "\n")
        f.write("# " + "SQLite Benchmark Results" + "\n")
        f.write("# Generated: " + timestamp + "\n\n")
        for line in summary_lines:
            f.write(line + "\n")

    # Append commented block into the sqlite SQL script for submission evidence
    if SQLITE_SCRIPT.exists():
        with open(SQLITE_SCRIPT, 'a') as sf:
            sf.write('\n-- =========================================================================')
            sf.write('\n-- BENCHMARK RESULTS (sqlite, automated run)')
            sf.write('\n-- Generated: ' + timestamp + '\n')
            for line in summary_lines:
                sf.write('-- ' + line + '\n')
            sf.write('-- =========================================================================\n')
        print(f"Appended benchmark results to {SQLITE_SCRIPT}")
    else:
        print(f"Warning: {SQLITE_SCRIPT} not found; results saved only to {OUT_FILE}")

    print(f"Results written to {OUT_FILE}")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
