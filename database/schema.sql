-- ===========================
-- MS SQL SERVER DATABASE SCHEMA
-- Sales Management System
-- ===========================
-- This script demonstrates various SQL concepts including:
-- - Table creation with relationships
-- - Constraints and data integrity
-- - Indexes for performance optimization
-- - Stored procedures
-- - Views for simplified data access

-- Create database
CREATE DATABASE IF NOT EXISTS SalesManagementDB;
GO

USE SalesManagementDB;
GO

-- ===========================
-- TABLE: Customers
-- Demonstrates: Basic table creation with constraints
-- ===========================
CREATE TABLE Customers (
    CustomerID INT PRIMARY KEY IDENTITY(1,1),
    FirstName NVARCHAR(50) NOT NULL,
    LastName NVARCHAR(50) NOT NULL,
    Email NVARCHAR(100) UNIQUE,
    Phone NVARCHAR(15),
    City NVARCHAR(50),
    Country NVARCHAR(50),
    CreatedDate DATETIME DEFAULT GETDATE()
);

-- Create index on Email for faster lookups
CREATE INDEX IDX_Customer_Email ON Customers(Email);
GO

-- ===========================
-- TABLE: Products
-- Demonstrates: Basic table creation with constraints
-- ===========================
CREATE TABLE Products (
    ProductID INT PRIMARY KEY IDENTITY(1,1),
    ProductName NVARCHAR(100) NOT NULL,
    Category NVARCHAR(50),
    Price DECIMAL(10, 2) NOT NULL,
    Stock INT DEFAULT 0,
    CreatedDate DATETIME DEFAULT GETDATE()
);

-- Create index on ProductName for faster searches
CREATE INDEX IDX_Product_Name ON Products(ProductName);
GO

-- ===========================
-- TABLE: Orders
-- Demonstrates: Foreign keys and relationships
-- ===========================
CREATE TABLE Orders (
    OrderID INT PRIMARY KEY IDENTITY(1,1),
    CustomerID INT NOT NULL,
    OrderDate DATETIME DEFAULT GETDATE(),
    TotalAmount DECIMAL(12, 2),
    Status NVARCHAR(20) DEFAULT 'Pending',
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID)
);

-- Create indexes for common queries
CREATE INDEX IDX_Order_CustomerID ON Orders(CustomerID);
CREATE INDEX IDX_Order_Date ON Orders(OrderDate);
GO

-- ===========================
-- TABLE: OrderItems
-- Demonstrates: Junction table for many-to-many relationships
-- ===========================
CREATE TABLE OrderItems (
    OrderItemID INT PRIMARY KEY IDENTITY(1,1),
    OrderID INT NOT NULL,
    ProductID INT NOT NULL,
    Quantity INT NOT NULL,
    UnitPrice DECIMAL(10, 2) NOT NULL,
    LineTotal DECIMAL(12, 2),
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID),
    FOREIGN KEY (ProductID) REFERENCES Products(ProductID)
);

-- Create indexes for common queries
CREATE INDEX IDX_OrderItem_OrderID ON OrderItems(OrderID);
CREATE INDEX IDX_OrderItem_ProductID ON OrderItems(ProductID);
GO

-- ===========================
-- INSERT SAMPLE DATA
-- ===========================

-- Insert sample customers
INSERT INTO Customers (FirstName, LastName, Email, Phone, City, Country)
VALUES
    ('John', 'Smith', 'john.smith@email.com', '555-1001', 'New York', 'USA'),
    ('Sarah', 'Johnson', 'sarah.j@email.com', '555-1002', 'Los Angeles', 'USA'),
    ('Michael', 'Williams', 'michael.w@email.com', '555-1003', 'Chicago', 'USA'),
    ('Emma', 'Brown', 'emma.brown@email.com', '555-1004', 'Houston', 'USA'),
    ('David', 'Jones', 'david.jones@email.com', '555-1005', 'Phoenix', 'USA'),
    ('Lisa', 'Garcia', 'lisa.garcia@email.com', '555-1006', 'Philadelphia', 'USA'),
    ('James', 'Miller', 'james.miller@email.com', '555-1007', 'San Antonio', 'USA'),
    ('Jennifer', 'Davis', 'jennifer.d@email.com', '555-1008', 'San Diego', 'USA');

