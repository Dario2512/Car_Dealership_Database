#!/bin/bash
# Simple script to create the SQLite3 database

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
cd "$PROJECT_ROOT"

DATA_DIR="$PROJECT_ROOT/data"
SQL_DIR="$PROJECT_ROOT/sql"

echo "Creating Car Dealership Database..."
sqlite3 "$DATA_DIR/car_dealership.db" < "$SQL_DIR/CarDealership_Database.sql.sqlite"

echo ""
echo "✅ Database created successfully!"
echo ""
echo "Database file: data/car_dealership.db"
echo ""
echo "To test the database, run:"
echo "  sqlite3 data/car_dealership.db"
echo ""
echo "Then try these commands:"
echo "  SELECT COUNT(*) FROM Inventory;"
echo "  SELECT COUNT(*) FROM Manufacturers;"
echo "  SELECT * FROM Car_Models LIMIT 5;"
