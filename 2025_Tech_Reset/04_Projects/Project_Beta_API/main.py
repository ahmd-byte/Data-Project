"""
Stock Price API - High-Performance REST API with FastAPI
Connects to the same Supabase database as Project 1.
"""
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# Initialize FastAPI
app = FastAPI(
    title="📈 Stock Price API",
    description="A high-performance API for stock price data. Built with FastAPI & PostgreSQL.",
    version="1.0.0"
)

# Enable CORS (for frontend apps)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- Pydantic Models (Type Safety) ---
class StockPrice(BaseModel):
    id: int
    symbol: str
    price: float
    currency: str
    timestamp: datetime

class StockCreate(BaseModel):
    symbol: str
    price: float
    currency: str = "MYR"

class StockResponse(BaseModel):
    success: bool
    data: Optional[List[StockPrice]] = None
    message: Optional[str] = None


# --- Database Helper ---
def get_db():
    """Get database connection."""
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)


# --- API Endpoints ---

@app.get("/", tags=["Health"])
def root():
    """Health check endpoint."""
    return {"status": "🚀 API is running!", "docs": "/docs"}


@app.get("/stocks", response_model=StockResponse, tags=["Stocks"])
def get_all_stocks(
    limit: int = Query(default=50, le=100, description="Max records to return"),
    symbol: Optional[str] = Query(default=None, description="Filter by stock symbol")
):
    """
    Get all stock prices from the database.
    
    - **limit**: Maximum number of records (default: 50, max: 100)
    - **symbol**: Optional filter by stock symbol (e.g., AAPL, 1155.KL)
    """
    try:
        conn = get_db()
        cur = conn.cursor()
        
        if symbol:
            cur.execute(
                "SELECT * FROM stock_prices WHERE symbol = %s ORDER BY timestamp DESC LIMIT %s",
                (symbol.upper(), limit)
            )
        else:
            cur.execute(
                "SELECT * FROM stock_prices ORDER BY timestamp DESC LIMIT %s",
                (limit,)
            )
        
        rows = cur.fetchall()
        cur.close()
        conn.close()
        
        return {"success": True, "data": rows}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/stocks/latest", tags=["Stocks"])
def get_latest_prices():
    """Get the latest price for each unique stock symbol."""
    try:
        conn = get_db()
        cur = conn.cursor()
        
        cur.execute("""
            SELECT DISTINCT ON (symbol) symbol, price, currency, timestamp
            FROM stock_prices
            ORDER BY symbol, timestamp DESC
        """)
        
        rows = cur.fetchall()
        cur.close()
        conn.close()
        
        return {"success": True, "data": rows, "count": len(rows)}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/stocks", tags=["Stocks"])
def create_stock(stock: StockCreate):
    """
    Add a new stock price entry.
    
    - **symbol**: Stock ticker (e.g., AAPL, GOOGL)
    - **price**: Current price
    - **currency**: Currency code (default: MYR)
    """
    try:
        conn = get_db()
        cur = conn.cursor()
        
        cur.execute(
            "INSERT INTO stock_prices (symbol, price, currency) VALUES (%s, %s, %s) RETURNING id",
            (stock.symbol.upper(), stock.price, stock.currency)
        )
        
        new_id = cur.fetchone()['id']
        conn.commit()
        cur.close()
        conn.close()
        
        return {"success": True, "message": f"Stock added with ID {new_id}", "id": new_id}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/stocks/{stock_id}", tags=["Stocks"])
def delete_stock(stock_id: int):
    """Delete a stock price entry by ID."""
    try:
        conn = get_db()
        cur = conn.cursor()
        
        cur.execute("DELETE FROM stock_prices WHERE id = %s", (stock_id,))
        deleted = cur.rowcount
        
        conn.commit()
        cur.close()
        conn.close()
        
        if deleted == 0:
            raise HTTPException(status_code=404, detail="Stock not found")
        
        return {"success": True, "message": f"Deleted stock with ID {stock_id}"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
