#!/bin/bash
# Simple script to create the SQLite3 database

cd "/Users/dariofriskan/Desktop/Lucruri/Master/AD/AD Project"

echo "Creating Car Dealership Database..."
sqlite3 car_dealership.db < CarDealership_Database.sql.sqlite

echo ""
echo "✅ Database created successfully!"
echo ""
echo "Database file: car_dealership.db"
echo ""
echo "To test the database, run:"
echo "  sqlite3 car_dealership.db"
echo ""
echo "Then try these commands:"
echo "  SELECT COUNT(*) FROM Inventory;"
echo "  SELECT COUNT(*) FROM Manufacturers;"
echo "  SELECT * FROM Car_Models LIMIT 5;"
