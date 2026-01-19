"""
Simple data download script using yfinance.
Downloads CSV files for the project asset list into the `Datasets/` directory.
Modify tickers or date range as needed.
"""
import os
from datetime import datetime

import yfinance as yf

# Output folder
OUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'Datasets')
os.makedirs(OUT_DIR, exist_ok=True)

# Ticker mapping (yfinance symbols)
TICKERS = {
    'AAPL': 'AAPL',
    'AMZN': 'AMZN',
    'MSFT': 'MSFT',
    'TSLA': 'TSLA',
    'NVDA': 'NVDA',
    'META': 'META',
    'GOLD': 'GC=F',      # Gold Futures
    'SILVER': 'SI=F',    # Silver Futures
    'OIL': 'CL=F',       # Crude Oil WTI Futures
    'BTC': 'BTC-USD',
    'ETH': 'ETH-USD',
    'NASDAQ': '^NDX'     # Nasdaq 100 (may vary by data provider)
}

# Download parameters
START = '2010-01-01'
END = datetime.today().strftime('%Y-%m-%d')
INTERVAL = '1d'


def download_all(tickers=TICKERS, start=START, end=END, interval=INTERVAL):
    for name, ticker in tickers.items():
        print(f"Downloading {name} ({ticker}) from {start} to {end}...")
        try:
            df = yf.download(ticker, start=start, end=end, interval=interval, progress=False)
            if df.empty:
                print(f"  Warning: no data for {ticker}.")
                continue
            # Use Close price column if present
            if 'Close' in df.columns:
                out_df = df[['Close']].rename(columns={'Close': 'Price'})
            elif 'Adj Close' in df.columns:
                out_df = df[['Adj Close']].rename(columns={'Adj Close': 'Price'})
            else:
                # Fallback: take first numeric column
                numeric_cols = df.select_dtypes('number').columns
                out_df = df[[numeric_cols[0]]].rename(columns={numeric_cols[0]: 'Price'})

            out_path = os.path.join(OUT_DIR, f"{name} - {ticker}.csv")
            out_df.to_csv(out_path, index_label='Date')
            print(f"  Saved to {out_path} ({len(out_df)} rows)")
        except Exception as e:
            print(f"  Error downloading {ticker}: {e}")


if __name__ == '__main__':
    download_all()
