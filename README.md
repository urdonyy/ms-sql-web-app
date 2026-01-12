# MS SQL Server Web Application - Installation and Setup Guide

A comprehensive full-stack web application demonstrating practical use of Microsoft SQL Server queries, including CRUD operations, complex JOINs, aggregate functions, stored procedures, views, and more.

NOTE: THIS IS FULLY VIBE CODED FULL STACK WEB APPLICATION !! THIS IS ONLY USE FOR EDUCATIONAL PURPOSES TO DEMONSTRATE DIFFERENT TYPES OF SQL QUERIES.

## 📋 Table of Contents

1. [Project Structure](#project-structure)
2. [System Requirements](#system-requirements)
3. [Installation Steps](#installation-steps)
4. [Configuration](#configuration)
5. [Running the Application](#running-the-application)
6. [Database Concepts Demonstrated](#database-concepts-demonstrated)
7. [Application Features](#application-features)
8. [API Endpoints](#api-endpoints)
9. [Troubleshooting](#troubleshooting)

---

## 📁 Project Structure

```
ms-sql-web-app/
├── backend/
│   ├── app.py                 # Flask application with API endpoints
│   └── requirements.txt        # Python dependencies
├── frontend/
│   ├── templates/             # HTML pages
│   │   ├── index.html        # Dashboard
│   │   ├── customers.html    # Customer management
│   │   ├── products.html     # Product management
│   │   ├── orders.html       # Order management
│   │   └── analytics.html    # Analytics and reports
│   └── static/
│       └── style.css         # Styling
├── database/
│   └── schema.sql            # Database schema and sample data
└── README.md                  # This file
```

---

## 🖥️ System Requirements

### Software Requirements

- **Python:** 3.8 or higher
- **Microsoft SQL Server:** 2019 or later (Express, Developer, or Enterprise)
- **SQL Server Management Studio (SSMS):** Optional but recommended
- **Web Browser:** Modern browser (Chrome, Firefox, Edge, Safari)

### Hardware Requirements

- **Minimum:** 4GB RAM, 500MB free disk space
- **Recommended:** 8GB RAM, 1GB free disk space

---

## 🚀 Installation Steps

### Step 1: Install Python Dependencies

Navigate to the project directory and install required packages:

```bash
cd ms-sql-web-app
pip install -r requirements.txt
```

**Key Dependencies:**

- `Flask` - Web framework
- `pyodbc` - SQL Server database driver
- `Werkzeug` - WSGI utilities

### Step 2: Install ODBC Driver

The application uses ODBC Driver 17 for SQL Server. Install it based on your OS:

**Windows:**

- Download from: https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server
- Run the installer and follow prompts

**macOS/Linux:**

```bash
# macOS with Homebrew
brew install odbc-driver-mssql

# Linux (Ubuntu/Debian)
sudo apt-get install odbc-driver-17-for-sql-server
```

### Step 3: Create the Database

#### Using SQL Server Management Studio (SSMS):

1. Open SSMS
2. Connect to your SQL Server instance
3. Open `database/schema.sql`
4. Execute the entire script (Press F5)

#### Using Command Line:

```bash
sqlcmd -S localhost -U sa -P YourPassword -i database/schema.sql
```

**Note:** Replace `YourPassword` with your SQL Server `sa` password.

---

## ⚙️ Configuration

### Database Configuration

Edit `backend/app.py` and update the `DB_CONFIG` dictionary (around line 20):

```python
DB_CONFIG = {
    'server': 'localhost',              # Your SQL Server instance name
    'database': 'SalesManagementDB',    # Database name
    'uid': 'sa',                        # SQL Server username
    'pwd': 'Your_Password_123',         # SQL Server password
    'driver': '{ODBC Driver 17 for SQL Server}',
}
```

### Example Configurations:

**Local SQL Server (Default Instance):**

```python
'server': 'localhost'
```

**Local SQL Server Express (Named Instance):**

```python
'server': 'DESKTOP-XXXXX\\SQLEXPRESS'  # Get instance name from SQL Server Configuration Manager
```

**Remote SQL Server:**

```python
'server': 'yourserver.database.windows.net'
'uid': 'username@servername'
```

---

## ▶️ Running the Application

### Start the Flask Application:

```bash
cd backend
python app.py
```

You should see output like:

```
===================================
MS SQL Server Web Application
===================================
...
 * Running on http://localhost:5000
```

### Access the Application:

Open your web browser and navigate to:

```
http://localhost:5000
```

---

## 📚 Database Concepts Demonstrated

### 1. **SELECT Queries**

- Basic SELECT with specific columns
- SELECT with WHERE clause for filtering
- SELECT with DISTINCT
- SELECT with TOP (limiting results)

**Example:**

```sql
-- Basic SELECT
SELECT CustomerID, FirstName, LastName, Email FROM Customers;

-- SELECT with WHERE
SELECT * FROM Orders WHERE Status = 'Completed';
```

### 2. **INSERT Operations**

- Single row INSERT
- INSERT with explicit column list
- Parameterized INSERT (prevents SQL injection)

**Example:**

```sql
-- Parameterized INSERT (used in app)
INSERT INTO Customers (FirstName, LastName, Email, Phone, City, Country)
VALUES (?, ?, ?, ?, ?, ?)
```

### 3. **UPDATE Operations**

- UPDATE with WHERE clause
- Parameterized UPDATE for safety

**Example:**

```sql
UPDATE Customers
SET Email = ?, Phone = ?
WHERE CustomerID = ?
```

### 4. **DELETE Operations**

- DELETE with WHERE clause
- Cascading deletes (customer deletion removes related orders)

**Example:**

```sql
DELETE FROM Orders WHERE CustomerID = ?
DELETE FROM Customers WHERE CustomerID = ?
```

### 5. **WHERE Clause**

- Filtering by single and multiple conditions
- LIKE operator for text search
- Comparison operators (=, >, <, >=, <=, !=)

**Example:**

```sql
SELECT * FROM Customers
WHERE FirstName LIKE '%John%' OR City = 'New York'
```

### 6. **ORDER BY**

- Ascending (ASC) and descending (DESC) sorting
- Multi-column sorting

**Example:**

```sql
SELECT * FROM Customers
ORDER BY LastName ASC, FirstName ASC

SELECT * FROM Orders
ORDER BY OrderDate DESC
```

### 7. **GROUP BY & HAVING**

- Grouping results by one or more columns
- Filtering groups with HAVING clause
- Often used with aggregate functions

**Example:**

```sql
SELECT
    Category,
    COUNT(*) AS ProductCount,
    SUM(Price) AS TotalValue
FROM Products
GROUP BY Category
HAVING COUNT(*) > 2
```

### 8. **JOIN Operations**

#### INNER JOIN

- Returns only matching records from both tables

```sql
SELECT o.OrderID, c.FirstName, c.LastName, o.TotalAmount
FROM Orders o
INNER JOIN Customers c ON o.CustomerID = c.CustomerID
```

#### LEFT JOIN

- Returns all records from left table plus matching from right table

```sql
SELECT c.CustomerID, c.FirstName, COUNT(o.OrderID) AS OrderCount
FROM Customers c
LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
GROUP BY c.CustomerID, c.FirstName
```

#### RIGHT JOIN

- Returns all records from right table plus matching from left table

```sql
SELECT p.ProductID, p.ProductName, COUNT(oi.OrderItemID) AS TimesPurchased
FROM OrderItems oi
RIGHT JOIN Products p ON oi.ProductID = p.ProductID
```

### 9. **Subqueries**

- Nested queries within WHERE, FROM, or SELECT
- Used for complex filtering and aggregation

**Example:**

```sql
-- Find customers who spent more than average
SELECT CustomerID, FirstName, LastName
FROM Customers
WHERE CustomerID IN (
    SELECT CustomerID FROM Orders
    GROUP BY CustomerID
    HAVING SUM(TotalAmount) > (SELECT AVG(TotalAmount) FROM Orders)
)
```

### 10. **Aggregate Functions**

- `COUNT(*)` - Count rows
- `SUM()` - Sum numeric values
- `AVG()` - Average value
- `MIN()` - Minimum value
- `MAX()` - Maximum value

**Example:**

```sql
SELECT
    COUNT(*) AS TotalOrders,
    SUM(TotalAmount) AS TotalRevenue,
    AVG(TotalAmount) AS AverageOrderValue,
    MIN(TotalAmount) AS MinOrder,
    MAX(TotalAmount) AS MaxOrder
FROM Orders
```

### 11. **Stored Procedures**

- Reusable parameterized queries at database level
- Encapsulates complex logic
- Better performance for frequently used queries

**Procedures in this application:**

- `sp_GetOrderDetails` - Retrieves order with items
- `sp_SearchCustomers` - Flexible customer search
- `sp_GetSalesReport` - Sales analysis by date range

**Usage Example:**

```sql
EXEC sp_GetOrderDetails @OrderID = 1
EXEC sp_SearchCustomers @SearchTerm = 'John'
```

### 12. **Views**

- Virtual tables based on SELECT queries
- Pre-computed aggregations
- Simplify complex queries

**Views in this application:**

- `CustomerOrderSummary` - Customer statistics
- `ProductSalesAnalytics` - Product performance metrics

**Usage:**

```sql
SELECT * FROM CustomerOrderSummary WHERE TotalOrders > 0
```

### 13. **Indexes**

- Speed up data retrieval
- Used on frequently searched columns
- Trade-off: faster reads, slower writes

**Indexes created:**

- Email index on Customers table
- ProductName index on Products table
- CustomerID index on Orders table
- OrderDate index on Orders table

### 14. **Parameterized Queries (SQL Injection Prevention)**

All queries use parameter binding (`?`) to prevent SQL injection:

```python
# Secure - uses parameterized query
query = "SELECT * FROM Customers WHERE CustomerID = ?"
cursor.execute(query, (customer_id,))

# NEVER DO THIS - vulnerable to SQL injection
query = f"SELECT * FROM Customers WHERE CustomerID = {customer_id}"  # Bad!
```

---

## 🎯 Application Features

### Dashboard

- Real-time sales statistics
- Top customers list
- Best-selling products
- Visual summary cards

### Customer Management

- List all customers
- Search customers by name, email, or city
- Add new customer
- Edit customer details
- Delete customer (with cascading delete)

### Product Management

- List all products
- Search products
- Add new product
- Edit product information
- Delete product
- Stock tracking with visual indicators

### Order Management

- List all orders with customer details
- Create new order with multiple items
- View detailed order information
- Update order status (Pending → Processing → Completed)
- Automatic total calculation

### Analytics & Reports

- **Category Performance:** Revenue and units by product category
- **Sales by Date:** Daily sales trends and metrics
- **Customer Analytics:** Spending patterns and order frequency
- **Aggregate Metrics:** COUNT, SUM, AVG, MIN, MAX calculations
- **GROUP BY Analysis:** Sales grouped by various dimensions

---

## 🔌 API Endpoints

### Customer Endpoints

```
GET    /api/customers              - List all customers
GET    /api/customers/<id>         - Get customer by ID
POST   /api/customers              - Create new customer
PUT    /api/customers/<id>         - Update customer
DELETE /api/customers/<id>         - Delete customer
GET    /api/customers/search?q=... - Search customers
```

### Product Endpoints

```
GET    /api/products               - List all products
GET    /api/products/<id>          - Get product by ID
POST   /api/products               - Create new product
PUT    /api/products/<id>          - Update product
DELETE /api/products/<id>          - Delete product
```

### Order Endpoints

```
GET    /api/orders                 - List all orders
GET    /api/orders/<id>            - Get order details with items
POST   /api/orders                 - Create new order
PUT    /api/orders/<id>            - Update order status
```

### Analytics Endpoints

```
GET    /api/analytics/sales-summary      - Overall sales metrics
GET    /api/analytics/top-customers      - Top 10 customers by spending
GET    /api/analytics/product-sales      - Top 10 products by revenue
GET    /api/analytics/customer-summary   - Customer analytics (from VIEW)
GET    /api/analytics/category-breakdown - Sales by product category
GET    /api/analytics/sales-by-date      - Daily sales trends
```

---

## 🐛 Troubleshooting

### Issue: "Connection to database failed"

**Solution:**

1. Verify SQL Server is running

   ```bash
   # Windows: Open Services and check SQL Server status
   # Or use PowerShell:
   Get-Service MSSQLSERVER | Select-Object Status
   ```

2. Check connection string in `app.py`
3. Verify credentials (username and password)
4. Test connection with SSMS

### Issue: "ODBC Driver 17 for SQL Server not found"

**Solution:**

1. Install ODBC driver from Microsoft (see Installation Step 2)
2. Update driver name in `DB_CONFIG` if using different version
3. Restart Python application after installation

### Issue: "Cannot connect to 'localhost'"

**Try:**

- `127.0.0.1` instead of `localhost`
- `.` (dot) for default instance
- `DESKTOP-COMPUTERNAME\SQLEXPRESS` for Express edition

### Issue: "Login failed for user 'sa'"

**Solution:**

1. Verify SQL Server authentication is enabled
2. Reset sa password in SSMS or SQL Server Configuration Manager
3. Update password in `DB_CONFIG`

### Issue: "Database already exists"

**Solution:**

- Uncomment the `CREATE DATABASE IF NOT EXISTS` line becomes `CREATE DATABASE`
- Or drop existing database first:
  ```sql
  DROP DATABASE SalesManagementDB;
  ```

### Issue: Tables not created

**Solution:**

1. Verify schema.sql executed without errors
2. Check if database was actually created:
   ```sql
   SELECT name FROM sys.databases WHERE name = 'SalesManagementDB'
   ```
3. Re-run schema.sql

### Issue: Port 5000 already in use

**Solution:**
Change the port in `app.py`:

```python
app.run(debug=True, host='localhost', port=5001)  # Use different port
```

---

## 📖 Learning Resources

### SQL Server Concepts

- [Microsoft SQL Server Documentation](https://learn.microsoft.com/en-us/sql/sql-server/)
- [SQL Server Management Studio](https://learn.microsoft.com/en-us/sql/ssms/)
- [T-SQL Reference](https://learn.microsoft.com/en-us/sql/t-sql/language-reference)

### Python/Flask

- [Flask Documentation](https://flask.palletsprojects.com/)
- [pyodbc Documentation](https://github.com/mkleehammer/pyodbc/wiki)

---

## 🔐 Security Notes

**Important for Production:**

1. Never hardcode credentials in source code
2. Use environment variables for sensitive data:

   ```python
   import os
   DB_CONFIG = {
       'server': os.getenv('DB_SERVER'),
       'uid': os.getenv('DB_USER'),
       'pwd': os.getenv('DB_PASSWORD'),
   }
   ```

3. Always use parameterized queries (this app does)
4. Implement proper authentication and authorization
5. Enable HTTPS in production
6. Use strong passwords for SQL Server
7. Limit database permissions based on principle of least privilege

---

## 📝 Sample Data

The database comes pre-loaded with:

- 8 sample customers
- 8 sample products across different categories
- 8 sample orders with multiple order items

You can clear and reload sample data by re-running the schema.sql file.

---

## 🎓 Practice Exercises

1. **Add a Reviews table** with ratings and comments
2. **Create a Discounts table** and implement discount codes
3. **Add inventory tracking** with stock movements log
4. **Implement user authentication** for the web interface
5. **Add email notifications** when orders are placed
6. **Create a dashboard widget** for monthly sales trends
7. **Add product ratings** from customer reviews
8. **Implement order filtering** by date range and status

---

## 📞 Support & Questions

For issues or questions:

1. Check the Troubleshooting section above
2. Review the SQL queries in `database/schema.sql` comments
3. Check Flask error messages in the terminal
4. Enable debug logging in `app.py`: `logger.setLevel(logging.DEBUG)`

---

## 📄 License

This project is provided as-is for educational purposes.

---

**Happy Learning! 🚀**

Start by exploring the database schema in `database/schema.sql` to understand the table relationships, then navigate through the application to see how each SQL concept is applied in practice.
