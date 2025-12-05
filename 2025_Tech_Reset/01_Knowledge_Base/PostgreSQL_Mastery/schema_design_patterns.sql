-- PostgreSQL Mastery: Schema Design Patterns

-- 1. Normalization (3NF)
-- Goal: Reduce redundancy. Split data into logical tables.

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id), -- Foreign Key
    total_amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending'
);

-- 2. Indexing for Performance
-- Create an index on columns you frequently filter or join by.
CREATE INDEX idx_orders_user_id ON orders(user_id);
CREATE INDEX idx_users_email ON users(email);

-- 3. JSONB for Flexibility
-- Use JSONB when the data structure varies (e.g., product attributes).
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    attributes JSONB -- {"color": "red", "size": "M"}
);

-- Querying JSONB (Find products where color is red)
-- SELECT * FROM products WHERE attributes->>'color' = 'red';

-- 4. Upsert (Insert or Update)
-- Useful for syncing data.
INSERT INTO users (id, email) VALUES (1, 'test@example.com')
ON CONFLICT (id) 
DO UPDATE SET email = EXCLUDED.email;
