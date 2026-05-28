from database import get_connection

def add_supplier(name, contact):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO suppliers (name, contact) VALUES (?, ?)', (name, contact))
    conn.commit()
    conn.close()
    print("Supplier added successfully.")

def view_suppliers():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM suppliers')
    suppliers = cursor.fetchall()
    conn.close()

    if not suppliers:
        print("No suppliers found.")
        return

    print(f"\n{'ID':<5} | {'Name':<20} | {'Contact'}")
    print("-" * 50)
    for supplier in suppliers:
        print(f"{supplier['id']:<5} | {supplier['name']:<20} | {supplier['contact']}")
    print("-" * 50)

def update_supplier(supplier_id, new_name, new_contact):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE suppliers SET name = ?, contact = ? WHERE id = ?', (new_name, new_contact, supplier_id))
    if cursor.rowcount > 0:
        print("Supplier updated successfully.")
    else:
        print("Supplier not found.")
    conn.commit()
    conn.close()

def delete_supplier(supplier_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM suppliers WHERE id = ?', (supplier_id,))
    if cursor.rowcount > 0:
        print("Supplier deleted successfully.")
    else:
        print("Supplier not found.")
    conn.commit()
    conn.close()
