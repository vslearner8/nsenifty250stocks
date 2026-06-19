import pandas as  pd
def get_nifty250():
    df=pd.read_csv("data/nifty250.csv")
    return df["Symbol"].dropna().tolist()