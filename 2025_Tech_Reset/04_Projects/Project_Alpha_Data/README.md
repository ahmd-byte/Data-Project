# 📊 Stock Data Pipeline

A serverless data pipeline that fetches stock market data, stores raw JSON locally, and persists structured data to PostgreSQL.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Supabase-green?logo=postgresql)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🎯 Overview

This project demonstrates a production-ready **ETL (Extract, Transform, Load)** pipeline pattern commonly used in data engineering. It simulates fetching real-time stock prices and stores them in both local files (for archival) and a cloud database (for querying).

### Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────────┐
│  Stock API  │ ──► │   Pipeline   │ ──► │  Local Storage  │
│ (Simulated) │     │  (Python)    │     │   (JSON Files)  │
└─────────────┘     └──────┬───────┘     └─────────────────┘
                          │
                          ▼
                   ┌──────────────┐
                   │  PostgreSQL  │
                   │  (Supabase)  │
                   └──────────────┘
```

## 🚀 Features

- **Automated Data Ingestion** - Fetches stock data for multiple symbols in one run
- **Dual Storage Strategy** - Raw JSON for archival + structured DB for queries
- **Cloud Database** - Uses Supabase (free PostgreSQL) for zero-cost hosting
- **Environment Configuration** - Secure credential management via `.env`
- **Extensible Design** - Easy to plug in real stock APIs (Alpha Vantage, Yahoo Finance)

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.12** | Core language |
| **psycopg2** | PostgreSQL driver |
| **python-dotenv** | Environment variable management |
| **Supabase** | Managed PostgreSQL database |

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/stock-data-pipeline.git
cd stock-data-pipeline

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# Install dependencies
pip install psycopg2-binary python-dotenv
```

## ⚙️ Configuration

1. **Create a Supabase project** at [supabase.com](https://supabase.com) (free)

2. **Run the schema** in Supabase SQL Editor:
```sql
CREATE TABLE IF NOT EXISTS stock_prices (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(10) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'MYR',
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_symbol ON stock_prices(symbol);
```

3. **Create `.env` file**:
```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@db.YOUR_PROJECT.supabase.co:5432/postgres
```

## 🏃 Usage

```bash
python pipeline.py
```

**Expected Output:**
```
🚀 Starting Stock Data Pipeline...
   Processing: ['MAYBANK', 'CIMB', 'TENAGA']

📊 Fetching MAYBANK...
  📁 Saved to: data\raw\MAYBANK\2025-12-05T15-15-31.json
  💾 Inserted into database: MAYBANK @ 234.56 MYR

✅ Pipeline completed successfully!
   Processed 3 stocks.
```

## 📁 Project Structure

```
stock-data-pipeline/
├── pipeline.py      # Main ETL script
├── schema.sql       # Database schema
├── .env             # Environment variables (not in git)
├── data/            # Local JSON storage
│   └── raw/
│       └── MAYBANK/
│           └── 2025-12-05T15-15-31.json
└── README.md
```

## 🔮 Future Enhancements

- [ ] Integrate real stock API (Alpha Vantage / Yahoo Finance)
- [ ] Add data validation with Pydantic
- [ ] Implement scheduled runs with APScheduler
- [ ] Add data visualization dashboard
- [ ] Deploy as AWS Lambda for serverless execution

## 📝 Lessons Learned

- **PostgreSQL fundamentals**: Schema design, indexing, and CRUD operations
- **Environment management**: Secure handling of credentials with `.env`
- **ETL patterns**: Extract → Transform → Load workflow
- **Cloud databases**: Setting up and connecting to Supabase

## 📄 License

MIT License - feel free to use this project for learning or as a template.

---

**Built with 🐍 Python & ☁️ Supabase**
