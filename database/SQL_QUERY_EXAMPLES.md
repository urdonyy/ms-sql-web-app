# SQL Query Examples Reference Guide

This document provides detailed examples of all SQL query types used in the application.

## ========================================

## 1. BASIC SELECT QUERIES

## ========================================

```sql
-- Simple SELECT all columns
SELECT * FROM Customers;

-- SELECT specific columns
SELECT CustomerID, FirstName, LastName, Email FROM Customers;

-- SELECT with column aliases
SELECT
    CustomerID AS ID,
    FirstName + ' ' + LastName AS FullName,
    Email
FROM Customers;
```

## ========================================

## 2. WHERE CLAUSE - FILTERING

## ========================================

```sql
-- WHERE with single condition
SELECT * FROM Customers WHERE Country = 'USA';

-- WHERE with multiple conditions (AND)
SELECT * FROM Orders
WHERE CustomerID = 1 AND Status = 'Completed';

-- WHERE with multiple conditions (OR)
SELECT * FROM Customers
WHERE City = 'New York' OR City = 'Los Angeles';

-- WHERE with LIKE (pattern matching)
SELECT * FROM Customers
WHERE FirstName LIKE 'John%';  -- Starts with John

-- WHERE with IN operator
SELECT * FROM Products
WHERE Category IN ('Electronics', 'Accessories');

-- WHERE with comparison operators
SELECT * FROM Orders
WHERE TotalAmount > 500 AND TotalAmount < 2000;

-- WHERE with BETWEEN
SELECT * FROM Orders
WHERE OrderDate BETWEEN '2024-01-01' AND '2024-12-31';
```

## ========================================

## 3. ORDER BY - SORTING

## ========================================

```sql
-- ORDER BY ascending (default)
SELECT FirstName, LastName, City
FROM Customers
ORDER BY LastName;

-- ORDER BY descending
SELECT * FROM Orders
ORDER BY OrderDate DESC;

-- ORDER BY multiple columns
SELECT * FROM Customers
ORDER BY Country ASC, City ASC, LastName ASC;

-- ORDER BY with expressions
SELECT
    ProductName,
    Price,
    Stock,
    (Price * Stock) AS InventoryValue
FROM Products
ORDER BY InventoryValue DESC;
```

## ========================================

## 4. INSERT - ADDING DATA

## ========================================

```sql
-- INSERT single row
INSERT INTO Customers
(FirstName, LastName, Email, Phone, City, Country)
VALUES ('John', 'Smith', 'john@email.com', '555-1234', 'New York', 'USA');

-- INSERT with parameterized query (SAFE - used in app)
INSERT INTO Customers
(FirstName, LastName, Email, Phone, City, Country)
VALUES (?, ?, ?, ?, ?, ?);

-- INSERT multiple rows
INSERT INTO Products (ProductName, Category, Price, Stock)
VALUES
    ('Laptop', 'Electronics', 999.99, 10),
    ('Mouse', 'Electronics', 29.99, 50),
    ('Keyboard', 'Electronics', 79.99, 30);

-- INSERT with SELECT (copying data)
INSERT INTO Products (ProductName, Category, Price, Stock)
SELECT ProductName, Category, Price, Stock
FROM OldProducts
WHERE Category = 'Electronics';
```

## ========================================

## 5. UPDATE - MODIFYING DATA

## ========================================

```sql
-- UPDATE with WHERE clause
UPDATE Customers
SET Email = 'newemail@email.com'
WHERE CustomerID = 1;

-- UPDATE multiple columns
UPDATE Orders
SET Status = 'Completed', TotalAmount = 1299.99
WHERE OrderID = 5;

-- UPDATE with parameterized query (SAFE - used in app)
UPDATE Customers
SET FirstName = ?, LastName = ?, Email = ?
WHERE CustomerID = ?;

-- UPDATE based on calculation
UPDATE OrderItems
SET LineTotal = Quantity * UnitPrice
WHERE OrderID = 1;

-- UPDATE with subquery
UPDATE Products
SET Stock = Stock - 5
WHERE ProductID IN (
    SELECT ProductID FROM OrderItems WHERE OrderID = 1
);
```

