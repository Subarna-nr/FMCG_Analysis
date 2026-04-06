import sys
import os
import argparse
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.config import Settings
from app.db import create_all_tables, DatabaseEngine
from app.generators import (
    ProductsGenerator, 
    StoresGenerator, 
    OrdersGenerator, 
    TransactionsGenerator
)
from app.loaders import (
    load_products,
    load_stores,
    load_orders,
    load_transactions
)

def print_banner():
    """Print application banner"""
    print("\n" + "="*70)
    print("  RETAIL DATASET GENERATOR & POSTGRESQL LOADER")
    print("  Version 1.0.0")
    print("="*70 + "\n")

def print_summary():
    """Print data summary"""
    print("\n" + "="*70)
    print("DATABASE SUMMARY")
    print("="*70)
    
    tables = ['products', 'stores', 'orders', 'order_items', 'transactions']
    
    for table in tables:
        if DatabaseEngine.table_exists(table):
            count = DatabaseEngine.get_row_count(table)
            print(f"  {table:20s}: {count:,} records")
        else:
            print(f"  {table:20s}: Table not found")
    
    print("="*70 + "\n")

def generate_all_data(num_orders=None):
    """Generate all datasets"""
    Settings.ensure_data_dir()
    
    if num_orders:
        Settings.NUM_ORDERS = num_orders
    
    print("="*70)
    print("GENERATING DATASETS")
    print("="*70)
    print(f"Orders: {Settings.NUM_ORDERS:,}")
    print(f"Date Range: {Settings.START_DATE} to {Settings.END_DATE}")
    print("="*70 + "\n")
    
    # Generate Products
    print("1️⃣  Generating Products...")
    pg = ProductsGenerator()
    products_df = pg.generate_all_products()
    products_path = os.path.join(Settings.DATA_DIR, 'products.csv')
    products_df.to_csv(products_path, index=False)
    print(f"   ✓ Saved: {products_path}\n")
    
    # Generate Stores
    print("2️⃣  Generating Stores...")
    sg = StoresGenerator()
    stores_df = sg.generate_stores()
    stores_path = os.path.join(Settings.DATA_DIR, 'stores.csv')
    stores_df.to_csv(stores_path, index=False)
    print(f"   ✓ Saved: {stores_path}\n")
    
    # Generate Orders
    print("3️⃣  Generating Orders...")
    og = OrdersGenerator()
    orders_df, order_items_df = og.generate_orders(
        num_orders=Settings.NUM_ORDERS,
        start_date=Settings.START_DATE,
        end_date=Settings.END_DATE
    )
    orders_path = os.path.join(Settings.DATA_DIR, 'orders.csv')
    order_items_path = os.path.join(Settings.DATA_DIR, 'order_items.csv')
    orders_df.to_csv(orders_path, index=False)
    order_items_df.to_csv(order_items_path, index=False)
    print(f"   ✓ Saved: {orders_path}")
    print(f"   ✓ Saved: {order_items_path}\n")
    
    # Generate Transactions
    print("4️⃣  Generating Transactions...")
    tg = TransactionsGenerator()
    transactions_df = tg.generate_transactions_from_orders(orders_df)
    transactions_path = os.path.join(Settings.DATA_DIR, 'transactions.csv')
    transactions_df.to_csv(transactions_path, index=False)
    print(f"   ✓ Saved: {transactions_path}\n")
    
    print("="*70)
    print("DATA GENERATION COMPLETE!")
    print("="*70 + "\n")

def load_all_data():
    """Load all data into PostgreSQL"""
    print("="*70)
    print("LOADING DATA INTO POSTGRESQL")
    print("="*70 + "\n")
    
    # Create tables
    create_all_tables()
    
    # Load data
    print("Loading Products...")
    load_products()
    
    print("\nLoading Stores...")
    load_stores()
    
    print("\nLoading Orders & Order Items...")
    load_orders()
    
    print("\nLoading Transactions...")
    load_transactions()
    
    print("\n" + "="*70)
    print("DATA LOADING COMPLETE!")
    print("="*70 + "\n")

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Retail Dataset Generator')
    parser.add_argument('--generate-only', action='store_true', 
                       help='Only generate CSVs, do not load to database')
    parser.add_argument('--load-only', action='store_true',
                       help='Only load existing CSVs to database')
    parser.add_argument('--orders', type=int,
                       help='Number of orders to generate (default: 200000)')
    
    args = parser.parse_args()
    
    print_banner()
    
    try:
        if args.load_only:
            load_all_data()
        elif args.generate_only:
            generate_all_data(args.orders)
        else:
            # Full pipeline: generate + load
            generate_all_data(args.orders)
            load_all_data()
        
        print_summary()
        
        print("✅ SUCCESS! All operations completed.\n")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()