#!/usr/bin/env python3
"""
Stress test for SQLite Car Dealership DB.

Creates a larger database (car_dealership_stress.db) with ~100k Inventory rows,
then runs concurrent read and write workloads to measure performance under load.

Usage: python3 stress_test_sqlite.py
"""

import sqlite3
import time
import random
import string
import statistics
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import os

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
DATA_DIR = PROJECT_ROOT / 'data'
OUTPUTS_DIR = PROJECT_ROOT / 'outputs'
STRESS_DB = DATA_DIR / "car_dealership_stress.db"
BASE_DB = DATA_DIR / "car_dealership.db"
OUT_DIR = OUTPUTS_DIR / "benchmarks"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = OUT_DIR / "stress_test_results.txt"

TARGET_ROWS = 100_000
WORKER_THREADS = 8
READ_QUERIES_PER_THREAD = 200
WRITE_QUERIES_PER_THREAD = 50


def create_stress_db(target_rows=TARGET_ROWS):
    # If base DB exists, copy schema and smaller data then bulk-insert to reach target
    if BASE_DB.exists():
        src = BASE_DB
    else:
        print("Base DB not found; creating minimal schema")
        src = None

    if STRESS_DB.exists():
        STRESS_DB.unlink()

    conn = sqlite3.connect(STRESS_DB)
    cur = conn.cursor()

    # Create minimal schema compatible with original script
    cur.executescript(r"""
    PRAGMA journal_mode=WAL;
    CREATE TABLE IF NOT EXISTS Manufacturers (
      manufacturer_id INTEGER PRIMARY KEY,
      manufacturer_name TEXT
    );
    CREATE TABLE IF NOT EXISTS Car_Models (
      model_id INTEGER PRIMARY KEY,
      model_name TEXT,
      manufacturer_id INTEGER,
      horsepower INTEGER
    );
    CREATE TABLE IF NOT EXISTS Inventory (
      inventory_id INTEGER PRIMARY KEY,
      vin TEXT UNIQUE,
      model_id INTEGER,
      acquisition_date TEXT,
      price INTEGER,
      status TEXT
    );
    CREATE INDEX IF NOT EXISTS idx_inventory_price ON Inventory(price);
    CREATE INDEX IF NOT EXISTS idx_inventory_model_status ON Inventory(model_id, status);
    """)

    conn.commit()

    # Populate manufacturers and models
    manufacturers = [(1, 'Acme Motors'), (2, 'Value Autos'), (3, 'Performance Ltd')]
    cur.executemany('INSERT OR IGNORE INTO Manufacturers(manufacturer_id, manufacturer_name) VALUES (?,?)', manufacturers)

    models = [(1, 'Apex'), (2, 'Bolt'), (3, 'Cruiser'), (4, 'Dynamo')]
    cur.executemany('INSERT OR IGNORE INTO Car_Models(model_id, model_name, manufacturer_id, horsepower) VALUES (?,?,?,?)',
                    [(m[0], m[1], (m[0] % 3) + 1, random.randint(90, 500)) for m in models])

    conn.commit()

    # Bulk insert inventory rows
    def gen_vin(n):
        return f"VIN{n:015d}"

    batch = []
    for i in range(1, target_rows + 1):
        vin = gen_vin(i)
        model_id = (i % 4) + 1
        acq = f"2020-01-{(i % 28) + 1:02d}"
        price = random.randint(5000, 200000)
        status = random.choice(['Available', 'Sold', 'Pending'])
        batch.append((vin, model_id, acq, price, status))
        if len(batch) >= 1000:
            cur.executemany('INSERT INTO Inventory(vin, model_id, acquisition_date, price, status) VALUES (?,?,?,?,?)', batch)
            conn.commit()
            batch = []
    if batch:
        cur.executemany('INSERT INTO Inventory(vin, model_id, acquisition_date, price, status) VALUES (?,?,?,?,?)', batch)
        conn.commit()

    conn.close()
    print(f"Created stress DB with ~{target_rows} inventory rows at {STRESS_DB}")


def read_workload(thread_id, queries):
    conn = sqlite3.connect(STRESS_DB)
    cur = conn.cursor()
    times = []
    for q in queries:
        start = time.perf_counter()
        cur.execute(q)
        _ = cur.fetchall()
        times.append(time.perf_counter() - start)
    conn.close()
    return times


