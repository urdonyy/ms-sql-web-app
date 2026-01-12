# Configuration Guide

## Database Connection Configuration

### 1. Locate the Configuration Section

Edit the file: `backend/app.py`

Find the `DB_CONFIG` dictionary (around line 20):

```python
DB_CONFIG = {
    'server': 'localhost',
    'database': 'SalesManagementDB',
    'uid': 'sa',
    'pwd': 'Your_Password_123',
    'driver': '{ODBC Driver 17 for SQL Server}',
}
```

---

## 2. Configuration Options

### Option A: Local SQL Server (Default)

**Best for:** Local development on Windows

```python
DB_CONFIG = {
    'server': 'localhost',
    'database': 'SalesManagementDB',
    'uid': 'sa',
    'pwd': 'your_sa_password',
    'driver': '{ODBC Driver 17 for SQL Server}',
}
```

### Option B: SQL Server Express (Named Instance)

**Best for:** Local SQL Server Express Edition

First, find your SQL Server instance name:

1. Open **SQL Server Configuration Manager**
2. Look under "SQL Server Services"
3. Your instance name appears like: `DESKTOP-ABC123\SQLEXPRESS`

```python
DB_CONFIG = {
    'server': 'DESKTOP-ABC123\\SQLEXPRESS',  # Note: double backslash
    'database': 'SalesManagementDB',
    'uid': 'sa',
    'pwd': 'your_sa_password',
    'driver': '{ODBC Driver 17 for SQL Server}',
}
```

### Option C: Azure SQL Database (Cloud)

**Best for:** Cloud-based deployment

Get credentials from Azure Portal:

```python
DB_CONFIG = {
    'server': 'yourserver.database.windows.net',
    'database': 'SalesManagementDB',
    'uid': 'username@servername',
    'pwd': 'YourAzurePassword123!',
    'driver': '{ODBC Driver 17 for SQL Server}',
}
```

### Option D: Named Instance on Remote Server

**Best for:** Enterprise SQL Server instances

```python
DB_CONFIG = {
    'server': 'servername.domain.com\\INSTANCENAME',
    'database': 'SalesManagementDB',
    'uid': 'domain\\username',
    'pwd': 'your_domain_password',
    'driver': '{ODBC Driver 17 for SQL Server}',
}
```

### Option E: Windows Authentication (No Password)

**Best for:** Domain-joined computers with SQL Server

```python
DB_CONFIG = {
    'server': 'localhost',
    'database': 'SalesManagementDB',
    'driver': '{ODBC Driver 17 for SQL Server}',
    'Trusted_Connection': 'yes',
}
# Note: No uid/pwd needed with Windows authentication
```

---

## 3. Configuration Parameters Explained

| Parameter  | Purpose                         | Example                                 |
| ---------- | ------------------------------- | --------------------------------------- |
| `server`   | SQL Server instance address     | `localhost`, `IP.Address`, `server.com` |
| `database` | Database name                   | `SalesManagementDB`                     |
| `uid`      | Username for SQL authentication | `sa`, `username`                        |
| `pwd`      | Password for the username       | Your SQL password                       |
| `driver`   | ODBC driver name                | `{ODBC Driver 17 for SQL Server}`       |

---

## 4. How to Find Your Server Name

### Windows

**Method 1: SQL Server Management Studio**

1. Open SSMS
2. Connection dialog shows server name in top field

**Method 2: Command Line**

```cmd
sqlcmd -L
```

Lists all available SQL Server instances

**Method 3: SQL Server Configuration Manager**

1. Open SQL Server Configuration Manager
2. Navigate to: SQL Server Services
3. Your instance appears as "SQL Server (INSTANCENAME)"

### Linux/Mac

**Method 1: Connection Test**

```bash
sqlcmd -S hostname -U username
```

**Method 2: Network Hostname**

```bash
hostname  # Get your computer name
```

---

## 5. Troubleshooting Connection Issues

### Error: "Connection to database failed"

**Step 1:** Verify SQL Server is running

```
Windows:
- Open Services (services.msc)
- Look for "SQL Server (MSSQLSERVER)" or "(SQLEXPRESS)"
- Status should be "Running"

Or use PowerShell:
Get-Service MSSQLSERVER | Select-Object Status
```

