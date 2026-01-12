# QUICK START GUIDE

## ⚡ Get Running in 5 Minutes

### 1. Prerequisites Check

```bash
python --version          # Should be 3.8+
pip --version            # Should exist
```

### 2. Install ODBC Driver

**Windows:**

- Download: https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server
- Run installer

**Mac/Linux:**

```bash
brew install odbc-driver-mssql  # macOS
```

### 3. Install Python Packages

```bash
cd ms-sql-web-app
pip install -r requirements.txt
```

### 4. Create Database

**Option A - Using SSMS (Easiest):**

1. Open SQL Server Management Studio
2. Connect to your SQL Server
3. File → Open → Select `database/schema.sql`
4. Press F5 to execute

**Option B - Using Command Line:**

```bash
sqlcmd -S localhost -U sa -P YourPassword -i database/schema.sql
```

### 5. Configure Connection

Edit `backend/app.py` (around line 20):

```python
DB_CONFIG = {
    'server': 'localhost',           # Your server
    'database': 'SalesManagementDB', # Database name
    'uid': 'sa',                     # Your username
    'pwd': 'Your_Password_123',      # Your password
    'driver': '{ODBC Driver 17 for SQL Server}',
}
```

### 6. Run Application

```bash
cd backend
python app.py
```

### 7. Open in Browser

```
http://localhost:5000
```

---

## 🧭 Where to Find Things

| Feature             | Location                            | URL                               |
| ------------------- | ----------------------------------- | --------------------------------- |
| **Dashboard**       | `frontend/templates/index.html`     | `http://localhost:5000/`          |
| **Customers**       | `frontend/templates/customers.html` | `http://localhost:5000/customers` |
| **Products**        | `frontend/templates/products.html`  | `http://localhost:5000/products`  |
| **Orders**          | `frontend/templates/orders.html`    | `http://localhost:5000/orders`    |
| **Analytics**       | `frontend/templates/analytics.html` | `http://localhost:5000/analytics` |
| **Database Schema** | `database/schema.sql`               | -                                 |
| **SQL Examples**    | `database/SQL_QUERY_EXAMPLES.md`    | -                                 |
| **API Code**        | `backend/app.py`                    | -                                 |
| **Styling**         | `frontend/static/style.css`         | -                                 |

---

## 🔍 What to Explore

### 1. **Backend API** (`backend/app.py`)

Look for these functions to understand SQL usage:

- `get_customers()` - SELECT with ORDER BY
- `create_customer()` - INSERT with parameterized query
- `search_customers()` - LIKE operator & stored procedure
- `get_top_customers()` - GROUP BY, HAVING, aggregate functions
- `get_product_sales()` - LEFT JOIN, complex aggregation
- `get_sales_summary()` - Multiple aggregate functions

### 2. **Database Schema** (`database/schema.sql`)

Demonstrates:

- Table creation with relationships (lines 8-66)
- Indexes for performance (lines 68-85)
- Sample data insertion (lines 87-125)
- VIEW creation (lines 127-157)
- Stored procedures (lines 159-205)
- Commented example queries (lines 207-287)

### 3. **SQL Examples** (`database/SQL_QUERY_EXAMPLES.md`)

Copy-paste ready examples of:

- SELECT queries
- INSERT/UPDATE/DELETE operations
- GROUP BY and HAVING
- All types of JOINs
- Subqueries
- Window functions

---

## 🎯 Key Concepts to Learn

1. **CRUD Operations**

   - Create new records (POST to /api/customers)
   - Read records (GET from /api/customers)
   - Update existing data (PUT to /api/customers/<id>)
   - Delete records (DELETE from /api/customers/<id>)

2. **Complex Queries**

   - Multi-table JOINs (OrderItems → Orders → Customers)
   - Aggregate functions (COUNT, SUM, AVG)
   - GROUP BY analysis by category, date, etc.

3. **Safety Features**

   - All queries use parameterized format (?)
   - Input validation on frontend
   - Error handling in backend

4. **Performance**
   - Indexes on frequently searched columns
   - Views for pre-computed aggregations
   - Stored procedures for complex logic

---

## ❓ Common Questions

**Q: Where is the sample data?**
A: It's automatically created when you run `schema.sql`. Check tables in SSMS.

**Q: How do I reset the database?**
A: Re-run `schema.sql` (deletes and recreates everything).

**Q: Can I use a cloud database?**
A: Yes! Update `server` in DB_CONFIG to your Azure SQL Database hostname.

**Q: How do I add a new field to the database?**
A: Modify the CREATE TABLE statement in `schema.sql` and re-run it, or use:

```sql
ALTER TABLE Customers ADD NewField NVARCHAR(50);
```

**Q: What if I get "Login failed"?**
A: Check your username/password in SSMS, then update DB_CONFIG in app.py.

---

## 📚 Next Steps

1. ✅ Get the application running (you just did this!)
2. 📊 Explore the Dashboard to see real data
3. 👥 Play with Customer CRUD operations
4. 🛍️ Create orders and see aggregation in Analytics
5. 📖 Read `database/SQL_QUERY_EXAMPLES.md` for deep understanding
6. 🔧 Modify queries in `backend/app.py` and test changes
7. 🎓 Use this as a template for your own projects

---

## 📞 Troubleshooting Quick Links

| Problem                     | Solution                              |
| --------------------------- | ------------------------------------- |
| Can't connect to SQL Server | Check server name, username, password |
| ODBC Driver not found       | Install from Microsoft website        |
| Port 5000 in use            | Change port in `app.py` last line     |
| Module not found error      | Run `pip install -r requirements.txt` |
| Tables not created          | Re-run `database/schema.sql` in SSMS  |

---

**You're all set! Start exploring the application now! 🚀**