def write_workload(thread_id, writes):
    conn = sqlite3.connect(STRESS_DB)
    cur = conn.cursor()
    times = []
    for w in writes:
        start = time.perf_counter()
        # simple update to random rows
        cur.execute('UPDATE Inventory SET price = price + ? WHERE inventory_id = ?', (random.randint(-1000, 1000), random.randint(1, TARGET_ROWS)))
        conn.commit()
        times.append(time.perf_counter() - start)
    conn.close()
    return times


def make_read_queries(n):
    qs = [
        "SELECT COUNT(*) FROM Inventory WHERE price BETWEEN 30000 AND 50000",
        "SELECT * FROM Inventory WHERE vin = 'VIN000000000000001'",
        "SELECT COUNT(*) FROM Inventory WHERE model_id = 1 AND status = 'Available'",
        "SELECT AVG(price) FROM Inventory WHERE model_id = 2",
        "SELECT COUNT(*) FROM Inventory WHERE acquisition_date >= '2020-01-15' AND price > 50000"
    ]
    out = []
    for i in range(n):
        out.append(random.choice(qs))
    return out


def run_stress_test():
    # Cold cache: delete page cache by re-creating DB connection after OS-level caches
    # Note: Dropping OS caches requires root privileges; here we simulate cold/warm by restarting connection and small sleep.
    timestamp = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
    results = [f"Stress test run: {timestamp}", f"Target rows: {TARGET_ROWS}"]

    # Warm-up run (populate any caches)
    conn = sqlite3.connect(STRESS_DB)
    cur = conn.cursor()
    cur.execute('PRAGMA mmap_size')
    cur.fetchall()
    conn.close()

    # Run concurrent read-heavy workload
    read_queries = [make_read_queries(READ_QUERIES_PER_THREAD) for _ in range(WORKER_THREADS)]
    write_batches = [list(range(WRITE_QUERIES_PER_THREAD)) for _ in range(WORKER_THREADS)]

    print('Starting concurrent read workload...')
    with ThreadPoolExecutor(max_workers=WORKER_THREADS) as ex:
        futures = [ex.submit(read_workload, i, read_queries[i]) for i in range(WORKER_THREADS)]
        all_times = []
        for f in futures:
            all_times.extend(f.result())

    results.append('Concurrent read workload completed')
    results.append(f'Reads: total {len(all_times)} samples, mean {statistics.mean(all_times):.6f}s, median {statistics.median(all_times):.6f}s')

    print('Starting concurrent mixed read/write workload...')
    with ThreadPoolExecutor(max_workers=WORKER_THREADS) as ex:
        read_futures = [ex.submit(read_workload, i, make_read_queries(READ_QUERIES_PER_THREAD // 4)) for i in range(WORKER_THREADS)]
        write_futures = [ex.submit(write_workload, i, write_batches[i]) for i in range(WORKER_THREADS)]
        mixed_times = []
        for f in read_futures + write_futures:
            mixed_times.extend(f.result())

    results.append('Concurrent mixed workload completed')
    results.append(f'Mixed ops: total {len(mixed_times)} samples, mean {statistics.mean(mixed_times):.6f}s, median {statistics.median(mixed_times):.6f}s')

    # Cold simulation: close connections and sleep to allow OS caches to settle
    print('Simulating cold cache (sleeping 5s)')
    time.sleep(5)
    # run a single read to measure cold timing
    conn = sqlite3.connect(STRESS_DB)
    cur = conn.cursor()
    start = time.perf_counter()
    cur.execute("SELECT COUNT(*) FROM Inventory WHERE price BETWEEN 30000 AND 50000")
    cur.fetchall()
    cold_time = time.perf_counter() - start
    conn.close()
    results.append(f'Cold read sample: {cold_time:.6f}s')

    # Warm read sample
    conn = sqlite3.connect(STRESS_DB)
    cur = conn.cursor()
    start = time.perf_counter()
    cur.execute("SELECT COUNT(*) FROM Inventory WHERE price BETWEEN 30000 AND 50000")
    cur.fetchall()
    warm_time = time.perf_counter() - start
    conn.close()
    results.append(f'Warm read sample: {warm_time:.6f}s')

    # Append results to OUT_FILE and to stress DB script (not present) as evidence
    with open(OUT_FILE, 'a') as f:
        f.write('\n' + '#' * 80 + '\n')
        for line in results:
            f.write(line + '\n')

    print('\n'.join(results))
    return results


if __name__ == '__main__':
    # Create DB if not exists
    if not STRESS_DB.exists() or STRESS_DB.stat().st_size < 1000:
        create_stress_db()
    run_stress_test()
