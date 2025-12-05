"""
Stock Data Pipeline - Fetches REAL market data from Yahoo Finance.
Stores locally + PostgreSQL (Supabase).
"""
import json
import os
import datetime
from pathlib import Path
import psycopg2
from dotenv import load_dotenv
import yfinance as yf

# Load environment variables
load_dotenv()

# Database connection from .env
DATABASE_URL = os.getenv("DATABASE_URL")

# Local storage directory
DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)


def get_db_connection():
    """Connect to Supabase PostgreSQL."""
    return psycopg2.connect(DATABASE_URL)


def fetch_market_data(symbol):
    """Fetch REAL stock data from Yahoo Finance."""
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        
        # Get current price (try different fields)
        price = info.get('regularMarketPrice') or info.get('currentPrice') or info.get('previousClose')
        currency = info.get('currency', 'USD')
        name = info.get('shortName', symbol)
        
        if price is None:
            print(f"  ⚠️ Could not get price for {symbol}")
            return None
            
        return {
            "symbol": symbol,
            "name": name,
            "price": round(price, 2),
            "currency": currency,
            "timestamp": datetime.datetime.now().isoformat()
        }
    except Exception as e:
        print(f"  ❌ Error fetching {symbol}: {e}")
        return None


def save_to_local(data, symbol):
    """Save raw JSON data to local folder."""
    folder = DATA_DIR / "raw" / symbol
    folder.mkdir(parents=True, exist_ok=True)
    
    filename = f"{data['timestamp'].replace(':', '-')}.json"
    filepath = folder / filename
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"  📁 Saved to: {filepath}")
    return filepath


def save_to_database(data, cursor):
    """Insert stock data into PostgreSQL."""
    cursor.execute(
        "INSERT INTO stock_prices (symbol, price, currency) VALUES (%s, %s, %s)",
        (data['symbol'], data['price'], data['currency'])
    )
    print(f"  💾 Inserted: {data['symbol']} @ {data['price']} {data['currency']}")


def run_pipeline(symbols=None):
    """Main pipeline function."""
    if symbols is None:
        # Default: Mix of US and Malaysian stocks
        symbols = [
            'AAPL',      # Apple
            'GOOGL',     # Google  
            'MSFT',      # Microsoft
            '1155.KL',   # Maybank (Bursa Malaysia)
            '1295.KL',   # Public Bank (Bursa Malaysia)
        ]
    
    print("\n🚀 Starting Stock Data Pipeline (REAL DATA)...")
    print(f"   Processing: {symbols}\n")
    
    results = []
    
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        for sym in symbols:
            print(f"📊 Fetching {sym}...")
            data = fetch_market_data(sym)
            
            if data:
                # 1. Save raw data locally
                save_to_local(data, sym)
                
                # 2. Save to PostgreSQL
                save_to_database(data, cur)
                
                results.append(data)
        
        conn.commit()
        cur.close()
        conn.close()
        
        print("\n✅ Pipeline completed successfully!")
        print(f"   Processed {len(results)} stocks with REAL prices.\n")
        
        # Display summary
        print("📈 Summary:")
        for r in results:
            print(f"   {r['symbol']}: {r['price']} {r['currency']}")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("   Make sure your DATABASE_URL in .env is correct!")
    
    return results


if __name__ == "__main__":
    run_pipeline()
