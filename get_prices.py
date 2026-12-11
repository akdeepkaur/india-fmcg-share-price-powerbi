"""
Step 2 of the FMCG project: download daily share prices for all companies
and save them as one tidy CSV (raw_data/prices.csv).

Setup (run once in your terminal):
    pip install yfinance pandas

Run:
    python get_prices.py
"""

from pathlib import Path

import pandas as pd
import yfinance as yf

# Company name -> Yahoo Finance ticker (NSE).
# Open each ticker on finance.yahoo.com once to confirm it still works.
COMPANIES = {
    "Hindustan Unilever": "HINDUNILVR.NS",
    "Nestle India": "NESTLEIND.NS",
    "ITC": "ITC.NS",
    "Dabur India": "DABUR.NS",
    "Marico": "MARICO.NS",
}

START_DATE = "2016-04-01"  # start of FY2017, so it lines up with annual financials

OUT_DIR = Path("raw_data")
OUT_DIR.mkdir(exist_ok=True)

frames = []
for name, ticker in COMPANIES.items():
    print(f"Downloading {name} ({ticker}) ...")
    df = yf.download(ticker, start=START_DATE, auto_adjust=False, progress=False)

    if df.empty:
        print(f"  !! No data returned for {ticker}. Check the ticker on Yahoo Finance.")
        continue

    # Newer yfinance versions return two-level column names; flatten them.
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()
    df["Company"] = name
    df["Ticker"] = ticker
    frames.append(df)

    print(f"  {len(df)} rows, {df['Date'].min().date()} to {df['Date'].max().date()}")

if not frames:
    raise SystemExit("No data downloaded. Check your internet connection and tickers.")

prices = pd.concat(frames, ignore_index=True)
prices = prices[
    ["Date", "Company", "Ticker", "Open", "High", "Low", "Close", "Adj Close", "Volume"]
]
prices = prices.sort_values(["Company", "Date"])

prices.to_csv(OUT_DIR / "prices.csv", index=False)
print(f"\nSaved {len(prices)} rows to {OUT_DIR / 'prices.csv'}")

# Quick sanity check: rows and missing values per company
print("\nRows per company:")
print(prices.groupby("Company").size())
print("\nMissing values:")
print(prices.isna().sum())
