"""
MS SQL Server Web Application - Flask Backend
Demonstrates practical usage of SQL Server queries in a full-stack application
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import pyodbc
import logging
from functools import wraps

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configure Flask to use frontend folder for templates and static files
import os
template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend', 'templates'))
static_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'frontend', 'static'))

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
app.secret_key = 'your-secret-key-change-in-production'

# ===========================
# DATABASE CONNECTION CONFIGURATION
# ===========================
# IMPORTANT: Update these connection parameters for your environment

DB_CONFIG = {
    'server': 'DON\\SQLEXPRESS',
    'database': 'SalesManagementDB',
    'driver': '{ODBC Driver 17 for SQL Server}',
    'Trusted_Connection': 'yes',  # Use Windows Authentication
}

def get_db_connection():
    """
    Establishes connection to MS SQL Server database
    
    Demonstrates:
    - Connection pooling concept
    - Error handling for database connections
    """
    try:
        connection_string = (
            f"Driver={DB_CONFIG['driver']};"
            f"Server={DB_CONFIG['server']};"
            f"Database={DB_CONFIG['database']};"
            f"Trusted_Connection=yes;"
        )
        conn = pyodbc.connect(connection_string)
        conn.autocommit = False  # Use transactions for data integrity
        return conn
    except pyodbc.Error as e:
        logger.error(f"Database connection error: {str(e)}")
        raise Exception("Failed to connect to database. Please check your configuration.")

def execute_query(query, params=None, fetch_all=True):
    """
    Safely executes parameterized SQL queries
    
    Demonstrates:
    - Parameterized queries (preventing SQL injection)
    - Proper error handling
    - Resource cleanup with context managers
    
    Args:
        query: SQL query string with ? placeholders
        params: Tuple of parameters to bind
        fetch_all: Boolean to fetch all or just one result
    
    Returns:
        Query result or None if error occurs
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        # Commit for INSERT, UPDATE, DELETE operations
        if query.strip().upper().startswith(('INSERT', 'UPDATE', 'DELETE')):
            conn.commit()
            return cursor.rowcount  # Return affected rows count
        
        # Fetch results for SELECT operations
        if fetch_all:
            results = cursor.fetchall()
        else:
            results = cursor.fetchone()
        
        cursor.close()
        conn.close()
        return results
    
    except pyodbc.Error as e:
        logger.error(f"Database query error: {str(e)}")
        raise Exception(f"Database error: {str(e)}")

def dict_from_row(row, cursor):
    """
    Converts database row to dictionary for JSON serialization
    """
    if row is None:
        return None
    
    return {
        description[0]: value
        for description, value in zip(cursor.description, row)
    }

def rows_to_dicts(rows, cursor):
    """
    Converts multiple database rows to list of dictionaries
    """
    return [
        dict(zip([description[0] for description in cursor.description], row))
        for row in rows
    ]

# ===========================
# CUSTOMER ROUTES (CRUD Operations)
# ===========================

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/customers')
def customers_page():
    """Customers management page"""
    return render_template('customers.html')

