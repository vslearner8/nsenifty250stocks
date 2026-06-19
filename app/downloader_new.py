import os
import requests
import pandas as pd
from datetime import datetime
from io import StringIO
from app.config import BHAVCOPY_DIR
 
class NSEDownloader:
    @staticmethod
    def download_bhavcopy(target_date=None):
        """
        Downloads the daily full Equity Bhavcopy from NSE archives for a specific date.
        If no date is provided, defaults to today's date.
        
        :param target_date: datetime object or string in 'YYYY-MM-DD' format
        """
        # Parse or default the target date
        if target_date is None:
            date_obj = datetime.today()
        elif isinstance(target_date, str):
            date_obj = datetime.strptime(target_date, "%Y-%m-%d")
        else:
            date_obj = target_date
 
        # Format date specifically for the NSE archive file layout (DDMMYYYY)
        date_str = date_obj.strftime("%d%m%Y")
        
        # Correct URL for full comprehensive EOD report
        url = f"https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{date_str}.csv"
        
        # Standard browser headers required to bypass NSE blocks
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9",
            "Referer": "https://www.nseindia.com/"
        }
        
        session = requests.Session()
        
        try:
            # Step 1: Hit the main domain first to initialize cookies/session state
            session.get("https://www.nseindia.com", headers=headers, timeout=10)
            
            # Step 2: Request the actual CSV payload from archives
            response = session.get(url, headers=headers, timeout=30)
            
            # If the market was closed (weekend/holiday), NSE returns a 404
            if response.status_code == 404:
                print(f"No Bhavcopy found for {date_obj.strftime('%Y-%m-%d')}. Market might have been closed.")
                return False
                
            if response.status_code != 200:
                raise Exception(f"NSE API failed with status code: {response.status_code}")
            
            # Step 3: Read CSV data cleanly straight into Pandas
            # Strip trailing/leading spaces from column names often present in NSE data
            csv_data = StringIO(response.text)
            df = pd.read_csv(csv_data)
            df.columns = df.columns.str.strip()
            
            # Step 4: Map and filter columns to match your original schema rules
            # The archive file uses uppercase standards: 'SYMBOL', 'CLOSE', 'TTL_TRD_QNT', etc.
            processed_rows = []
            for _, row in df.iterrows():
                processed_rows.append({
                    "Symbol": row.get("SYMBOL"),
                    "Close": row.get("CLOSE"),
                    "Volume": row.get("TTL_TRD_QNT", 0),
                    "TradedValue": row.get("TURNOVER_LACS", 0) # Reported in Lakhs by default here
                })
                
            final_df = pd.DataFrame(processed_rows)
            
            # Step 5: Save output to destination
            os.makedirs(BHAVCOPY_DIR, exist_ok=True)
            output_file = BHAVCOPY_DIR / f"bhavcopy_{date_str}.csv"
            
            final_df.to_csv(output_file, index=False)
            print(f"NSE data downloaded successfully to {output_file}")
            return True
 
        except Exception as e:
            print(f"Error downloading Bhavcopy: {str(e)}")
            return False
 