## ========================================

## 6. DELETE - REMOVING DATA

## ========================================

```sql
-- DELETE with WHERE clause
DELETE FROM Customers WHERE CustomerID = 5;

-- DELETE with complex WHERE
DELETE FROM Orders
WHERE Status = 'Cancelled' AND OrderDate < '2024-01-01';

-- DELETE with subquery
DELETE FROM OrderItems
WHERE ProductID IN (
    SELECT ProductID FROM Products WHERE Stock = 0
);

-- CASCADE DELETE (remove customer and all orders)
DELETE FROM Orders WHERE CustomerID = 1;
DELETE FROM Customers WHERE CustomerID = 1;
```

## ========================================

## 7. GROUP BY - AGGREGATION

## ========================================

```sql
-- GROUP BY single column with COUNT
SELECT Category, COUNT(*) AS ProductCount
FROM Products
GROUP BY Category;

-- GROUP BY with multiple aggregate functions
SELECT
    Category,
    COUNT(*) AS ProductCount,
    AVG(Price) AS AveragePrice,
    SUM(Stock) AS TotalStock
FROM Products
GROUP BY Category;

-- GROUP BY with ORDER BY
SELECT
    Category,
    COUNT(*) AS ProductCount,
    SUM(Stock) AS TotalStock
FROM Products
GROUP BY Category
ORDER BY TotalStock DESC;

-- GROUP BY with multiple columns
SELECT
    c.Country,
    c.City,
    COUNT(DISTINCT c.CustomerID) AS CustomerCount,
    COUNT(o.OrderID) AS OrderCount
FROM Customers c
LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
GROUP BY c.Country, c.City
ORDER BY CustomerCount DESC;
```

## ========================================

## 8. HAVING - FILTERING GROUPS

## ========================================

```sql
-- HAVING to filter groups
SELECT
    Category,
    COUNT(*) AS ProductCount
FROM Products
GROUP BY Category
HAVING COUNT(*) > 2;

-- HAVING with aggregate comparison
SELECT
    p.Category,
    AVG(p.Price) AS AveragePrice
FROM Products p
GROUP BY p.Category
HAVING AVG(p.Price) > 100;

-- HAVING with multiple conditions
SELECT
    c.CustomerID,
    c.FirstName + ' ' + c.LastName AS CustomerName,
    COUNT(o.OrderID) AS OrderCount,
    SUM(o.TotalAmount) AS TotalSpent
FROM Customers c
LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.FirstName, c.LastName
HAVING COUNT(o.OrderID) > 0 AND SUM(o.TotalAmount) > 500;
```

## ========================================

## 9. AGGREGATE FUNCTIONS

## ========================================

```sql
-- COUNT - Count rows
SELECT COUNT(*) AS TotalCustomers FROM Customers;
SELECT COUNT(Email) AS EmailCount FROM Customers;  -- Ignores NULL
SELECT COUNT(DISTINCT Country) AS CountriesCovered FROM Customers;

-- SUM - Sum numeric values
SELECT SUM(TotalAmount) AS TotalRevenue FROM Orders;
SELECT SUM(Stock) AS TotalInventory FROM Products;

-- AVG - Average value
SELECT AVG(Price) AS AveragePrice FROM Products;
SELECT AVG(TotalAmount) AS AverageOrderValue FROM Orders;

-- MIN - Minimum value
SELECT MIN(Price) AS CheapestProduct FROM Products;
SELECT MIN(OrderDate) AS OldestOrder FROM Orders;

-- MAX - Maximum value
SELECT MAX(Price) AS MostExpensiveProduct FROM Products;
SELECT MAX(TotalAmount) AS LargestOrder FROM Orders;

-- Combining aggregates
SELECT
    COUNT(*) AS TotalOrders,
    SUM(TotalAmount) AS TotalRevenue,
    AVG(TotalAmount) AS AverageOrderValue,
    MIN(TotalAmount) AS MinOrder,
    MAX(TotalAmount) AS MaxOrder
FROM Orders;
```

## ========================================

## 10. INNER JOIN

## ========================================

