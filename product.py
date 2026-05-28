from database import get_connection

def add_product(name, description, price, supplier_id, initial_stock=0, low_stock_threshold=5):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # Insert product
        cursor.execute(
            'INSERT INTO products (name, description, price, supplier_id) VALUES (?, ?, ?, ?)',
            (name, description, price, supplier_id)
        )
        product_id = cursor.lastrowid

        # Initialize inventory for the new product
        cursor.execute(
            'INSERT INTO inventory (product_id, quantity, low_stock_threshold) VALUES (?, ?, ?)',
            (product_id, initial_stock, low_stock_threshold)
        )
        conn.commit()
        print(f"Product '{name}' added successfully with ID {product_id}.")
    except Exception as e:
        conn.rollback()
        print(f"Failed to add product: {e}")
    finally:
        conn.close()

def view_products():
    conn = get_connection()
    cursor = conn.cursor()
    # Join with supplier to show supplier name if available
    cursor.execute('''
        SELECT p.id, p.name, p.description, p.price, s.name as supplier_name
        FROM products p
        LEFT JOIN suppliers s ON p.supplier_id = s.id
    ''')
    products = cursor.fetchall()
    conn.close()

    if not products:
        print("No products found.")
        return

    print(f"\n{'ID':<5} | {'Name':<20} | {'Price':<10} | {'Supplier':<20} | {'Description'}")
    print("-" * 80)
    for p in products:
        supplier_name = p['supplier_name'] if p['supplier_name'] else 'N/A'
        description = p['description'] if p['description'] else ''
        print(f"{p['id']:<5} | {p['name']:<20} | {p['price']:<10.2f} | {supplier_name:<20} | {description}")
    print("-" * 80)

def update_product(product_id, new_name, new_description, new_price, new_supplier_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE products
        SET name = ?, description = ?, price = ?, supplier_id = ?
        WHERE id = ?
    ''', (new_name, new_description, new_price, new_supplier_id, product_id))

    if cursor.rowcount > 0:
        print("Product updated successfully.")
    else:
        print("Product not found.")
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM products WHERE id = ?', (product_id,))
    if cursor.rowcount > 0:
        print("Product deleted successfully. (Inventory records cascade deleted).")
    else:
        print("Product not found.")
    conn.commit()
    conn.close()
