# 🚗 Car Dealership Database - Quick Start Guide

## Database Status: ✅ READY FOR TESTING

**Location:** `/Users/dariofriskan/Desktop/Lucruri/Master/AD/AD Project/car_dealership.db`

---

## 📊 What's Included

| Component | Count |
|-----------|-------|
| Manufacturers | 15 |
| Car Models | 39 |
| Inventory Records | 250 |
| Sales Records | 50 |
| Performance Indexes | 5 |

---

## 🚀 Quick Start (3 ways)

### **Method 1: Interactive Terminal (Easiest)**

```bash
sqlite3 "/Users/dariofriskan/Desktop/Lucruri/Master/AD/AD Project/car_dealership.db"
```

Then type SQL commands directly:
```sql
SELECT COUNT(*) FROM Inventory;
SELECT * FROM Car_Models LIMIT 5;
```

Type `.quit` to exit.

---

### **Method 2: Run Python Test Script**

```bash
python3 "/Users/dariofriskan/Desktop/Lucruri/Master/AD/AD Project/test_database.py"
```

This runs 7 comprehensive tests showing:
- Top 10 most expensive cars
- Price distribution analysis
- Inventory by manufacturer
- Status breakdown
- High-performance vehicles
- Sales summary
- Index performance

---

### **Method 3: Run Single Query**

```bash
sqlite3 "/Users/dariofriskan/Desktop/Lucruri/Master/AD/AD Project/car_dealership.db" "SELECT COUNT(*) FROM Inventory;"
```

---

## 📚 Sample Queries to Try

### **1. Find Most Expensive Cars**
```sql
SELECT vin, price, color FROM Inventory ORDER BY price DESC LIMIT 10;
```

### **2. BMW Inventory**
```sql
SELECT i.vin, i.price, cm.model_name
FROM Inventory i
JOIN Car_Models cm ON i.model_id = cm.model_id
JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
WHERE m.manufacturer_name = 'BMW';
```

### **3. Cars in Price Range**
```sql
SELECT COUNT(*) FROM Inventory WHERE price BETWEEN 50000 AND 100000;
```

### **4. High-Performance Cars (400+ HP)**
```sql
SELECT i.vin, cm.model_name, cm.horsepower, i.price
FROM Inventory i
JOIN Car_Models cm ON i.model_id = cm.model_id
WHERE cm.horsepower > 400
ORDER BY cm.horsepower DESC;
```

### **5. Inventory by Status**
```sql
SELECT status, COUNT(*) FROM Inventory GROUP BY status;
```

### **6. Price Distribution**
```sql
SELECT 
  CASE 
    WHEN price < 50000 THEN 'Budget'
    WHEN price < 100000 THEN 'Mid-Range'
    WHEN price < 200000 THEN 'Premium'
    ELSE 'Luxury'
  END as price_category,
  COUNT(*) as count,
  AVG(price) as avg_price
FROM Inventory
GROUP BY price_category;
```

### **7. Check Index Usage (Performance)**
```sql
EXPLAIN QUERY PLAN SELECT * FROM Inventory WHERE price > 100000;
```

Expected output should show: `USING COVERING INDEX idx_inventory_price`

### **8. Join Example (All Cars with Details)**
```sql
SELECT i.vin, i.price, i.color, cm.model_name, m.manufacturer_name, cm.horsepower
FROM Inventory i
JOIN Car_Models cm ON i.model_id = cm.model_id
JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
LIMIT 10;
```

---

## 📈 Test Results from Latest Run

**Inventory Statistics:**
- Total Cars: 250
- Price Range: $22,122 - $298,222
- Average Price: $163,240.70

**Status Distribution:**
- Available: 165 (66%)
- Under Inspection: 30 (12%)
- Sold: 30 (12%)
- Reserved: 25 (10%)

**Top Manufacturers by Inventory:**
1. Toyota: 28 vehicles
2. Audi: 28 vehicles
3. BMW: 27 vehicles

**Sales Summary:**
- Total Sales: 50
- Total Revenue: $6,570,270
- Avg Sale Price: $131,405

**Index Performance:**
- ✅ Price Index: Using COVERING INDEX (Most Efficient)
- ✅ Composite Index: Using INDEX (Efficient)

---

## 🔍 Index Details

| Index Name | Column(s) | Purpose |
|------------|-----------|---------|
| idx_inventory_price | price | Range queries, sorting |
| idx_inventory_vin | vin | Exact match lookups |
| idx_inventory_model_status | model_id, status | Filter by model & availability |
| idx_inventory_model_price | model_id, price | Premium car searches |
| idx_inventory_acquisition_date | acquisition_date | Time-based queries |

---

## 💡 Advanced Testing

### **Transaction Simulation (Preventing Double-Selling)**

```sql
BEGIN;
SELECT * FROM Inventory WHERE inventory_id = 1 FOR UPDATE;
UPDATE Inventory SET status = 'Sold' WHERE inventory_id = 1;
INSERT INTO Sales (inventory_id, customer_name, sale_price, sale_date)
VALUES (1, 'Test Customer', 50000, date('now'));
COMMIT;
```

### **Performance Comparison**

**Without moving to index:**
```sql
EXPLAIN QUERY PLAN 
SELECT * FROM Inventory WHERE status = 'Available';
-- Shows: SCAN TABLE (Full table scan - slower)
```

**With index:**
```sql
EXPLAIN QUERY PLAN 
SELECT * FROM Inventory WHERE model_id = 5 AND status = 'Available';
-- Shows: USING INDEX (Fast)
```

---

## 📁 Files in Your Project

- `car_dealership.db` ← **The database file**
- `CarDealership_Database.sql.sqlite` - SQL schema for SQLite
- `CarDealership_Database.sql` - Original MySQL schema
- `setup_database.py` - Script that created the database
- `test_database.py` - Comprehensive test suite
- `PROJECT_STATUS_REPORT.html` - Status report (for submission)
- `PROJECT_STATUS_REPORT.md` - Status report (markdown)

---

## ❓ Troubleshooting

**Problem: "database is locked"**
- Solution: Restart terminal or close other connections

**Problem: ".db file not found"**
- Solution: Run `setup_database.py` to recreate it

**Problem: Slow queries**
- Solution: Run `EXPLAIN QUERY PLAN` to check index usage

---

## ✅ What's Tested & Working

- ✅ All 4 tables created with constraints
- ✅ 250 inventory records with realistic data
- ✅ 5 performance indexes created
- ✅ Complex multi-table joins working
- ✅ Sorting and filtering optimized
- ✅ Aggregate functions working
- ✅ Sales transaction tracking working
- ✅ Index effectiveness verified

---

**Next Step:** Update your PROJECT_STATUS_REPORT.html (already created) and submit it as your project progress document!

For your midterm, you now have a working database system demonstrating:
1. ✅ Database design with proper normalization
2. ✅ Real data generation (250+ records)
3. ✅ Performance optimization through indexing
4. ✅ Complex queries and joins
5. ✅ Transaction scenarios

Good luck! 🎓