-- Insert sample products
INSERT INTO Products (ProductName, Category, Price, Stock)
VALUES
    ('Laptop Pro 15', 'Electronics', 1299.99, 15),
    ('Wireless Mouse', 'Electronics', 29.99, 50),
    ('USB-C Cable', 'Accessories', 19.99, 100),
    ('Monitor 4K', 'Electronics', 599.99, 8),
    ('Mechanical Keyboard', 'Electronics', 149.99, 25),
    ('Laptop Stand', 'Accessories', 49.99, 30),
    ('External SSD 1TB', 'Storage', 129.99, 20),
    ('USB Hub', 'Accessories', 39.99, 40);

-- Insert sample orders
INSERT INTO Orders (CustomerID, TotalAmount, Status)
VALUES
    (1, 1329.98, 'Completed'),
    (2, 649.98, 'Completed'),
    (3, 1449.98, 'Pending'),
    (4, 179.98, 'Completed'),
    (5, 2599.96, 'Processing'),
    (1, 199.97, 'Completed'),
    (6, 799.97, 'Pending'),
    (3, 379.97, 'Completed');

-- Insert sample order items
INSERT INTO OrderItems (OrderID, ProductID, Quantity, UnitPrice, LineTotal)
VALUES
    (1, 1, 1, 1299.99, 1299.99),
    (1, 2, 1, 29.99, 29.99),
    (2, 4, 1, 599.99, 599.99),
    (2, 5, 1, 49.99, 49.99),
    (3, 1, 1, 1299.99, 1299.99),
    (3, 3, 1, 19.99, 19.99),
    (4, 5, 1, 149.99, 149.99),
    (4, 6, 1, 29.99, 29.99),
    (5, 1, 2, 1299.99, 2599.98),
    (6, 7, 1, 129.99, 129.99),
    (6, 3, 1, 19.99, 19.99),
    (6, 2, 1, 29.99, 29.99),
    (7, 4, 1, 599.99, 599.99),
    (7, 6, 1, 49.99, 49.99),
    (7, 2, 1, 29.99, 29.99),
    (8, 5, 2, 149.99, 299.98),
    (8, 7, 1, 129.99, 129.99),
    (8, 2, 1, 29.99, 29.99);

GO

-- ===========================
-- VIEW: CustomerOrderSummary
-- Demonstrates: SQL Views for simplified data access
-- ===========================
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
GO

-- ===========================
-- VIEW: ProductSalesAnalytics
-- Demonstrates: Complex view with aggregates
-- ===========================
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
GO

-- ===========================
-- STORED PROCEDURE: sp_GetOrderDetails
-- Demonstrates: Stored procedures for encapsulation
-- ===========================
CREATE PROCEDURE sp_GetOrderDetails
    @OrderID INT
AS
BEGIN
    -- Select order header with customer details
    SELECT
        o.OrderID,
        o.OrderDate,
        o.Status,
        o.TotalAmount,
        c.FirstName,
        c.LastName,
        c.Email,
        c.Phone,
        c.City
    FROM Orders o
    INNER JOIN Customers c ON o.CustomerID = c.CustomerID
    WHERE o.OrderID = @OrderID;

    -- Select order items with product details
    SELECT
        oi.OrderItemID,
        oi.ProductID,
        p.ProductName,
        oi.Quantity,
        oi.UnitPrice,
        oi.LineTotal
    FROM OrderItems oi
    INNER JOIN Products p ON oi.ProductID = p.ProductID
    WHERE oi.OrderID = @OrderID;
END;
GO

-- ===========================
-- STORED PROCEDURE: sp_SearchCustomers
-- Demonstrates: Parameterized queries for safety
-- ===========================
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
        Country,
        CreatedDate
    FROM Customers
    WHERE
        FirstName LIKE '%' + @SearchTerm + '%' OR
        LastName LIKE '%' + @SearchTerm + '%' OR
        Email LIKE '%' + @SearchTerm + '%' OR
        City LIKE '%' + @SearchTerm + '%'
    ORDER BY LastName, FirstName;