**Step 2:** Verify ODBC Driver

```
Windows:
- Control Panel → Programs → Programs and Features
- Look for "ODBC Driver 17 for SQL Server"
- If not found, download from Microsoft

Linux:
sudo apt-get install odbc-driver-17-for-sql-server

Mac:
brew install odbc-driver-mssql
```

**Step 3:** Test connection with sqlcmd

```
sqlcmd -S localhost -U sa -P YourPassword
```

If this works, the issue is in your app.py configuration.

### Error: "Login failed for user 'sa'"

**Solution 1:** Reset SA password in SSMS

1. Open SSMS
2. Right-click Server → Properties
3. Security tab
4. Change SA password

**Solution 2:** Use a different user

- Create a new SQL Server user
- Grant it necessary permissions
- Update DB_CONFIG with new credentials

### Error: "ODBC Driver not found"

**Windows:**

- Download ODBC Driver 17 from Microsoft
- Run installer
- Restart Python application

**Try alternative driver names:**

```python
# Instead of:
'driver': '{ODBC Driver 17 for SQL Server}',

# Try:
'driver': '{ODBC Driver 18 for SQL Server}',
# or
'driver': '{SQL Server}',
# or
'driver': '{SQL Server Native Client 11.0}',
```

### Error: "Cannot connect to 'localhost'"

**Try alternatives:**

```python
'server': '127.0.0.1',      # Use IP instead of hostname
'server': '.',               # Use dot for default instance
'server': '(local)',         # Alternative for localhost
```

---

## 6. Environment Variable Configuration (Recommended for Production)

Instead of hardcoding credentials, use environment variables:

**Step 1:** Create .env file (or set system environment variables)

```bash
# .env file
DB_SERVER=localhost
DB_DATABASE=SalesManagementDB
DB_USER=sa
DB_PASSWORD=your_password
DB_DRIVER={ODBC Driver 17 for SQL Server}
```

**Step 2:** Modify app.py to read environment variables

```python
import os
from dotenv import load_dotenv

load_dotenv()  # Requires: pip install python-dotenv

DB_CONFIG = {
    'server': os.getenv('DB_SERVER', 'localhost'),
    'database': os.getenv('DB_DATABASE', 'SalesManagementDB'),
    'uid': os.getenv('DB_USER', 'sa'),
    'pwd': os.getenv('DB_PASSWORD'),
    'driver': os.getenv('DB_DRIVER', '{ODBC Driver 17 for SQL Server}'),
}
```

**Step 3:** Add .env to .gitignore

```
# .gitignore
.env
*.pyc
__pycache__/
```

**Benefits:**

- ✅ Credentials not in source code
- ✅ Different configs for dev/prod
- ✅ Easy to share code without exposing secrets
- ✅ Production-ready approach

---

## 7. Verify Configuration Works

After updating DB_CONFIG, test the connection:

**Method 1: Using sqlcmd**

```bash
sqlcmd -S localhost -U sa -P YourPassword -d SalesManagementDB
1> SELECT @@version
2> GO
```

**Method 2: Run a simple test in Python**

Create a file `test_connection.py`:

```python
import pyodbc

DB_CONFIG = {
    'server': 'localhost',
    'database': 'SalesManagementDB',
    'uid': 'sa',
    'pwd': 'Your_Password_123',
    'driver': '{ODBC Driver 17 for SQL Server}',
}

try:
    connection_string = (
        f"Driver={DB_CONFIG['driver']};"
        f"Server={DB_CONFIG['server']};"
        f"Database={DB_CONFIG['database']};"
        f"UID={DB_CONFIG['uid']};"
        f"PWD={DB_CONFIG['pwd']};"
    )
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Customers")
    count = cursor.fetchone()[0]
    print(f"✓ Connection successful! Found {count} customers in database.")
    cursor.close()
    conn.close()
except Exception as e:
    print(f"✗ Connection failed: {str(e)}")
```

Run it:

```bash
python test_connection.py
```

---

## 8. Performance Configuration

### Connection Pooling (Advanced)

For production, consider connection pooling:

