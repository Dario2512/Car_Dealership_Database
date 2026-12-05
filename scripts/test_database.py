#!/usr/bin/env python3
"""
Interactive testing script for Car Dealership Database
"""

import sqlite3
import os
from pathlib import Path

def run_tests():
    # Resolve project-relative path (script will be moved to `scripts/`)
    SCRIPT_DIR = Path(__file__).resolve().parent
    PROJECT_ROOT = SCRIPT_DIR.parent
    DATA_DIR = PROJECT_ROOT / 'data'

    db_path = DATA_DIR / 'car_dealership.db'

    if not db_path.exists():
        print(f"❌ Database not found at {db_path}!")
        return

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    print("\n" + "=" * 80)
    print("CAR DEALERSHIP DATABASE - COMPREHENSIVE TEST SUITE")
    print("=" * 80 + "\n")
    
    # Test 1
    print("TEST 1: Top 10 Most Expensive Cars")
    print("-" * 80)
    cursor.execute("""
        SELECT i.vin, i.price, i.color, cm.model_name, m.manufacturer_name
        FROM Inventory i
        JOIN Car_Models cm ON i.model_id = cm.model_id
        JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
        ORDER BY i.price DESC
        LIMIT 10
    """)
    print(f"{'VIN':<18} {'Price':<15} {'Color':<10} {'Model':<15} {'Manufacturer':<15}")
    print("-" * 80)
    for row in cursor.fetchall():
        print(f"{row['vin']:<18} ${row['price']:<14,.0f} {row['color']:<10} {row['model_name']:<15} {row['manufacturer_name']:<15}")
    
    # Test 2
    print("\n\nTEST 2: Price Range Distribution")
    print("-" * 80)
    cursor.execute("""
        SELECT 
            CASE 
                WHEN price < 50000 THEN 'Budget (< $50K)'
                WHEN price < 100000 THEN 'Mid-Range ($50K-$100K)'
                WHEN price < 200000 THEN 'Premium ($100K-$200K)'
                ELSE 'Luxury (> $200K)'
            END as price_category,
            COUNT(*) as count,
            ROUND(AVG(price), 2) as avg_price,
            MIN(price) as min_price,
            MAX(price) as max_price
        FROM Inventory
        GROUP BY price_category
        ORDER BY MIN(price)
    """)
    print(f"{'Category':<30} {'Count':<10} {'Avg Price':<15} {'Min':<15} {'Max':<15}")
    print("-" * 80)
    for row in cursor.fetchall():
        print(f"{row['price_category']:<30} {row['count']:<10} ${row['avg_price']:<14,.0f} ${row['min_price']:<14,.0f} ${row['max_price']:<14,.0f}")
    
    # Test 3
    print("\n\nTEST 3: Inventory by Manufacturer")
    print("-" * 80)
    cursor.execute("""
        SELECT m.manufacturer_name, COUNT(*) as inventory_count, 
               ROUND(AVG(i.price), 0) as avg_price
        FROM Inventory i
        JOIN Car_Models cm ON i.model_id = cm.model_id
        JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
        GROUP BY m.manufacturer_name
        ORDER BY inventory_count DESC
    """)
    print(f"{'Manufacturer':<20} {'Inventory':<15} {'Avg Price':<15}")
    print("-" * 80)
    for row in cursor.fetchall():
        print(f"{row['manufacturer_name']:<20} {row['inventory_count']:<15} ${row['avg_price']:<14,.0f}")
    
    # Test 4
    print("\n\nTEST 4: Inventory Status Breakdown")
    print("-" * 80)
    cursor.execute("""
        SELECT status, COUNT(*) as count, 
               ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM Inventory), 1) as percentage
        FROM Inventory
        GROUP BY status
        ORDER BY count DESC
    """)
    print(f"{'Status':<20} {'Count':<15} {'Percentage':<15}")
    print("-" * 80)
    for row in cursor.fetchall():
        print(f"{row['status']:<20} {row['count']:<15} {row['percentage']:<14.1f}%")
    
    # Test 5
    print("\n\nTEST 5: High Performance Vehicles (400+ HP, > $75K)")
    print("-" * 80)
    cursor.execute("""
        SELECT i.vin, i.price, cm.model_name, cm.horsepower, m.manufacturer_name
        FROM Inventory i
        JOIN Car_Models cm ON i.model_id = cm.model_id
        JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
        WHERE cm.horsepower >= 400 AND i.price > 75000
        ORDER BY cm.horsepower DESC
    """)
    print(f"{'VIN':<18} {'Price':<15} {'Model':<15} {'HP':<10} {'Manufacturer':<15}")
    print("-" * 80)
    for row in cursor.fetchall():
        print(f"{row['vin']:<18} ${row['price']:<14,.0f} {row['model_name']:<15} {row['horsepower']:<10} {row['manufacturer_name']:<15}")
    
    # Test 6
    print("\n\nTEST 6: Sales Summary")
    print("-" * 80)
    cursor.execute("""
        SELECT COUNT(*) as total_sales, 
               ROUND(SUM(sale_price), 2) as total_revenue,
               ROUND(AVG(sale_price), 2) as avg_sale_price
        FROM Sales
    """)
    row = cursor.fetchone()
    print(f"Total Sales:        {row['total_sales']}")
    print(f"Total Revenue:      ${row['total_revenue']:,.2f}")
    print(f"Avg Sale Price:     ${row['avg_sale_price']:,.2f}")
    
    # Test 7
    print("\n\nTEST 7: Index Performance - Query Plans")
    print("-" * 80)
    
    # Test with index
    print("\n✅ Query WITH Index (price > 100000):")
    cursor.execute("EXPLAIN QUERY PLAN SELECT COUNT(*) FROM Inventory WHERE price > 100000")
    for row in cursor.fetchall():
        print(f"  {row[3]}")
    
    # Test filter
    print("\n✅ Query with multiple filters (model_id + status):")
    cursor.execute("EXPLAIN QUERY PLAN SELECT * FROM Inventory WHERE model_id = 1 AND status = 'Available'")
    for row in cursor.fetchall():
        print(f"  {row[3]}")
    
    print("\n" + "=" * 80)
    print("✅ ALL TESTS COMPLETED")
    print("=" * 80 + "\n")
    
    conn.close()

if __name__ == "__main__":
    run_tests()
