import database
import supplier
import product
import inventory
import sales
import reports

def print_menu():
    print("\n" + "="*40)
    print("      INVENTORY MANAGEMENT SYSTEM")
    print("="*40)
    print("1. Manage Suppliers")
    print("2. Manage Products")
    print("3. Manage Inventory & Stock")
    print("4. Manage Sales")
    print("5. Generate Reports (CSV)")
    print("0. Exit")
    print("="*40)

def manage_suppliers():
    while True:
        print("\n--- Supplier Management ---")
        print("1. Add Supplier")
        print("2. View Suppliers")
        print("3. Update Supplier")
        print("4. Delete Supplier")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ")

        if choice == '1':
            name = input("Enter supplier name: ")
            contact = input("Enter supplier contact: ")
            supplier.add_supplier(name, contact)
        elif choice == '2':
            supplier.view_suppliers()
        elif choice == '3':
            supplier.view_suppliers()
            sid = int(input("Enter supplier ID to update: "))
            name = input("Enter new name: ")
            contact = input("Enter new contact: ")
            supplier.update_supplier(sid, name, contact)
        elif choice == '4':
            supplier.view_suppliers()
            sid = int(input("Enter supplier ID to delete: "))
            supplier.delete_supplier(sid)
        elif choice == '0':
            break
        else:
            print("Invalid choice.")

def manage_products():
    while True:
        print("\n--- Product Management ---")
        print("1. Add Product")
        print("2. View Products")
        print("3. Update Product")
        print("4. Delete Product")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ")

        if choice == '1':
            name = input("Enter product name: ")
            desc = input("Enter product description: ")
            price = float(input("Enter price: "))

            supplier.view_suppliers()
            sid_input = input("Enter supplier ID (or press enter to skip): ")
            sid = int(sid_input) if sid_input else None

            initial_stock = int(input("Enter initial stock quantity: "))
            threshold = int(input("Enter low stock threshold: "))

            product.add_product(name, desc, price, sid, initial_stock, threshold)
        elif choice == '2':
            product.view_products()
        elif choice == '3':
            product.view_products()
            pid = int(input("Enter product ID to update: "))
            name = input("Enter new name: ")
            desc = input("Enter new description: ")
            price = float(input("Enter new price: "))

            supplier.view_suppliers()
            sid_input = input("Enter new supplier ID (or press enter to skip): ")
            sid = int(sid_input) if sid_input else None

            product.update_product(pid, name, desc, price, sid)
        elif choice == '4':
            product.view_products()
            pid = int(input("Enter product ID to delete: "))
            product.delete_product(pid)
        elif choice == '0':
            break
        else:
            print("Invalid choice.")

def manage_inventory():
    while True:
        print("\n--- Inventory Management ---")
        print("1. View Inventory")
        print("2. Check Low Stock Alerts")
        print("3. Update/Restock Stock")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ")

        if choice == '1':
            inventory.view_inventory()
        elif choice == '2':
            inventory.check_low_stock()
        elif choice == '3':
            inventory.view_inventory()
            pid = int(input("Enter product ID to restock: "))
            qty = int(input("Enter quantity to add (positive number): "))
            inventory.update_stock(pid, qty)
        elif choice == '0':
            break
        else:
            print("Invalid choice.")

def manage_sales():
    while True:
        print("\n--- Sales Management ---")
        print("1. Record a Sale")
        print("2. View Sales History")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ")

        if choice == '1':
            inventory.view_inventory()
            pid = int(input("Enter product ID sold: "))
            qty = int(input("Enter quantity sold: "))
            sales.record_sale(pid, qty)
        elif choice == '2':
            sales.view_sales()
        elif choice == '0':
            break
        else:
            print("Invalid choice.")

def generate_reports():
    while True:
        print("\n--- Report Generation ---")
        print("1. Export Inventory Report to CSV")
        print("2. Export Sales Report to CSV")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ")

        if choice == '1':
            filename = input("Enter filename (default: inventory_report.csv): ")
            if not filename:
                filename = "inventory_report.csv"
            reports.export_inventory_report(filename)
        elif choice == '2':
            filename = input("Enter filename (default: sales_report.csv): ")
            if not filename:
                filename = "sales_report.csv"
            reports.export_sales_report(filename)
        elif choice == '0':
            break
        else:
            print("Invalid choice.")

def main():
    # Initialize DB
    database.setup_database()

    while True:
        print_menu()
        choice = input("Select an option: ")

        if choice == '1':
            manage_suppliers()
        elif choice == '2':
            manage_products()
        elif choice == '3':
            manage_inventory()
        elif choice == '4':
            manage_sales()
        elif choice == '5':
            generate_reports()
        elif choice == '0':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
