# Simple Inventory Management System

A simple, beginner-friendly Inventory Management System built with Python, SQLite, and Pandas.

## Features
- **Product Management:** Add, Update, Delete, View products
- **Stock Management:** View stock, check low-stock alerts
- **Supplier Management:** Add, Update, Delete, View suppliers
- **Sales Transactions:** Record sales with automatic stock updates
- **Reports:** Generate inventory and sales reports in CSV format using Pandas

## Prerequisites
- Python 3.7+
- SQLite3 (comes built-in with Python)
- Pandas library

## Setup Instructions

1. Clone the repository or download the source code.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python main.py
   ```

The application is entirely menu-driven via the command line. Upon the first run, a SQLite database file (`inventory.db`) will be automatically created to store all records.
