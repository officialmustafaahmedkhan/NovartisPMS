import sqlite3
import os

# Connect to database
db_paths = [
    'instance/pharmacy.db',
    'pharmacy_database.db',
    'pharmacy.db'
]

db_path = None
for path in db_paths:
    if os.path.exists(path):
        db_path = path
        break

if not db_path:
    print(f"Database not found. Checked: {', '.join(db_paths)}")
    db_path = 'instance/pharmacy.db' # Default fallback
    # Create directory if it doesn't exist just to avoid error on connect if we were to write (but we are reading)
    # But here we just want to show error if not found.
    if not os.path.exists(os.path.dirname(db_path)) and os.path.dirname(db_path):
        try:
            os.makedirs(os.path.dirname(db_path))
        except:
            pass

print(f"Using database: {db_path}")

try:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
except sqlite3.OperationalError as e:
    print(f"Could not connect to database: {e}")
    exit(1)

print("=" * 100)
print(f"PHARMACY DATABASE CONTENTS")
print("=" * 100)

def print_table(title, query, headers, widths):
    print(f"\n📋 {title}")
    print("-" * 100)
    try:
        cursor.execute(query)
        rows = cursor.fetchall()
        
        if not rows:
            print("No records found.")
            return

        # Create format string based on widths
        fmt = " ".join([f"{{:<{w}}}" for w in widths])
        
        # Print header
        print(fmt.format(*headers))
        print("-" * 100)
        
        # Print rows
        for row in rows:
            # Handle None values
            clean_row = [str(val) if val is not None else 'N/A' for val in row]
            # Truncate if too long (simple check)
            clean_row = [val[:w-1] + '…' if len(val) > w else val for val, w in zip(clean_row, widths)]
            print(fmt.format(*clean_row))
            
        print(f"\nTotal Records: {len(rows)}")
    except sqlite3.OperationalError as e:
        print(f"Error reading table '{title}': {e}")
        print("Note: This might happen if the database file is empty or schema does not match.")

# Users
print_table(
    "USERS", 
    "SELECT user_id, username, role, name FROM users", 
    ["ID", "Username", "Role", "Name"], 
    [5, 15, 15, 30]
)

# Categories
print_table(
    "CATEGORIES",
    "SELECT category_id, category_name FROM categories",
    ["ID", "Name"],
    [5, 30]
)

# Suppliers
print_table(
    "SUPPLIERS",
    "SELECT supplier_id, name, contact, email, address FROM suppliers",
    ["ID", "Name", "Contact", "Email", "Address"],
    [5, 25, 15, 25, 25]
)

# Medicines
print_table(
    "MEDICINES",
    "SELECT medicine_id, name, category_id, stock, price, supplier_id, expiry_date FROM medicines",
    ["ID", "Name", "CatID", "Stock", "Price", "SupID", "Expiry"],
    [5, 25, 8, 8, 10, 8, 15]
)

# Customers
print_table(
    "CUSTOMERS",
    "SELECT customer_id, name, phone, email, total_purchases FROM customers",
    ["ID", "Name", "Phone", "Email", "Purchases"],
    [5, 20, 15, 25, 12]
)

# Prescriptions
print_table(
    "PRESCRIPTIONS",
    "SELECT prescription_id, customer_id, doctor_name, date, status FROM prescriptions",
    ["ID", "CustID", "Doctor", "Date", "Status"],
    [8, 8, 20, 15, 15]
)

# Purchases
print_table(
    "PURCHASES",
    "SELECT purchase_id, supplier_id, medicine_id, quantity, cost_price, purchase_date FROM purchases",
    ["ID", "SupID", "MedID", "Qty", "Cost", "Date"],
    [8, 8, 8, 8, 10, 15]
)

# Sales
print_table(
    "SALES",
    "SELECT sale_id, sale_date, customer_id, total_amount, payment_method FROM sales",
    ["ID", "Date", "CustID", "Total", "Method"],
    [8, 15, 8, 10, 15]
)

# Sale Details
print_table(
    "SALE DETAILS",
    "SELECT sale_detail_id, sale_id, medicine_id, quantity, price FROM sale_details",
    ["ID", "SaleID", "MedID", "Qty", "Price"],
    [8, 8, 8, 8, 10]
)

print("\n" + "=" * 100)
print(f"Database location: {os.path.abspath(db_path) if db_path else 'Not found'}")
print("=" * 100)

conn.close()