```sql
-- Basic INNER JOIN
SELECT
    o.OrderID,
    c.FirstName,
    c.LastName,
    o.OrderDate,
    o.TotalAmount
FROM Orders o
INNER JOIN Customers c ON o.CustomerID = c.CustomerID;

-- INNER JOIN with WHERE clause
SELECT
    o.OrderID,
    c.FirstName + ' ' + c.LastName AS CustomerName,
    p.ProductName,
    oi.Quantity,
    oi.LineTotal
FROM Orders o
INNER JOIN Customers c ON o.CustomerID = c.CustomerID
INNER JOIN OrderItems oi ON o.OrderID = oi.OrderID
INNER JOIN Products p ON oi.ProductID = p.ProductID
WHERE o.Status = 'Completed';

-- INNER JOIN with aggregation
SELECT
    c.CustomerID,
    c.FirstName,
    c.LastName,
    COUNT(o.OrderID) AS OrderCount,
    SUM(o.TotalAmount) AS TotalSpent
FROM Customers c
INNER JOIN Orders o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.FirstName, c.LastName;
```

## ========================================

## 11. LEFT JOIN

## ========================================

```sql
-- LEFT JOIN (includes all from left table)
SELECT
    c.CustomerID,
    c.FirstName,
    c.LastName,
    COUNT(o.OrderID) AS OrderCount
FROM Customers c
LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.FirstName, c.LastName;

-- LEFT JOIN to find customers with no orders
SELECT
    c.CustomerID,
    c.FirstName,
    c.LastName,
    c.Email
FROM Customers c
LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
WHERE o.OrderID IS NULL;  -- Only customers with no orders

-- Multiple LEFT JOINs
SELECT
    p.ProductID,
    p.ProductName,
    p.Category,
    COUNT(oi.OrderItemID) AS TimesSold,
    SUM(oi.LineTotal) AS Revenue
FROM Products p
LEFT JOIN OrderItems oi ON p.ProductID = oi.ProductID
LEFT JOIN Orders o ON oi.OrderID = o.OrderID
GROUP BY p.ProductID, p.ProductName, p.Category;
```

## ========================================

## 12. RIGHT JOIN

## ========================================

```sql
-- RIGHT JOIN (includes all from right table)
SELECT
    p.ProductID,
    p.ProductName,
    COUNT(oi.OrderItemID) AS TimesPurchased
FROM OrderItems oi
RIGHT JOIN Products p ON oi.ProductID = p.ProductID
GROUP BY p.ProductID, p.ProductName;

-- RIGHT JOIN to find products never ordered
SELECT
    p.ProductID,
    p.ProductName,
    p.Category,
    p.Price
FROM OrderItems oi
RIGHT JOIN Products p ON oi.ProductID = p.ProductID
WHERE oi.OrderItemID IS NULL;
```

## ========================================

## 13. SUBQUERIES

## ========================================

```sql
-- Subquery in WHERE clause
SELECT CustomerID, FirstName, LastName
FROM Customers
WHERE CustomerID IN (
    SELECT DISTINCT CustomerID FROM Orders
);

-- Subquery with comparison
SELECT *
FROM Orders
WHERE TotalAmount > (
    SELECT AVG(TotalAmount) FROM Orders
);

-- Subquery in FROM clause
SELECT
    Category,
    ProductCount,
    AveragePrice
FROM (
    SELECT
        Category,
        COUNT(*) AS ProductCount,
        AVG(Price) AS AveragePrice
    FROM Products
    GROUP BY Category
) AS CategoryStats
WHERE ProductCount > 2;

-- Correlated subquery
SELECT
    c.CustomerID,
    c.FirstName,
    c.LastName,
    (SELECT COUNT(*) FROM Orders WHERE CustomerID = c.CustomerID) AS OrderCount
FROM Customers c;

-- Subquery with GROUP BY and HAVING
SELECT CustomerID, FirstName, LastName
FROM Customers
WHERE CustomerID IN (
    SELECT CustomerID
    FROM Orders
    GROUP BY CustomerID
    HAVING SUM(TotalAmount) > 1000
);
```

## ========================================

## 14. VIEWS - SAVED QUERIES

