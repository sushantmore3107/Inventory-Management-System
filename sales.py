from database import get_connection
import inventory

def record_sale(product_id, quantity_sold):
    conn = get_connection()
    cursor = conn.cursor()

    # Check if product exists and get price
    cursor.execute('SELECT price FROM products WHERE id = ?', (product_id,))
    product = cursor.fetchone()

    if not product:
        print("Product not found.")
        conn.close()
        return

    price = product['price']
    total_amount = price * quantity_sold

    # Attempt to deduct from stock
    if inventory.update_stock(product_id, -quantity_sold):
        # Only record sale if stock deduction was successful
        cursor.execute(
            'INSERT INTO sales (product_id, quantity_sold, total_amount) VALUES (?, ?, ?)',
            (product_id, quantity_sold, total_amount)
        )
        conn.commit()
        print(f"Sale recorded successfully! Total amount: ${total_amount:.2f}")

    conn.close()

def view_sales():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT s.id, p.name, s.quantity_sold, s.total_amount, s.sale_date
        FROM sales s
        JOIN products p ON s.product_id = p.id
        ORDER BY s.sale_date DESC
    ''')
    sales = cursor.fetchall()
    conn.close()

    if not sales:
        print("No sales records found.")
        return

    print(f"\n{'Sale ID':<10} | {'Product':<20} | {'Qty':<5} | {'Total ($)':<10} | {'Date'}")
    print("-" * 75)
    for sale in sales:
        print(f"{sale['id']:<10} | {sale['name']:<20} | {sale['quantity_sold']:<5} | {sale['total_amount']:<10.2f} | {sale['sale_date']}")
    print("-" * 75)
