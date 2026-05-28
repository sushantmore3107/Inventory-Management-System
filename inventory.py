from database import get_connection

def view_inventory():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT p.id, p.name, i.quantity, i.low_stock_threshold
        FROM inventory i
        JOIN products p ON i.product_id = p.id
    ''')
    inventory = cursor.fetchall()
    conn.close()

    if not inventory:
        print("Inventory is empty.")
        return

    print(f"\n{'Product ID':<12} | {'Name':<20} | {'Stock Qty':<10} | {'Threshold':<10} | {'Status'}")
    print("-" * 75)
    for item in inventory:
        status = "LOW STOCK" if item['quantity'] <= item['low_stock_threshold'] else "OK"
        print(f"{item['id']:<12} | {item['name']:<20} | {item['quantity']:<10} | {item['low_stock_threshold']:<10} | {status}")
    print("-" * 75)

def update_stock(product_id, quantity_change):
    """
    quantity_change can be positive (restock) or negative (sale)
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Check if inventory record exists
    cursor.execute('SELECT quantity FROM inventory WHERE product_id = ?', (product_id,))
    record = cursor.fetchone()

    if record:
        new_quantity = record['quantity'] + quantity_change
        if new_quantity < 0:
            print("Error: Not enough stock to perform this operation.")
            conn.close()
            return False

        cursor.execute('UPDATE inventory SET quantity = ? WHERE product_id = ?', (new_quantity, product_id))
        conn.commit()
        print(f"Stock updated successfully. New quantity: {new_quantity}")
        conn.close()
        return True
    else:
        print("Product inventory record not found.")
        conn.close()
        return False

def check_low_stock():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT p.id, p.name, i.quantity, i.low_stock_threshold
        FROM inventory i
        JOIN products p ON i.product_id = p.id
        WHERE i.quantity <= i.low_stock_threshold
    ''')
    low_stock_items = cursor.fetchall()
    conn.close()

    if not low_stock_items:
        print("No low stock alerts. All items are adequately stocked.")
        return

    print("\n--- LOW STOCK ALERTS ---")
    print(f"{'Product ID':<12} | {'Name':<20} | {'Current Stock':<15} | {'Threshold'}")
    print("-" * 65)
    for item in low_stock_items:
        print(f"{item['id']:<12} | {item['name']:<20} | {item['quantity']:<15} | {item['low_stock_threshold']}")
    print("-" * 65)
