import pandas as pd
from datetime import datetime

from app.config import BHAVCOPY_DIR


class BhavcopyProcessor:

    @staticmethod
    def load_latest():

        file_path = (
            BHAVCOPY_DIR /
            "nifty250.csv"
        )

        df = pd.read_csv(file_path)

        return df

    @staticmethod
    def clean(df):

        today = datetime.now().strftime(
            "%Y-%m-%d"
        )

        df["Date"] = today

        columns = [
            "Date",
            "Symbol",
            "Close",
            "Volume",
            "TradedValue"
        ]

        return df[columns]
