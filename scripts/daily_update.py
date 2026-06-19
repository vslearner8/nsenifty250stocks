import pandas as pd
import yfinance as yf 
from app.database import DatabaseManager
from app.nifty250 import get_nifty250
import os
import traceback
 
def run():
 
    symbols = get_nifty250()
 
    print(f"Updating {len(symbols)} symbols..." )
 
    success = 0
 
    for symbol in symbols:
 
        try:
 
            ticker = yf.Ticker(
                f"{symbol}.NS"
            )
 
            df = ticker.history(period="10d" )

            print(f"\n{symbol}")
            print(df.tail())
 
            if df.empty:
                continue
 
            df = df.reset_index()
 
            db_df = pd.DataFrame()
 
            db_df["Date"] = (
                df["Date"].dt.strftime("%Y-%m-%d")
            )
 
            db_df["Symbol"] = symbol
 
            db_df["Close"] = (
                df["Close"]
            )
 
            db_df["Volume"] = (
                df["Volume"]
            )
 
            db_df["TradedValue"] = (
                df["Close"] * df["Volume"]
            )

            db_df = db_df.drop_duplicates(subset=["Symbol", "Date"],keep="first")
 
            print(
                "Rows:",
                len(db_df),
                "Unique Dates:",
                db_df["Date"].nunique()
            )
            
            dups = db_df[
                db_df.duplicated(
                    subset=["Symbol", "Date"],
                    keep=False
                )
            ]
            
            if not dups.empty:
                print("\nDUPLICATES FOUND:")
                print(dups)
            
            DatabaseManager.insert_history(db_df)
            
            success += 1
            print(f"{symbol} updated")
 
        
        except Exception as e:
 
            print(f"{symbol},Execution failed")
            traceback.print_exc()
 
    print(
        f"\nUpdated {success} stocks"
    )

    print(df.tail())
    print(df["Date"].max())
    
    #Run screener afer database refresh
    print("\nRunning screener....")
    os.system("python -m app.main")
    print("\nScreener completed.")
 
 
if __name__ == "__main__":
    run()