import requests
import pandas as pd
 
from app.config import BHAVCOPY_DIR
 
 
class NSEDownloader:
 
    @staticmethod
    def download_bhavcopy():
 
        url = (
            "https://www.nseindia.com/api/"
            "market-data-pre-open?key=NIFTY"
        )
 
        headers = {
            "User-Agent": (
                "Mozilla/5.0 "
                "(Windows NT 10.0; Win64; x64)"
            ),
            "Accept-Language": "en-US,en;q=0.9",
            "Referer": "https://www.nseindia.com/",
        }
 
        session = requests.Session()
 
        # Generate cookies
        session.get(
            "https://www.nseindia.com",
            headers=headers,
            timeout=10
        )
 
        response = session.get(
            url,
            headers=headers,
            timeout=30
        )
 
        if response.status_code != 200:
 
            raise Exception(
                f"NSE API failed: {response.status_code}"
            )
 
        data = response.json()
 
        rows = []
 
        for item in data["data"]:
 
            meta = item["metadata"]
 
            rows.append({
 
                "Symbol": meta.get("symbol"),
 
                "Close": meta.get("lastPrice"),
 
                "Volume": meta.get(
                    "totalTradedVolume",
                    0
                ),
 
                "TradedValue": meta.get(
                    "totalTradedValue",
                    0
                )
 
            })
 
        df = pd.DataFrame(rows)
 
        output_file = (
            BHAVCOPY_DIR /
            "nifty250.csv"
        )
 
        df.to_csv(output_file, index=False)
 
        print(
            "NSE data downloaded successfully."
        )