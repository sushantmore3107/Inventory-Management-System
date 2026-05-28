import pandas as pd
from database import DB_NAME
import sqlite3

def export_inventory_report(filename="inventory_report.csv"):
    try:
        conn = sqlite3.connect(DB_NAME)
        query = '''
            SELECT p.id as product_id, p.name as product_name, p.price,
                   i.quantity, i.low_stock_threshold, s.name as supplier_name
            FROM inventory i
            JOIN products p ON i.product_id = p.id
            LEFT JOIN suppliers s ON p.supplier_id = s.id
        '''
        df = pd.read_sql_query(query, conn)
        conn.close()

        if df.empty:
            print("No inventory data to export.")
            return

        # Add a derived column to indicate status
        df['status'] = df.apply(lambda row: 'Low Stock' if row['quantity'] <= row['low_stock_threshold'] else 'Adequate', axis=1)

        df.to_csv(filename, index=False)
        print(f"Inventory report exported successfully to '{filename}'.")
    except Exception as e:
        print(f"Error exporting inventory report: {e}")

def export_sales_report(filename="sales_report.csv"):
    try:
        conn = sqlite3.connect(DB_NAME)
        query = '''
            SELECT s.id as sale_id, p.name as product_name,
                   s.quantity_sold, s.total_amount, s.sale_date
            FROM sales s
            JOIN products p ON s.product_id = p.id
        '''
        df = pd.read_sql_query(query, conn)
        conn.close()

        if df.empty:
            print("No sales data to export.")
            return

        df.to_csv(filename, index=False)
        print(f"Sales report exported successfully to '{filename}'.")
    except Exception as e:
        print(f"Error exporting sales report: {e}")
