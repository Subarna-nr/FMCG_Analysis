CREATE TABLE IF NOT EXISTS orders (
    order_id BIGSERIAL PRIMARY KEY,

    order_date DATE NOT NULL,
    store_id INT NOT NULL,

    total_items INT NOT NULL,
    total_order_value NUMERIC(12,2) NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_orders_store
        FOREIGN KEY (store_id)
        REFERENCES stores (store_id)
);