@app.route('/api/customers', methods=['GET'])
def get_customers():
    """
    Demonstrates:
    - Basic SELECT query
    - Returning data as JSON
    """
    try:
        query = """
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
            ORDER BY LastName, FirstName
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        customers = [dict(zip(columns, row)) for row in results]
        
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'data': customers})
    
    except Exception as e:
        logger.error(f"Error fetching customers: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/customers/<int:customer_id>', methods=['GET'])
def get_customer(customer_id):
    """
    Demonstrates:
    - Parameterized SELECT with WHERE clause
    - SQL Injection prevention
    """
    try:
        query = """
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
            WHERE CustomerID = ?
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, (customer_id,))
        
        result = cursor.fetchone()
        if result:
            columns = [description[0] for description in cursor.description]
            customer = dict(zip(columns, result))
            cursor.close()
            conn.close()
            return jsonify({'success': True, 'data': customer})
        
        cursor.close()
        conn.close()
        return jsonify({'success': False, 'error': 'Customer not found'}), 404
    
    except Exception as e:
        logger.error(f"Error fetching customer: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/customers', methods=['POST'])
def create_customer():
    """
    Demonstrates:
    - INSERT query with parameterized values
    - Data validation
    - Error handling
    """
    try:
        data = request.get_json()
        
        # Validation
        if not data.get('firstName') or not data.get('lastName'):
            return jsonify({'success': False, 'error': 'First name and last name required'}), 400
        
        query = """
            INSERT INTO Customers 
            (FirstName, LastName, Email, Phone, City, Country)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        
        params = (
            data.get('firstName'),
            data.get('lastName'),
            data.get('email'),
            data.get('phone'),
            data.get('city'),
            data.get('country')
        )
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        
        # Get the newly inserted customer ID
        cursor.execute("SELECT @@IDENTITY")
        customer_id = cursor.fetchone()[0]
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True, 
            'message': 'Customer created successfully',
            'customerID': int(customer_id)
        }), 201
    
    except Exception as e:
        logger.error(f"Error creating customer: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/customers/<int:customer_id>', methods=['PUT'])
def update_customer(customer_id):
    """
    Demonstrates:
    - UPDATE query with parameterized values
    - Checking if record exists before updating
    """
    try:
        data = request.get_json()
        
        # Validation
        if not data.get('firstName') or not data.get('lastName'):
            return jsonify({'success': False, 'error': 'First name and last name required'}), 400
        
        query = """
            UPDATE Customers
            SET FirstName = ?, LastName = ?, Email = ?, Phone = ?, City = ?, Country = ?
            WHERE CustomerID = ?
        """
        
        params = (
            data.get('firstName'),
            data.get('lastName'),
            data.get('email'),
            data.get('phone'),
            data.get('city'),
            data.get('country'),
            customer_id
        )
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        
        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({'success': False, 'error': 'Customer not found'}), 404
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Customer updated successfully'})
    
    except Exception as e:
        logger.error(f"Error updating customer: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/customers/<int:customer_id>', methods=['DELETE'])
def delete_customer(customer_id):
    """
    Demonstrates:
    - DELETE query with WHERE clause
    - Cascade handling and referential integrity
    """
    try:
        # First delete related orders
        delete_orders = "DELETE FROM Orders WHERE CustomerID = ?"
        
        # Then delete the customer
        delete_customer_query = "DELETE FROM Customers WHERE CustomerID = ?"
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Delete related orders
        cursor.execute(delete_orders, (customer_id,))
        
        # Delete customer
        cursor.execute(delete_customer_query, (customer_id,))
        
        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({'success': False, 'error': 'Customer not found'}), 404
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Customer deleted successfully'})
    
    except Exception as e:
        logger.error(f"Error deleting customer: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/customers/search', methods=['GET'])
def search_customers():
    """
    Demonstrates:
    - Parameterized search with LIKE operator
    - Calling stored procedure
    - Multiple WHERE conditions
    """
    try:
        search_term = request.args.get('q', '').strip()
        
        if not search_term:
            return get_customers()
        
        # Using stored procedure for complex search logic
        query = """
            EXEC sp_SearchCustomers @SearchTerm = ?
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, (search_term,))
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        customers = [dict(zip(columns, row)) for row in results]
        
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'data': customers})
    
    except Exception as e:
        logger.error(f"Error searching customers: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

# ===========================
# PRODUCTS ROUTES
# ===========================

@app.route('/products')
def products_page():
    """Products management page"""
    return render_template('products.html')

@app.route('/api/products', methods=['GET'])
def get_products():
    """
    Demonstrates:
    - SELECT with ORDER BY clause
    - Aggregate functions in subquery
    """
    try:
        query = """
            SELECT 
                ProductID,
                ProductName,
                Category,
                CAST(Price AS FLOAT) AS Price,
                Stock,
                CreatedDate
            FROM Products
            ORDER BY ProductName
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        products = [dict(zip(columns, row)) for row in results]
        
        logger.info(f"Products query returned {len(products)} rows")
        
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'data': products})
    
    except Exception as e:
        logger.error(f"Error fetching products: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get single product"""
    try:
        query = """
            SELECT 
                ProductID,
                ProductName,
                Category,
                CAST(Price AS FLOAT) AS Price,
                Stock,
                CreatedDate
            FROM Products
            WHERE ProductID = ?
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, (product_id,))
        
        result = cursor.fetchone()
        if result:
            columns = [description[0] for description in cursor.description]
            product = dict(zip(columns, result))
            cursor.close()
            conn.close()
            return jsonify({'success': True, 'data': product})
        
        cursor.close()
        conn.close()
        return jsonify({'success': False, 'error': 'Product not found'}), 404
    
    except Exception as e:
        logger.error(f"Error fetching product: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/products', methods=['POST'])
def create_product():
    """
    Demonstrates:
    - INSERT with validation
    - Parameterized queries
    """
    try:
        data = request.get_json()
        
        if not data.get('productName') or data.get('price') is None:
            return jsonify({'success': False, 'error': 'Product name and price required'}), 400
        
        query = """
            INSERT INTO Products 
            (ProductName, Category, Price, Stock)
            VALUES (?, ?, ?, ?)
        """
        
        params = (
            data.get('productName'),
            data.get('category'),
            float(data.get('price')),
            int(data.get('stock', 0))
        )
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        
        cursor.execute("SELECT @@IDENTITY")
        product_id = cursor.fetchone()[0]
        
        conn.commit()
        cursor.close()
        conn.close()
        
        logger.info(f"Product created: ID {product_id}")
        
        return jsonify({
            'success': True,
            'message': 'Product created successfully',
            'productID': int(product_id)
        }), 201
    
    except Exception as e:
        logger.error(f"Error creating product: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    """UPDATE product"""
    try:
        data = request.get_json()
        
        if not data.get('productName') or data.get('price') is None:
            return jsonify({'success': False, 'error': 'Product name and price required'}), 400
        
        query = """
            UPDATE Products
            SET ProductName = ?, Category = ?, Price = ?, Stock = ?
            WHERE ProductID = ?
        """
        
        params = (
            data.get('productName'),
            data.get('category'),
            float(data.get('price')),
            int(data.get('stock', 0)),
            product_id
        )
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        
        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({'success': False, 'error': 'Product not found'}), 404
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Product updated successfully'})
    
    except Exception as e:
        logger.error(f"Error updating product: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    """DELETE product"""
    try:
        # Delete related order items first
        delete_items = "DELETE FROM OrderItems WHERE ProductID = ?"
        delete_product_query = "DELETE FROM Products WHERE ProductID = ?"
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute(delete_items, (product_id,))
        cursor.execute(delete_product_query, (product_id,))
        
        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({'success': False, 'error': 'Product not found'}), 404
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Product deleted successfully'})
    
    except Exception as e:
        logger.error(f"Error deleting product: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

# ===========================
# ORDERS ROUTES
# ===========================

@app.route('/orders')
def orders_page():
    """Orders management page"""
    return render_template('orders.html')

@app.route('/api/orders', methods=['GET'])
def get_orders():
    """
    Demonstrates:
    - INNER JOIN between Orders and Customers
    - ORDER BY with multiple columns
    """
    try:
        query = """
            SELECT
                o.OrderID,
                o.OrderDate,
                o.Status,
                CAST(o.TotalAmount AS FLOAT) AS TotalAmount,
                c.CustomerID,
                c.FirstName,
                c.LastName,
                c.Email
            FROM Orders o
            INNER JOIN Customers c ON o.CustomerID = c.CustomerID
            ORDER BY o.OrderDate DESC
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        orders = [dict(zip(columns, row)) for row in results]
        
        logger.info(f"Orders query returned {len(orders)} rows")
        
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'data': orders})
    
    except Exception as e:
        logger.error(f"Error fetching orders: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/orders/<int:order_id>', methods=['GET'])
def get_order_details(order_id):
    """
    Demonstrates:
    - Calling stored procedure
    - Complex JOIN operations
    """
    try:
        query = "EXEC sp_GetOrderDetails @OrderID = ?"
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, (order_id,))
        
        # First result set: order header
        order_result = cursor.fetchone()
        if not order_result:
            cursor.close()
            conn.close()
            return jsonify({'success': False, 'error': 'Order not found'}), 404
        
        columns = [description[0] for description in cursor.description]
        order = dict(zip(columns, order_result))
        
        # Move to next result set
        cursor.nextset()
        
        # Second result set: order items
        items_results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        order['items'] = [dict(zip(columns, row)) for row in items_results]
        
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'data': order})
    
    except Exception as e:
        logger.error(f"Error fetching order details: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/orders', methods=['POST'])
def create_order():
    """
    Demonstrates:
    - INSERT with related data
    - Transaction management
    """
    try:
        data = request.get_json()
        
        if not data.get('customerID') or not data.get('items'):
            return jsonify({'success': False, 'error': 'Customer ID and items required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Calculate total amount
        total_amount = sum(item.get('quantity', 0) * item.get('unitPrice', 0) 
                          for item in data.get('items', []))
        
        # Create order
        order_query = """
            INSERT INTO Orders 
            (CustomerID, TotalAmount, Status)
            VALUES (?, ?, ?)
        """
        
        cursor.execute(order_query, (
            data.get('customerID'),
            total_amount,
            'Pending'
        ))
        
        cursor.execute("SELECT @@IDENTITY")
        order_id = cursor.fetchone()[0]
        
        # Add order items
        item_query = """
            INSERT INTO OrderItems 
            (OrderID, ProductID, Quantity, UnitPrice, LineTotal)
            VALUES (?, ?, ?, ?, ?)
        """
        
        for item in data.get('items', []):
            line_total = item.get('quantity') * item.get('unitPrice')
            cursor.execute(item_query, (
                order_id,
                item.get('productID'),
                item.get('quantity'),
                item.get('unitPrice'),
                line_total
            ))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Order created successfully',
            'orderID': int(order_id)
        }), 201
    
    except Exception as e:
        logger.error(f"Error creating order: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/orders/<int:order_id>', methods=['PUT'])
def update_order(order_id):
    """UPDATE order status"""
    try:
        data = request.get_json()
        
        if not data.get('status'):
            return jsonify({'success': False, 'error': 'Status required'}), 400
        
        query = """
            UPDATE Orders
            SET Status = ?
            WHERE OrderID = ?
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, (data.get('status'), order_id))
        
        if cursor.rowcount == 0:
            cursor.close()
            conn.close()
            return jsonify({'success': False, 'error': 'Order not found'}), 404
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Order updated successfully'})
    
    except Exception as e:
        logger.error(f"Error updating order: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

# ===========================
# ANALYTICS ROUTES
# ===========================

@app.route('/analytics')
def analytics_page():
    """Analytics and reports page"""
    return render_template('analytics.html')

@app.route('/api/analytics/sales-summary', methods=['GET'])
def get_sales_summary():
    """
    Demonstrates:
    - Aggregate functions: COUNT, SUM, AVG, MIN, MAX
    """
    try:
        # Simpler query that doesn't require JOIN
        query = """
            SELECT
                COUNT(*) AS TotalOrders,
                (SELECT COUNT(*) FROM Customers) AS TotalCustomers,
                SUM(CAST(TotalAmount AS FLOAT)) AS TotalRevenue,
                AVG(CAST(TotalAmount AS FLOAT)) AS AverageOrderValue,
                MIN(CAST(TotalAmount AS FLOAT)) AS MinimumOrder,
                MAX(CAST(TotalAmount AS FLOAT)) AS MaximumOrder
            FROM Orders
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        
        result = cursor.fetchone()
        if result:
            columns = [description[0] for description in cursor.description]
            summary = dict(zip(columns, result))
        else:
            summary = {
                'TotalOrders': 0,
                'TotalCustomers': 0,
                'TotalRevenue': 0,
                'AverageOrderValue': 0,
                'MinimumOrder': 0,
                'MaximumOrder': 0
            }
        
        cursor.close()
        conn.close()
        
        logger.info(f"Sales summary response: {summary}")
        return jsonify({'success': True, 'data': summary})
    
    except Exception as e:
        logger.error(f"Error fetching sales summary: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/analytics/top-customers', methods=['GET'])
def get_top_customers():
    """
    Demonstrates:
    - GROUP BY with aggregates
    - HAVING clause for filtering groups
    - ORDER BY with DESC
    """
    try:
        query = """
            SELECT TOP 10
                c.CustomerID,
                c.FirstName + ' ' + c.LastName AS CustomerName,
                COUNT(o.OrderID) AS TotalOrders,
                CAST(SUM(ISNULL(o.TotalAmount, 0)) AS FLOAT) AS TotalSpent,
                CAST(AVG(CAST(o.TotalAmount AS FLOAT)) AS FLOAT) AS AverageOrderValue
            FROM Customers c
            LEFT JOIN Orders o ON c.CustomerID = o.CustomerID
            GROUP BY c.CustomerID, c.FirstName, c.LastName
            HAVING COUNT(o.OrderID) > 0
            ORDER BY SUM(ISNULL(o.TotalAmount, 0)) DESC
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        customers = [dict(zip(columns, row)) for row in results]
        
        logger.info(f"Top customers returned {len(customers)} records")
        
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'data': customers})
    
    except Exception as e:
        logger.error(f"Error fetching top customers: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/analytics/product-sales', methods=['GET'])
def get_product_sales():
    """
    Demonstrates:
    - LEFT JOIN (all products, even those not sold)
    - Aggregate functions with JOIN
    - Complex grouping and sorting
    """
    try:
        query = """
            SELECT TOP 10
                p.ProductID,
                p.ProductName,
                p.Category,
                CAST(p.Price AS FLOAT) AS Price,
                COUNT(oi.OrderItemID) AS UnitsSold,
                CAST(SUM(ISNULL(oi.LineTotal, 0)) AS FLOAT) AS Revenue,
                CAST(AVG(CAST(oi.UnitPrice AS FLOAT)) AS FLOAT) AS AveragePrice
            FROM Products p
            LEFT JOIN OrderItems oi ON p.ProductID = oi.ProductID
            GROUP BY p.ProductID, p.ProductName, p.Category, p.Price
            HAVING COUNT(oi.OrderItemID) > 0
            ORDER BY SUM(ISNULL(oi.LineTotal, 0)) DESC
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        products = [dict(zip(columns, row)) for row in results]
        
        logger.info(f"Product sales returned {len(products)} records")
        
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'data': products})
    
    except Exception as e:
        logger.error(f"Error fetching product sales: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/analytics/customer-summary', methods=['GET'])
def get_customer_summary():
    """
    Demonstrates:
    - Using SQL VIEW
    - Pre-calculated aggregates
    """
    try:
        query = """
            SELECT
                CustomerID,
                FirstName,
                LastName,
                Email,
                City,
                TotalOrders,
                CAST(TotalSpent AS FLOAT) AS TotalSpent,
                CAST(AverageOrderValue AS FLOAT) AS AverageOrderValue,
                LastOrderDate
            FROM CustomerOrderSummary
            WHERE TotalOrders > 0
            ORDER BY TotalSpent DESC
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        customers = [dict(zip(columns, row)) for row in results]
        
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'data': customers})
    
    except Exception as e:
        logger.error(f"Error fetching customer summary: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/analytics/category-breakdown', methods=['GET'])
def get_category_breakdown():
    """
    Demonstrates:
    - GROUP BY with multiple columns
    - Aggregate calculations
    """
    try:
        query = """
            SELECT
                p.Category,
                COUNT(DISTINCT p.ProductID) AS ProductCount,
                COUNT(oi.OrderItemID) AS TotalUnitsSold,
                CAST(SUM(ISNULL(oi.LineTotal, 0)) AS FLOAT) AS TotalRevenue,
                CAST(AVG(CAST(p.Price AS FLOAT)) AS FLOAT) AS AverageProductPrice
            FROM Products p
            LEFT JOIN OrderItems oi ON p.ProductID = oi.ProductID
            GROUP BY p.Category
            ORDER BY TotalRevenue DESC
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        categories = [dict(zip(columns, row)) for row in results]
        
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'data': categories})
    
    except Exception as e:
        logger.error(f"Error fetching category breakdown: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/analytics/sales-by-date', methods=['GET'])
def get_sales_by_date():
    """
    Demonstrates:
    - Date functions in SQL Server
    - Aggregate functions by date
    """
    try:
        query = """
            SELECT
                CAST(o.OrderDate AS DATE) AS OrderDate,
                COUNT(o.OrderID) AS OrderCount,
                CAST(SUM(ISNULL(o.TotalAmount, 0)) AS FLOAT) AS DailyRevenue,
                CAST(AVG(CAST(o.TotalAmount AS FLOAT)) AS FLOAT) AS AverageOrderValue
            FROM Orders o
            GROUP BY CAST(o.OrderDate AS DATE)
            ORDER BY OrderDate DESC
        """
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        
        results = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        sales = [dict(zip(columns, row)) for row in results]
        
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'data': sales})
    
    except Exception as e:
        logger.error(f"Error fetching sales by date: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

# ===========================
# ERROR HANDLERS
# ===========================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'success': False, 'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({'success': False, 'error': 'Internal server error'}), 500

# ===========================
# APPLICATION ENTRY POINT
# ===========================

if __name__ == '__main__':
    print("""
    ===================================
    MS SQL Server Web Application
    ===================================
    
    Before running the application:
    
    1. Install dependencies:
       pip install flask pyodbc
    
    2. Create the database:
       - Open SQL Server Management Studio
       - Run: database/schema.sql
    
    3. Update database connection in app.py:
       - Set DB_CONFIG with your SQL Server details
       - server: Your SQL Server instance name
       - uid: Your SQL Server username
       - pwd: Your SQL Server password
    
    4. Run the application:
       python app.py
    
    Application will be available at:
    http://localhost:5000
    ===================================
    """)
    
    app.run(debug=True, host='localhost', port=5000)
