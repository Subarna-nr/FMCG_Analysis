# ============================================================================
# FILE: README.md
# ============================================================================
# Retail Dataset Generator & PostgreSQL Loader

## Project Overview
Generates realistic retail data (Products, Stores, Orders, Transactions) and loads into PostgreSQL.

### Data Coverage
- **Products**: ~2,500 SKUs across ITC, Reckitt, P&G brands
- **Stores**: 300 stores across India (Tier 1/2/3 cities)
- **Orders**: 200,000 orders (June 2023 - December 2025)
- **Transactions**: 200,000 payment transactions

## Quick Start

### 1. Setup
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure database
cp .env.example .env
# Edit .env with your PostgreSQL credentials
```

### 2. Run
```bash
python -m app.main
```

### 3. Options
```bash
# Generate only (no DB insert)
python -m app.main --generate-only

# Load only (requires existing CSVs)
python -m app.main --load-only

# Custom order count
python -m app.main --orders 500000
```

## Project Structure
```
dataset_to_postgres/
├── app/
│   ├── config/          # Configuration
│   ├── db/              # Database connection & table creation
│   ├── generators/      # Data generators
│   ├── loaders/         # Data loaders
│   ├── schemas/         # SQL schemas
│   └── main.py          # Entry point
├── data/generated/      # Generated CSV files
└── .env                 # Configuration
```

## Database Schema
- `products` - Product catalog with hierarchy
- `stores` - Store locations and details
- `orders` - Order master data
- `order_items` - Order line items
- `transactions` - Payment transactions


# ============================================================================
# FILE: app/__init__.py
# ============================================================================
"""
Retail Dataset Generator and PostgreSQL Loader
"""
__version__ = "1.0.0"