END;
GO

-- ===========================
-- STORED PROCEDURE: sp_GetSalesReport
-- Demonstrates: Complex queries with aggregates
-- ===========================
CREATE PROCEDURE sp_GetSalesReport
    @StartDate DATETIME,
    @EndDate DATETIME
AS
BEGIN
    SELECT
        c.CustomerID,
        c.FirstName + ' ' + c.LastName AS CustomerName,
        COUNT(o.OrderID) AS OrderCount,
        SUM(o.TotalAmount) AS TotalSales,
        AVG(o.TotalAmount) AS AvgOrderValue,
        MAX(o.OrderDate) AS LastOrderDate
    FROM Customers c
    INNER JOIN Orders o ON c.CustomerID = o.CustomerID
    WHERE o.OrderDate BETWEEN @StartDate AND @EndDate
    GROUP BY c.CustomerID, c.FirstName, c.LastName
    HAVING COUNT(o.OrderID) > 0
    ORDER BY TotalSales DESC;
END;
GO

-- ===========================
-- SAMPLE QUERIES TO DEMONSTRATE SQL CONCEPTS
-- ===========================

-- 1. BASIC SELECT with WHERE clause
-- Find all customers from USA
-- SELECT * FROM Customers WHERE Country = 'USA';

-- 2. ORDER BY - Sort customers by last name
-- SELECT FirstName, LastName, City FROM Customers ORDER BY LastName, FirstName;

-- 3. AGGREGATE FUNCTIONS - Get sales statistics
-- SELECT
--     COUNT(*) AS TotalOrders,
--     SUM(TotalAmount) AS TotalRevenue,
--     AVG(TotalAmount) AS AverageOrderValue,
--     MIN(TotalAmount) AS MinimumOrder,
--     MAX(TotalAmount) AS MaximumOrder
-- FROM Orders;

-- 4. GROUP BY & HAVING - Products with high sales
-- SELECT
--     p.ProductName,
--     COUNT(oi.OrderItemID) AS UnitsSold,
--     SUM(oi.LineTotal) AS Revenue
-- FROM Products p
-- LEFT JOIN OrderItems oi ON p.ProductID = oi.ProductID
-- GROUP BY p.ProductID, p.ProductName
-- HAVING SUM(oi.LineTotal) > 500
-- ORDER BY Revenue DESC;

-- 5. INNER JOIN - Get orders with customer and product info
-- SELECT
--     o.OrderID,
--     c.FirstName + ' ' + c.LastName AS CustomerName,
--     p.ProductName,
--     oi.Quantity,
--     oi.LineTotal
-- FROM Orders o
-- INNER JOIN Customers c ON o.CustomerID = c.CustomerID
-- INNER JOIN OrderItems oi ON o.OrderID = oi.OrderID
-- INNER JOIN Products p ON oi.ProductID = p.ProductID;

-- 6. LEFT JOIN - All customers with their order count (even those with no orders)
-- SELECT
--     c.CustomerID,
--     c.FirstName,
--     c.LastName,
--     COUNT(o.OrderID) AS OrderCount
-- FROM Customers c
-- LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
-- GROUP BY c.CustomerID, c.FirstName, c.LastName;

-- 7. RIGHT JOIN - All products with their sales info
-- SELECT
--     p.ProductID,
--     p.ProductName,
--     COUNT(oi.OrderItemID) AS TimesPurchased
-- FROM OrderItems oi
-- RIGHT JOIN Products p ON oi.ProductID = p.ProductID
-- GROUP BY p.ProductID, p.ProductName;

-- 8. SUBQUERY - Find customers who spent more than average
-- SELECT
--     CustomerID,
--     FirstName,
--     LastName
-- FROM Customers
-- WHERE CustomerID IN (
--     SELECT CustomerID
--     FROM Orders
--     GROUP BY CustomerID
--     HAVING SUM(TotalAmount) > (SELECT AVG(TotalAmount) FROM Orders)
-- );
