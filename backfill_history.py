import time
import yfinance as yf
import pandas as pd
 
from app.database import DatabaseManager
from app.nifty250 import get_nifty250
 
 
DatabaseManager.initialize()
 
symbols = get_nifty250()
 
print(f"Total symbols: {len(symbols)}")
 
success = 0
failed = 0
 
 
for idx, symbol in enumerate(symbols):
 
    try:
 
        print(
            f"\n[{idx+1}/{len(symbols)}] "
            f"Downloading {symbol}"
        )
 
        ticker = yf.Ticker(
            f"{symbol}.NS"
        )
 
        df = ticker.history(
            period="2y",
            auto_adjust=False
        )
 
        if df.empty:
 
            print(
                f"{symbol} -> Empty dataframe"
            )
 
            failed += 1
 
            continue
 
        df = df.reset_index()
 
        df["Date"] = (
            pd.to_datetime(df["Date"])
            .dt.strftime("%Y-%m-%d")
        )
 
        df["Symbol"] = symbol
 
        df["TradedValue"] = (
            df["Close"] *
            df["Volume"]
        )
 
        final_df = df[[
            "Date",
            "Symbol",
            "Close",
            "Volume",
            "TradedValue"
        ]]
 
        DatabaseManager.insert_daily_data(
            final_df
        )
 
        success += 1
 
        print(
            f"{symbol} -> SUCCESS "
            f"({len(final_df)} rows)"
        )
 
        # Avoid Yahoo rate limit
        time.sleep(1)
 
    except Exception as e:
 
        failed += 1
 
        print(
            f"{symbol} -> FAILED"
        )
 
        print(e)
 
        continue
 
 
print("\nBACKFILL COMPLETED")
 
print(f"Success: {success}")
 
print(f"Failed: {failed}")