```python
# Install: pip install pyodbc-pool
from pyodbcpool import ConnectionPool

pool = ConnectionPool(
    connection_string,
    min_size=5,
    max_size=20,
    timeout=30
)

def get_db_connection():
    return pool.get_connection()
```

### Timeout Settings

For slow networks or large queries:

```python
DB_CONFIG = {
    'server': 'localhost',
    'database': 'SalesManagementDB',
    'uid': 'sa',
    'pwd': 'Your_Password_123',
    'driver': '{ODBC Driver 17 for SQL Server}',
    'timeout': 30,  # Connection timeout in seconds
}

# Or in connection string:
connection_string += 'Connection Timeout=30;'
```

---

## 9. Multi-Environment Configuration

For development, staging, and production:

```python
import os

ENVIRONMENT = os.getenv('ENVIRONMENT', 'development')

DB_CONFIGS = {
    'development': {
        'server': 'localhost',
        'database': 'SalesManagementDB_DEV',
        'uid': 'sa',
        'pwd': 'dev_password',
        'driver': '{ODBC Driver 17 for SQL Server}',
    },
    'staging': {
        'server': 'staging-sql.company.com',
        'database': 'SalesManagementDB_STAGING',
        'uid': 'staging_user',
        'pwd': os.getenv('STAGING_DB_PASSWORD'),
        'driver': '{ODBC Driver 17 for SQL Server}',
    },
    'production': {
        'server': 'prod-sql.company.com',
        'database': 'SalesManagementDB',
        'uid': 'prod_user',
        'pwd': os.getenv('PROD_DB_PASSWORD'),
        'driver': '{ODBC Driver 17 for SQL Server}',
    }
}

DB_CONFIG = DB_CONFIGS[ENVIRONMENT]
```

Usage:

```bash
# Development (default)
python app.py

# Staging
set ENVIRONMENT=staging
python app.py

# Production
set ENVIRONMENT=production
python app.py
```

---

## 10. Common Configuration Mistakes

❌ **Mistake 1:** Single backslash in server name

```python
# Wrong:
'server': 'DESKTOP-ABC123\SQLEXPRESS'

# Correct:
'server': 'DESKTOP-ABC123\\SQLEXPRESS'
```

❌ **Mistake 2:** Wrong driver name

```python
# Wrong:
'driver': 'ODBC Driver 17 for SQL Server'

# Correct:
'driver': '{ODBC Driver 17 for SQL Server}'
```

❌ **Mistake 3:** Credentials in source code

```python
# Wrong for production:
'pwd': 'My_Real_Password_123'

# Correct:
'pwd': os.getenv('DB_PASSWORD')
```

❌ **Mistake 4:** Not creating database first

```
# Before running app, create database:
1. Run database/schema.sql in SSMS
2. Verify tables exist
3. Then start Flask app
```

---

## 11. Security Best Practices

1. **Never commit credentials to Git**

   ```bash
   echo ".env" >> .gitignore
   ```

2. **Use strong passwords**

   - 12+ characters
   - Mix uppercase, lowercase, numbers, symbols

3. **Limit user permissions**

   - SQL Server user needs only necessary permissions
   - Use database role membership

4. **Use environment variables in production**

   ```python
   'pwd': os.getenv('DB_PASSWORD')
   ```

5. **Rotate passwords periodically**

   - Update in SQL Server
   - Update in environment variables

6. **Use connection encryption (Azure SQL)**
   ```python
   connection_string += 'Encrypt=yes;TrustServerCertificate=no;'
   ```

---

## Quick Reference

### Connection String Components

```
Driver={ODBC Driver 17 for SQL Server}
Server=localhost
Database=SalesManagementDB
UID=sa
PWD=password
Encrypt=no
TrustServerCertificate=no
Connection Timeout=30
```

### Required ODBC Versions

- **ODBC Driver 17** - SQL Server 2012+
- **ODBC Driver 18** - SQL Server 2016+
- **ODBC Driver 13.1** - Older systems

Check installed version:

```bash
# Windows
odbcconf /q /a {REGSVR "C:\Windows\System32\msodbcsql17.dll"}

# Get list
Get-OdbcDriver -Name "ODBC*"
```

---

**Configuration ready? Now run the application!**

```bash
cd backend
python app.py
```

Then visit: `http://localhost:5000`
