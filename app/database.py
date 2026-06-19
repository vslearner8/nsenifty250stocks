import sqlite3
import pandas as pd
from app.config import DB_PATH,DB_FILE


class DatabaseManager:

    @staticmethod
    def get_connection():

        return sqlite3.connect(DB_PATH)

    @staticmethod
    def initialize():

        conn = DatabaseManager.get_connection()

        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_history (

            Date TEXT,
            Symbol TEXT,
            Close REAL,
            Volume REAL,
            TradedValue REAL

        )
        """)

        conn.commit()
        conn.close()
    
    
    @staticmethod
    def insert_history(df):
    
        conn = sqlite3.connect(DB_FILE)
    
        for _, row in df.iterrows():
    
            conn.execute(
                """
                INSERT OR REPLACE INTO stock_history
                (
                    Date,
                    Symbol,
                    Close,
                    Volume,
                    TradedValue
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    row["Date"],
                    row["Symbol"],
                    row["Close"],
                    row["Volume"],
                    row["TradedValue"]
                )
            )
    
        conn.commit()
        conn.close()

    @staticmethod
    def load_symbol_history(symbol):

        conn = DatabaseManager.get_connection()

        query = f"""
        SELECT *
        FROM stock_history
        WHERE Symbol = '{symbol}'
        ORDER BY Date
        """

        df = pd.read_sql(query, conn)

        conn.commit()
        conn.close()

        return df
