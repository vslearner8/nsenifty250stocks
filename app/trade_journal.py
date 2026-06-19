import pandas as pd
import os
from datetime import datetime
 
 
class TradeJournal:
 
    FILE = "data/trades.csv"
 
    @staticmethod
    def initialize():
 
        if not os.path.exists(TradeJournal.FILE):
 
            df = pd.DataFrame(
                columns=[
                    "Date",
                    "Symbol",
                    "Action",
                    "Price",
                    "Quantity",
                    "Notes"
                ]
            )
 
            df.to_csv(
                TradeJournal.FILE,
                index=False
            )
 
    @staticmethod
    def save_trade(
        symbol,
        action,
        price,
        quantity,
        notes
    ):
 
        TradeJournal.initialize()
 
        df = pd.read_csv(
            TradeJournal.FILE
        )
 
        new_trade = pd.DataFrame(
            [{
                "Date": datetime.now(),
                "Symbol": symbol,
                "Action": action,
                "Price": price,
                "Quantity": quantity,
                "Notes": notes
            }]
        )
 
        df = pd.concat(
            [df, new_trade],
            ignore_index=True
        )
 
        df.to_csv(
            TradeJournal.FILE,
            index=False
        )
 
    @staticmethod
    def load_trades():
 
        TradeJournal.initialize()
 
        return pd.read_csv(TradeJournal.FILE)