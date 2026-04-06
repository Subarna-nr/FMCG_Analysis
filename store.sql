CREATE TABLE IF NOT EXISTS stores (
    store_id SERIAL PRIMARY KEY,
    store VARCHAR(50) NOT NULL UNIQUE     -- Hypermarket, Supermarket, etc.
);
