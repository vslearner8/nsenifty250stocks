import pandas as pd
from pathlib import Path
 
# -----------------------------------------
# Sector Master Mapping
# -----------------------------------------
 
SECTOR_MAP = {
 
    # BANKING
    "HDFCBANK": "Banking",
    "ICICIBANK": "Banking",
    "SBIN": "Banking",
    "AXISBANK": "Banking",
    "KOTAKBANK": "Banking",
    "INDUSINDBK": "Banking",
    "BANKBARODA": "Banking",
    "PNB": "Banking",
    "FEDERALBNK": "Banking",
    "IDFCFIRSTB": "Banking",
    "AUBANK": "Banking",
 
    # FINANCIAL SERVICES
    "BAJFINANCE": "Financial Services",
    "BAJAJFINSV": "Financial Services",
    "CHOLAFIN": "Financial Services",
    "MUTHOOTFIN": "Financial Services",
    "SHRIRAMFIN": "Financial Services",
    "LICHSGFIN": "Financial Services",
    "PFC": "Financial Services",
    "RECLTD": "Financial Services",
 
    # INSURANCE
    "SBILIFE": "Insurance",
    "HDFCLIFE": "Insurance",
    "ICICIPRULI": "Insurance",
    "ICICIGI": "Insurance",
    "LICI": "Insurance",
 
    # IT
    "TCS": "IT",
    "INFY": "IT",
    "WIPRO": "IT",
    "TECHM": "IT",
    "HCLTECH": "IT",
    "LTIM": "IT",
    "PERSISTENT": "IT",
    "MPHASIS": "IT",
    "COFORGE": "IT",
    "OFSS": "IT",
 
    # AUTO
    "MARUTI": "Auto",
    "TATAMOTORS": "Auto",
    "M&M": "Auto",
    "BAJAJ-AUTO": "Auto",
    "HEROMOTOCO": "Auto",
    "ASHOKLEY": "Auto",
    "EICHERMOT": "Auto",
    "TVSMOTOR": "Auto",
    "BALKRISIND": "Auto",
 
    # PHARMA
    "SUNPHARMA": "Pharma",
    "DRREDDY": "Pharma",
    "CIPLA": "Pharma",
    "DIVISLAB": "Pharma",
    "AUROPHARMA": "Pharma",
    "LUPIN": "Pharma",
    "TORNTPHARM": "Pharma",
    "ALKEM": "Pharma",
    "ZYDUSLIFE": "Pharma",
 
    # FMCG
    "ITC": "FMCG",
    "HINDUNILVR": "FMCG",
    "NESTLEIND": "FMCG",
    "BRITANNIA": "FMCG",
    "DABUR": "FMCG",
    "MARICO": "FMCG",
    "GODREJCP": "FMCG",
    "COLPAL": "FMCG",
    "UBL": "FMCG",
 
    # ENERGY
    "RELIANCE": "Energy",
    "ONGC": "Energy",
    "IOC": "Energy",
    "BPCL": "Energy",
    "HINDPETRO": "Energy",
    "OIL": "Energy",
    "PETRONET": "Energy",
 
    # POWER & UTILITIES
    "NTPC": "Power",
    "POWERGRID": "Power",
    "ADANIGREEN": "Power",
    "TATAPOWER": "Power",
    "NHPC": "Power",
    "TORNTPOWER": "Power",
 
    # METALS
    "TATASTEEL": "Metals",
    "JSWSTEEL": "Metals",
    "HINDALCO": "Metals",
    "VEDL": "Metals",
    "SAIL": "Metals",
    "NMDC": "Metals",
    "JINDALSTEL": "Metals",
 
    # TELECOM
    "BHARTIARTL": "Telecom",
    "IDEA": "Telecom",
 
    # CEMENT
    "ULTRACEMCO": "Cement",
    "SHREECEM": "Cement",
    "ACC": "Cement",
    "AMBUJACEM": "Cement",
    "DALBHARAT": "Cement",
 
    # REALTY
    "DLF": "Realty",
    "LODHA": "Realty",
    "OBEROIRLTY": "Realty",
    "GODREJPROP": "Realty",
    "PRESTIGE": "Realty",
 
    # CONSUMER DURABLES
    "TITAN": "Consumer",
    "VOLTAS": "Consumer",
    "WHIRLPOOL": "Consumer",
    "CROMPTON": "Consumer",
 
    # CAPITAL GOODS
    "LT": "Capital Goods",
    "SIEMENS": "Capital Goods",
    "ABB": "Capital Goods",
    "CUMMINSIND": "Capital Goods",
    "POLYCAB": "Capital Goods",
    "CGPOWER": "Capital Goods",
    "BHEL": "Capital Goods",
 
    # CHEMICALS
    "PIDILITIND": "Chemicals",
    "SRF": "Chemicals",
    "DEEPAKNTR": "Chemicals",
    "AARTIIND": "Chemicals",
    "NAVINFLUOR": "Chemicals",
 
    # TEXTILES
    "PAGEIND": "Textiles",
    "TRIDENT": "Textiles",
 
    # AVIATION
    "INDIGO": "Aviation",
 
    # RETAIL
    "TRENT": "Retail",
    "DMART": "Retail"
}
 
# -----------------------------------------
# Load Nifty250 Universe
# -----------------------------------------
 
nifty_file = Path("data/nifty250.csv")
 
df = pd.read_csv(nifty_file)
 
sector_df = pd.DataFrame()
 
sector_df["Symbol"] = (
    df["Symbol"]
    .astype(str)
    .str.strip()
)
 
sector_df["Sector"] = (
    sector_df["Symbol"]
    .map(SECTOR_MAP)
    .fillna("Unknown")
)
 
sector_df = sector_df.sort_values("Symbol")
 
output_file = Path("data/sector_mapping.csv")
 
sector_df.to_csv(
    output_file,
    index=False
)
 
print(
    f"Created sector mapping with "
    f"{len(sector_df)} symbols"
)
 
print(
    sector_df["Sector"]
    .value_counts()
)
 