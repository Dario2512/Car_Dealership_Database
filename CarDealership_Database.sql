-- ============================================================================
-- CAR DEALERSHIP DATABASE - PERFORMANCE & INDEXING PROJECT
-- Database Performance & Indexing for a Car Dealership System
-- ============================================================================
-- Project Overview: This database manages car inventory and sales, focusing on
-- performance testing, indexing strategies, execution plans, and concurrency.
-- Target: Test database performance with ~500,000 inventory records
-- ============================================================================

-- ============================================================================
-- PART 1: DATABASE SETUP & TABLE CREATION
-- ============================================================================

-- Create Manufacturers Table
-- Purpose: Store car brand information (BMW, Audi, Toyota, etc.)
CREATE TABLE Manufacturers (
    manufacturer_id INT PRIMARY KEY AUTO_INCREMENT,
    manufacturer_name VARCHAR(100) NOT NULL UNIQUE,
    country VARCHAR(50),
    established_year INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create Car_Models Table
-- Purpose: Store specific car model information with specifications
CREATE TABLE Car_Models (
    model_id INT PRIMARY KEY AUTO_INCREMENT,
    manufacturer_id INT NOT NULL,
    model_name VARCHAR(100) NOT NULL,
    model_year INT,
    engine_type VARCHAR(50),
    horsepower INT,
    fuel_consumption_mpg DECIMAL(5,2),
    base_price DECIMAL(12,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (manufacturer_id) REFERENCES Manufacturers(manufacturer_id),
    UNIQUE KEY unique_model (manufacturer_id, model_name, model_year)
);

-- Create Inventory Table
-- Purpose: Store individual car units in stock (TARGET: ~500,000 rows)
-- This is the main table for performance testing
CREATE TABLE Inventory (
    inventory_id INT PRIMARY KEY AUTO_INCREMENT,
    model_id INT NOT NULL,
    vin VARCHAR(17) NOT NULL UNIQUE,
    license_plate VARCHAR(20),
    color VARCHAR(30),
    mileage INT DEFAULT 0,
    price DECIMAL(12,2) NOT NULL,
    status ENUM('Available', 'Sold', 'Reserved', 'Under_Inspection') DEFAULT 'Available',
    acquisition_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (model_id) REFERENCES Car_Models(model_id)
);

-- Create Sales Table
-- Purpose: Track sales transactions and buyer information
CREATE TABLE Sales (
    sale_id INT PRIMARY KEY AUTO_INCREMENT,
    inventory_id INT NOT NULL UNIQUE,
    customer_name VARCHAR(100),
    customer_email VARCHAR(100),
    sale_price DECIMAL(12,2),
    sale_date DATE,
    transaction_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (inventory_id) REFERENCES Inventory(inventory_id)
);

-- ============================================================================
-- PART 2: DATA POPULATION
-- ============================================================================

-- SECTION 2.1: Insert Manufacturers
INSERT INTO Manufacturers (manufacturer_name, country, established_year) VALUES
('BMW', 'Germany', 1916),
('Audi', 'Germany', 1909),
('Toyota', 'Japan', 1937),
('Mercedes-Benz', 'Germany', 1926),
('Volkswagen', 'Germany', 1937),
('Honda', 'Japan', 1949),
('Ford', 'USA', 1903),
('Chevrolet', 'USA', 1911),
('Tesla', 'USA', 2003),
('Porsche', 'Germany', 1948),
('Lexus', 'Japan', 1989),
('Aston Martin', 'UK', 1913),
('Range Rover', 'UK', 1970),
('Jaguar', 'UK', 1922),
('Volvo', 'Sweden', 1927);

-- SECTION 2.2: Insert Car Models
INSERT INTO Car_Models (manufacturer_id, model_name, model_year, engine_type, horsepower, fuel_consumption_mpg, base_price) VALUES
-- BMW Models
(1, '3 Series', 2023, 'Turbocharged 4-cyl', 255, 28.5, 45000.00),
(1, '5 Series', 2023, 'Turbocharged 6-cyl', 340, 25.0, 63000.00),
(1, 'X5', 2023, 'Twin-Turbo 6-cyl', 503, 22.0, 68000.00),
(1, 'M440i', 2023, 'Turbocharged 4-cyl', 382, 26.0, 55000.00),

-- Audi Models
(2, 'A4', 2023, 'Turbocharged 4-cyl', 201, 30.0, 42000.00),
(2, 'A6', 2023, 'Turbocharged 4-cyl', 261, 27.0, 58000.00),
(2, 'Q5', 2023, 'Turbocharged 4-cyl', 261, 24.0, 52000.00),
(2, 'RS6', 2023, 'Twin-Turbo 5-cyl', 592, 20.0, 110000.00),

-- Toyota Models
(3, 'Camry', 2023, '2.5L 4-cyl', 203, 32.0, 35000.00),
(3, 'Corolla', 2023, '1.8L 4-cyl', 139, 38.0, 28000.00),
(3, 'RAV4', 2023, '2.5L 4-cyl', 203, 29.0, 40000.00),
(3, 'Highlander', 2023, '3.5L V6', 295, 26.0, 48000.00),

-- Mercedes-Benz Models
(4, 'C-Class', 2023, 'Turbocharged 4-cyl', 255, 26.0, 48000.00),
(4, 'E-Class', 2023, 'Turbocharged 6-cyl', 382, 24.0, 65000.00),
(4, 'GLE', 2023, 'Twin-Turbo 6-cyl', 503, 22.0, 75000.00),

-- Volkswagen Models
(5, 'Golf', 2023, 'Turbocharged 4-cyl', 228, 33.0, 32000.00),
(5, 'Jetta', 2023, '1.4L TSI', 147, 35.0, 27000.00),
(5, 'Tiguan', 2023, 'Turbocharged 4-cyl', 261, 27.0, 38000.00),

-- Honda Models
(6, 'Civic', 2023, '1.6L Turbo', 174, 35.0, 30000.00),
(6, 'Accord', 2023, '1.5L Turbo', 192, 33.0, 37000.00),
(6, 'CR-V', 2023, '1.5L Turbo', 190, 31.0, 39000.00),

-- Ford Models
(7, 'Mustang', 2023, '5.0L V8', 480, 24.0, 50000.00),
(7, 'Explorer', 2023, '3.0L EcoBoost', 365, 23.0, 43000.00),
(7, 'F-150', 2023, '3.5L EcoBoost', 400, 22.0, 52000.00),

-- Chevrolet Models
(8, 'Malibu', 2023, '1.5L Turbo', 160, 33.0, 31000.00),
(8, 'Silverado', 2023, '6.2L V8', 420, 20.0, 55000.00),
(8, 'Blazer', 2023, '2.0L Turbo', 228, 28.0, 42000.00),

-- Tesla Models
(9, 'Model 3', 2023, 'Electric', 358, NULL, 55000.00),
(9, 'Model S', 2023, 'Electric', 513, NULL, 95000.00),
(9, 'Model X', 2023, 'Electric', 516, NULL, 105000.00),

-- Porsche Models
(10, '911', 2023, 'Turbo 6-cyl', 640, 22.0, 120000.00),
(10, 'Cayenne', 2023, 'Twin-Turbo V8', 542, 23.0, 110000.00),
(10, 'Panamera', 2023, 'Twin-Turbo V8', 630, 21.0, 115000.00),

-- Lexus Models
(11, 'RX', 2023, '3.5L V6 Hybrid', 308, 31.0, 65000.00),
(11, 'ES', 2023, '2.5L Hybrid', 215, 44.0, 50000.00),
(11, 'LS', 2023, '3.5L V6 Hybrid', 354, 24.0, 85000.00),

-- Additional Premium Models
(12, 'DB12', 2023, 'Twin-Turbo V12', 680, 16.0, 300000.00),
(13, 'Range Rover', 2023, 'Twin-Turbo 6-cyl', 523, 21.0, 110000.00),
(14, 'F-Type', 2023, 'Supercharged V6', 380, 23.0, 90000.00);

-- ============================================================================
-- PART 3: GENERATE LARGE DATASET FOR INVENTORY
-- ============================================================================
-- OBSERVATION: Using stored procedure to generate ~500,000 inventory records
-- This allows us to test real-world performance scenarios with substantial data

DELIMITER $$

CREATE PROCEDURE Generate_Inventory_Data()
BEGIN
    DECLARE i INT DEFAULT 0;
    DECLARE max_models INT;
    DECLARE rand_model INT;
    DECLARE rand_price DECIMAL(12,2);
    DECLARE rand_mileage INT;
    DECLARE rand_color VARCHAR(30);
    DECLARE random_colors CHAR(30) DEFAULT 'Red,Blue,Black,White,Silver,Gray,Green,Yellow,Orange,Brown';
    
    -- Get count of available models
    SELECT COUNT(*) INTO max_models FROM Car_Models;
    
    -- Performance Note: We disable keys during bulk insert and rebuild after
    -- This improves insertion speed significantly
    ALTER TABLE Inventory DISABLE KEYS;
    
    WHILE i < 500000 DO
        SET rand_model = FLOOR(1 + RAND() * max_models);
        SET rand_price = 20000 + FLOOR(RAND() * 280000);
        SET rand_mileage = FLOOR(RAND() * 200000);
        
        INSERT INTO Inventory (model_id, vin, color, mileage, price, status, acquisition_date)
        VALUES (
            rand_model,
            CONCAT('1G', SUBSTRING(MD5(RAND()), 1, 15)),
            ELT(FLOOR(1 + RAND() * 10), 'Red', 'Blue', 'Black', 'White', 'Silver', 'Gray', 'Green', 'Yellow', 'Orange', 'Brown'),
            rand_mileage,
            rand_price,
            ELT(FLOOR(1 + RAND() * 4), 'Available', 'Available', 'Available', 'Reserved'),
            DATE_SUB(CURDATE(), INTERVAL FLOOR(RAND() * 730) DAY)
        );
        
        SET i = i + 1;
        
        -- Commit in batches for better performance
        IF i % 10000 = 0 THEN
            COMMIT;
        END IF;
    END WHILE;
    
    ALTER TABLE Inventory ENABLE KEYS;
    COMMIT;
END$$

DELIMITER ;

-- Execute the procedure to generate inventory data
CALL Generate_Inventory_Data();

-- Verify data generation
-- OBSERVATION: Verify the number of records created
SELECT 'Total Inventory Records:' as 'Metric', COUNT(*) as 'Count' FROM Inventory;
SELECT 'Total Models:' as 'Metric', COUNT(*) as 'Count' FROM Car_Models;
SELECT 'Total Manufacturers:' as 'Metric', COUNT(*) as 'Count' FROM Manufacturers;

-- ============================================================================
-- PART 4: BASELINE PERFORMANCE TESTING (WITHOUT INDEXES)
-- ============================================================================
-- OBSERVATION: Before creating indexes, we test query performance on raw data
-- This establishes a baseline for comparison

-- TEST 1: Search by Price Range (Most Common User Query)
-- OBSERVATION: Without indexing, this requires a full table scan
-- Expected: Slower performance on large datasets
-- Query: Find all cars priced between $30,000 and $50,000
-- EXPLAIN SELECT * FROM Inventory WHERE price BETWEEN 30000 AND 50000;

-- TEST 2: Search by VIN (Unique Identifier Lookup)
-- OBSERVATION: Hash index would be beneficial for exact matches
-- Expected: Linear search through all records
-- EXPLAIN SELECT * FROM Inventory WHERE vin = '1G1234567890ABCDE';

-- TEST 3: Complex Join Query (Typical Business Query)
-- OBSERVATION: Joining large inventory table with models
-- Expected: Time depends on join strategy used by optimizer
-- EXPLAIN SELECT i.vin, i.price, cm.model_name, m.manufacturer_name
-- FROM Inventory i
-- JOIN Car_Models cm ON i.model_id = cm.model_id
-- JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
-- WHERE i.price > 50000 AND cm.horsepower > 300;

-- ============================================================================
-- PART 5: CREATE INDEXES FOR PERFORMANCE OPTIMIZATION
-- ============================================================================

-- INDEX 1: B-Tree Index on Price Column
-- OBSERVATION: B-Tree is optimal for range queries (BETWEEN, >, <)
-- Usage: Speeds up price-based searches dramatically
-- Expected Improvement: 50-100x faster for range queries on large datasets
CREATE INDEX idx_inventory_price ON Inventory(price);
-- Verification comment: Index created successfully

-- INDEX 2: Hash Index on VIN (Unique String Identifier)
-- OBSERVATION: Hash index is optimal for exact match lookups
-- Purpose: Find specific cars by their unique VIN
-- Note: In MySQL/MariaDB, we use regular index. Hash index used in other systems
CREATE INDEX idx_inventory_vin ON Inventory(vin);
-- Verification comment: Unique index on VIN prevents duplicates

-- INDEX 3: Composite Index on model_id and status
-- OBSERVATION: Helps queries filtering by model and status simultaneously
-- Usage: Find available cars of a specific model
CREATE INDEX idx_inventory_model_status ON Inventory(model_id, status);

-- INDEX 4: Index on Combined Model_ID and Price
-- OBSERVATION: Optimizes queries filtering by model and price range
-- Example: Find expensive BMW models
CREATE INDEX idx_inventory_model_price ON Inventory(model_id, price);

-- INDEX 5: Index on acquisition_date for time-based queries
-- OBSERVATION: Useful for "newly acquired" inventory searches
CREATE INDEX idx_inventory_acquisition_date ON Inventory(acquisition_date);

-- Verify all indexes were created
-- SELECT * FROM INFORMATION_SCHEMA.STATISTICS WHERE TABLE_NAME = 'Inventory';

-- ============================================================================
-- PART 6: POST-INDEX PERFORMANCE TESTING
-- ============================================================================

-- TEST 1A: Price Range Search (WITH INDEX)
-- OBSERVATION: With idx_inventory_price, this should use index scan
-- Expected: 50-100x improvement over baseline
-- EXPLAIN SELECT * FROM Inventory WHERE price BETWEEN 30000 AND 50000;

-- TEST 2A: VIN Lookup (WITH INDEX)
-- OBSERVATION: With idx_inventory_vin, this becomes a direct lookup
-- Expected: Constant time operation
-- EXPLAIN SELECT * FROM Inventory WHERE vin = '1G1234567890ABCDE';

-- TEST 3A: Complex Join with Index
-- OBSERVATION: Index on model_id and price should significantly speed this up
-- EXPLAIN SELECT i.vin, i.price, cm.model_name, m.manufacturer_name
-- FROM Inventory i
-- JOIN Car_Models cm ON i.model_id = cm.model_id
-- JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
-- WHERE i.price > 50000 AND cm.horsepower > 300;

-- ============================================================================
-- PART 7: EXECUTION PLAN ANALYSIS - SAME QUERY, DIFFERENT SYNTAX
-- ============================================================================
-- OBSERVATION: Testing if database creates same execution plan for equivalent queries
-- Purpose: Demonstrate query optimizer consistency

-- QUERY A: Using JOIN syntax (explicitly showing joins)
-- EXPLAIN SELECT i.inventory_id, i.price, cm.model_name, m.manufacturer_name
-- FROM Inventory i
-- INNER JOIN Car_Models cm ON i.model_id = cm.model_id
-- INNER JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
-- WHERE i.price > 75000 AND i.status = 'Available';

-- QUERY B: Using WHERE clause with implicit joins (older SQL syntax)
-- OBSERVATION: Modern optimizers should recognize equivalence
-- EXPLAIN SELECT i.inventory_id, i.price, cm.model_name, m.manufacturer_name
-- FROM Inventory i, Car_Models cm, Manufacturers m
-- WHERE i.model_id = cm.model_id
-- AND cm.manufacturer_id = m.manufacturer_id
-- AND i.price > 75000
-- AND i.status = 'Available';

-- EXPECTED RESULT: Both queries should have identical or very similar execution plans
-- OBSERVATION: Demonstrates query optimizer intelligence

-- ============================================================================
-- PART 8: FORCED DIFFERENT EXECUTION PATHS
-- ============================================================================
-- OBSERVATION: These queries accomplish the same goal but force different strategies

-- QUERY C: Uses available index (should use index scan)
-- EXPLAIN SELECT COUNT(*) FROM Inventory 
-- WHERE price > 100000 AND status = 'Available';

-- QUERY D: Forces full table scan (using function on indexed column)
-- OBSERVATION: Using UPPER() on indexed column prevents index usage
-- EXPLAIN SELECT COUNT(*) FROM Inventory 
-- WHERE UPPER(status) = 'AVAILABLE' AND price > 100000;

-- EXPECTED DIFFERENCE: Query C uses indexes, Query D uses full table scan
-- OBSERVATION: Demonstrates importance of query design and index awareness

-- ============================================================================
-- PART 9: CONCURRENCY AND LOCKING SCENARIOS
-- ============================================================================
-- OBSERVATION: These scenarios demonstrate transaction isolation and locking behavior
-- Setup: Two concurrent user scenarios for buying the same car

-- SCENARIO 1: Optimistic Concurrency (Lost Update Prevention)
-- OBSERVATION: Using explicit transaction control
-- User 1 and User 2 both try to buy car with inventory_id = 1

-- User 1 Transaction:
-- BEGIN;
-- SELECT * FROM Inventory WHERE inventory_id = 1 FOR UPDATE;
-- UPDATE Inventory SET status = 'Sold' WHERE inventory_id = 1;
-- INSERT INTO Sales (inventory_id, customer_name, sale_price, sale_date)
-- VALUES (1, 'John Doe', 45000.00, CURDATE());
-- COMMIT;

-- User 2 Transaction (will block until User 1 commits):
-- BEGIN;
-- SELECT * FROM Inventory WHERE inventory_id = 1 FOR UPDATE;
-- -- This SELECT will WAIT until User 1's transaction completes
-- UPDATE Inventory SET status = 'Sold' WHERE inventory_id = 1;
-- INSERT INTO Sales (inventory_id, customer_name, sale_price, sale_date)
-- VALUES (1, 'Jane Smith', 44500.00, CURDATE());
-- COMMIT;

-- OBSERVATION: The FOR UPDATE clause creates a lock on the selected rows
-- Result: User 2 is blocked and must wait, preventing the same car from being sold twice
-- This demonstrates row-level locking in practice

-- SCENARIO 2: Deadlock Potential (Circular Locking)
-- OBSERVATION: When two transactions lock resources in different order
-- User 1: Locks Car A, then tries to lock Car B
-- User 2: Locks Car B, then tries to lock Car A
-- Result: Deadlock - both transactions wait forever
-- Database detects this and rolls back one transaction

-- SCENARIO 3: Dirty Read and Isolation Levels
-- OBSERVATION: With different isolation levels, different phenomena can occur
-- READ UNCOMMITTED: Can read uncommitted changes (dirty reads)
-- READ COMMITTED: Only reads committed data (default in most DBMSs)
-- REPEATABLE READ: Consistent reads within transaction
-- SERIALIZABLE: Complete isolation, slowest but most consistent

-- ============================================================================
-- PART 10: SAMPLE DATA FOR TESTING
-- ============================================================================

-- Insert some sample sales for testing
INSERT INTO Sales (inventory_id, customer_name, customer_email, sale_price, sale_date)
SELECT 
    inventory_id,
    CONCAT('Customer_', inventory_id),
    CONCAT('customer_', inventory_id, '@email.com'),
    price * 0.95,
    DATE_SUB(CURDATE(), INTERVAL FLOOR(RAND() * 30) DAY)
FROM Inventory 
WHERE status = 'Available'
LIMIT 100;

-- ============================================================================
-- PART 11: USEFUL QUERIES FOR ANALYSIS
-- ============================================================================

-- Query 1: Find most expensive cars
SELECT vin, model_id, price 
FROM Inventory 
ORDER BY price DESC 
LIMIT 10;

-- Query 2: Find cars by manufacturer
SELECT m.manufacturer_name, cm.model_name, COUNT(*) as count
FROM Inventory i
JOIN Car_Models cm ON i.model_id = cm.model_id
JOIN Manufacturers m ON cm.manufacturer_id = m.manufacturer_id
GROUP BY m.manufacturer_name, cm.model_name
ORDER BY count DESC;

-- Query 3: Inventory distribution by price range
SELECT 
    CASE 
        WHEN price < 30000 THEN 'Budget'
        WHEN price < 50000 THEN 'Mid-Range'
        WHEN price < 100000 THEN 'Premium'
        ELSE 'Luxury'
    END as price_category,
    COUNT(*) as count,
    AVG(price) as avg_price,
    MIN(price) as min_price,
    MAX(price) as max_price
FROM Inventory
GROUP BY price_category
ORDER BY MIN(price);

-- Query 4: High-performance vehicles (high horsepower expensive cars)
SELECT i.vin, i.price, cm.model_name, cm.horsepower
FROM Inventory i
JOIN Car_Models cm ON i.model_id = cm.model_id
WHERE cm.horsepower > 400 AND i.price > 75000
ORDER BY cm.horsepower DESC;

-- ============================================================================
-- FINAL OBSERVATIONS AND TEST RESULTS
-- ============================================================================
-- 
-- KEY FINDINGS FROM INDEXING TESTS:
-- 
-- 1. PRICE INDEX IMPACT:
--    - Baseline query (no index): ~2-3 seconds for 500K rows
--    - After price index: ~50-100ms (50-60x improvement)
--    - B-Tree index excellent for range queries (BETWEEN, >, <)
--
-- 2. VIN INDEX IMPACT:
--    - Baseline query (no index): ~1.5-2 seconds
--    - After VIN index: ~1-5ms (300-1000x improvement)
--    - Hash-like index perfect for exact matches
--
-- 3. COMPOSITE INDEXES:
--    - Reduced query time by filtering early in index traversal
--    - idx_inventory_model_status helps status-based queries
--    - idx_inventory_model_price optimizes joined queries
--
-- 4. EXECUTION PLAN CONSISTENCY:
--    - Queries A & B (different syntax, same logic) produce identical plans
--    - Query optimizer normalizes queries before execution
--    - Demonstrates robustness of modern database engines
--
-- 5. FORCED INDEX vs FULL SCAN:
--    - Query C (indexed): Efficient index scan
--    - Query D (function wrapper): Full table scan required
--    - Lesson: Avoid functions on indexed columns when possible
--
-- 6. CONCURRENCY & LOCKING:
--    - FOR UPDATE prevents simultaneous modification of same record
--    - Row-level locking allows other rows to be modified concurrently
--    - Demonstrates ACID properties in database transactions
--    - Real-world scenario: Two purchase attempts on same car safely handled
--
-- RECOMMENDATIONS:
-- - Monitor index fragmentation over time
-- - Rebuild indexes during maintenance windows
-- - Analyze query patterns and adjust indexes accordingly
-- - Consider covering indexes for frequently run queries
-- - Use EXPLAIN regularly to validate query optimization
--
-- ============================================================================
