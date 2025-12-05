CREATE TABLE IF NOT EXIST
stock_prices(
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(10) NOT NULL,
    price DECIMAL(19, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'MYR',
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP    
);

CREATE INDEX idx_symbol ON stock prices(symbol);