## ========================================

```sql
-- Create VIEW
CREATE VIEW CustomerOrderSummary AS
SELECT
    c.CustomerID,
    c.FirstName,
    c.LastName,
    c.Email,
    c.City,
    COUNT(o.OrderID) AS TotalOrders,
    SUM(o.TotalAmount) AS TotalSpent,
    AVG(o.TotalAmount) AS AverageOrderValue,
    MAX(o.OrderDate) AS LastOrderDate
FROM Customers c
LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.FirstName, c.LastName, c.Email, c.City;

-- Query VIEW
SELECT * FROM CustomerOrderSummary WHERE TotalOrders > 0;

-- Create VIEW with product analytics
CREATE VIEW ProductSalesAnalytics AS
SELECT
    p.ProductID,
    p.ProductName,
    p.Category,
    p.Price,
    p.Stock,
    COUNT(oi.OrderItemID) AS TotalUnitsSold,
    SUM(oi.LineTotal) AS TotalRevenue,
    AVG(oi.UnitPrice) AS AverageSoldPrice,
    MAX(oi.Quantity) AS HighestQuantityOrdered
FROM Products p
LEFT JOIN OrderItems oi ON p.ProductID = oi.ProductID
GROUP BY p.ProductID, p.ProductName, p.Category, p.Price, p.Stock;
```

## ========================================

## 15. STORED PROCEDURES

## ========================================

```sql
-- Stored Procedure with parameters
CREATE PROCEDURE sp_GetOrderDetails
    @OrderID INT
AS
BEGIN
    -- Get order header info
    SELECT
        o.OrderID,
        o.OrderDate,
        o.Status,
        o.TotalAmount,
        c.FirstName,
        c.LastName,
        c.Email
    FROM Orders o
    INNER JOIN Customers c ON o.CustomerID = c.CustomerID
    WHERE o.OrderID = @OrderID;

    -- Get order items
    SELECT
        oi.OrderItemID,
        p.ProductName,
        oi.Quantity,
        oi.UnitPrice,
        oi.LineTotal
    FROM OrderItems oi
    INNER JOIN Products p ON oi.ProductID = p.ProductID
    WHERE oi.OrderID = @OrderID;
END;

-- Execute procedure
EXEC sp_GetOrderDetails @OrderID = 1;

-- Stored Procedure for search
CREATE PROCEDURE sp_SearchCustomers
    @SearchTerm NVARCHAR(100)
AS
BEGIN
    SELECT
        CustomerID,
        FirstName,
        LastName,
        Email,
        Phone,
        City,
        Country
    FROM Customers
    WHERE
        FirstName LIKE '%' + @SearchTerm + '%' OR
        LastName LIKE '%' + @SearchTerm + '%' OR
        Email LIKE '%' + @SearchTerm + '%' OR
        City LIKE '%' + @SearchTerm + '%'
    ORDER BY LastName, FirstName;
END;

-- Execute search
EXEC sp_SearchCustomers @SearchTerm = 'John';
```

## ========================================

## 16. INDEXES - PERFORMANCE

## ========================================

```sql
-- Create INDEX on frequently searched column
CREATE INDEX IDX_Customer_Email ON Customers(Email);

-- Create INDEX on product name
CREATE INDEX IDX_Product_Name ON Products(ProductName);

-- Create INDEX on foreign keys
CREATE INDEX IDX_Order_CustomerID ON Orders(CustomerID);
CREATE INDEX IDX_OrderItem_OrderID ON OrderItems(OrderID);
CREATE INDEX IDX_OrderItem_ProductID ON OrderItems(ProductID);

-- Create composite INDEX (multiple columns)
CREATE INDEX IDX_Customer_City_Country ON Customers(City, Country);

-- Drop INDEX if not needed
DROP INDEX IDX_Customer_Email ON Customers;

-- Query performance tip: Use EXPLAIN PLAN
-- SSMS: Right-click query → "Display Estimated Execution Plan"
```

## ========================================

## 17. TRANSACTIONS & ROLLBACK

## ========================================

