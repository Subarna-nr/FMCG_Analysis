CREATE TABLE IF NOT EXISTS products (
    product_id SERIAL PRIMARY KEY,

    brand TEXT NOT NULL,
    sub_brand TEXT NOT NULL,

    category TEXT NOT NULL,
    sub_category TEXT NOT NULL,

    psku TEXT NOT NULL,
    sku TEXT NOT NULL,
    pack_size TEXT NOT NULL,

    mrp NUMERIC(10,2) NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
