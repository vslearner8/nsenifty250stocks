import pandas as pd 
from app.downloader import NSEDownloader
from app.processor import BhavcopyProcessor
from app.database import DatabaseManager
from app.indicators import IndicatorEngine
from app.screener import Screener
from app.report_generator import ReportGenerator
from app.nifty250 import get_nifty250 
 
 
def run():
 
    print("\n===================================")
    print("NIFTY 250 PRODUCTION SCREENER")
    print("===================================\n")
 
    # ---------------------------------------------------
    # Initialize Database
    # ---------------------------------------------------
 
    DatabaseManager.initialize()
 
    # ---------------------------------------------------
    # Load Universe
    # ---------------------------------------------------
 
    symbols = get_nifty250()
 
    print(
        f"Total symbols loaded: "
        f"{len(symbols)}"
    )
 
    results = []
 
    # ---------------------------------------------------
    # Main Processing Loop
    # ---------------------------------------------------
 
    for idx, symbol in enumerate(symbols):
 
        try:
 
            print(
                f"[{idx+1}/{len(symbols)}] "
                f"Processing {symbol}"
            )
 
            # ---------------------------------------------
            # Historical Data
            # ---------------------------------------------
 
            stock_df = (
                DatabaseManager.load_symbol_history(symbol)
            )
 
            if stock_df.empty:
 
                print(
                    f"{symbol} -> "
                    f"No data"
                )
 
                continue
 
            print(
                f"{symbol} -> "
                f"{len(stock_df)} rows"
            )
 
            # ---------------------------------------------
            # Standardize Columns
            # ---------------------------------------------
 
            stock_df.columns = [
                c.upper()
                for c in stock_df.columns
            ]
 
            # ---------------------------------------------
            # Minimum History
            # ---------------------------------------------
 
            if len(stock_df) < 200:
 
                print(
                    f"{symbol} -> "
                    f"Less than 200 rows"
                )
 
                continue
 
            # ---------------------------------------------
            # Indicators
            # ---------------------------------------------
 
            stock_df = ( IndicatorEngine.calculate(stock_df )
            )

            # ---------------------------------------------
            # DEBUG COALINDIA
            # ---------------------------------------------

            if symbol == "COALINDIA":
                print(
                    stock_df[
                        ["DATE", "CLOSE"]
                    ].tail(10)
                )
            
                print(
                    "DMA50 =",
                    stock_df.iloc[-1]["DMA50"]
                )
            
                print(
                    "DMA100 =",
                    stock_df.iloc[-1]["DMA100"]
                )
            
                print(
                    "DMA200 =",
                    stock_df.iloc[-1]["DMA200"]
                )

                print(
                    "\nManual 50-day Average =",
                    stock_df["CLOSE"]
                    .tail(50)
                    .mean()
                )
            
                print(
                    "Manual 100-day Average =",
                    stock_df["CLOSE"]
                    .tail(100)
                    .mean()
                )
            
                print(
                    "Manual 200-day Average =",
                    stock_df["CLOSE"]
                    .tail(200)
                    .mean()
                )
            
            # ---------------------------------------------
            # Signals
            # ---------------------------------------------
 
            stock_df = (Screener.apply( stock_df )
            )
 
            # ---------------------------------------------
            # Remove rows where DMAs unavailable
            # ---------------------------------------------
 
            stock_df = stock_df.dropna(
                subset=[
                    "DMA50",
                    "DMA100",
                    "DMA200"
                ]
            )
 
            if stock_df.empty:
 
                print(
                    f"{symbol} -> "
                    f"No indicator rows"
                )
 
                continue
 
            # ---------------------------------------------
            # Latest Row
            # ---------------------------------------------
 
            latest = stock_df.iloc[-1]
            
            row = {
 
                "Symbol":
                    latest["SYMBOL"],
 
                "Close":
                    round(
                        latest["CLOSE"],2
                    ),
 
                "Volume":
                    int(
                        latest["VOLUME"]
                    ),
 
                "TradedValue":
                    round(
                        latest["TRADEDVALUE"],2
                    ),
 
                "DMA50":
                    round(
                        latest["DMA50"],2
                    ),
 
                "DMA100":
                    round(
                        latest["DMA100"],2
                    ),
 
                "DMA200":
                    round(
                        latest["DMA200"],2
                    ),
 
                "RVOL":
                    round(
                        latest["RVOL"],2
                    ),
 
                "Distance200DMA":
                    round(
                        latest[
                            "DISTANCE200DMA" ],2
                    ),
 
                "Breakout52W":
                    bool(
                        latest[
                            "BREAKOUT_52W"]
                    ),
 
                "Signal":
                    latest[
                        "Signal"
                    ]
 
            }
 
            results.append(row)
 
            print(
                f"{symbol} -> "
                f"{row['Signal']}"
            )
 
        except Exception as e:
 
            print(
                f"{symbol} -> ERROR"
            )
 
            print(e)
 
            continue
 
    # ---------------------------------------------------
    # Final DataFrame
    # ---------------------------------------------------
 
    final_df = pd.DataFrame(results)
 
    print(
        f"\nFinal result count: "
        f"{len(final_df)}"
    )
 
    if final_df.empty:
 
        print("\nNo stocks matched." )
 
        return
 
    # ---------------------------------------------------
    # Momentum Score
    # ---------------------------------------------------
 
    final_df["MomentumScore"] = (
        (final_df["Close"] > final_df["DMA50"]).astype(int)*20
        +
        (final_df["Close"] > final_df["DMA100"]).astype(int)*20
        + 
        (final_df["Close"] > final_df["DMA200"]).astype(int)*20 
        + 
        (final_df["RVOL"] > 1.5).astype(int)*20 
        + 
        (final_df["Distance200DMA" ] < 25).astype(int)*20
 
    )
    final_df["MomentumScore"]+=(final_df["RVOL"].fillna(0).clip(upper=2)*10 )

    #-----------------------------------
    #MomentumSignal
    #------------------------------------

    final_df["MomentumSignal"] = "Weak"
 
    final_df.loc[
        final_df["MomentumScore"] >= 80,
        "MomentumSignal"
    ] = "Strong"
    
    final_df.loc[
        (final_df["MomentumScore"] >= 60)
        & (final_df["MomentumScore"] < 80),
        "MomentumSignal"
    ] = "Moderate"
 
    # ---------------------------------------------------
    # Sector Mapping
    # ---------------------------------------------------
 
    try:
 
        sector_df = pd.read_csv(
            "data/sector_mapping.csv"
        )
 
        final_df = final_df.merge(
            sector_df,
            on="Symbol",
            how="left"
        )
 
    except Exception as e:
 
        print(
            "Sector mapping "
            f"failed: {e}"
        )
 
    # ---------------------------------------------------
    # Ranking
    # ---------------------------------------------------
 
    signal_rank = {
 
        "STRONG BUY": 4,
        "BUY": 3,
        "HOLD": 2,
        "AVOID": 1
 
    }
 
    final_df["SignalRank"] = (final_df["Signal"].map(signal_rank))
 
    final_df = final_df.sort_values(
        by=[
            "SignalRank",
            "MomentumScore",
            "RVOL",
            "TradedValue"
        ],
        ascending=False
    )
 
    final_df.drop(
        columns=["SignalRank"],
        inplace=True
    )
 
    # ---------------------------------------------------
    # Export Excel
    # ---------------------------------------------------
 
    ReportGenerator.generate(final_df)
 
    print("\nProduction screener ""generated successfully." )
 
 
if __name__ == "__main__":
    run()