```sql
-- Transaction example
BEGIN TRANSACTION;

INSERT INTO Orders (CustomerID, TotalAmount, Status)
VALUES (1, 500.00, 'Pending');

INSERT INTO OrderItems (OrderID, ProductID, Quantity, UnitPrice, LineTotal)
VALUES (SCOPE_IDENTITY(), 1, 1, 500.00, 500.00);

COMMIT;  -- Save changes

-- Or rollback if error occurs
BEGIN TRANSACTION;

INSERT INTO Orders (CustomerID, TotalAmount, Status)
VALUES (1, 500.00, 'Pending');

ROLLBACK;  -- Undo changes
```

## ========================================

## 18. BEST PRACTICES - PARAMETERIZED QUERIES

## ========================================

```sql
-- SAFE - Parameterized (used in application)
SELECT * FROM Customers WHERE CustomerID = ?
-- Execute with parameter: (5)

INSERT INTO Customers (FirstName, LastName, Email)
VALUES (?, ?, ?)
-- Execute with parameters: ('John', 'Smith', 'john@email.com')

-- UNSAFE - String concatenation (vulnerable to SQL injection)
-- NEVER DO THIS:
query = "SELECT * FROM Customers WHERE CustomerID = " + user_input
```

## ========================================

## 19. CASE STATEMENT

## ========================================

```sql
-- CASE statement for conditional logic
SELECT
    OrderID,
    TotalAmount,
    CASE
        WHEN Status = 'Completed' THEN 'Finished'
        WHEN Status = 'Pending' THEN 'Waiting'
        WHEN Status = 'Processing' THEN 'In Progress'
        ELSE 'Unknown'
    END AS StatusDescription
FROM Orders;

-- CASE with comparison
SELECT
    ProductName,
    Price,
    CASE
        WHEN Price < 50 THEN 'Budget'
        WHEN Price BETWEEN 50 AND 200 THEN 'Mid-Range'
        ELSE 'Premium'
    END AS PriceCategory
FROM Products;
```

## ========================================

## 20. WINDOW FUNCTIONS (Advanced)

## ========================================

```sql
-- ROW_NUMBER for ranking
SELECT
    ROW_NUMBER() OVER (ORDER BY TotalAmount DESC) AS Rank,
    CustomerID,
    TotalAmount
FROM Orders;

-- RANK and DENSE_RANK
SELECT
    RANK() OVER (ORDER BY TotalAmount DESC) AS Rank,
    DENSE_RANK() OVER (ORDER BY TotalAmount DESC) AS DenseRank,
    OrderID,
    TotalAmount
FROM Orders;

-- PARTITION BY for grouped calculations
SELECT
    Category,
    ProductName,
    Price,
    AVG(Price) OVER (PARTITION BY Category) AS CategoryAvgPrice
FROM Products;
```

---

## Quick Reference Summary

| Operation         | Command     | Example                                       |
| ----------------- | ----------- | --------------------------------------------- |
| **Select**        | SELECT      | `SELECT * FROM Customers;`                    |
| **Filter**        | WHERE       | `WHERE Country = 'USA'`                       |
| **Sort**          | ORDER BY    | `ORDER BY LastName DESC`                      |
| **Group**         | GROUP BY    | `GROUP BY Category`                           |
| **Filter Groups** | HAVING      | `HAVING COUNT(*) > 2`                         |
| **Insert**        | INSERT INTO | `INSERT INTO Customers (Name) VALUES (?)`     |
| **Update**        | UPDATE      | `UPDATE Customers SET Email = ? WHERE ID = ?` |
| **Delete**        | DELETE      | `DELETE FROM Customers WHERE ID = ?`          |
| **Join**          | INNER JOIN  | `FROM A INNER JOIN B ON A.ID = B.AID`         |
| **Count**         | COUNT()     | `COUNT(*)` or `COUNT(Email)`                  |
| **Sum**           | SUM()       | `SUM(Amount)`                                 |
| **Average**       | AVG()       | `AVG(Price)`                                  |
| **Min/Max**       | MIN/MAX     | `MIN(Price), MAX(Price)`                      |

---

For more examples, review the Flask backend (`backend/app.py`) which contains real-world usage of all these query types!
