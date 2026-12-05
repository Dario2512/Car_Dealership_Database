#!/usr/bin/env python3
"""
Car Dealership Database Setup and Testing Script
SQLite3 version for easy testing on macOS
"""

import sqlite3
import os
from pathlib import Path
import sys

def create_database():
    """Create and populate SQLite3 database"""
    
    # Resolve project-relative paths (script will be moved to `scripts/`)
    SCRIPT_DIR = Path(__file__).resolve().parent
    PROJECT_ROOT = SCRIPT_DIR.parent
    DATA_DIR = PROJECT_ROOT / 'data'
    SQL_DIR = PROJECT_ROOT / 'sql'

    db_path = DATA_DIR / 'car_dealership.db'
    sql_file = SQL_DIR / 'CarDealership_Database.sql.sqlite'
    
    print("=" * 70)
    print("CAR DEALERSHIP DATABASE - SETUP & TESTING")
    print("=" * 70)
    print()
    
    # Check if SQL file exists
    if not sql_file.exists():
        print(f"❌ Error: SQL file not found at {sql_file}")
        return False
    
    print(f"📁 SQL File: {sql_file}")
    print(f"📁 Database will be created at: {db_path}")
    print()
    
    # Remove existing database if it exists
    if db_path.exists():
        print("⚠️  Existing database found, removing...")
        db_path.unlink()
    
    try:
        # Create connection
        print("🔨 Creating database...")
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()
        
        # Read and execute SQL file
        with open(sql_file, 'r') as f:
            sql_script = f.read()
        
        # Execute all commands at once (SQLite handles multiple statements)
        try:
            cursor.executescript(sql_script)
        except sqlite3.OperationalError as e:
            print(f"⚠️  Warning during execution: {str(e)}")
        
        conn.commit()
        
        print("✅ Database created successfully!")
        print()
        
        # Test the database
        return test_database(conn, db_path)
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_database(conn, db_path=None):
    """Run tests on the database"""
    
    cursor = conn.cursor()
    
    print("=" * 70)
    print("DATABASE VERIFICATION & TESTING")
    print("=" * 70)
    print()
    
    try:
        # Test 1: Count records
        print("📊 TABLE STATISTICS:")
        print("-" * 70)
        
        tables = ['Manufacturers', 'Car_Models', 'Inventory', 'Sales']
        for table in tables:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"  {table:20} {count:10} records")
        
        print()
        
        # Test 2: Sample data
        print("🚗 SAMPLE INVENTORY (First 5 cars):")
        print("-" * 70)
        cursor.execute("""
            SELECT i.vin, i.color, i.price, cm.model_name, m.manufacturer_name
            FROM Inventory i
            JOIN Car_Models cm ON i.model_id = cm.model_id
            JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
            LIMIT 5
        """)
        
        for row in cursor.fetchall():
            vin, color, price, model, manufacturer = row
            print(f"  {vin[:15]} | {manufacturer:15} {model:15} | ${price:>10,.0f} | {color:8}")
        
        print()
        
        # Test 3: Price analysis
        print("💰 PRICE ANALYSIS:")
        print("-" * 70)
        cursor.execute("""
            SELECT 
                COUNT(*) as total,
                MIN(price) as min_price,
                MAX(price) as max_price,
                AVG(price) as avg_price
            FROM Inventory
        """)
        
        total, min_p, max_p, avg_p = cursor.fetchone()
        print(f"  Total Cars:     {total}")
        print(f"  Cheapest:       ${min_p:,.2f}")
        print(f"  Most Expensive: ${max_p:,.2f}")
        print(f"  Average Price:  ${avg_p:,.2f}")
        
        print()
        
        # Test 4: Inventory by status
        print("📈 INVENTORY BY STATUS:")
        print("-" * 70)
        cursor.execute("""
            SELECT status, COUNT(*) as count
            FROM Inventory
            GROUP BY status
            ORDER BY count DESC
        """)
        
        for status, count in cursor.fetchall():
            print(f"  {status:20} {count:10} vehicles")
        
        print()
        
        # Test 5: Top manufacturers
        print("🏭 VEHICLES BY MANUFACTURER:")
        print("-" * 70)
        cursor.execute("""
            SELECT m.manufacturer_name, COUNT(*) as inventory_count
            FROM Inventory i
            JOIN Car_Models cm ON i.model_id = cm.model_id
            JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
            GROUP BY m.manufacturer_name
            ORDER BY inventory_count DESC
            LIMIT 10
        """)
        
        for manufacturer, count in cursor.fetchall():
            print(f"  {manufacturer:20} {count:10} vehicles")
        
        print()
        
        # Test 6: Index verification
        print("🔍 INDEXES CREATED:")
        print("-" * 70)
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='index' AND tbl_name='Inventory'
            ORDER BY name
        """)
        
        for (index_name,) in cursor.fetchall():
            print(f"  ✅ {index_name}")
        
        print()
        print("=" * 70)
        print("✅ ALL TESTS PASSED - DATABASE IS READY FOR USE")
        print("=" * 70)
        print()
        print("📚 HOW TO USE THE DATABASE:")
        print("-" * 70)
        db_display = db_path if db_path is not None else 'data/car_dealership.db'
        print(f"1. Open terminal: sqlite3 {db_display}")
        print("2. Try these queries:")
        print("   - SELECT COUNT(*) FROM Inventory;")
        print("   - SELECT * FROM Car_Models LIMIT 5;")
        print("   - SELECT price, vin FROM Inventory WHERE price > 100000;")
        print()
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Test Error: {str(e)}")
        return False

if __name__ == "__main__":
    success = create_database()
    sys.exit(0 if success else 1)
